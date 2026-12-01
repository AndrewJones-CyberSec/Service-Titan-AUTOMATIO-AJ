"""🛟 Built to last (3.0).

- control.json next to toolbox.js (served here from a small local web server, like GitHub Pages):
  none (404), a 📣 message (✕ hides it), a tool turned off (its tile says why and it won't open),
  the whole Toolbox off, a 🏠 new home, a typo (yellow bar, the last good one still counts),
  unreachable (the last one read still counts), and a tool turned off while it's open.
- A tool that can't start: its tile says so, it won't open, every other tool still works.
- The Toolbox can't start at all: a red card with the error, 📋 Copy report, and Close.
- Errors from the Toolbox's own code go to the yellow bar and the problem log in the report.
- 💾 Back up and 📂 Restore: a file with the settings (not the screen's size and place), put back.

Runs on tests/board_moves.html."""
import sys, re, json, pathlib, tempfile, threading, functools, http.server
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
TOOLBOX = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / 'toolbox.js').read_text()
URL = (HERE / 'board_moves.html').as_uri()
fails = []
def check(cond, what):
    print(('PASS ' if cond else 'FAIL ') + what)
    if not cond: fails.append(what)

# A stand-in for GitHub Pages: control.json is whatever the test writes (or nothing).
SITE = pathlib.Path(tempfile.mkdtemp())
class Pages(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')   # GitHub Pages sends this too
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Pages, directory=str(SITE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
HOME = 'http://127.0.0.1:%d/' % srv.server_address[1]
CTL = SITE / 'control.json'
def control(data):
    if data is None:
        if CTL.exists(): CTL.unlink()
    elif isinstance(data, str): CTL.write_text(data)
    else: CTL.write_text(json.dumps(data))

def ev(page, js, arg=None):
    return page.evaluate(js, arg) if arg is not None else page.evaluate(js)
def start(b, home=True, brk=None, keep=False):
    page = b.new_page(viewport={'width': 1400, 'height': 950}, accept_downloads=True)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(URL + '#/DispatchBoard')
    page.wait_for_selector('a.appointment')
    if not keep: ev(page, "() => { localStorage.clear(); localStorage.setItem('stSeenVersion', 'x'); localStorage.setItem('stGuideSeen', '1'); }")
    ev(page, "(a) => { window.__stToolboxHome = a[0]; window.__stToolboxBreak = a[1]; }", [HOME if home else '', brk or ''])
    page.evaluate(TOOLBOX)
    page.wait_for_timeout(700)
    return page, errors
def bar(page):
    return ev(page, "() => { const b = document.getElementById('st-control-bar'); return b && b.style.display !== 'none' ? b.innerText : ''; }")
def yellow(page):
    return ev(page, "() => { const b = Array.from(document.querySelectorAll('#st-toolbox > .st-bar')).find(b => b.style.display !== 'none' && /may have changed|turned off|didn.t start|Off for now|ran into/.test(b.innerText)); return b ? b.innerText : ''; }")
def tile(page, key):
    return ev(page, "(k) => { const t = document.querySelector('#st-toolbox .st-tile[data-tool=' + k + ']'); return t ? t.innerText : ''; }", key)
def view(page):
    return ev(page, "() => document.querySelector('#st-toolbox .st-head').innerText")
def open_tool(page, name):
    page.evaluate("() => { const h = document.getElementById('st-exp-head'); if (h && document.getElementById('st-exp').style.display === 'none') h.click(); }")
    page.locator('#st-toolbox .st-tile', has_text=name).click()
    page.wait_for_timeout(250)
def report(page):
    return ev(page, "() => window.__stToolbox.report()")

with sync_playwright() as p:
    b = p.chromium.launch()

    # ================= No control file =================
    control(None)
    page, errors = start(b)
    check(bar(page) == '', 'no control.json: no blue bar')
    check('Saved notes' in tile(page, 'notes') and '⛔' not in tile(page, 'texts'), 'no control.json: every tile as usual')
    r = report(page)
    check('Loaded from: ' + HOME in r and 'Control file: none' in r, 'the report says where it was loaded from and that there is no control file')
    check('Recent errors: none' in r and 'v3.' in r, 'the report has the version and the problem log (empty)')
    open_tool(page, 'Customer Texts')
    check('Customer Texts' in view(page), 'tools open as usual')
    check(not errors, 'no page errors (%s)' % errors[:2])
    page.close()

    # ================= A message =================
    control({'message': 'Customer Texts is slow today, be patient.', 'off': {}})
    page, errors = start(b)
    check('📣 Customer Texts is slow today' in bar(page), 'a message shows in the blue bar (%r)' % bar(page)[:60])
    page.locator('#st-control-bar button', has_text='Hide').click()
    check(bar(page) == '', '✕ Hide hides it')
    page.close()

    # ================= A tool turned off =================
    control({'off': {'Customer Texts': 'ServiceTitan changed the Chat Center; being fixed.', 'moves': False}})
    page, errors = start(b)
    t = tile(page, 'texts')
    check('⛔ Off for now: ServiceTitan changed the Chat Center' in t, 'its tile says it is off and why (%r)' % t)
    check('⛔' not in tile(page, 'moves'), '"moves": false leaves Move Jobs on')
    check(ev(page, "() => document.querySelector('#st-toolbox .st-tile[data-tool=texts]').classList.contains('st-off')"), 'the tile is marked off')
    page.locator('#st-toolbox .st-tile[data-tool=texts]').click()
    page.wait_for_timeout(200)
    check('Toolbox' in view(page) and 'Customer Texts' not in view(page), 'it does not open')
    check('turned off for now' in yellow(page), 'the bar says why (%r)' % yellow(page)[:80])
    open_tool(page, 'Move Jobs')
    check('Move Jobs' in view(page), 'the other tools still open')
    # Turned off while it's open: back to the menu, and it says so.
    control({'off': {'moves': 'Paused for a fix.'}})
    ev(page, "() => window.__stToolbox.checkControl()")
    page.wait_for_timeout(400)
    check('Toolbox' in view(page) and 'Move Jobs' not in view(page), 'a tool turned off while open goes back to the menu')
    check('Paused for a fix' in yellow(page), 'and says why (%r)' % yellow(page)[:80])
    check('⛔' not in tile(page, 'texts'), 'Customer Texts is back on once control.json says so')
    page.close()
    # Not loaded from its install page (pasted in some other way): no control file is read.
    page, errors = start(b, home=False)
    check('⛔' not in tile(page, 'moves') and 'Control file: none' in report(page), 'not loaded from its install page: no control file used')
    page.close()

    # ================= A typo: the last good one still counts =================
    control({'off': {'biz': 'Off while we check something.'}})
    page, errors = start(b)
    check('⛔' in tile(page, 'biz'), 'Business Unit off')
    CTL.write_text('{"off": {"biz": "x"')   # a typo
    ev(page, "() => window.__stToolbox.checkControl()")
    page.wait_for_timeout(400)
    check('Control file' in yellow(page) and 'typo' in yellow(page), 'a typo in control.json shows in the yellow bar (%r)' % yellow(page)[:90])
    check('Off while we check something' in tile(page, 'biz'), 'and the last good one still counts')
    check('typo' in report(page), 'the report says so too')
    # Fixed: the yellow bar goes.
    control({'off': {}})
    ev(page, "() => window.__stToolbox.checkControl()")
    page.wait_for_timeout(400)
    check('typo' not in yellow(page) and '⛔' not in tile(page, 'biz'), 'once it\'s fixed, the bar goes and the tool is back')
    # Can't be reached at all (GitHub down): the last one read still counts.
    control({'off': {'biz': 'Still off.'}})
    ev(page, "() => window.__stToolbox.checkControl()")
    page.wait_for_timeout(300)
    # Deleted (404) after it was read: the last copy still counts.
    control(None)
    ev(page, "() => window.__stToolbox.checkControl()")
    page.wait_for_timeout(300)
    check('Still off' in tile(page, 'biz') and 'missing on' in report(page), 'deleted after being read: the last copy still counts (3.0)')
    control({'off': {'biz': 'Still off.'}})
    page.route('**/control.json*', lambda r: r.abort())
    ev(page, "() => window.__stToolbox.checkControl()")
    page.wait_for_timeout(400)
    check('Still off' in tile(page, 'biz') and "couldn't be read" in report(page), 'unreachable: the last one read still counts, and the report says so')
    page.close()

    # ================= The whole Toolbox off =================
    control({'off': {'all': 'Down for maintenance until noon.'}})
    page, errors = start(b)
    check('turned off for now' in bar(page) and 'maintenance' in bar(page), 'the bar says the Toolbox is off (%r)' % bar(page)[:80])
    check(all('⛔' in tile(page, k) for k in ['notes', 'jobs', 'msgs', 'biz', 'texts', 'moves']), 'every tile says off')
    page.locator('#st-toolbox .st-tile[data-tool=notes]').click()
    check('Notes' not in view(page), 'no tool opens')
    check(page.locator('#st-control-bar button', has_text='Hide').count() == 0, 'it can\'t be hidden')
    page.close()

    # ================= A new home =================
    control({'moved': 'https://example.github.io/toolbox/', 'message': 'ignored while moved'})
    page, errors = start(b)
    t = bar(page)
    check('new home' in t and 'https://example.github.io/toolbox/' in t, 'the bar says where the new home is (%r)' % t[:100])
    check(ev(page, "() => document.querySelector('#st-control-bar a').href") == 'https://example.github.io/toolbox/', 'with a link to it')
    check('Saved notes' in tile(page, 'notes'), 'the tools still work meanwhile')
    page.close()
    # Already on the new home: no bar. Came through the old address's forwarder: the bar.
    control({'moved': HOME.replace('http://', 'https://')})
    page, errors = start(b)
    check(bar(page) == '', 'loaded from the new home itself: no "moved" bar')
    page.close()
    page = b.new_page()
    page.goto(URL + '#/DispatchBoard'); page.wait_for_selector('a.appointment')
    ev(page, "(h) => { localStorage.clear(); window.__stToolboxHome = h; window.__stToolboxForwarded = true; }", HOME)
    page.evaluate(TOOLBOX); page.wait_for_timeout(700)
    check('new home' in bar(page), 'came through the old address\'s forwarder: the "moved" bar')
    page.close()
    control({'moved': 'javascript:alert(1)'})
    page, errors = start(b)
    check(bar(page) == '', 'only an https address counts as a new home')
    page.close()
    control(None)

    # ================= A tool that can't start =================
    page, errors = start(b, brk='texts')
    check(ev(page, "() => !!document.getElementById('st-toolbox')"), 'the Toolbox still opens')
    check('Didn\'t start' in tile(page, 'texts'), 'the broken tool\'s tile says it didn\'t start (%r)' % tile(page, 'texts'))
    page.locator('#st-toolbox .st-tile[data-tool=texts]').click()
    check('Customer Texts' not in view(page), 'it doesn\'t open')
    check('didn\'t start' in yellow(page), 'the yellow bar says so (%r)' % yellow(page)[:80])
    open_tool(page, 'Move Jobs')
    check('Move Jobs' in view(page), 'the other tools still work')
    r = report(page)
    check('Customer Texts (starting): broken on purpose' in r and "Tools that didn't start: texts" in r, 'the report has the error and the tool')
    ev(page, "() => window.__stToolbox.close()")
    page.wait_for_timeout(700)
    check(ev(page, "() => !document.getElementById('st-toolbox') && !window.__stToolbox"), 'it still closes cleanly')
    check(not errors, 'no page errors (%s)' % errors[:2])
    page.close()

    # ================= The Toolbox can't start at all =================
    page, errors = start(b, brk='startup')
    card = ev(page, "() => { const c = document.getElementById('st-toolbox-crash'); return c ? c.innerText : ''; }")
    check('couldn\'t start' in card and 'broken on purpose' in card, 'a red card says it couldn\'t start, and why (%r)' % card[:80])
    check(ev(page, "() => !document.getElementById('st-toolbox')"), 'no half-built Toolbox is left on the page')
    check(ev(page, "() => !!(window.__stToolbox && window.__stToolbox.crashed)"), 'the bookmark can close it again')
    saved = json.loads(ev(page, "() => localStorage.getItem('stErrors')") or '[]')
    check(any(x['where'] == 'starting up' for x in saved), 'the problem log has it')
    page.locator('#st-toolbox-crash button', has_text='Close').click()
    check(ev(page, "() => !document.getElementById('st-toolbox-crash') && !window.__stToolbox"), 'Close removes the card')
    page.close()

    # ================= Errors from the Toolbox's own code =================
    page, errors = start(b)
    # An error thrown by the Toolbox's code (it goes by st-toolbox.js), and one by the page's own.
    ev(page, "() => { setTimeout(() => { throw new Error('the page itself'); }, 0); }")
    page.evaluate("setTimeout(() => { throw new Error('a toolbox problem'); }, 0)\n//# sourceURL=st-toolbox.js")
    page.wait_for_timeout(300)
    check('ran into a problem (a toolbox problem)' in yellow(page), 'the Toolbox\'s own error shows in the yellow bar (%r)' % yellow(page)[:90])
    r = report(page)
    check('a toolbox problem' in r and 'the page itself' not in r, 'the report has the Toolbox\'s error, not the page\'s')
    page.close()

    # ================= 💾 Back up and 📂 Restore =================
    page, errors = start(b)
    ev(page, """() => { localStorage.setItem('stNoteFolders', JSON.stringify([{ name: 'Mine', notes: ['Hello'] }])); localStorage.setItem('stMsgs', '["Good morning"]');
                        localStorage.setItem('stPos', '10,10'); localStorage.setItem('stErrors', '[]'); localStorage.setItem('somethingElse', 'x'); }""")
    with page.expect_download() as dl:
        page.locator('#st-keep-row button', has_text='Back up').click()
    path = dl.value.path()
    data = json.loads(pathlib.Path(path).read_text())
    check(dl.value.suggested_filename.startswith('toolbox-settings-') and dl.value.suggested_filename.endswith('.json'), 'it saves toolbox-settings-<day>.json (%s)' % dl.value.suggested_filename)
    check(data['toolbox'] == 'ServiceTitan Toolbox settings' and data['version'].startswith('3.'), 'the file says what it is and its version')
    s = data['settings']
    check('stNoteFolders' in s and 'stMsgs' in s, 'with the notes and messages')
    check('stPos' not in s and 'stErrors' not in s and 'somethingElse' not in s, 'but not the screen place, the problem log, or anything not the Toolbox\'s')
    check(re.search(r'💾 Saved \d+ settings', page.inner_text('#st-backup-box')) is not None, 'it says what it saved (%r)' % page.inner_text('#st-backup-box')[:40])
    # A new computer: nothing saved. Restore.
    ev(page, "() => { localStorage.clear(); }")
    page.set_input_files('#st-restore-file', path)
    page.wait_for_timeout(200)
    check('Restore' in page.inner_text('#st-backup-box') and 'settings' in page.inner_text('#st-backup-box'), 'it asks first, saying how many and from when')
    check(ev(page, "() => localStorage.getItem('stNoteFolders')") is None, 'nothing changes before it\'s confirmed')
    page.locator('#st-backup-box button', has_text='Restore').click()
    check('✅ Restored' in page.inner_text('#st-backup-box'), 'then restores and says to reopen')
    check(json.loads(ev(page, "() => localStorage.getItem('stNoteFolders')"))[0]['name'] == 'Mine', 'the notes are back')
    # Not a backup.
    bad = pathlib.Path(tempfile.mkdtemp()) / 'other.json'
    bad.write_text('{"hello": 1}')
    page.set_input_files('#st-restore-file', str(bad))
    page.wait_for_timeout(200)
    check('isn\'t a Toolbox settings backup' in page.inner_text('#st-backup-box'), 'another file is refused')
    check(not errors, 'no page errors (%s)' % errors[:2])
    page.close()

    # ================= Damaged saved settings (from the 3.0 break-it review) =================
    # A never-message list that can't be read blocks sending instead of counting as "nobody blocked".
    control(None)
    for bad in ['not json', '{"1":"Tech One"', '[]', '5']:
        page = b.new_page(viewport={'width': 1400, 'height': 950})
        page.goto(URL + '#/DispatchBoard'); page.wait_for_selector('a.appointment')
        ev(page, "(v) => { localStorage.clear(); localStorage.setItem('stSeenVersion', 'x'); localStorage.setItem('stGuideSeen', '1'); localStorage.setItem('stMsgTeams', '{}'); localStorage.setItem('stMsgNever', v); }", bad)
        page.evaluate(TOOLBOX); page.wait_for_timeout(500)
        open_tool(page, 'Tech Messages')
        page.wait_for_timeout(300)
        t = page.inner_text('#st-toolbox')
        check('never-message list saved in this browser is damaged' in t and 'Tech Messages' in view(page), 'Tech Messages with a damaged never-list (%s) sends nothing and says why' % bad)
        page.close()
    # Wrong-shaped saved settings don't stop a tool from starting.
    page = b.new_page(viewport={'width': 1400, 'height': 950})
    page.goto(URL + '#/DispatchBoard'); page.wait_for_selector('a.appointment')
    ev(page, "() => { localStorage.clear(); localStorage.setItem('stSeenVersion', 'x'); ['stMsgSel', 'stCtTypes', 'stCtPick', 'stMsgTeams', 'stMsgTeamIds'].forEach(k => localStorage.setItem(k, '5')); localStorage.setItem('stCtNever', '{}'); }")
    page.evaluate(TOOLBOX); page.wait_for_timeout(500)
    check(all("Didn't start" not in tile(page, k) for k in ['msgs', 'texts']), 'wrong-shaped saved settings don\'t stop Tech Messages or Customer Texts from starting')
    open_tool(page, 'Customer Texts')
    check('Customer Texts' in view(page), 'and Customer Texts opens')
    page.close()
    # "false", 0, "no", "off" in control.json leave a tool on.
    control({'off': {'texts': 'false', 'notes': 0, 'biz': 'No', 'moves': 'off', 'jobs': 'Broken today'}})
    page, errors = start(b)
    check(all('⛔' not in tile(page, k) for k in ['texts', 'notes', 'biz']) and '⛔' in tile(page, 'jobs') and '⛔' in tile(page, 'moves'), '"false", 0 and "No" leave a tool on; a reason, or "off", turns it off')
    page.close()
    control(None)
    # Restore: a damaged backup restores nothing; one that can't all be written restores nothing.
    page, errors = start(b)
    ev(page, "() => { localStorage.setItem('stMsgs', '[[\"a\",\"b\"]]'); }")
    d = pathlib.Path(tempfile.mkdtemp())
    (d / 'bad.json').write_text(json.dumps({'toolbox': 'ServiceTitan Toolbox settings', 'version': '3.0', 'saved': 'garbage', 'settings': {'stMsgs': '[["x","y"]]', 'stMsgNever': '[1,2]'}}))
    page.set_input_files('#st-restore-file', str(d / 'bad.json')); page.wait_for_timeout(200)
    check('damaged' in page.inner_text('#st-backup-box') and 'nothing was restored' in page.inner_text('#st-backup-box'), 'a backup with a wrong-shaped safety list is refused whole')
    check(ev(page, "() => localStorage.getItem('stMsgs')") == '[["a","b"]]', 'and nothing was changed')
    (d / 'ok.json').write_text(json.dumps({'toolbox': 'ServiceTitan Toolbox settings', 'version': 'x' * 500, 'saved': 'garbage', 'settings': {'stMsgs': '[["x","y"]]', 'stMsgNever': '{}', 'stCtNever': '[]'}}))
    page.set_input_files('#st-restore-file', str(d / 'ok.json')); page.wait_for_timeout(200)
    t = page.inner_text('#st-backup-box')
    check('an earlier day' in t and 'Invalid Date' not in t and 'xxxx' not in t and 'safety lists' in t, 'the question has no "Invalid Date" or junk version, and mentions the safety lists')
    ev(page, "() => { const orig = Storage.prototype.setItem; window.__n = 0; Storage.prototype.setItem = function (k, v) { if (/^stCtNever$/.test(k)) throw new Error('QuotaExceededError'); return orig.apply(this, arguments); }; }")
    page.locator('#st-backup-box button', has_text='Restore').click()
    check('Nothing was restored' in page.inner_text('#st-backup-box') and ev(page, "() => localStorage.getItem('stMsgs')") == '[["a","b"]]', 'storage full partway: everything written is put back')
    page.close()

    # ================= The testers' copy (next/toolbox.js) =================
    control({'off': {'texts': 'Paused.'}})
    page = b.new_page(viewport={'width': 1400, 'height': 950})
    page.goto(URL + '#/DispatchBoard'); page.wait_for_selector('a.appointment')
    ev(page, "(h) => { localStorage.clear(); localStorage.setItem('stSeenVersion', 'x'); window.__stToolboxHome = h + 'next/'; }", HOME)
    page.evaluate(TOOLBOX); page.wait_for_timeout(700)
    check(ev(page, "() => window.__stToolbox.channel") == 'next' and '· next' in ev(page, "() => document.getElementById('st-ver-pill').textContent"), 'loaded from next/: it says "next" in the title bar')
    check('⛔' in tile(page, 'texts') and 'Control file: read' in report(page) and "testers' copy" in report(page), 'it reads the one control.json at the top, and the report says it\'s the testers\' copy')
    page.close()
    page, errors = start(b)
    check(ev(page, "() => window.__stToolbox.channel") == 'stable' and 'next' not in ev(page, "() => document.getElementById('st-ver-pill').textContent"), 'the usual copy says nothing about next')
    page.close()
    control(None)

    # ================= Polite retries: reads only =================
    page, errors = start(b)
    ev(page, """() => {
      window.__hits = {}; const orig = window.fetch;
      window.fetch = function (url, opt) {
        const u = String(url).split('?')[0];
        if (u.indexOf('/fake/busy') > -1) {
          window.__hits[u] = (window.__hits[u] || 0) + 1;
          const n = window.__hits[u];
          if (u.indexOf('busy-read') > -1 && n <= 2) return Promise.resolve(new Response('', { status: 429, headers: { 'Retry-After': '0' } }));
          if (u.indexOf('busy-always') > -1) return Promise.resolve(new Response('', { status: 503 }));
          return Promise.resolve(new Response('{"ok":1}', { status: 200 }));
        }
        return orig.apply(this, arguments);
      };
    }""")
    r = ev(page, "() => window.__stToolbox.readJSON('/fake/busy-read').then(v => v, e => 'ERR ' + e.message)")
    check(r == {'ok': 1} and ev(page, "() => window.__hits['/fake/busy-read']") == 3, 'a read answered 429 twice is asked again and then works (%r, %s tries)' % (r, ev(page, "() => window.__hits['/fake/busy-read']")))
    t0 = ev(page, "() => performance.now()")
    r = ev(page, "() => window.__stToolbox.readJSON('/fake/busy-always').then(v => v, e => 'ERR ' + e.message)")
    took = ev(page, "() => performance.now()") - t0
    check(isinstance(r, str) and r.startswith('ERR') and '503' in r and ev(page, "() => window.__hits['/fake/busy-always']") == 3, 'still busy after two more tries: it gives up with why (%r)' % r)
    check(took < 8000, 'and the waits are short (%d ms)' % took)
    page.close()

    b.close()

srv.shutdown()
print('\n%d failed' % len(fails) if fails else '\nall passed')
sys.exit(1 if fails else 0)
