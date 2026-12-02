"""🔀 Move Jobs → 📥 Move Unassigned jobs to another day (stay in UA, 3.0.1), on the fake Dispatch
board (board_moves.html): the whole Unassigned tab (+ Tray tab, every page) or ＋ All Unassigned goes
to another day at the same times and lengths, still with no tech; no assign or unassign is sent; a
job with a tech is left alone (picked, or given a tech between Review and Move); refusals; ↩ Put back."""
import sys, time, pathlib, json, datetime
from playwright.sync_api import sync_playwright
import fastclock

HERE = pathlib.Path(__file__).parent
TOOLBOX = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / 'toolbox.js').read_text()
URL = (HERE / 'board_moves.html').as_uri()
# A copy without this way yet (toolbox.js before 3.0.1 is promoted): nothing to check here.
if "'uaDay'" not in TOOLBOX:
    print('SKIP this copy of the Toolbox has no 📥 Move Unassigned jobs to another day (added in 3.0.1)')
    sys.exit(0)
fails = []
def check(cond, what):
    print(('PASS ' if cond else 'FAIL ') + what)
    if not cond: fails.append(what)

def B(page, text):
    return page.locator('#st-toolbox button:visible', has_text=text).first
def T(page):
    return page.locator('#st-toolbox').inner_text()
def ev(page, js):
    return page.evaluate(js)
def log(page):
    return ev(page, "() => Array.from(document.querySelectorAll('#st-toolbox pre')).filter(p => p.offsetParent).map(p => p.textContent).join('\\n')")
def busy(page):
    return ev(page, "() => !!Array.from(document.querySelectorAll('#st-toolbox button')).find(b => b.offsetParent && /^Stop/.test(b.textContent))")
def wait_done(page, t=60):
    time.sleep(0.4); end = time.time() + t
    while time.time() < end:
        if not busy(page): return True
        fastclock.skip(page)
    return False
def review(page):
    B(page, 'Review').click()
    page.wait_for_function("() => { const b = document.getElementById('st-move-go'); return (b && b.offsetParent) || /Couldn't check|signed you out|Nothing to do|has no jobs|isn't on the board|Pick another day|has passed|Pick the day/.test(document.getElementById('st-toolbox').innerText); }", timeout=20000)
    time.sleep(0.2)
    return T(page)
def review_text(page):
    return ev(page, "() => { const b = document.getElementById('st-move-go'); return b && b.offsetParent ? b.closest('div').parentElement.innerText : ''; }")
def go_text(page):
    return ev(page, "() => document.getElementById('st-move-go').textContent")
def go(page):
    page.click('#st-move-go')
    return wait_done(page)
def tick(page, kind):
    page.check('#st-toolbox input.st-move-tick-' + kind)
def mode(page, label):
    page.locator('#st-toolbox label:visible', has_text=label).first.locator('input').check()
def day_from(page, tech):
    page.select_option('#st-move-day-from', str(tech))
def day_to(page, tech):
    page.select_option('#st-move-day-to', str(tech) if tech else '')
def ymd(d):
    return d.strftime('%Y-%m-%d')
def set_day(page, d):
    page.fill('#st-move-day', ymd(d))
def appt(page, a):
    return ev(page, "() => { const x = APPTS[%d]; return { techs: x.techs.slice().sort((a, b) => a - b), s: x.s.getTime(), e: x.e.getTime(), ws: x.ws ? new Date(x.ws).getTime() : null }; }" % a)
def local(page, a):
    """[y, m, d, h, min] of an appointment's start, in the page's time."""
    return ev(page, "() => { const d = APPTS[%d].s; return [d.getFullYear(), d.getMonth() + 1, d.getDate(), d.getHours(), d.getMinutes()]; }" % a)
def calls(page):
    return ev(page, "() => window.calls.slice()")
def snapshot(page):
    return ev(page, "() => JSON.stringify(Object.keys(APPTS).map(k => [k, APPTS[k].techs.slice().sort((a, b) => a - b), APPTS[k].s.getTime(), APPTS[k].e.getTime(), APPTS[k].ws ? new Date(APPTS[k].ws).getTime() : null]))")
def put_back(page):
    B(page, 'Put back').click()
    page.wait_for_function("() => { const b = document.getElementById('st-move-go'); return b && b.offsetParent; }", timeout=20000)
    time.sleep(0.2)
    for k in ('status', 'booked', 'shared', 'window', 'skills'):
        if page.locator('#st-toolbox input.st-move-tick-' + k).count(): tick(page, k)
    return go(page)
def page_today(page):
    y, m, d = ev(page, "() => { const d = new Date(); return [d.getFullYear(), d.getMonth() + 1, d.getDate()]; }")
    return datetime.date(y, m, d)

def clear_jobs(page):
    if B(page, 'Clear').count(): B(page, 'Clear').click()
