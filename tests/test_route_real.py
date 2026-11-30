"""👁️ Route View: 📌 Real route and 📥 Unassigned by department (2.9.2).

⚡ Dispatch Pro takes jobs off the board every few minutes, so dispatchers hold a job's spot with an
event on the tech's row with the job's number in it. 📌 Real route shows those jobs in the route at
the event's time: ⤴ in Unassigned, ↪ now on another tech, ❓ not found. A job still on the tech's own
route isn't shown twice (the event just names it). 📥 Unassigned counts the day's Unassigned list by
department (the department that did the most of that job type in the last 4 weeks), says how many
are held on a route, and lists them. Nothing is changed.

Runs on tests/board_router.html (Dustin J, Project Coordinator: 7001 8-10, 7002 1-3; Eli E has 7005
9-11; the Unassigned list for the day: 5 Project Coordinator jobs, 3 plumbing, 1 electrical, 1 install)."""
import sys, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
TOOLBOX = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / 'toolbox.js').read_text()
URL = (HERE / 'board_router.html').as_uri()
fails = []
def check(cond, what):
    print(('PASS ' if cond else 'FAIL ') + what)
    if not cond: fails.append(what)

# Dustin's events: a hold for an Unassigned job (11-12:30), one for a job now on Eli (3-4), one for his
# own 1-3 job (4-5), a number that isn't a job (5-5:30), a phone number (no job), and a plain meeting.
EVENTS = """() => {
  const at = (h, m) => { const d = new Date(NB.day()); d.setHours(h, m || 0, 0, 0); return d; };
  window.EVENTS = { 201: [
    { start: at(7), end: at(8), name: 'Morning meeting' },
    { start: at(11), end: at(12, 30), name: 'Hold 7101 Near Quote' },
    { start: at(15), end: at(16), name: 'DP pulled #7005' },
    { start: at(16), end: at(17), name: 'Hold 7002' },
    { start: at(17), end: at(17, 30), name: 'Hold 9999999 call 6015550101' }
  ] };
}"""

def W(page):
    return page.evaluate("() => { const w = document.getElementById('st-rview'); return w && w.style.display !== 'none' ? w.innerText : ''; }")
def cards(page, tech):
    return page.evaluate("(t) => Array.from(document.querySelectorAll('#st-rview [data-rv-lane=\"' + t + '\"] .st-rview-card')).map(c => [c.getAttribute('data-job'), c.getAttribute('data-held') || ''])", tech)
