# Looking after the Toolbox

This is the guide for whoever looks after the ServiceTitan Toolbox once its author has moved on. You don't need to be a programmer for parts 1–3. Parts 4–7 are for someone comfortable editing JavaScript.

**The short version:**

- Everyone's bookmark loads `toolbox.js` from this project's GitHub Pages address **every time it's clicked**. Whatever is in `toolbox.js` on the `main` branch is what everyone runs, within a few minutes of a change. New versions go to `next/toolbox.js` first, for a tester or two (part 4).
- If something goes wrong, **turn the tool off first** (part 2, no code), then fix it (part 4).
- Every change runs ~2,000 automatic checks on GitHub (the **Actions** tab). Don't release a change with a red ✗. **⏪ Roll back** in the Actions tab undoes the last release in one click.

---

## 1. How it reaches people

| Piece | Where | What it does |
|---|---|---|
| The install page | `index.html`, served by GitHub Pages | Has the 🧰 Toolbox button people drag to their bookmarks bar |
| The bookmark | In each person's browser | A tiny loader: adds `toolbox.js?t=<now>` to the ServiceTitan page. `?t=` means it's never cached, so a change reaches everyone on their next click |
| `toolbox.js` | This repository, `main` branch | The whole Toolbox: one file, no build step. Edit it and commit |
| `control.json` | Next to `toolbox.js` | Messages and off switches for every copy (part 2) |
| People's settings | Each person's browser (localStorage keys starting `st…`, and IndexedDB for Quick Job Info) | Their notes, messages, rules, filters. Never sent anywhere. 💾 Back up / 📂 Restore move them |

GitHub Pages is set up in the repository's **Settings → Pages** (source: the `main` branch, root folder). The address is `https://<account>.github.io/<repository>/`. The install page works out everything else from its own address, so it keeps working under any account or name.

**Who can break it:** anyone who can push to `main`. Keep that list short (Settings → Collaborators). Better still, turn on a rule that changes go through a pull request with the tests passing (Settings → Rules → Rulesets → *Require a pull request* and *Require status checks: Tests*).

## 2. control.json: steer every copy without touching code

`control.json` sits next to `toolbox.js`. Every open Toolbox reads it when it opens and again every 5 minutes. To change it: open it on GitHub, press the ✏️ pencil, edit, **Commit changes**. GitHub Pages takes a minute or two to publish it.

```json
{
  "_help": "…",
  "message": "",
  "off": {},
  "moved": "",
  "mapboxKey": ""
}
```

| What you want | What to write |
|---|---|
| Tell everyone something (blue bar, ✕ hides it) | `"message": "Customer Texts is slow today. ServiceTitan knows."` |
| Turn a tool off, with why | `"off": { "Customer Texts": "ServiceTitan changed the Chat Center; being fixed." }` |
| Turn several off | `"off": { "texts": "Being fixed.", "Move Jobs": "Paused until Monday." }` |
| Turn the whole Toolbox off | `"off": { "all": "Down for maintenance until noon." }` |
| Turn a tool back on | Take it out of `"off"` (or set it to `false`). **Don't delete the file to turn things back on:** once a copy has been read, a missing file keeps the last copy counting for up to a week (so a GitHub hiccup can't turn a tool back on) |
| Send everyone to a new home (part 6) | `"moved": "https://new-account.github.io/toolbox/"` |
| Use a different Mapbox key for Tech Router (part 5) | `"mapboxKey": "pk.ey…"` |

Tool names (either column works): `notes` Notes · `jobs` Job Notifications · `msgs` Tech Messages · `biz` Business Unit · `texts` Customer Texts · `moves` Move Jobs · `router` Tech Router · `ai` Quick Job Info · `rview` Route View · `all` everything.

What happens:

- A tool turned off shows **⛔ Off for now: <why>** on its tile and won't open. If someone has it open, even mid-run, the run is stopped and they're sent back to the menu with the reason.
- **A typo** in the file (a missing quote or comma) shows a yellow bar (*Control file: control.json has a typo*), and the last good version keeps counting. Paste the file into any JSON checker to find it. The automatic tests also check it.
- If GitHub can't be reached, the last version read (up to a week old) keeps counting, so a tool turned off stays off.
- Only `https://` addresses count for `"moved"`, and only `pk.` keys for `"mapboxKey"`.

