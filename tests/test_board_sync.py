"""Board reads under changing dates, filters, overlapping requests and partial tray replies."""
import pathlib
import sys
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
URL = (HERE / 'board_router.html').as_uri()
src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / 'toolbox.js').read_text()
if "const techReads = new Map()" not in src:
    print('SKIP board sync checks on the pre-3.1 release')
    sys.exit(0)
# Only the fixture exposes internals, so tests can control response order deterministically.
src = src.replace('health.checkBoard(false);', 'window.syncTest = {board, st}; health.checkBoard(false);')
errors = []


def check(expression, label):
    assert page.evaluate('async () => { const {board, st} = syncTest; ' + expression + ' }'), label
    print('PASS ' + label)


with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    page = browser.new_page()
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(URL + '#/DispatchBoard')
    page.wait_for_selector('.technician')
    page.evaluate(src)
    page.wait_for_function('() => window.syncTest && syncTest.board.latest() !== null', timeout=5000)
    check("""const s = board.latest(), report = __stToolbox.report();
        return report.includes('Schedule: ' + s.techs.length + ' techs, ' + s.byJob.size + ' jobs')
            && !s.techs.some(t => t.name && report.includes(t.name))
            && ![...s.byJob.keys()].some(id => id.length > 5 && report.includes(id));""",
          'Report contains counts without technician names or job IDs')
    check("""const btn = board.q('[data-cy="dc-date"]');
        window.originalDate = btn.textContent;
        btn.textContent = 'Tuesday, January 5, 2027';
        return board.iso(board.day()) === '2027-01-05';""", 'Full weekday and month')
    check("""const btn = board.q('[data-cy="dc-date"]');
        btn.textContent = 'Feb 29, 2027';
        return board.day() === null;""", 'Invalid date cannot roll into March')
    check("""const btn = board.q('[data-cy="dc-date"]');
        btn.textContent = ''; btn.setAttribute('aria-label', 'Feb 29, 2028');
        const good = board.iso(board.day()) === '2028-02-29';
        btn.textContent = originalDate;
        return good;""", 'Accessible date label and leap year')
    check("""const btn = board.refreshButton();
        btn.setAttribute('aria-label', 'Refresh Dispatch Board');
        const found = board.refreshButton() === btn;
        const extra = btn.cloneNode(true); btn.after(extra);
        const ambiguous = !board.refreshButton();
        extra.remove(); return found && ambiguous;""", 'Refresh accepts a board label and rejects ambiguous alternatives')
    check("""const before = NB.resourceCalls.length;
        await Promise.all([board.load({fresh:true}), board.load({fresh:true, techs:true})]);
        return NB.resourceCalls.length === before + 1;""", 'Mandatory roster check cannot join a schedule-only request')
    check("""const before = NB.resourceCalls.length;
        const key = Object.keys(sessionStorage).find(x => x.startsWith('SHARED_DISPATCH_FILTERS_KEY_'));
        window.filterKey = key;
        const f = JSON.parse(sessionStorage[key]);
        f.selectedTeamIds = ['1']; f.selectedSkillIds = ['2']; sessionStorage[key] = JSON.stringify(f);
        await Promise.all([board.techsUnfiltered(), board.techsUnfiltered()]);
        await board.load();
        return NB.resourceCalls.length === before + 1 && document.getElementById('st-toolbox').innerText.includes('1 team · 1 skill');""",
          'The menu follows team and skill filters and reuses the unfiltered roster')
    check("""const f = JSON.parse(sessionStorage[filterKey]); f.selectedBusinessUnitIds = ['123'];
        sessionStorage[filterKey] = JSON.stringify(f);
        const before = NB.resourceCalls.length;
        await Promise.all([board.techsUnfiltered(), board.techsUnfiltered(), board.techsUnfiltered()]);
        return NB.resourceCalls.length === before + 1;""", 'Three simultaneous roster reads make one request')
    check("""const original = st.getJSON;
        let release, began;
        const gate = new Promise(r => { release = r; });
        const started = new Promise(r => { began = r; });
        st.getJSON = async (...args) => {
          if (args[0].includes('daily-assignments')) {
            st.getJSON = original;
            began();
            await gate;
          }
          return original(...args);
        };
        const old = Promise.all([board.load({fresh:true}), board.load()].map(p => p.then(() => false, e => e.kind === 'board')));
        await Promise.race([started, new Promise((_, reject) => setTimeout(() => reject(Error('No schedule request')), 5000))]);
        const btn = board.q('[data-cy="dc-date"]');
        btn.textContent = 'Jan 6, 2027';
        const fresh = await board.load({fresh:true});
        release();
        return (await old).every(Boolean) && board.snap() === fresh && board.latest() === fresh;""",
          'Both callers reject the late schedule after a day change')
    check("""window.oldFetch = window.fetch;
        window.tray = (mode) => {
          window.fetch = (url, opts) => {
            if (url !== '/Dispatch/GetJobs') return oldFetch(url, opts);
            const skip = JSON.parse(opts.body).QueryFilter.Skip;
            const Jobs = Array.from({length: skip ? 1 : 500}, (_, i) => ({JobId: i+skip+1, Id: i+skip+1}));
            if (skip && mode === 'duplicate') Jobs[0] = {JobId: 1, Id: 1};
            const Count = mode === 'limit' ? 5001 : skip && mode === 'changed' ? 502 : 501;
            return Promise.resolve(new Response(JSON.stringify({Jobs: skip && mode === 'missing' ? null : Jobs, Count}),
                {headers:{'Content-Type':'application/json'}}));
          };
        };
        tray('ok');
        const rows = await st.getJobs('Hold', board.isoT(board.day()), []);
        return rows.length === 501 && rows[500].Id === 501;""", 'Every page is returned in order')
    for mode in ['missing', 'changed', 'duplicate', 'limit']:
        check("""tray('%s');
            try { await board.unassigned('Fixture', {fresh:true}); }
            catch(e) { return e.kind === 'bad'; }
            return false;""" % mode, 'Reject a partial tray before use — ' + mode)
    check("""tray('ok');
        const pending = board.unassigned('Fixture', {fresh:true});
        const f = JSON.parse(sessionStorage[filterKey]);
        f.selectedTeamIds = ['3']; sessionStorage[filterKey] = JSON.stringify(f);
        try { await pending; } catch(e) { return e.kind === 'board'; }
        return false;""", 'Do not use an Unassigned list after a filter change')
    assert not errors, errors
    page.close()

    page = browser.new_page()
    page.clock.install(time='2026-12-15T12:00:00Z')
    page.goto(URL + '#/DispatchBoard')
    page.wait_for_selector('.technician')
    page.clock.pause_at('2026-12-15T12:01:00Z')
    page.evaluate('() => { window.BOARD_DOWN = true; }')
    page.evaluate(src)
    page.clock.run_for(3500)
    check("""const n = NB.calls.filter(u => u.endsWith('/resources')).length; return n > 0 && n <= 2;""",
          'An outage does not trigger a request on every 700ms tick')
    page.clock.resume()
    check("""window.BOARD_DOWN = false;
        await board.load({fresh:true, techs:true});
        return !!board.latest();""", 'Manual retry bypasses background backoff')
    browser.close()