def ua_text(page):
    return page.evaluate("() => document.getElementById('st-rview-ua').innerText.replace(/\\s+/g, ' ')")

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={'width': 1500, 'height': 950})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(URL + '#/DispatchBoard')
    page.wait_for_selector('a.appointment')
    page.evaluate("() => { localStorage.clear(); localStorage.setItem('stSeenVersion', 'x'); }")
    page.evaluate(EVENTS)
    page.evaluate(TOOLBOX)
    page.locator('#st-exp-head').click()
    page.locator('#st-toolbox button:visible', has_text='Route View').first.click()
    page.wait_for_function("() => document.querySelector('#st-rview-list label[data-tech=\"201\"]')", timeout=10000)
    page.locator('#st-rview-list label[data-tech="201"] input').check()
    page.wait_for_function("() => document.querySelectorAll('#st-rview .st-rview-held').length >= 3", timeout=15000)

    # ---- 📌 Real route ----
    c = cards(page, '201')
    check(['7101', 'ua'] in c, 'the Unassigned job an event holds shows in Dustin\'s route, marked held (%s)' % c)
    check(['7005', 'other'] in c, 'the job now on Eli shows where the event holds it')
    check(['9999999', 'none'] in c, 'a job number that\'s nowhere still shows, as not found')
    check(sum(1 for x in c if x[0] == '7002') == 1, 'his own job the event names isn\'t shown twice')
    check(not any(x[0] == '6015550101' for x in c), 'a 10-digit phone number on an event isn\'t taken for a job')
    held = page.evaluate("() => document.querySelector('#st-rview .st-rview-card[data-job=\"7101\"]').innerText")
    check('Near Quote' in held and 'In Unassigned' in held and '11' in held, 'the held card: customer, ⤴ In Unassigned, the event\'s time (%r)' % held)
    other = page.evaluate("() => document.querySelector('#st-rview .st-rview-card[data-job=\"7005\"]').innerText")
    check('Now on Eli' in other and 'Ed Volt' in other, 'the job on another tech says who has it now (%r)' % other)
    tip = page.evaluate("() => document.querySelector('#st-rview .st-rview-card[data-job=\"7101\"]').title")
    check('Hold 7101 Near Quote' in tip, 'its tooltip names the event')
    ev = page.evaluate("() => Array.from(document.querySelectorAll('#st-rview [data-rv-lane=\"201\"] [data-holds]')).map(e => e.innerText)")
    check(any('Hold 7002' in e and '7002 on route' in e for e in ev), 'the event for a job already on his route says so (%s)' % ev)
    w = W(page)
    check('Morning meeting' in w, 'events show their names now, not just "Event"')
    check('📌 3 held' in w, 'his name cell counts the held jobs')
    check('3 held by events (1 in Unassigned)' in w, 'the footer counts them too')
    page.locator('#st-rview-real').click()
    page.wait_for_function("() => document.querySelectorAll('#st-rview .st-rview-held').length === 0", timeout=5000)
    check([x[0] for x in cards(page, '201')] == ['7001', '7002'], '📌 Real route off: only what\'s on the board (%s)' % cards(page, '201'))
    check(page.evaluate("() => localStorage.getItem('stRviewReal')") == '0', 'off is remembered')
    page.locator('#st-rview-real').click()
    page.locator('#st-rview button[data-mode="order"]').click()
    page.wait_for_function("() => document.querySelectorAll('#st-rview .st-rview-held').length >= 3", timeout=5000)
    order = [x[0] for x in cards(page, '201')]
    check(order == ['7001', '7101', '7002', '7005', '9999999'], '➡️ In order: the real route, held jobs in their places (%s)' % order)
    check('2. 📌' in page.evaluate("() => document.querySelector('#st-rview .st-rview-card[data-job=\"7101\"]').innerText"), 'and numbered as a stop')

    # ---- 📥 Unassigned by department ----
    page.wait_for_function("() => /Project Coordinator 5/.test(document.getElementById('st-rview-ua').innerText)", timeout=15000)
    t = ua_text(page)
    check('10 jobs' in t and '1 held on a route' in t, 'every department: the total and how many are held (%r)' % t)
    check('Project Coordinator 5' in t and 'Plumbing Dept - Sales/Service 3' in t and 'Install HVAC 1' in t, 'each department\'s count, learned from the last 4 weeks')
    page.locator('#st-rview-ua button[data-dept="Project Coordinator"]').click()
    t = ua_text(page)
    check('Project Coordinator: 5 jobs of 10' in t and '1 held on a route' in t and '4 not on any route' in t, 'picking a department: its count, held and not (%r)' % t)
    check(page.evaluate("() => localStorage.getItem('stRviewDept')") == 'Project Coordinator', 'your department is remembered')
    check(page.evaluate("() => document.getElementById('st-rview-dept').value") == 'Project Coordinator', 'and shown in the picker')
    page.locator('#st-rview-ua-list-btn').click()
    rows = page.evaluate("() => Array.from(document.querySelectorAll('#st-rview-ua-list [data-ua-job]')).map(r => [r.getAttribute('data-ua-job'), r.innerText.replace(/\\s+/g, ' ')])")
    check(sorted(r[0] for r in rows) == ['7101', '7104', '7108', '7109', '7110'], '▾ List: just that department\'s Unassigned jobs (%s)' % [r[0] for r in rows])
    r7101 = next((r[1] for r in rows if r[0] == '7101'), '')
    check('📌 Dustin' in r7101, 'the held one says whose route holds it (%r)' % r7101)
    check(all('Not on a route' in r[1] for r in rows if r[0] != '7101'), 'the others say they\'re not on any route')
    page.select_option('#st-rview-dept', 'Plumbing Dept - Sales/Service')
    t = ua_text(page)
    check('Plumbing Dept - Sales/Service: 3 jobs of 10' in t, 'another department from the picker (%r)' % t)
    page.select_option('#st-rview-dept', '')
    check('10 jobs' in ua_text(page), 'All departments again')

    check(page.evaluate("() => window.WRITES.length") == 0, 'nothing was changed')
    check(not errors, 'no page errors: %s' % errors)
    b.close()

print('\nAll passed' if not fails else '\n%d FAILED' % len(fails))
sys.exit(1 if fails else 0)
