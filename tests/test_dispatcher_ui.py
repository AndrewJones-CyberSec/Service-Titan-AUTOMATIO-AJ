"""Everyday dispatching at laptop height, including several techs matching one search."""
import pathlib
import sys
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
URL = (HERE / 'board_moves.html').as_uri()
source = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / 'toolbox.js').read_text()
if 'st-top-menu' not in source:
    print('SKIP new controls on the pre-3.1 copy')
    sys.exit(0)


def check(condition, label):
    assert condition, label
    print('PASS ' + label)


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport={'width': 1280, 'height': 720})
    page.set_default_timeout(12000)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(URL + '#/DispatchBoard')
    page.wait_for_selector('a.appointment')
    page.evaluate('localStorage.clear()')
    page.evaluate(source)
    panel = page.locator('#st-toolbox')
    menu = page.locator('#st-top-menu')
    check(menu.is_hidden(), 'Menu is only offered inside a tool')
    check(panel.locator('.st-tile:visible').evaluate_all(
        '(tiles) => tiles.every(t => t.scrollWidth <= t.clientWidth && t.children[1].lastChild.scrollWidth <= t.children[1].lastChild.clientWidth + 1)'),
        'All main menu descriptions fit at the default width')
    panel.locator('[data-tool="moves"]').click()
    page.wait_for_function("() => document.querySelectorAll('#st-move-to option').length > 1")
    to = page.locator('#st-move-to')
    find = panel.get_by_label('Find a tech for To', exact=True).filter(visible=True).first
    review = panel.get_by_text('Review (changes nothing)', exact=True)
    step = page.locator('#st-move-next')
    check('Choose a tech' in step.inner_text(), 'Explains the first step before Review')
    find.fill('a')
    check(to.input_value() == '' and 'matching techs' in step.inner_text(), 'Multiple matches wait for a choice')
    to.select_option('102')
    check(to.input_value() == '102' and 'Pick at least one job' in step.inner_text(), 'Explicit choice stays selected and the next step changes')
    panel.locator('button:visible', has_text='Pick on board').first.click()
    page.locator('a.appointment[data-id="9001"]').click()
    check(review.is_enabled(), 'Ready to review one job')
    from_find = panel.get_by_label('Find a tech for From', exact=True).filter(visible=True).first
    from_find.fill('nobodymatches')
    check(review.is_disabled() and 'No match' in step.inner_text(), 'A misspelled name cannot replace everyone')
    from_find.fill('Jack')
    check(page.locator('#st-move-from').input_value() == '101' and review.is_enabled(), 'A single match still selects quickly')
    panel.locator('.st-view:visible').evaluate('(v) => v.scrollTop = v.scrollHeight')
    check(menu.bounding_box()['y'] < 100, 'Menu stays in reach at the bottom of the tool')
    menu.click()
    check(panel.locator('[data-tool="moves"]').is_visible() and menu.is_hidden(), 'Return without hunting for the bottom button')
    for key in ['notes', 'jobs', 'msgs', 'biz', 'texts', 'ai', 'router', 'rview']:
        tile = panel.locator('.st-tile[data-tool="' + key + '"]')
        if not tile.is_visible():
            page.locator('#st-exp-head').click()
        tile.click()
        menu.click()
        check(tile.is_visible(), 'Header returns from ' + key)
    check(not errors, 'No browser errors: ' + str(errors))
    browser.close()
