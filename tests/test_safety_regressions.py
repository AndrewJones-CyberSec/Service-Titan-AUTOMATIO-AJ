"""🛡️ Safety regressions found by the 3.0 pre-release break-it round (Customer Texts on board_texts.html).

- Stop (and Close → Stop it and close) while a read is waiting on ServiceTitan's "too many requests"
  retries: nothing more is sent after Stop.
- The STOP guard: with ServiceTitan's chat record unreadable (so the open conversation is the only place
  a STOP shows), whatever shape the conversation's messages come in, a customer who replied STOP is
  never texted. (601-555-0004, Carl Diaz, replied STOP.)
- control.json turns Customer Texts off mid-run: the run stops, the tool stays open to show its results,
  and nothing in it can start again (a second run used to send more texts).

Each case builds on the fake Chat Center's window.SENT (what would have been sent)."""
import sys, json, time, pathlib, tempfile, threading, functools, http.server
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
TOOLBOX = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / 'toolbox.js').read_text()
URL = (HERE / 'board_texts.html').as_uri()
fails = []
def check(cond, what):
    print(('PASS ' if cond else 'FAIL ') + what)
    if not cond: fails.append(what)

# A stand-in for GitHub Pages, for control.json.
SITE = pathlib.Path(tempfile.mkdtemp())
class Pages(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*'); self.send_header('Cache-Control', 'no-store'); super().end_headers()
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Pages, directory=str(SITE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
HOME = 'http://127.0.0.1:%d/' % srv.server_address[1]
CTL = SITE / 'control.json'
def control(d):
    if d is None: CTL.unlink(missing_ok=True)
    else: CTL.write_text(json.dumps(d))

def ev(p, js, a=None): return p.evaluate(js, a) if a is not None else p.evaluate(js)
def Bt(page, t): return page.locator('#st-toolbox button:visible', has_text=t).first
def sent(pg): return ev(pg, "() => window.SENT.map(x => x[0])")
def start(b, init=None):
    page = b.new_page(viewport={'width': 1400, 'height': 950})
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)))
    page.goto(URL + '#/DispatchBoard'); page.wait_for_selector('a.appointment')
    ev(page, "() => { localStorage.clear(); localStorage.setItem('stSeenVersion', 'x'); localStorage.setItem('stGuideSeen', '1'); }")
    if init: ev(page, init[0], init[1]) if isinstance(init, tuple) else ev(page, init)
    ev(page, "(h) => { window.__stToolboxHome = h; }", HOME)
    page.evaluate(TOOLBOX); page.wait_for_timeout(600)
    Bt(page, 'Customer Texts').click()
    return page, errs
def auto_run(pg, kind='Quote ('):
    """Loads the holds, ticks a kind, Auto-send, reviews and starts. Returns how many it planned."""
    Bt(pg, 'Load holds').click()
    pg.wait_for_function("() => /Loaded \\d+ hold/.test(document.getElementById('st-toolbox').innerText)", timeout=10000)
    pg.locator('#st-toolbox label:visible', has_text=kind).first.locator('input').check()
    pg.locator('#st-toolbox label:visible', has_text='Auto-send').locator('input').check()
    Bt(pg, 'Review and send').click()
    pg.wait_for_function("() => /Will text|Nobody to text/.test(document.getElementById('st-toolbox').innerText)", timeout=40000)
    n = ev(pg, "() => { const m = document.getElementById('st-toolbox').innerText.match(/Send (\\d+) texts?/); return m ? Number(m[1]) : 0; }")
    if n:
        pg.fill('#st-ct-confirm-count', str(n)); Bt(pg, 'Send %d text' % n).click()
    return n

BUSY = """() => { const orig = window.fetch; window.BUSY = false;
  window.fetch = function (url, opt) {
    if (window.BUSY && String(url).indexOf('/GrowthChatCenter/') === 0) return Promise.resolve(new Response('', { status: 429, headers: { 'Retry-After': '8' } }));
    return orig.apply(this, arguments); }; }"""
