"""🔕 Job Notifications → ↩ Unconfirm appointments (2.9.3):
- ↩ Unassigned unconfirms only the confirmed appointments in the Unassigned list (UA).
- ↩ Whole board unconfirms every confirmed appointment on the board's day: the timeline and the
  Unassigned list. Canceled ones, and one from another day, are left alone.
- ↩ Jobs on the list: only the jobs on the list.
- It asks first, saying how many (and how many aren't confirmed); Cancel changes nothing.
- Each one is read again right before: one done since, or already unconfirmed, is left alone.
- One that doesn't stay unconfirmed is a ⚠️ card. Nothing to unconfirm says so.
- 2.9.4: techs the board's Teams filter hides are included in ↩ Whole board; appointments the
  board's data shows as not confirmed are read fresh (the board can be behind); problems
  separated by fine ones don't count as "in a row"."""
import sys, time, pathlib
from playwright.sync_api import sync_playwright
import fastclock

HERE = pathlib.Path(__file__).parent
TOOLBOX = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / 'toolbox.js').read_text()
URL = (HERE / 'board_texts.html').as_uri()
fails = []
def check(cond, what):
    print(('PASS ' if cond else 'FAIL ') + what)
    if not cond: fails.append(what)

# Board (board_texts.html): timeline 6001 Kim Wu, 6002 Lou Ng, 6003 Mo Day, 6004 (canceled),
# 6005 (yesterday's); Unassigned 7101 Pia Lane, 7102 Kim Wu, 7103 (canceled). Appointment = job + 100000.
def T(page): return page.locator('#st-toolbox').inner_text()
def B(page, sel): return page.locator('#st-toolbox ' + sel)
def busy(page): return page.evaluate("() => !!Array.from(document.querySelectorAll('#st-toolbox button')).find(b => b.offsetParent && /^Stop/.test(b.textContent))")
def wait_done(page, t=60):
    time.sleep(0.4); end = time.time() + t
    while time.time() < end:
        if not busy(page): return True
        fastclock.skip(page)
    return False
def confirmed(page): return page.evaluate("() => Object.keys(window.CONFIRMED).filter(k => window.CONFIRMED[k]).sort()")
def posts(page): return page.evaluate("() => window.CONFIRM_POSTS.map(p => p.jobAppointmentId + ':' + p.isConfirmed)")
def set_confirmed(page, ids): page.evaluate("(ids) => { window.CONFIRMED = {}; ids.forEach(a => { window.CONFIRMED[a] = true; }); window.CONFIRM_POSTS = []; }", ids)
def ask(page, btn_id, want):
    page.click('#' + btn_id)
    page.wait_for_function("(w) => document.getElementById('st-toolbox').innerText.indexOf(w) > -1", arg=want, timeout=15000)
    return T(page)
def yes(page):
    page.locator('#st-toolbox button:visible', has_text='Yes, unconfirm').first.click()
    check(wait_done(page), 'run finished')
    return T(page)
def sections(page): return page.evaluate("() => Array.from(document.querySelectorAll('#st-toolbox .st-cust-section')).filter(s => s.offsetParent).map(s => s.getAttribute('data-title'))")