**Check it works on the real board, once after each release:** open the Toolbox in ServiceTitan → **📋 Report** at the bottom of the menu → paste somewhere. The line `Control file:` should say `read at <time>` (or `none on …` if there's no file). If it says `couldn't be read`, the ServiceTitan page is blocking it, and part 2 won't work there. Use part 4 (edit `toolbox.js`) instead.

## 3. When someone says "it's broken"

1. **Ask for the report.** In the Toolbox: **📋 Report** at the bottom of the menu (or **Copy report** in the yellow bar, or on the red card if it couldn't start). It has the version, what's showing in the yellow bar with the exact thing it couldn't find, and the last few errors from the Toolbox's own code with where they happened. No customer data.
2. **Is it dangerous?** Anything that sends texts or messages, or changes jobs (Customer Texts, Tech Messages, Move Jobs, Business Unit, Job Notifications) doing the wrong thing: **turn it off now** in `control.json` (part 2). Read-only tools (Quick Job Info, Tech Router, Route View) can wait.
3. **Is it everyone?** If one person: have them reload the ServiceTitan page and click the bookmark again. If it's everyone, ServiceTitan probably changed something. Go to part 4.
4. **The red card** ("The Toolbox couldn't start") means it failed before anything showed. The report's *Recent errors* says where.

What the Toolbox already does about it:

- **🩺 Check** (bottom of the menu) checks that the board's parts are where it expects, without clicking anything.
- A **yellow bar** names the tool and what's missing whenever a tool can't find something it needs while working.
- A tool that can't even start is set aside (*🛠️ Didn't start* on its tile); the rest keep working.

## 4. Fixing it (for someone who can edit JavaScript)

### Run the tests on your computer

```
pip install playwright
playwright install chromium
python3 tests/run_all.py              # everything, about 4 minutes
python3 tests/run_all.py texts        # only suites with "texts" in their name
```

The tests load `toolbox.js` into fake copies of the Dispatch board (`tests/*.html`, built on `tests/newboard.js`). Nothing touches ServiceTitan. GitHub runs the same tests on every change (`.github/workflows/tests.yml`).

### When ServiceTitan changes its pages

Almost every breakage is ServiceTitan renaming or moving something the Toolbox looks for. The yellow bar's report gives the exact thing in `[brackets]`, for example `[button[data-tracking-id="crm-notes-add-note-button"]]`. To fix it:

1. Search `toolbox.js` for that text. It's in a `health.flag(...)` call, right next to the code that looks for it.
2. In ServiceTitan, right-click the real button or field → **Inspect**, and find what it's called now (a `data-cy`, `data-tracking-id`, `aria-label`, or its words).
3. Change the Toolbox to look for the new name. Where you can, accept **both** old and new (ServiceTitan sometimes rolls changes out gradually).
4. Update the fake board in `tests/` to match the new page, and add a test for the new name.
5. Run the tests, then release (below).

Data the Toolbox reads straight from ServiceTitan (the same requests its own pages make) is all in one place: the `st` section, near the top. If a request's address or answer changes, it's fixed there for every tool.

### Releasing an update: next first, then everyone

There are two copies of the Toolbox on the site:

| File | Who runs it | Bookmark |
|---|---|---|
| `toolbox.js` | **Everyone** | 🧰 Toolbox (the one on the install page) |
| `next/toolbox.js` | **One or two testers** who agreed to try changes first | 🧪 Toolbox (next), under *For testers* on the install page. Its title bar says **next** in amber |

Both read the same `control.json`, so a tool turned off is off in both.

1. **Make the change in `next/toolbox.js`**, on a branch, and open a pull request. Raise `VERSION` (3.0 → 3.0.1 for a fix, 3.1 for something new), add a line at the top of `WHATS_NEW`, and the same under a new heading at the top of `CHANGELOG.md`. Run the tests on it: `python3 tests/run_all.py next/toolbox.js`. GitHub runs them too (green ✓ on the pull request).
2. **Merge.** The testers get it on their next click. Everyone else still runs `toolbox.js`, unchanged.
3. **Let the testers use it for a day or two** on real dispatching. Ask them to press 📋 Report if anything looks off.
4. **Promote it:** GitHub → **Actions** → **Promote next to everyone** → **Run workflow** → type `PROMOTE`. It runs every test on `next/toolbox.js` once more, then copies it over `toolbox.js`. Everyone has it within a few minutes.

**An urgent fix** that can't wait for testers: make the same change in both files, test both, and merge.

**One-time setup for Promote and Roll back:** Settings → Actions → General → *Workflow permissions* → **Read and write permissions** → Save. (They commit to `main` for you.) If you turn on a rule that `main` only takes pull requests, add **GitHub Actions** to that rule's bypass list, or Promote and Roll back can't save their change.

### Rolling back a bad release

Fastest first:

1. **Turn the tool off** in `control.json` (part 2). Within 5 minutes, no code. Best when one tool is the problem.
2. **⏪ Roll back:** GitHub → **Actions** → **Roll back** → **Run workflow** → type `ROLLBACK`. It puts `toolbox.js` back to how it was before its last change (each run goes back one more change). Within a few minutes, everyone runs the earlier version. `next/toolbox.js` is left alone, so the fix can be made there.
3. **By hand**, if Actions isn't working: **Commits** → find the last good one → open `toolbox.js` at that commit (**Browse files**) → **Raw** → copy it all → edit `toolbox.js` on `main` → paste → commit.

### Map of `toolbox.js`

It's one file, in this order. Search for the heading text to jump there.

| Section (search for) | What's in it |
|---|---|
| `VERSION =` / `WHATS_NEW` | The version and what's new in each |
| `Shared helpers` | Small helpers: `get`/`set` (settings), `el` (make an element), `smallBtn`, `wait`/`until` |
| `🛟 Built to last (3.0): where the Toolbox` | `HOME` (where it was loaded from), `errlog` (the problem log), and the start of the `try` that catches a failed start |
| `Reading ServiceTitan's own data` | `st`: every request to ServiceTitan, with time limits, signed-out and no-permission detection, and `st.pool` (a few reads at a time) |
| `The Dispatch board (` | `board`: finding things on the new board (it lives in a shadow root), reading the day's data, the Unassigned list, noticing new techs |
| `Panel shell` | The Toolbox's look (`sheet`, with the 3.0 look near the end), the panel and title bar |
| `Picking jobs` | The shared job list and 🖱️ Pick on board used by most tools |
| `Health check` | `health`: the yellow bar, 🩺 Check, `health.flag(tool, what, detail)`, the report |
| `The whole board` | `boardData`: every job on the day, for ＋ Whole board and friends |
| `🛟 Built to last (3.0)` (the second one) | `TOOL_REGISTRY`, `safeTool`, catching the Toolbox's own errors, `control` (control.json), 💾 `backup` |
| `Tool 1` … `Tool 9` | One tool each: Notes, Job Notifications, Tech Messages, Business Unit, Customer Texts, Move Jobs, Tech Router, Quick Job Info, Route View. Each is `const name = safeTool('key', () => { … return { leave, refresh, cleanup, … }; });` |
| `Hold filters`, `What you've taught it` | Shared by Customer Texts / Quick Job Info / Tech Router |
| `📖 Guide and ❔ Help` | The tour and each tool's help |
| `Dragging, closing, and starting up` | Moving and resizing, closing (stops a running tool first), and the start; then the `catch` that shows the red card |

### Adding a tool

1. A new `Tool 10` section: `const mine = safeTool('mine', () => { … return { leave() {}, refresh() {}, cleanup() {} }; });` (add `isRunning()` and `stop()` if it runs over many jobs).
2. Add its tile to `TOOLS`, its title to `TITLES`, its pane to `views`, and one line to `TOOL_REGISTRY`. Opening, leaving, closing and control.json then work for it with no other changes.
3. Add a `tests/test_mine.py` (copy a small one, like `test_departments.py`).

### Tuning

| Setting (search for) | Now | What it does |
|---|---|---|
| `st.pool(…, 4, …)` | 4 at a time | How many ServiceTitan reads at once. Higher is faster, but ServiceTitan may slow down or refuse (the pool already drops to one at a time when it does). Raise carefully |
| `NOTE_TTL`, `LEG_TTL` | 10, 15 min | How long Tech Router keeps notes and drive times |
| `EVERY = 5 * 60000` (in `control`) | 5 min | How often control.json is read again |
| `ROSTER_EVERY` | 3 min | How often the tech list is checked for new hires |

## 5. Accounts and keys

- **GitHub:** the repository and its Pages site. Whoever owns the repository decides who can change what everyone runs.
- **Mapbox** (drive times for Tech Router): a public key (`pk.…`) is built into `toolbox.js` as `BUILT_IN_KEY`. **It belongs to the original author's Mapbox account.** To stop depending on it: make a free Mapbox account (mapbox.com), create a public token restricted to the URL `https://go.servicetitan.com`, and put it in `control.json` as `"mapboxKey"` (or replace `BUILT_IN_KEY`). Without a working key Tech Router still works, guessing drive times from straight-line miles. People can also set their own key in Tech Router → ⚙️ Drive times.
- **US Census** (zip code locations): public, no key.
- **Nothing else.** The Toolbox uses each person's own ServiceTitan sign-in; it has no passwords or keys of its own and sends nothing to anyone but ServiceTitan, Mapbox and the Census.

## 6. Moving it to a new home (a company GitHub account)

A GitHub Pages address includes the account name, so moving the repository changes the address everyone's bookmark points to. Do it so nobody notices:

1. **Make the new home.** Either *transfer* this repository to the company's GitHub account (Settings → General → Danger Zone → Transfer), or *fork* it there. Turn on GitHub Pages there (Settings → Pages → `main`, root). Note the new address, e.g. `https://airsouth-it.github.io/Service-Titan-AUTOMATIO-AJ/`.
2. **Keep the old address working.** The old account needs a repository with the *same name* serving a `toolbox.js` that loads the new one. (After a transfer, the old owner can create a new repository with the old name; after a fork, the original keeps serving.) Its whole `toolbox.js`:

   ```js
   // The Toolbox has moved. This loads it from its new home, so old bookmarks keep working.
   (function () {
     window.__stToolboxForwarded = true;   // so the new copy knows to show "moved" (step 3)
     var s = document.createElement('script');
     s.src = 'https://NEW-ADDRESS-HERE/toolbox.js?t=' + Date.now();
     s.charset = 'utf-8';
     document.head.appendChild(s);
   })();
   ```

   With GitHub Pages on, every old bookmark now runs the new copy. It reads `control.json` from its **new** home, because it works out where it was loaded from itself.
3. **Ask people to reinstall** from the new address: in the **new** home's `control.json`, set `"moved"` to the new install page's address. Only people still using the old bookmark (who come through the forwarder) see the 🏠 *new home* bar with the link; people who already reinstalled don't. (If you forked instead and the old copy still runs the full Toolbox, set `"moved"` in the **old** copy's `control.json` instead.)
4. Once everyone has reinstalled, the forwarder can go.

People's settings live in their browser and are tied to ServiceTitan's address, not GitHub's, so moving the Toolbox never loses them.

## 7. What it keeps, and where

- **In each person's browser:** settings under localStorage keys starting `st` (notes, messages, rules, filters, sizes), the problem log (`stErrors`, last 15 errors, no customer data), the last control.json read (`stControl`), and Quick Job Info's memory in IndexedDB (holds seen, key sentences of job notes, any CSV added: no phone numbers or emails). 🗑️ in Quick Job Info wipes its memory.
- **Never:** passwords, phone numbers in Quick Job Info's memory, anything sent to a server of the Toolbox's own (it has none).