SHAPE = """(shape) => {
  window.CHAT_API_DOWN = true;
  new MutationObserver(() => {
    document.querySelectorAll('.cht-conversations').forEach(c => {
      if (!c.__vm || c.__hooked) return; c.__hooked = true;
      const real = c.__vm.MessagesByDay(), msgs = real[0].Messages;
      const v = shape === 'items' ? [{ Date: 'x', Items: msgs }] : shape === 'empty' ? [] : shape === 'null' ? null
              : shape === 'flat' ? msgs.map(m => Object.assign({}, m))
              : shape === 'renamed' ? [{ Date: 'x', Messages: msgs.map(m => { const o = Object.assign({}, m); o.Text = o.Body; delete o.Body; return o; }) }]
              : shape === 'nodir' ? [{ Date: 'x', Messages: msgs.map(m => { const o = Object.assign({}, m); delete o.IsInbound; delete o.IsOutbound; return o; }) }]
              : shape === 'nullmsg' ? [{ Date: 'x', Messages: [null].concat(msgs) }] : real;
      c.__vm.MessagesByDay = ko.observable(v);
    });
  }).observe(document.body, { childList: true, subtree: true });
}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    control(None)

    # ---- Stop while a read is retrying: nothing more goes out ----
    for mode in ['stop', 'close']:
        pg, errs = start(b, BUSY)
        n = auto_run(pg)
        t0 = time.time()
        while len(sent(pg)) < 1 and time.time() - t0 < 30: time.sleep(0.05)
        ev(pg, "() => { window.BUSY = true; }"); time.sleep(0.3)
        before = len(sent(pg))
        if mode == 'stop': Bt(pg, 'Stop').click()
        else:
            ev(pg, "() => window.__stToolbox.close()"); time.sleep(0.3)
            Bt(pg, 'Stop it and close').click()
        time.sleep(22)   # longer than the retries take (8 s + 8 s)
        check(len(sent(pg)) == before, '%s while a read was retrying: nothing more sent (%d before, %d after)' % (mode, before, len(sent(pg))))
        pg.close()

    # ---- The STOP guard, whatever shape the conversation's messages come in ----
    for shape in ['normal', 'items', 'empty', 'flat', 'null', 'renamed', 'nodir', 'nullmsg']:
        pg, errs = start(b, (SHAPE, shape))
        auto_run(pg)
        try: pg.wait_for_function("() => /Done:|Stopped/.test(document.getElementById('st-toolbox').innerText)", timeout=120000)
        except Exception: pass
        s = sent(pg)
        check('6015550004' not in s, 'chat record unreadable, messages as %r: the customer who replied STOP is not texted (sent %s)' % (shape, s))
        if shape in ('items', 'flat', 'null', 'renamed', 'nodir', 'nullmsg'):
            check(s == [] and "couldn't read the conversation to check for STOP" in ev(pg, "() => document.getElementById('st-toolbox').innerText"), '%r: the run stops before typing anything' % shape)
        pg.close()

    # ---- Turned off mid-run: nothing can start again in it ----
    pg, errs = start(b)
    auto_run(pg)
    t0 = time.time()
    while len(sent(pg)) < 1 and time.time() - t0 < 30: time.sleep(0.05)
    control({'off': {'texts': 'Broken today, do not use'}})
    ev(pg, "() => window.__stToolbox.checkControl()")
    pg.wait_for_function("() => /Done:|Stopped/.test(document.getElementById('st-toolbox').innerText)", timeout=60000)
    n1 = len(sent(pg))
    check('Customer Texts' in ev(pg, "() => document.querySelector('#st-toolbox .st-head').innerText"), 'turned off mid-run: the run stops and the tool stays open with its results')
    Bt(pg, '← Back').click(); pg.wait_for_timeout(300)
    box = pg.locator('#st-toolbox label:visible', has_text='Non Operational (').first.locator('input')
    was = box.is_checked()
    box.click(force=True); pg.wait_for_timeout(200)
    check(box.is_checked() == was, 'a box can\'t be ticked in a tool that\'s turned off')
    check('turned off for now' in ev(pg, "() => Array.from(document.querySelectorAll('#st-toolbox > .st-bar')).map(b => b.style.display !== 'none' ? b.innerText : '').join(' ')"), 'and the bar says why')
    for t in ['Review and send', 'Start (type only)']:
        if pg.locator('#st-toolbox button:visible', has_text=t).count(): Bt(pg, t).click(force=True)
    pg.wait_for_timeout(1500)
    check(len(sent(pg)) == n1, 'no second run: nothing more sent (%d, then %d)' % (n1, len(sent(pg))))
    Bt(pg, 'Menu').click(); pg.wait_for_timeout(300)
    check('Toolbox' in ev(pg, "() => document.querySelector('#st-toolbox .st-head').innerText"), '← Menu still works')
    control(None)
    pg.close()
    b.close()

srv.shutdown()
print('\n%d FAILED' % len(fails) if fails else '\nALL PASSED')
for f in fails: print(' - ' + f)
sys.exit(1 if fails else 0)
