"""Runs the Toolbox tests against ../toolbox.js (or the file given) and prints a summary.

    python3 tests/run_all.py              # every suite, a few at a time
    python3 tests/run_all.py other.js     # tests another copy
    python3 tests/run_all.py moves texts  # only the suites with "moves" or "texts" in their name
                                          # (a quick check while working on one tool; the full
                                          # run is still what counts before a release)
    python3 tests/run_all.py --jobs 1     # one suite at a time, like before
    python3 tests/run_all.py --shard 2/3  # only the second of three equal shares of the suites
                                          # (GitHub runs the three shares on three machines at once)

Suites run side by side (each in its own browser, on its own fake board), which takes about half
the time. The suites that time how fast the Toolbox is (ALONE, below) run afterwards with nothing
else going, so their timing checks measure the Toolbox, not a busy computer.

Needs Python 3 and Playwright (pip install playwright, then: playwright install chromium).
The tests use fake copies of the Dispatch board, so nothing touches ServiceTitan.
"""
import os, pathlib, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = pathlib.Path(__file__).parent
# Suites with checks on how long things take: run one at a time, after the others.
ALONE = {'test_move_speed.py', 'test_concurrency.py', 'test_message_speed.py'}

args = sys.argv[1:]
jobs = max(2, min(3, os.cpu_count() or 2))
if '--jobs' in args:
    i = args.index('--jobs')
    jobs = max(1, int(args[i + 1]))
    del args[i:i + 2]
# About how long each suite takes, in seconds (a full run, Dec 2026), to share them out evenly.
# A suite not listed (a new one) is guessed from its size. Only the balance depends on these.
SECONDS = {
    'test_safety_regressions.py': 108, 'test_move_safety.py': 55, 'test_move_jobs.py': 44,
    'test_built_to_last.py': 37, 'test_concurrency.py': 32, 'test_tech_router.py': 31,
    'test_move_speed.py': 30, 'test_message_speed.py': 30, 'test_customer_texts.py': 29,
    'test_confirm_replies.py': 26, 'test_job_notifications.py': 23, 'test_job_info.py': 21,
    'test_notes.py': 19, 'test_business_unit.py': 18, 'test_tech_menu.py': 17,
    'test_plan_modes.py': 17, 'test_move_day.py': 17, 'test_panel_size.py': 13,
    'test_guide.py': 13, 'test_place_job.py': 12, 'test_install_page.py': 11,
    'test_confirm_skip.py': 11, 'test_router_holds.py': 10, 'test_review_fixes.py': 10,
    'test_outreach.py': 10, 'test_offers.py': 10, 'test_msg_teams.py': 10, 'test_trades.py': 9,
    'test_board_reads.py': 9, 'test_unconfirm.py': 8, 'test_talked_today.py': 8,
    'test_dispatch_pro.py': 8, 'test_when.py': 7, 'test_phone_calls.py': 7,
    'test_move_jobs_day.py': 7, 'test_move_ua_day.py': 6, 'test_notify_types.py': 5,
    'test_new_techs.py': 5, 'test_animations.py': 5, 'test_older_texts.py': 4,
    'test_tech_messages.py': 3, 'test_route_view.py': 3, 'test_no_permission.py': 3,
    'test_departments.py': 3, 'test_route_real.py': 2
}
# --shard i/n: this machine's share of the suites. Every suite is in exactly one share, so the n
# shares together run everything once. Longest suites are shared out first (SECONDS, above), so the
# shares take about as long as each other; the timing suites (ALONE) are spread one to a share.
shard = None
if '--shard' in args:
    i = args.index('--shard')
    k, n = (int(x) for x in args[i + 1].split('/'))
    if not (1 <= k <= n): sys.exit('--shard wants i/n with 1 <= i <= n, like 2/3')
    shard = (k, n)
    del args[i:i + 2]
target = next((a for a in args if a.endswith('.js')), str(HERE.parent / 'toolbox.js'))
words = [a for a in args if not a.endswith('.js')]
suites = sorted(HERE.glob('test_*.py'))
if words:
    suites = [t for t in suites if any(w.lower() in t.name.lower() for w in words)]
    if not suites:
        print('No suite matches: ' + ', '.join(words))
        sys.exit(1)
if shard:
    k, n = shard
    secs = lambda t: SECONDS.get(t.name, t.stat().st_size / 2000)
    def deal(group):
        # Longest first, each to the share with the least so far: every machine finishes about together.
        load, mine = [0.0] * n, []
        for t in sorted(group, key=lambda t: (-secs(t), t.name)):
            j = load.index(min(load))
            load[j] += secs(t)
            if j == k - 1: mine.append(t)
        return mine
    suites = deal([t for t in suites if t.name not in ALONE]) + deal([t for t in suites if t.name in ALONE])
    print('Share %d of %d: %d suites' % (k, n, len(suites)), flush=True)

def run(t):
    started = time.time()
    out = subprocess.run([sys.executable, str(t), target], capture_output=True, text=True)
    return t, out, time.time() - started

results = {}
def report(r):
    t, out, secs = r
    text = out.stdout + out.stderr
    p = text.count('\nPASS ') + text.startswith('PASS ')
    f = text.count('\nFAIL ') + text.startswith('FAIL ')
    crashed = 'Traceback' in text
    status = 'CRASHED' if crashed else ('FAILED' if f or out.returncode else 'ok')
    results[t.name] = (p, f, status)
    print('%-32s %3d passed  %2d failed  %4.0fs  %s' % (t.name, p, f, secs, status), flush=True)
    if status != 'ok':
        for line in text.splitlines():
            if line.startswith('FAIL ') or 'Error' in line:
                print('    ' + line, flush=True)

start = time.time()
together = [t for t in suites if t.name not in ALONE]
alone = [t for t in suites if t.name in ALONE]
if jobs > 1:
    # The longest suites start first, so the run doesn't end waiting on one slow straggler.
    order = sorted(together, key=lambda t: -t.stat().st_size)
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for f in as_completed([pool.submit(run, t) for t in order]):
            report(f.result())
else:
    for t in together:
        report(run(t))
for t in alone:
    report(run(t))

total_pass = sum(r[0] for r in results.values())
total_fail = sum(r[1] for r in results.values())
bad = [n for n, r in results.items() if r[2] != 'ok']
print('\n%d passed, %d failed in %.0fs (%d suites, %d at a time)' % (total_pass, total_fail, time.time() - start, len(results), jobs))
sys.exit(1 if bad else 0)