def type_jobs(page, nums):
    page.fill('#st-toolbox input:visible[placeholder^="Or type job"]', nums)
    page.locator('#st-toolbox button:visible', has_text='Add').filter(has_not_text='All').filter(has_not_text='note').first.click()

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={'width': 1400, 'height': 1100})
    fastclock.install(page)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(URL + '#/DispatchBoard')
    page.wait_for_selector('a.appointment')
    page.evaluate(TOOLBOX)
    B(page, 'Move Jobs').click()
    page.wait_for_function("() => document.querySelectorAll('#st-move-to option').length > 1", timeout=10000)
    today = page_today(page)
    tomorrow, day2 = today + datetime.timedelta(days=1), today + datetime.timedelta(days=2)
    start = snapshot(page)
    UA = (9101, 9102, 9103)

    # ---- The mode and its controls ----
    check('Move Unassigned jobs to another day' in T(page), 'the new way is listed')
    mode(page, 'Move Unassigned jobs to another day')
    check(page.locator('#st-move-day').is_visible(), 'Day is shown')
    check(ev(page, "() => document.getElementById('st-move-day').value") == ymd(tomorrow), 'Day starts as the day after the board\'s')
    check(B(page, 'Tray tab').is_visible() and B(page, 'All Unassigned').is_visible(), '+ Tray tab and ＋ All Unassigned are there')
    check(not page.locator('#st-move-to').is_visible() and not page.locator('#st-move-day-from').is_visible(), 'no tech lists')
    check('Jobs that have a tech are left alone' in T(page), 'the hint says jobs with a tech stay')
    check(B(page, 'Review').is_disabled(), 'Review waits for a picked job')

    # ---- Refusals ----
    B(page, 'Tray tab').click()
    page.wait_for_function("() => /3 jobs picked/.test(document.getElementById('st-toolbox').innerText)", timeout=10000)
    set_day(page, today)
    review(page)
    check('Pick another day' in T(page), 'the board\'s own day is refused')
    set_day(page, today - datetime.timedelta(days=1))
    review(page)
    check('has passed' in T(page), 'a day that has passed is refused')
    check(snapshot(page) == start and not calls(page), 'nothing changed by the refusals')

    # ---- The whole Unassigned tab, plus a job on a tech (Amy Lee, Jack W) ----
    type_jobs(page, '7001')
    set_day(page, day2)
    review(page)
    rt = review_text(page)
    check("Unassigned list" in rt.splitlines()[0], 'the review says it: ' + rt.splitlines()[0])
    for c in ('Ivy Kim', 'Jon Poe', 'Kim Wu'):
        check(c in rt, c + ' is in the review')
    check('Amy Lee' in rt and "isn't in Unassigned (on Jack W)" in rt, 'the job on a tech is left alone, saying so')
    check('No tech is added' in rt, 'the review says no tech is added')
    check(go_text(page) == 'Move 3 jobs', 'Go moves the 3: ' + go_text(page))
    before = {a: appt(page, a) for a in UA + (9001,)}
    check(go(page), 'the run finished')
    for a in UA:
        y, mo, d, hh, mi = local(page, a)
        x = appt(page, a)
        check(datetime.date(y, mo, d) == day2, '#%d is on %s now' % (a, day2))
        check(x['e'] - x['s'] == before[a]['e'] - before[a]['s'], '#%d keeps its length' % a)
        check(x['techs'] == [], '#%d still has no tech (Unassigned)' % a)
    for a, h in ((9101, 9), (9102, 10), (9103, 14)):
        check(local(page, a)[3:] == [h, 0], '#%d keeps its clock time %d:00' % (a, h))
    check(appt(page, 9001) == before[9001], 'the job on a tech didn\'t move')
    check(not [c for c in calls(page) if c[0] != 'time'], 'no assign or unassign sent')
    puts = ev(page, "() => window.timePuts.map(p => p.body)")
    check(len(puts) == 3 and all(p_['technicianIdsToAdd'] == [] and p_['technicianIdsToRemove'] == [] for p_ in puts), 'three new times, no techs')
    check('3 done' in T(page), 'done: 3')
    put_back(page)
    for a in UA:
        check(appt(page, a) == before[a], '#%d put back exactly' % a)
    check(snapshot(page) == start, 'the whole board is as it started')

    # ---- ＋ All Unassigned, and a job given a tech between Review and Move ----
    ev(page, "() => { window.calls = []; window.timePuts = []; }")
    clear_jobs(page)
    B(page, 'All Unassigned').click()
    page.wait_for_function("() => /3 jobs picked/.test(document.getElementById('st-toolbox').innerText)", timeout=10000)
    set_day(page, tomorrow)
    review(page)
    check(go_text(page) == 'Move 3 jobs', '＋ All Unassigned: Go moves the 3')
    ev(page, "() => { APPTS[9102].techs = [102]; }")   # a dispatcher puts Jon Poe on Blake meanwhile
    check(go(page), 'run finished')
    check(local(page, 9101)[2] == tomorrow.day and local(page, 9103)[2] == tomorrow.day, 'the two still in Unassigned moved')
    check(local(page, 9102)[2] == today.day and appt(page, 9102)['techs'] == [102], 'the one given a tech since stayed where it is')
    check('changed since the review' in log(page), 'the run says it changed since the review')
    put_back(page)
    ev(page, "() => { APPTS[9102].techs = []; }")
    check(snapshot(page) == start, 'put back')

    check(not errors, 'no page errors: %s' % errors)
    b.close()

print('\n%d failed' % len(fails) if fails else '\nall passed')
sys.exit(1 if fails else 0)