with sync_playwright() as p:
    b = p.chromium.launch(); page = b.new_page(viewport={'width': 1400, 'height': 1000}); fastclock.install(page)
    errors = []; page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(URL + '#/DispatchBoard'); page.wait_for_selector('a.appointment')
    page.evaluate(TOOLBOX)
    page.locator('#st-toolbox button:visible', has_text='Job Notifications').first.click()
    # 3.0: ↩ Unconfirm is the third choice at the top of the tool, next to 🔔 and ⚡.
    page.wait_for_selector('#st-switch-kind [data-switch="unconf"]')
    check(not page.is_visible('#st-unconf-board'), 'the Unconfirm buttons are hidden until ↩ Unconfirm is picked at the top')
    page.click('#st-switch-kind [data-switch="unconf"]')
    page.wait_for_selector('#st-unconf-board', state='visible')
    check(not page.locator('#st-toolbox button:visible', has_text='Turn off').count(), 'with ↩ Unconfirm picked, turn off / on are put away')

    # ---- The box ----
    t = T(page)
    check('↩ Unconfirm appointments on' in t, 'Unconfirm box shows with the board\'s day')
    check(page.evaluate("() => ['st-unconf-board', 'st-unconf-ua', 'st-unconf-picked'].map(id => !!document.getElementById(id) && !!document.getElementById(id).offsetParent).join()") == 'true,true,true', 'three buttons: Whole board, Unassigned, Jobs on the list')
    check(page.evaluate("() => document.getElementById('st-unconf-picked').disabled"), 'Jobs on the list is grayed out with no jobs on the list')

    # ---- ↩ Unassigned: only the UA ----
    set_confirmed(page, [106001, 106002, 106004, 106005, 107101, 107103])
    t = ask(page, 'st-unconf-ua', 'Unconfirm 1 appointment in the Unassigned list')
    print(t.split('↩ Unconfirm appointments')[1][:400])
    check('1 appointment isn\'t confirmed and will be left alone' in t, 'confirm says how many aren\'t confirmed (7102)')
    check('nothing is texted' in t, 'confirm says nothing is texted')
    check(posts(page) == [], 'nothing sent before Yes')
    # Cancel changes nothing.
    page.locator('#st-toolbox button:visible', has_text='Cancel').first.click()
    check(posts(page) == [] and 'Yes, unconfirm' not in T(page), 'Cancel: nothing sent, the question goes away')
    ask(page, 'st-unconf-ua', 'Unconfirm 1 appointment in the Unassigned list')
    t = yes(page)
    check(posts(page) == ['107101:false'], 'only the UA appointment was unconfirmed: %s' % posts(page))
    check(confirmed(page) == ['106001', '106002', '106004', '106005', '107103'], 'timeline and canceled UA left confirmed: %s' % confirmed(page))
    check('Done: 1 unconfirmed' in t, 'says what it did')
    check('↩ Unconfirmed' in ' '.join(sections(page)), 'a ↩ Unconfirmed card section: %s' % sections(page))

    # ---- ↩ Whole board: the timeline and the UA ----
    set_confirmed(page, [106001, 106002, 106004, 106005, 107101, 107103])
    t = ask(page, 'st-unconf-board', 'Unconfirm 3 appointments on the whole board')
    check('(2 on the timeline, 1 in Unassigned)' in t, 'confirm splits timeline / Unassigned')
    check('2 appointments aren\'t confirmed' in t, 'the rest aren\'t confirmed (6003, 7102: left alone)')
    t = yes(page)
    check(sorted(posts(page)) == ['106001:false', '106002:false', '107101:false'], 'whole board unconfirmed: %s' % posts(page))
    check(confirmed(page) == ['106004', '106005', '107103'], 'canceled and yesterday\'s left alone: %s' % confirmed(page))
    check('Done: 3 unconfirmed' in t, 'Done: 3 unconfirmed')

    # ---- Nothing to unconfirm ----
    page.evaluate("() => { window.CONFIRM_POSTS = []; }")
    ask(page, 'st-unconf-board', 'Nothing to unconfirm')
    check(posts(page) == [] and 'Yes, unconfirm' not in T(page), 'nothing confirmed: says so, asks nothing')

    # ---- ↩ Jobs on the list ----
    set_confirmed(page, [106001, 106003, 107101, 107102])
    page.fill('#st-toolbox input:visible[placeholder^="Or type job"]', '6003 7102 6002')
    page.locator('#st-toolbox button:visible', has_text='Add').filter(has_not_text='All').filter(has_not_text='note').first.click()
    page.wait_for_function("() => /\\(3\\)/.test(document.getElementById('st-unconf-picked').textContent) && !document.getElementById('st-unconf-picked').disabled", timeout=10000)
    t = ask(page, 'st-unconf-picked', 'Unconfirm 2 appointments of the jobs on the list')
    check('(1 in Unassigned)' in t and '1 appointment isn\'t confirmed' in t, 'picked: 6003 + 7102 to do, 6002 not confirmed')
    yes(page)
    check(sorted(posts(page)) == ['106003:false', '107102:false'], 'only the jobs on the list: %s' % posts(page))
    check(confirmed(page) == ['106001', '107101'], 'others still confirmed: %s' % confirmed(page))

    # ---- Read again right before: done since, already unconfirmed ----
    set_confirmed(page, [106001, 106002, 107101])
    ask(page, 'st-unconf-board', 'Unconfirm 3 appointments')
    page.evaluate("() => { window.APPT_STATUS[106001] = 4; window.CONFIRMED[106002] = false; }")
    t = yes(page)
    check(posts(page) == ['107101:false'], 'done-since and already-unconfirmed not sent: %s' % posts(page))
    check('Left alone: the appointment is done' in t and 'Already not confirmed' in t, 'cards say why')
    page.evaluate("() => { delete window.APPT_STATUS[106001]; }")

    # ---- Doesn't stick: ⚠️ card ----
    set_confirmed(page, [106002])
    page.evaluate("() => { window.CONFIRM_IGNORE[106002] = true; }")
    ask(page, 'st-unconf-board', 'Unconfirm 1 appointment')
    t = yes(page)
    check('⚠️ Problems' in ' '.join(sections(page)) and 'didn\'t keep it unconfirmed' in t and '🔗 Open job' in t, '⚠️ card with Open job when it doesn\'t stick')
    check('1 problem' in t, 'summary counts the problem')
    page.evaluate("() => { window.CONFIRM_IGNORE = {}; }")

    # ---- 2.9.4: the board's data behind (no ✅ mark): read fresh, still unconfirmed ----
    set_confirmed(page, [106001, 107101])
    page.evaluate("() => { window.BOARD_NO_CONFIRM = true; }")
    t = ask(page, 'st-unconf-board', 'Unconfirm 2 appointments on the whole board')
    yes(page)
    check(sorted(posts(page)) == ['106001:false', '107101:false'], 'confirmed ones the board\'s data didn\'t mark still unconfirmed: %s' % posts(page))
    page.evaluate("() => { window.BOARD_NO_CONFIRM = false; }")

    # ---- Other buttons work again after a run ----
    check(not page.evaluate("() => document.getElementById('st-unconf-board').disabled"), 'buttons usable again after the run')
    check(not errors, 'no page errors: %s' % errors)

    # ---- 2.9.4: techs the board's Teams filter hides (Ivan, Installers: 6002) ----
    page = b.new_page(viewport={'width': 1400, 'height': 1000}); fastclock.install(page)
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(URL + '?teams#/DispatchBoard'); page.wait_for_selector('a.appointment')
    page.evaluate("() => { const k = Object.keys(sessionStorage).find(k => /^SHARED_DISPATCH_FILTERS_KEY_/.test(k)); const v = JSON.parse(sessionStorage.getItem(k)); v.selectedTeamIds = ['1']; sessionStorage.setItem(k, JSON.stringify(v)); }")
    page.evaluate(TOOLBOX)
    page.locator('#st-toolbox button:visible', has_text='Job Notifications').first.click()
    page.click('#st-switch-kind [data-switch="unconf"]')
    page.wait_for_selector('#st-unconf-board')
    set_confirmed(page, [106001, 106002])
    t = ask(page, 'st-unconf-board', 'Unconfirm 2 appointments on the whole board')
    check('1 of them is on techs your board\'s Teams filter hides' in t, 'says which are on hidden techs')
    yes(page)
    check(sorted(posts(page)) == ['106001:false', '106002:false'], 'the hidden tech\'s appointment unconfirmed too: %s' % posts(page))
    check(not errors, 'no page errors (Teams filter): %s' % errors)
    b.close()

print('\nALL PASSED' if not fails else '\n%d FAILED' % len(fails))
sys.exit(1 if fails else 0)
