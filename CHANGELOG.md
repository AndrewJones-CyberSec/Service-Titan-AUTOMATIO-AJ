# Changelog

## 3.1

- **Check the board at a glance.** The menu shows the date, branches, active team and skill filters, technician count and scheduled job count. Each job counts once, even if several techs share it. Jobs in the tray are separate. Press **Check** to refresh the numbers.
- **Easier navigation.** Use **Menu** at the top of any tool to go back. Tool descriptions wrap, and choices are easier to click.
- **Move Jobs** asks you to choose when several techs match a search. A misspelled name can no longer default to replacing everyone. If **Review** is gray, the message below explains what to do next.
- **More reliable board updates.** The Toolbox shares overlapping technician requests, slows down retries during outages and rejects late schedule answers after a date or filter change. It recognizes more date and Refresh labels and warns about incomplete Hold and Unassigned lists.
- **Report** includes the board date, filter counts and when the schedule was last read. These new details leave out names and record IDs.

## 3.0.1

- **🔀 Move Jobs: new 📥 Move Unassigned jobs to another day (stay in UA).** Open the Unassigned tab in the Jobs Tray and press **+ Tray tab** (the whole tab, every page), or **＋ All Unassigned**, or pick or type the jobs. Pick the **Day** (it starts as the day after the board's) and **Review**: each job goes to that day's Unassigned list at the same time and length, and no tech is added.
  - A job that has a tech is left alone, saying so, and so is one a dispatcher gives a tech between Review and Move.
  - The board's own day and a day that has passed are refused. **↩ Put back** sets the days back.
  - It's the same careful run as 📅 Move picked jobs to another day (2.5.2): the board's own request for a new time, one job first, a lost answer checked by reading the job, and the run says how many arrival windows still show the old date.
- Tests: new `tests/test_move_ua_day.py`.

## 3.0

**Built to last.** The Toolbox keeps working, and can be looked after, without the person who built it. Same tools, same buttons in the same places.

- **🛟 One tool breaking no longer takes the others down.** Each tool starts on its own (`safeTool`): if ServiceTitan changes something a tool needs as it starts, that tool's tile says *🛠️ Didn't start*, it won't open, the yellow bar says so, and every other tool works as usual.
- **🧯 If the Toolbox can't start at all**, a small red card says so with the error, **Copy report** and **Close**, instead of the bookmark quietly doing nothing. Nothing on the page is changed, and clicking the bookmark again closes the card.
- **📋 A problem log.** Errors from the Toolbox's own code while it's open (never ServiceTitan's) go to the yellow bar and to a short log kept in the browser (`stErrors`, the last 15). **📋 Report**, new at the bottom of the menu, copies everything needed to fix a problem: version, where it was loaded from, the control file, the browser, problems showing, and the log. No customer data.
- **📣 control.json: steer every copy without touching code.** A small file next to `toolbox.js`. Whoever looks after the Toolbox edits it on GitHub, and within 5 minutes every open Toolbox:
  - shows a **📣 message** in a blue bar (✕ hides it),
  - turns **a tool off** with why (`"off": { "Customer Texts": "ServiceTitan changed the Chat Center; being fixed." }`): its tile says *⛔ Off for now*, it won't open, and if it's open (even running) it's stopped and goes back to the menu,
  - turns **the whole Toolbox off** (`"off": { "all": "…" }`),
  - says it has **🏠 moved** to a new home, with a link to reinstall from (`"moved": "https://…/"`),
  - swaps the **Mapbox key** Tech Router uses (`"mapboxKey": "pk.…"`).
  - A typo in the file shows in the yellow bar and the last good one keeps counting; if GitHub can't be reached, the last one read (up to a week old) keeps counting, so a tool turned off stays off. With no file, nothing changes. See **HANDOFF.md**.
- **💾 Back up and 📂 Restore** at the bottom of the menu: every note, message, folder, safety rule, area and filter you've set up, to one `toolbox-settings-<day>.json` file, and back (it asks first, and leaves anything not in the backup as it is). For a new computer, a cleared browser, or setting up a new dispatcher the same way.
- **✨ A fresh look, nothing moved.** A deeper title bar with a color line under it, the menu's tiles as cards on a soft gray, softer layered shadows, glossier main buttons, quieter hover and press states, fields that light up on hover, cards with a little depth, a colored edge on the bars, smoother text and slimmer scrollbars. Every button, list and tool is where it was, the same size.
- **⚡ Faster Tech Router planning.** 🗺️ Plan the day with **Both** is about 20% quicker on a full day (60 techs, 300 jobs) and holds the page up less (about 25% less time frozen): each place's drive-time key and each straight-line guess is worked out once instead of thousands of times, and the "is the tech free then?" check stops at the first clash. Same plans as before.
- **Simpler to look after (under the hood).** Every tool is listed once, in `TOOL_REGISTRY`: opening and leaving a tool, closing the Toolbox (stopping a running tool first), the tool to reopen, and control.json all go through it, where each used to be its own list of nine tools. A new tool is added in one place. Closing carries on past a tool that fails to clean up (it goes to the problem log).
- **HANDOFF.md**: the guide for whoever looks after the Toolbox next: how it's hosted, releasing and rolling back, control.json, what to do when ServiceTitan changes, a map of `toolbox.js`, and moving it to a new home.
- **Automatic tests on GitHub** (`.github/workflows/tests.yml`): every change pushed or proposed runs the whole test suite, so a broken update is caught before it reaches everyone.
- **Fixed before release, from a four-way review** (a new hire, a break-it tester, an automation expert and a visual designer):
  - A 🛡️ never-message list (Tech Messages) or 🚫 never-text list (Customer Texts) that's saved but damaged is never taken for "nobody blocked" any more: nothing is sent until it's checked and saved again, and the tool says so.
  - A saved setting of the wrong shape no longer stops Tech Messages or Customer Texts from starting.
  - 📂 Restore checks every value first (the safety lists must have the right shape) and is all or nothing: if storage fills up partway, what was written is put back. Its question mentions the safety lists, and never shows "Invalid Date".
  - control.json: once a copy has been read, the file going missing keeps the last copy (a GitHub hiccup can't turn a tool back on); `false`, `0`, `"no"`, `"false"` and `"off"` all mean on; a tool turned off **while running** is stopped and stays open, so its results and ↩ Put back can still be seen.
  - Gray secondary text and placeholders now meet WCAG AA contrast (3.98:1 → 5.9:1), and keyboard focus is a solid blue ring.
  - What's new is one line with **More**, and goes away when a tool is opened.
  - A question or Start button that appears below the bottom of the Toolbox after a click scrolls into view.
  - Customer Texts' grayed-out Start says what's missing; Move Jobs' **To** starts on *Pick a tech…*; Notes says a typed note still needs **Add Note**; 📋 Report says where to send it; the version label is hidden inside tools so long names fit; Move Jobs' Help names the right button; the install page no longer says "Six time-savers".
- **Safer releases (from the review):** a second copy, `next/toolbox.js`, for a tester or two (🧪 *For testers* on the install page; its title bar says **next** in amber). GitHub **Actions** gets **🚀 Promote next to everyone** (tests it, then copies it over `toolbox.js`) and **⏪ Roll back** (puts `toolbox.js` back one change). Both copies read the same control.json. See HANDOFF.md, part 4.
- **More from the review:** a read that ServiceTitan answers *too many requests* (429) or *busy* (503) is asked again, up to twice, after the wait it asks for (changes are never sent twice). Customer Texts stops before typing if it can't read a conversation's messages (it couldn't see a STOP). The picked option in a list is tinted, secondary buttons are quieter, 🧪 Experimental tools is a calm row, *Unconfirm appointments* is explained in a line, *Late OK* reads *OK if late by*, and *past shifts* reads *past the end of shifts*.
- **From the pre-release test round** (a dispatcher's day, a second break-it round, a fix-by-fix check, and a release-process audit), and two bugs reported on Dec 1:
  - **Job Notifications → ↩ Unconfirm is now the third choice at the top**, next to 🔔 Notifications and ⚡ Dispatch Pro. Picking it shows the Unconfirm buttons in place of turn off / on.
  - **+ Tray tab** (was + Tray page) adds the whole Unassigned or Hold tab, every page, read from ServiceTitan's data, even when the tray isn't showing them all. Any other tab: the page showing.
  - **An answer you couldn't see** (Dec 1: pressing ↩ Unconfirm or Turn off after scrolling down seemed to do nothing): a tool's message that lands out of view right after your click also shows in the bar at the top of the Toolbox. Turn off / on waits while Unconfirm is still reading the board, and a Toolbox you've made taller is filled by its tool (no blank area).
  - **Stop really stops:** Customer Texts checks Stop again after its reads, before typing and before Send (a Stop during a "busy" retry could let one more text out); ✅ Confirm and ↩ Unconfirm check it before each change.
  - **STOP replies:** if the Chat Center shows a conversation's messages in a shape the Toolbox doesn't know (each message checked too: its text and which way it went), or ServiceTitan's record of them comes back without those, the run stops before typing; if ServiceTitan's record of a conversation couldn't be read and the page shows no messages, that customer is set aside to text later.
  - **A tool turned off in control.json while running** stays open to show its results and ↩ Put back, but nothing in it can start again. `"off"` as a value now means off.
  - Retries wait 1 then 3 seconds when ServiceTitan doesn't say how long. Restore refuses a backup with a non-text value, and puts things back in the right order if storage fills up. The scroll-into-view never pushes what you just clicked off the top.
  - **📲 Offer times → 📥 Check replies:** a reply that names an offered day but asks for a clock time or something else (*Can he come Saturday at 3 instead?*) goes to Needs a look; it used to count as picking that day when the time fell inside its window. *Saturday works* and *Can we do Saturday?* still pick it.
  - What's new's **More** works. The Guide has a step for 💾 Back up, 📂 Restore and 📋 Report. 📋 Report starts with a *What happened* line to fill in. Move Jobs' review says when going ahead replaces ↩ Put back. Wording: *1 team*, *this job*. The version bar doesn't say *Updated* after a roll back or when a tester switches bookmarks.
  - **Release process:** ⏪ Roll back steps back one release at a time by release tags (never below 3.0); 🚀 Promote refuses a version that wasn't raised or was used before, tags the release, and keeps a control.json edit made while it ran. See HANDOFF.md, *Shipping 3.0 (once)*.
- Tests: new `tests/test_built_to_last.py` and `tests/test_safety_regressions.py`. `tests/test_animations.py` and `tests/test_panel_size.py` press the **–** / **▢** button itself (since 2.9, 📖 Guide is the first button in the title bar).

## 2.9.4

- **Fixed: 🔕 Job Notifications → ↩ Unconfirm appointments didn't get everyone.**
  - **↩ Whole board** (and **↩ Jobs on the list**) now includes techs the board's Teams or Skills filter hides: their day is read too (`board.dayAllTechs()`), and the question says how many are on hidden techs (*3 of them are on techs your board's Teams filter hides*).
  - Every appointment the board's data shows as **not** confirmed is read fresh before the question (6 at a time), so one confirmed since the board was read, or one whose ✅ mark the board's data left out, is still unconfirmed. One that can't be read goes on the list and is read again at its turn.
  - A run no longer stops for "3 problems in a row" when fine ones came in between.
  - *Moved to another day* only counts when the start is more than 12 hours from what the board showed, so the same time written another way (with or without a time zone) isn't taken for a move.
- Tests: `tests/test_unconfirm.py` covers a Teams filter and board data without the ✅ mark (`BOARD_NO_CONFIRM` on `board_texts.html`).

## 2.9.3

- **New in 🔕 Job Notifications: ↩ Unconfirm appointments** for the day the board shows, in a box of its own (it works whichever switch, 🔔 or ⚡, is picked):
  - **↩ Whole board**: every confirmed appointment on the timeline and in the whole Unassigned list (all pages, your board's branches).
  - **↩ Unassigned**: only the confirmed appointments in the Unassigned list (UA).
  - **↩ Jobs on the list (n)**: only the jobs on the list above.
  - The board is read fresh first, and the question says how many it would unconfirm (*Unconfirm 14 appointments on the whole board on Tue, Dec 1 (11 on the timeline, 3 in Unassigned)?*), how many aren't confirmed and are left alone, and how many are done. Nothing changes until **Yes, unconfirm 14**; **Cancel** leaves everything as it is.
  - It sends the same request as ⋮ → **Remove confirmation** on the job panel (the one 📥 Check replies uses to confirm), three at a time: only the ✅ Confirmed mark comes off, and nothing is texted.
  - Each appointment is read again right before: one already unconfirmed, done, canceled or moved to another day since is left alone, with why. Afterwards each one is read again to make sure it stuck; one that didn't is a **⚠️ Problems** card with **🔗 Open job**. 3 problems in a row stop the run. **Stop**, **Copy results** and **📜 Details** work as for turning notifications off.
  - Canceled appointments, and appointments from another day, are never touched. The board is refreshed afterwards so its ✅ marks match.
- Tests: new `tests/test_unconfirm.py`.

## 2.9.2

- **👁️ Route View: 📌 Real route** (on to start; the button in the window's title bar, remembered as `stRviewReal`). ⚡ Dispatch Pro takes jobs off the board every few minutes, so dispatchers hold a job's spot with an **event on the tech's row with the job's number in it** ("Hold 12345678", "#12345678", "12345678-1").
  - Each event's numbers are looked up in the day's board, then its Unassigned list. The job shows in that tech's route **at the event's time**, dashed and marked 📌, saying where it really is: **⤴ In Unassigned**, **↪ Now on Eli**, or **❓ Not on this day's board or Unassigned list**. Its tooltip names the event and the job's own booked time.
  - A job that's still on the tech's own route isn't shown twice: the event says *✓ #12345678 on route*.
  - Held jobs count as stops in ➡️ In order (numbered, with the open time around them), in 🗺️ Map, in the tech's name cell (*📌 2 held*) and the footer (*📌 3 held by events (2 in Unassigned)*).
  - Numbers of 4 to 10 digits are read; one that isn't a job on the day only shows as ❓ when it's 6 to 9 digits, so a zip code, a time or a phone number isn't taken for a missing job.
  - Events show their names on the ⏱️ Timeline now (*📌 Morning meeting*), not just *📌 Event*. The board's reads keep each event's name and every word on it (`events: [{ start, end, name, text, id }]`); which field ServiceTitan keeps the name in wasn't known for sure, so the likely ones are tried and every text on the event is searched. If the board sends events with no words at all, the footer says so.
- **👁️ Route View: 📥 Unassigned by department**, a bar under the title bar for the day shown (◀ ▶ days too).
  - Every department: the Unassigned list's total, how many are 📌 held on a route, then each department's count (click one to pick it).
  - Pick your department once (`stRviewDept`): *Sales: 7 jobs of 24 · 📌 4 held on a route · 🚫 3 not on any route · ❓ 1 can't tell*.
  - A job's department is the one that did the most of its job type in the last 4 weeks, from 🧭 Tech Router's reading of the schedules (read once a day, kept in this browser). Teams with a manager's name on the end count as one department (*Sales - Dustin J* is *Sales*).
  - **▾ List** (`stRviewUaOpen`) shows them by time: customer, job type, town, and **📌 Dustin 11 AM–12:30 PM** when an event holds it, or **🚫 Not on a route**. Click one for 📋 Quick Job Info.
  - The Unassigned list is read with the routes (every 2 minutes while the window is open, ↻ for now). If it can't be read, the routes still show and the bar says why.
- Tests: new `tests/test_route_real.py`; the fake board's events can have names (`EVENTS[id] = [{ start, end, name }]`).

## 2.9

- **New: 📖 Guide and ❔ Help**, a button in the title bar, for people new to the Toolbox.
  - **On the menu, 📖 Guide:** a one-minute tour (16 steps). Each part of the Toolbox lights up in turn (the title bar, the board's day, every tool, 🧪 Experimental tools, 🖱️ picking on the board, 🩺 Check) with a card beside it: **← Back**, **Next →**, **✕** to leave at any time; **←** / **→** and **Esc** work too. The rest is dimmed but still works, so you can try things as you go. Nothing on the board changes.
  - **In a tool, ❔ Help:** a card at the top of the tool with what it does, its steps in order and a tip or two, plus **▶ Walk me through it** (that tool's own short walk-through, lighting up its real controls) and **📖 Toolbox tour**. Press the button again (or ✕) to close it; it also goes when you leave the tool, and so does a walk-through.
  - **Never forced:** nothing opens by itself. A new user sees a small *👋 New here? A one-minute tour* line on the menu until they open the tour or press ✕ (`stGuideSeen`).
- **Fixed: 👁️ Route View had no ← Menu button** to get back to the other tools.
- Tests: new `tests/test_guide.py` (every tool's walk-through has to light up a real control on each step).

## 2.8

- **New (Beta, under 🧪 Experimental tools): 👁️ Route View.** Pick one tech (or several) and see their day left to right, like the board, in a wide window of its own.
  - Pick by ticking names (find box, team filter, **＋ All shown**), or **🖱️ Pick on board**: click a tech's name or one of their jobs. The first pick opens the window; picks are remembered (`stRviewSel`).
  - **⏱️ Timeline:** an hour ruler, every job at its time and colored by its status for that tech, two at once stacked, shift / 🌴 time off / 📌 events, a red now line, **−** / **+** zoom (`stRviewZoom`).
  - **➡️ In order:** numbered stops with *back to back*, *open* time or *⚠️ overlaps* between them, shift start and end. 📞 Phone calls aren't numbered.
  - **◀ ▶** other days (the same techs, read like Tech Router's other days, without touching the board's own data), **📅 Board's day** back.
  - Click a job for 📋 Quick Job Info, 🔎 to open it, a name to find the tech on the board, 🗺️ Map for their stops in Google Maps in order.
  - The window starts along the bottom, left of the Toolbox, so the techs' names on the board stay in sight; it can be dragged and resized (remembered, `stRviewBox`), stays open while other tools are used, and closes with the Toolbox.
  - Kept current from the board's own reads, plus a fresh read every 2 minutes while open. It only reads.
- Tests: new `tests/test_route_view.py`.

## 2.7.1

- **New in 📱 Customer Texts → 📥 Check replies: ☎️ Talked with them today = confirmed.** A customer we've spoken or chatted with today goes on the **✅ Will confirm** list when their appointment starts within 24 hours, even without a C reply.
  - Talked means: a call from them of 15 seconds or more, one of our calls of a minute or more (a shorter one of ours is most likely no answer or a voicemail), or any text they sent us today. Read from the customer's call log (`/app/api/customers/searchCalls`) and their conversations, the same thresholds as 📋 Quick Job Info.
  - The card says how: *☎️ Talked with them today: we called them at 10:42 AM (3 min), they texted at 11:05 AM.*
  - Looks at customers under No reply yet, Not texted, and Needs a look when they replied with something other than a plain yes (or the confirm text didn't go through). Only their appointments within the next 24 hours are confirmed.
  - Not when they said STOP or anything about canceling, rescheduling or another day today, or they have an unread text that couldn't be read: those stay under **⚠️ Needs a look** with why.
  - It's a tick box at the top of Check replies, **on** to start; untick it to go back to C replies only (remembered in this browser, `stCtSpokeToday`). Changing it checks again.
  - Nothing is confirmed until you press Confirm. **↩ Take off** puts them back where they were. Right before confirming, all of their numbers are looked at again: a new text since the check stops it, and so does an appointment now more than 24 hours away.
  - If the call log can't be read, texts still count and the report says so.
- Tests: new `tests/test_talked_today.py`; the fake board answers call-log reads (`CALLS`, `CALLS_DOWN`). The older Check replies suites run with the new choice off.

## 2.7

- **New in 🔕 Job Notifications: ⚡ Dispatch Pro** (asked for by Kyle). A row at the top picks the switch: **🔔 Job Notifications** or **⚡ Dispatch Pro**. The same list, buttons, 🗂️ By job type, cards and retries work for both.
  - Each job's Dispatch Pro setting is read from the job's data (*IsSmartDispatchEnabled*) as it's added, without opening anything: **⚡ on** / **⭕ off**.
  - Turning it off or on opens only the jobs that need it, flips the switch in the Dispatch Pro widget below Job Notifications (`servicetitan-dispatch-pro-job-details`, switch `data-cy="dispatch-pro-switch"`), and checks it stuck.
  - **No permission:** a login that can't change Dispatch Pro gets a grayed-out switch. It's never clicked: the run stops at the first job, says the login has no permission, and changes nothing (no *Try again*).
  - A done job has no Dispatch Pro switch: shown as a problem, not retried.
  - 🔔 and ⚡ keep their own readings and their own job type settings (`stProTypes`); the choice is remembered (`stSwitchKind`).
- **Techs stay up to date** (*"I had to delete and redo the bookmark so it could pull up new techs"*):
  - The Toolbox listens for the board's own reads of its techs and day (its 🔄 Refresh, a new day or filter) and reads the board again too. It only listens; it never changes them, and puts the page back the way it was when closed.
  - Every 3 minutes, and when you come back to the tab, it checks the day's tech list (one small read). Someone added or removed: it reads the board fresh, presses the board's own 🔄 Refresh (never while a tool is running) so the board shows them too, and says who in the bar at the top (*👷 Tech list updated (new: … · no longer on the board: …)*).
  - Anyone who left comes off 💬 Tech Messages' saved picks.
- **Never off the bottom of the screen:**
  - The Toolbox is never taller than the screen: the title bar stays put and the tool inside scrolls, for every tool (before, only some tools did, and a long list could push the buttons out of reach).
  - When a tool fills up and the Toolbox would reach past the bottom of the screen, it moves up. Dragging it by the title bar keeps its bottom on screen too.
  - **Taller or shorter:** drag the new grip on its bottom edge, or the bottom-right corner for both ways at once. Remembered; double-click to fit it to what's in it again.
- Tests: new `tests/test_dispatch_pro.py` (picking the switch, reading, turning on and off only the jobs that need it, notifications untouched, no permission, a job with no switch, remembered) and `tests/test_new_techs.py` (a new hire and someone who left, the board's Refresh pressed, saved picks cleaned up, the page's XMLHttpRequest put back); `tests/test_panel_size.py` checks the bottom edge, the screen's height, and a short screen. The fake job page (`tests/board.html`) has the Dispatch Pro widget.

## 2.6.1

- **Fixed: 📱 Customer Texts → ＋ Everyone on the board texted Unassigned customers.** Since 1.6.1 it added the timeline *and* the whole Unassigned list. It now adds only jobs on a tech's schedule for the day the board shows. 🔕 Job Notifications' ＋ Whole board is unchanged.
- ＋ Jobs with a tag… in Customer Texts adds only timeline jobs too.
- The Unassigned list can still be texted on purpose: ＋ A department… → Unassigned list, or click/type the jobs.
- **Check before texting** warns at the top when any customers in the list are Unassigned (with the count) and marks each one **⚠️ UA**, so they can be taken off before Send.

## 2.6

- **New in 📱 Customer Texts: 📲 Offer times.** A folder that texts customers on hold a couple of openings to reply 1 or 2 to, each customer their own, and then lists who picked which. Nothing is booked by the Toolbox.
  - **🗓️ Times to offer:** the openings you want filled, each a day (tomorrow to three weeks out), an arrival window (8 AM–12 PM, 12–5 PM, 5–9 PM) and how many spots. ＋ and − change the spots, ✕ takes one off, a day that has come drops off. Each line shows how many customers it's out to. Saved in this browser.
  - **Each customer's own times** (two unless you pick one or three):
    - a time of day their summary asks for is kept to (*prefers afternoons*, *mornings only*, *no mornings*, *not home until 2*, *gets off at 5*); if there's no opening like that, they get what there is and the card says so. *Went out this morning* isn't a wish.
    - a day we already have a job in their city or zip code comes first, and the text says so: *(we'll already be in Magee that day)*. It reads the schedule of each day offered (one request a day); untick it under the openings to leave it out.
    - no opening goes to more customers at once than its spots times *each spot to up to* (3 unless changed), since most people don't answer.
    - two different days when there are two.
  - **Fill-ins:** `{options}` is that customer's times (*1 for Wednesday, November 11 between 12 and 5 PM, or 2 for Thursday, November 12 between 12 and 5 PM*), and `{about}` what the hold is, from its job type (*your water heater quote*, *your HVAC quote*, *your AC repair*, *your maintenance visit*). `{about}` works in every folder; `{options}` only in one that offers times.
  - **You see every text first.** Start is **Review each text**: after the usual check (STOP, unread replies, the repeat rule, the 🚫 never-text list, PHONE CALL ONLY, a hold booked since), every customer is a card with why they got those times, the times (change one and the text is written again), and the text itself to type over (↺ Written text puts it back). ✕ Leave out skips them. Type only and Auto-send work as before; the count typed is the texts still on.
  - **📥 Check replies to offers** reads each conversation an offer is out to (nothing is sent; unread ones stay unread) and sorts them:
    - **✅ Picked a time:** *1*, *2 please*, *#2*, *option 1*, *the first one*, or the day they were offered (*Thursday works*), or *either*. A time (*2pm*, *1:30*), *1 or 2?*, or a number that wasn't offered isn't a pick. More picks than an opening has spots is flagged.
    - **⚠️ Needs a look:** anything else, with their words and what they were offered. **→ 1** / **→ 2** sets the time yourself (*Set by you*), ↩ Not picked undoes it.
    - **💤 No reply yet**, and **🚫 Said no or opted out** (*no thanks*, *neither*, STOP).
    - **📗 Off the Hold list:** a hold booked or closed in ServiceTitan since is taken off the list by itself (and one spot off the time set for it).
    - **✓ Booked**, once you've booked it in ServiceTitan, takes them off the list and one spot off that opening. 🔎 Open job opens the job; 🗑 Forget just takes them off.
  - Which folders offer times is the **📲 Offers times** box in 📁 Edit folders (on for Offer times). What's been offered to whom is kept in this browser for 45 days.
  - Someone who already saved their own folders gets 📲 Offer times once, at the end of their list.
- **Fixed: 💬 Tech Messages → 👥 Choose techs hid a whole team with only a count to say so** (*"it doesn't show the service techs"*). A team that wasn't on the board when 🛡️ Who can be messaged was set up starts blocked, as it should, but nothing said which team or how to fix it. Now Choose techs names every team it's hiding and why, with **🛡️ Allow teams…**:
  - **🆕 Not set up in 🛡️ yet** (a new team), **🛡️ Blocked teams**, and **🚫 Never-message list**.
  - **🔎 Not on the board:** techs the board's Teams or Skills filter hides (a tech has to be on the board to be messaged), by team, with what to do.
  - *…and 3 techs with no jobs on the board* when "Only show techs with jobs" is hiding some.
  - **A team renamed for a new lead keeps its setting.** ServiceTitan's team names carry their leads' names (*Level 1 Service - Mike T.*); the 🛡️ settings now remember each team's id too, so a new name doesn't block the team again.
  - **(no team) works:** ticking it in 🛡️ now lets techs with no team be picked (it did nothing before). Clicking a blocked tech on the board says which of these it is.
- Tests: new `tests/test_msg_teams.py` (a service team added after setup: named, 🛡️ Allow teams…, still blocked until ticked, then listed; a renamed team kept by its id; (no team) ticked and unticked; the board's Teams filter). The fake board's tech list keeps to its Teams filter.
- Tests: new `tests/test_offers.py` (reading replies, time-of-day wishes and `{about}` by themselves; the folder and its openings; each customer's times and text; changing a text and a time, leaving someone out, the count; what's kept after the run, a failed text not kept; picks, more picks than spots, a reply set by you, an unread one left unread, ✓ Booked, a hold booked since, STOP, 🗑 Forget; no opening left; Type only; `{options}` in another folder, making a folder offer times). The fake board (`board_texts.html`) takes `HOLD_MORE`, `HOLD_GONE` and `OTHER_DAYS`.

## 2.5.2

- **🔀 Move Jobs: new 📅 Move picked jobs to another day (same techs).** For moving a handful of jobs on several techs, like all of the day's phone calls, without moving anyone's whole day. Pick the jobs (on the board, from the Unassigned list, or typed in) and the **Day** (it starts as the day after the board's). Each picked job goes to that day **at the same time and the same length, on exactly the techs it has now**: only its day changes, and no tech is added or taken off.
  - Every visit of a picked job on the board's day moves. A job with two techs moves for both (no *other techs* warning, since that's the point).
  - **Review** checks everyone on each job for being **already booked** on the new day (other jobs, time off, meetings, every branch and team); the picked jobs don't count as booked for each other. Also jobs that aren't Scheduled and a time outside the arrival window. Done and Canceled jobs and jobs that aren't on the board's day are left alone, saying why.
  - It's the same careful run as 📅 Move a tech's day (2.1.6–2.1.8): the board's own request for a new time, one job first, a job changed since the review left alone, a lost answer checked by reading the job, and the run says how many arrival windows still show the old date.
  - The board's own day and a day that has passed are refused. **↩ Put back** sets the days back.
- Tests: new `tests/test_move_jobs_day.py`.

## 2.5.1

- **📱 Customer Texts: someone else having a conversation open no longer stops the run.** ServiceTitan hides the message box while another user has a customer's conversation open. That customer is now skipped (*their conversation had no message box (someone else may have it open). Text them later*), listed under **Needs a look**, and the run goes on to the next one. Only 3 in a row stops the run, with the yellow bar, since that means the Chat Center itself has changed.
- **✅ Confirm Appt skips customers already confirmed.** A customer whose appointments that day are all confirmed in ServiceTitan (a coworker, a call, ServiceTitan's own reminder) isn't sent a confirm text: they're on the check screen under Skipping with why (*already confirmed in ServiceTitan, so no confirm text needed*). The board's day is read fresh for the check, and each customer's appointments are read again right before their text, so one confirmed while the run goes is skipped too. A customer with one confirmed appointment and one not is still texted. Works for ＋ Everyone on the board, ＋ A department…, picked and typed jobs. Other folders (Tech Updates, Reschedule, OutReach…) text confirmed jobs as before.
- Tests: new `tests/test_confirm_skip.py` (confirmed skipped on the check screen and during the run; a customer half confirmed; typed jobs; other folders; one no-box conversation skipped and the run goes on; 3 in a row stop it). `tests/test_customer_texts.py` checks the run goes on past a conversation with no message box. The fake board (`board_texts.html`) takes `NO_BOX`.

## 2.5

- **New: 📋 Quick Job Info. It replaces 🧠 Toolbox AI.** One card with everything about a job, quick to read. It only reads; it never changes a job, sends a text or adds a note by itself.
  - **Picking:** open it on the board and 🖱️ is already on. Click any job on the board or a Jobs Tray row (holds too), then the next one: the card follows. Or type a job number and 🔎 Look up.
  - **The top:** job number (📋 copies it), customer, job type, branch, status, and the job's tags in ServiceTitan's colors. One line says what to do next: don't call, read their unread text, **they already have another job booked (check the hold is still needed)**, answer their text, **they called us**, wait until their day, check the part, **already called today**, try a text, try another time of day, or call to book it.
  - **Watch-outs:** **📵 Hard to reach (n tries)** from their real call log: since we last spoke, our calls of 40 seconds or less, plus notes that say we didn't reach them (a call and its note count once). A call of a minute or more, any call from them, or a text back is speaking with them. **☎️ Called us**, **💬 Texts back**, **🗓️ Another job booked**, ⭐ high priority, and everything the notes, summary and now the **tags** say (an *Elderly* tag is 🧓).
  - **Sections:** 📋 At a glance; ⏸️ The hold (created, hold reason, call-back day) or 🗓️ Appointment (day, window, techs); priority, total, campaign, recall or warranty of another job, visits, last tech out; 📍 address (opens Google Maps) and every phone number, each with 📋; 📝 the whole summary; 🗒️ every note, newest first; 💬 texts; ☎️ calls.
  - **🏠 Customer, read by itself every time** (the same data their customer page reads, in under a second): customer since, how many jobs, lifetime total, canceled jobs, active club, who usually goes, last job done, their own tags, the **equipment** at the house and its age, and **📜 every other job**. No 📚 Learn needed any more.
  - **Buttons:** 🎯 Place, 📱 Text (Customer Texts with the job picked), 📝 Note, **🔀 Move** (Move Jobs with the job picked), 🔎 Open job, **📋 Copy job info** (the card as plain text).
  - **⏸️ Holds tab:** the Hold list, best first, with the 🔎 filter, 📍 areas and 📌 saved filters as before; the holds showing also get their call log read (📵 hard to reach, 📞 called today, ☎️ called us). 📋 Info opens one, ← Holds goes back.
  - **Kept:** 👎 teaching phrases (and Tech Router's "don't call"), 🔮 chances, 📥 CSV reports (now under ⚙️ More). Holds that leave the Hold list are now found booked or lost from the customer's own job list.
  - **Gone:** call scripts, "How did the call go?", the best time to call learned from logged calls, ⚙️ Call script settings, and 📚 Learn (months of schedules); the customer's history is read fresh instead. What 📚 Learn saved is no longer used.
- **🧪 Experimental tools:** tools still being built and tested (Beta, now 🧭 Tech Router) are at the bottom of the menu, under a 🧪 Experimental tools bar that folds open (it remembers, in this browser). The finished tools are above it.
- Tests: `tests/test_job_info.py` replaces `tests/test_ai.py` (the card for a hold, a board job, an Unassigned job and an old job; hard to reach, called today, another job booked, they called us; the customer's history, club, equipment, other jobs; Copy job info; the buttons; picking that stays on; the customer page's data down; the Holds tab and its call chips; holds found booked or lost from the job list; CSV and chances; teaching; the filters and Customer Texts' filter; no IndexedDB; the Hold list down). `board_ai.html` has each customer's jobs, calls, memberships, lifetime total, equipment and tags. `tests/test_tech_router.py` checks Tech Router is under 🧪 Experimental tools; the suites that open it unfold that first.

## 2.4.4

- **📱 Customer Texts never texts PHONE CALL ONLY jobs.** A phone call isn't a visit, so there's nothing to text the customer about. They're skipped on the check screen with why (*a PHONE CALL ONLY job (a call, not a visit), so it's never texted*), before their numbers are even looked up. It works for jobs on the board, in the Unassigned list, on the Hold list, picked from the Jobs Tray (the type is read from the Hold or Unassigned list) or typed in. Any case counts (*Phone Call Only*), the same test as 🧭 Tech Router's.
- **A customer with a phone call and a visit** gets texted about the visit (one text each, as before).
- **🌙 Late jobs:** ＋ Everyone on the board and ＋ A department… leave out jobs starting at **6 PM or later**, and say how many (*🌙 Left out 2 jobs at 6 PM or later*). A late job you click on the board or type in yourself is still texted. ⚙️ Settings → 🌙 Late jobs changes the time (4 PM to 9 PM) or turns it off.
- Tests: new `tests/test_phone_calls.py` (phone calls on the board, in Unassigned, on the Hold list, tray-picked and typed; a customer with both; auto-send; late jobs left out by ＋ Everyone and ＋ A department…, clicked and typed ones kept, 7 PM and Off). The fake board (`board_texts.html`) takes `JOB_TYPES` and `APPT_HOUR`.

## 2.4.3

- **📱 Customer Texts: 🔎 Filter on the Hold list.** Under the kinds you tick (Quote, Service…), **🔎 Filter** narrows who gets texted: only the ticked kinds' holds that pass the filter. *6 holds ticked, 2 in the filter (🔎 🔴 Red) → 2 customers*, and Start says the same. It's the same filter as 🧠 Toolbox AI's ⏸️ Holds to call (without job types, which the ticks already do): **📍 your areas** (the same ones, taught in either tool), 🏷️ tags, 🧠 what the AI reads in them, ⭐ high or urgent, ⏳ age, and the new ones below. **📌 Saved filters** work here too. Customer Texts keeps its own filter in use and saved filters; the AI's are separate.
- **New in both filters:**
  - **🗺️ State:** the state on each hold (*MS (5)*, *AL (1)*).
  - **🗂️ Hold reason or status:** why it's on hold, when the Hold list says (any reason it sends), or from a 📥 report added to 🧠 Toolbox AI with a *Hold Reason* column, for a hold the list gives none for. And the job's status, when the Hold list has more than one. When there's no reason anywhere, it says how to add them.
  - **📅 Created between** two dates (the job's Created date), or just a start or an end. **✕ Any date** clears them.
- The two filters are one shared piece (`holdFilter` in `toolbox.js`), so they work the same way.
- Tests: `tests/test_ai.py` adds state, the list's hold reason and a report's, dates (both, and only an end), and Customer Texts' filter (an area taught in the AI, state, reason, dates, a saved filter, Start checking only the filter's customers, its own filter kept apart). The fake Hold list has a state and hold reasons.

## 2.4.2

- **🧠 Toolbox AI → ⏸️ Holds to call: 🔎 Filter, 📍 your areas and 📌 saved filters.** Only the holds you want to work:
  - **📍 Your areas:** ＋ New area, then a name, a color (🔴 Red, 🟠 Orange, 🟡 Yellow, 🟢 Green, 🔵 Blue, 🟣 Purple, ⚪ Gray), and its cities and zip codes: ticked from the ones on the Hold list (with how many holds each has), or typed in. A hold is in an area when its city or zip code is (*MENDENHALL* and *Mendenhall* are the same city). ✏️ changes one; deleting one takes it out of saved filters too. Once the AI has seen 3 holds booked or lost in an area, it says how many got booked there (*🔴 Red (8) · 67% book*).
  - **🏷️ Tags** (in ServiceTitan's colors), **🧰 job types** (*Every Quote*, *Every Repair*… or ▸ single job types), **🧠 what the AI reads in them** (ready to book, waiting on parts, thinking over the price, financing, away, asked us to call back, no heat or AC…), **⭐ high or urgent only**, and **⏳ age** (under a week, 1 to 4 weeks, over a month). Each one shows how many holds have it.
  - Within each part any one counts (*Red or Yellow*); every part used has to pass (*Red and every Quote*). The line above the list says what's showing (*🔎 2 of 5 holds: 🔴 Red*), and when nothing matches it says so.
  - **📌 Save this filter** with a name: it's a button above the list from then on (✕ deletes it). **All holds** clears the filter.
  - Each hold in the list shows its area, and so does its 🧠 write-up.
  - The filter in use, your areas and your saved filters are kept in this browser. Nothing is read again when the filter changes.
- Tests: `tests/test_ai.py` adds the filter (an area by city, another by a typed zip code, the two together, every Quote, Red and Quotes with nothing left, waiting on parts, a tag, high or urgent, age, a saved filter, kept after closing, an area changed and deleted). The fake Hold list's holds are in different towns, with tags.

## 2.4.1

- **🧠 Toolbox AI: 👎 Something's wrong? (teach it).** The AI reads notes with a list of the ways dispatchers write things, which misses shorthand and your own words. Now you can teach it, right in the write-up:
  - **Read wrong:** ✕ on a chip (🔥 No heat or AC, 🚫 Don't call…), then keep the words that made it look that way (*"not cooling upstairs"*). Those words don't mean that any more.
  - **Missed something:** pick the sentence, what it means (any of its chips, or 🚫 Doesn't want calls), and the words that say it (*"pt on order"*, *"TCC"*, *"waiting on tax refund"*). The words have to be in the sentence, side by side (case and punctuation don't matter).
  - Each lesson works right away (the job is read again from what was already read, nothing is asked of ServiceTitan again), on every job from then on: the write-up, the chips (📖 marks one you taught), the kind of call script, ⏸️ Holds to call, and the chances.
  - **A phrase taught as 🚫 Doesn't want calls counts in 🧭 Tech Router too**, so 📞 Fill a spot, 🗺️ Plan the day and 🎯 Place a job don't suggest calling them (and one taught as not meaning it is no longer read as "don't call").
  - **📖 What you've taught it** lists the lessons, with ↩ to take one back. Saved in this browser.
- **🧠 Toolbox AI learns without taps:**
  - **Credit on its own:** when a hold is booked (it left the Hold list with a visit on the schedule) within 14 days of a call, the approach gets the credit: a "📅 Call back later" counts as booked, and if no call was logged at all, the approach you were shown for it does. *(1 counted on its own: the hold got booked within 14 days)* says so under the script. A script you were shown is noted (once a day per hold and approach), but never counted as a call.
  - **The best time to call:** from the calls logged (each with its hour), when customers pick up: *🕑 Customers pick up most in the afternoon (3–6): 9 of 10 calls; mornings 1 of 8* (once there are 10 calls and a clear best time), in the write-up and at the top of ⏸️ Holds to call. And when this customer picked up last (*🕑 They picked up in the middle of the day (12–3) last time (Oct 31, 2:00 PM)*), from the notes' times and your calls. When calls at this time of day haven't reached them, the next step says when to try instead (*🕑 Try in the afternoon (3–6): customers pick up most then (9 of 10 calls), and calls in the morning haven't reached them*).
- Tests: `tests/test_ai.py` adds teaching (✕ on a chip, a missed phrase used on another job, words not in the sentence refused, "do not solicit" taught as don't call and left out of Holds to call, ↩), credit on its own (after "call back later", and after a script shown with no tap, each picked next time; scripts shown aren't calls), and the best time to call (customers' and this customer's).

## 2.4

- **New: 🧠 Toolbox AI (Beta).** A small AI that lives in your browser and learns from your own ServiceTitan data. It doesn't chat: it reads, and it suggests. It never changes a job, sends a text or adds a note by itself.
  - **🔎 Explain a job:** press 🖱️ and click a job on the board (or a row in the Jobs Tray), or type its number, then **🧠 Explain**. It reads what ServiceTitan has on the job that a dispatcher can see: the job summary; the job's, customer's and location's notes; its appointments; and the customer's texts. Then it writes up **📋 What's going on**:
    - where it stands (*⏸️ On hold. The job was created Oct 15 (3 weeks ago).*, *🗓️ Scheduled for Wed, Nov 4, 8–12 with Mike*, *🔧 Mike is working on it now*);
    - why a hold is waiting (*thinking over the $8,900 price; wants to talk it over with their husband*; waiting on parts, financing, a warranty company, insurance or a landlord; away until a day; asked us to call back; a permit);
    - the calls that didn't reach them, with the days and the time of day (*📵 Called 2 times without reaching them (Nov 2, Nov 1, all in the morning)*), and the last time we did;
    - their texts (*💬 They texted yesterday: "Yes please, Tuesday works"*; our last text and whether they answered). A conversation with an **unread** reply isn't read at all, so it stays unread for you;
    - a call-back day they named (*after the 15th*, *next week*, *Nov 9*, *in 2 weeks*), and how far off it is;
    - this job's visits and the last tech out, the customer's other jobs (*A customer since 2023: 6 other jobs (last: Maintenance, Apr 2, Mike)*), and who usually goes;
    - **⚠️ watch-outs** as chips: 🚫 don't call (Tech Router's reading), 🕑 a time they asked for, 🔥 no heat or AC / leak / gas, 🧓 elderly, baby or a health need, 😠 upset, 🔁 same problem again, 🛡️ warranty, 💬 prefers texts, 🗣️ Spanish, 🔑 gate code / dog / tenant, ⭐ club member, ✅ ready to book, ❌ may not want it, 💲 the amount.
    - One line at the top says what to do next: call to book it, 🚫 don't call, read their unread text first, answer the text they sent, ⏳ wait until the day they named, check the part is in, already called today, try a text after 3 calls with no answer, or try another time of day when the calls were all in the morning.
  - **📞 Call script (holds):** what to say to get it booked, filled in with the customer's first name, your name (from your ServiceTitan login, or ⚙️), the company, what the job is (*the estimate for your new system*, *your water heater repair*), the last tech out (*Jake was out there on Oct 14, so I can try to get Jake back out to you*), their husband or landlord, the amount, the day they named. It picks the kind of call from the newest note that says why (talking it over, waiting on parts, financing, approval, away, call back, thinking over the price, a permit, hard to reach, ready, may not want it), each with an opener, why you're calling, a line to show you care when it's urgent or they're upset, the offer, the close, **🛡️ If they say…** answers, and a **📬 voicemail**.
    - **How did the call go? (teaches the AI):** ✅ Booked it, 📅 Call back later, 📬 No answer, ❌ Not interested. Each kind of call has one to three approaches (*Did you talk it over?* or *Both of you there*; *Any questions?*, *We have openings* or *Monthly payments*…). The one that has booked the most holds of that kind is used next time (*🏆 This approach booked 4 of 6 "Talking it over" calls where you reached them*), and the tabs show how each did. After the answer: 🎯 Put it on a tech, 📱 Text them, 📝 a note, or 🚫 Stop suggesting it (Tech Router's list).
    - It only says what's true for your company: financing and club members' priority are only mentioned once you tick them in **⚙️ Call script**.
  - **⏸️ Holds to call:** the Hold list, best to call first: a call-back day that has come, ready to book, the chance it books, high priority; a day still to come, *may not want it* and called today go lower. Holds whose summary says not to call, and holds marked 🚫 in Tech Router, are left out (and it says how many). One request; 🧠 on each explains it.
  - **🔮 Chance it books:** once it has seen 20 holds booked or lost, it gives a chance for each hold (*about 60%, learned from 84 holds: 📈 Financing (12 of 15 booked)*), and how holds of the same type went (*Quote - HVAC: 31 of 48 got booked (65%), usually within 9 days*). It learns from the words, the reasons and the job types on holds that were booked and ones that were lost.
  - **📚 Memory:** **📚 Learn** reads months or years of schedules (3 months to 3 years) a week at a time, newest first: for every appointment, the job, the customer, the location, the job type, the techs, the status and the tags. No phone numbers, emails or street addresses are kept. It's saved in this browser (IndexedDB), never sent anywhere.
    - **Nothing is read or kept twice.** Each day is read once it can't change any more (14 days old); pressing Learn again only reads the days it hasn't read, the last 14 days and the next 30. One record per appointment: reading a day again replaces it, and drops an appointment no longer on that day. A longer reach later (1 year after 3 months) only adds the older months. Stop keeps what's been read; Learn again carries on. Opened after 6 hours or more, it catches up on the new days by itself.
    - **Watching the Hold list:** every look at the Hold list is kept, and a hold that has left it is looked into: **booked** (it, or a new job for the same customer, is on the schedule), **lost** (every visit canceled), or moved to another branch. That's what the chances are learned from.
    - **📥 Add outside data (CSV):** a report exported from ServiceTitan (or any CSV with a *Job #* column). Columns are found by their names: Job #, Customer Name, Customer ID, Location ID, Job Type, Job Status, Hold Reason, Job Summary, Created Date, Completed Date, Jobs Total, Technician, Business Unit, Tags, City, Zip. A title row above the header is fine. One record per job number, so the same report again adds nothing (*0 new, 0 updated, 31 already known*), and a newer one only updates. Rows with a Hold Reason and a final status teach the chances; the rest add to customers' other jobs. Phone numbers and emails in the file are never kept. **How to get a CSV from ServiceTitan** folds open under the button.
    - **🗑️ Forget everything** wipes it (after you confirm).
    - Without IndexedDB (a private window, or blocked site data) it still explains jobs and gives scripts, and says its memory is off.
  - For other tools (and the tests): `window.__stToolbox.read(text)` gives the AI's reading of a piece of text (what it's about, amounts, a call-back day, who to ask for).
- **🧭 Tech Router** shares its reading of notes with the AI (a customer who doesn't want calls, a time they asked for), opens 🎯 Place a job from the AI's **🎯 Find a time**, and takes the AI's 🚫 Stop suggesting it.
- Tests: new `tests/test_ai.py` on `tests/board_ai.html` (a hold explained: why, the price, her husband, calls, texts, chips; an unread conversation not read; do not call; waiting on parts; away until a day; a done job elsewhere; a job clicked on the board; Learn 3 months, then again with nothing kept twice and only recent days read, an appointment gone from a recent day dropped and from a settled day kept, then 1 year; Holds to call in order; holds booked and lost; the approach that booked picked next time; 🚫 after not interested; a CSV added once with quotes, commas and money, phones not kept, the chances; ⚙️ name and financing; forget everything; no IndexedDB; the Hold list down). The fake board's past schedules can carry customers, and a request is the board's day only when it's for that one day (as the board asks).

## 2.3.2

- **🧭 Tech Router: customers who don't want calls from us are left out.** Holds are suggested to call and book, but some customers have asked us not to call. Now, if a job's summary, or the job's, customer's or location's notes (any age, pinned or not), say so, it isn't suggested to call:
  - **📞 Fill a spot** leaves out their hold, and an Unassigned job of theirs on a later day (that's a call to move it up). One already on that day's Unassigned list stays, since it can be assigned without a call, marked *🚫 notes: don't call*. **🚫 Left out** folds away which ones and why (*#7211 DNC Summary: The job summary says: "Customer says do NOT call, text only."*). It looks at 4 more jobs for each open time, so the list stays full.
  - **🗺️ Plan the day → ＋ Fit in holds** doesn't fit their hold in, and says how many it left out.
  - **🎯 Place a job** on their hold says *🚫 Don't call to book it: the notes say not to*, with the note, instead of a day to book it. Any other job of theirs gets the 🚫 note under the suggestion.
  - What counts: *do not call*, *don't contact*, *never call*, *doesn't want (any) calls*, *doesn't want to receive calls from us*, *said not to call*, *stop calling*, *no more calls*, *remove from (our) call list*, *do not call list*, *DNC*. What doesn't: a time to call (*do not call before 10am*, *until after 3*, *on Mondays*, *in the morning*), which number (*don't call the house phone*), *no call no show*, and ordinary notes about calls. The notes read are the ones Tech Router already reads for customers' time requests, so it asks ServiceTitan nothing more.
- **🚫 Holds not to suggest again.** A hold you've already called about (or that said no) kept coming back. Now 🚫 on a hold, in 📞 Fill a spot, on a ⏸️ stop in 🗺️ Plan the day, or in 🎯 Place a job, puts it on a don't-suggest list: Fill a spot and Plan the day leave it out (and say how many they left out) until you take it off. **🚫 Holds not suggested (n)**, at the bottom of Tech Router, lists them with the day each was added and ↩ to suggest one again (🎯 Place a job has ↩ too). The list is saved in this browser, so each person has their own.
- Tests: new `tests/test_router_holds.py` (28 sentences that count or don't as "don't call"; holds left out of Fill a spot with where it was said, an old location note too; a later day's Unassigned job left out and that day's marked; ＋ Fit in holds; 🎯 Place a job on a hold and on an Unassigned job; 🚫 and ↩ in all three places, and the list).

## 2.3.1

- **Fixed: 🗺️ Plan the day kept customers' time requests only for the Unassigned jobs while planning.** In 📋 The board and Both, a job already on the board could be moved to another tech, or given a time, that its customer's request couldn't keep (*Please make this the last stop*, *not home until 1pm*): the board's jobs' summaries and notes were only read after the plan was made, so the route marked it *⚠️ asked* afterwards but the plan still sent it. Now, planning the board, every board job's summary and the job's, customer's and location's notes are read first (kept 10 minutes, as everywhere in Tech Router), and a change that breaks a request isn't made, the same as one that would make a stop late. ＋ Unassigned works as before (the board's jobs don't change tech there). If some couldn't be read, the plan says how many.
- Tests: `tests/test_plan_modes.py` checks a board job asked to be the last stop stays the last stop.

## 2.3

- **🗺️ Plan the day: choose what it plans.** Above the button: **＋ Unassigned** (the Unassigned list into the board as it stands, as before), **📋 The board** (re-plan the jobs already on the board: who does each one, and in what order, for less driving and fewer late stops) or **Both**. Remembered.
  - **🕐 Set times too** (unticked to start): each planned job gets its new time, inside its arrival window (what the customer was told), laid out back to back from the day's first slot as on the board (the same way ✨ Optimize's order does). 🔀 Move Jobs sets them with the techs, and ↩ Put back puts both back. Unticked, the board's jobs keep their times and only who does them changes, and a job keeping its time only goes to a tech who's free then.
  - **What never moves:** jobs underway (on the way, working, done), shared jobs, jobs with two visits that day, and phone calls. A board job never leaves a tech with none, changes tech only to someone who does that kind of job (in the last 4 weeks), and only for 15 minutes or more saved.
  - **Smarter:** the Unassigned jobs are placed the job with the fewest good places first (the gap between its best place and its second best), so a job only one tech can take isn't crowded out by one that had other choices; Urgent and High still go first. Then the plan is made better a move at a time: a job to its best place on another tech's route (or a better place on its own), and two jobs at the same time swapping techs, kept only when the day gets better in all and no rule is broken (no stop later than Late OK that wasn't, none of the board's jobs later than it was, no one much further past their shift). It's done with straight-line guesses, then again with Mapbox's drive times for the routes that change. With 🕐 ticked, a day isn't reshuffled to save a minute: each board job put out of its order, or away from its booked time, counts against the change.
  - **Before → after** for the routes that change: 🚗 driving, ⚠️ late stops, ⏱ time past shifts. Route cards show 🔁 jobs coming from another tech (and ↗ going to one), and 🕐 each new time (*10:30 AM → 10 AM*). With 🕐 unticked, an Unassigned job whose booked time is far from when the tech would get there says so (*🕐 booked 11 AM*).
  - Drive times for the routes come in a few Mapbox requests, packed together (the test board's four routes: one request, where it was one each).
  - **Skills** are checked for every job that changes tech: an Unassigned job goes to someone who has them (or is left not planned, saying which), a board job back to its own tech.
- **🔀 Move Jobs** takes a plan's new times: each job gets its tech and its time, checked in the review (already booked at the new time, skills, outside its window) and read back after. A job from the Unassigned list gets its tech first, then its time, as on the board; ↩ Put back undoes both.
- **Fixed (from 2.2):** a plan that swaps two jobs at the same time between two techs (🔁 Trade jobs, or 📋 The board) had each job counted as "already booked" for the other in Move Jobs' review, so it needed a tick. A plan's own jobs don't count as booked for each other now.
- **🔕 Job Notifications → 🗂️ By job type** (new). It lists the job types on the board's day (the timeline and the Unassigned list) with how many jobs each has. Set any of them to **🔔 on**, **🔕 off** or **—** (left alone); it's saved in this browser.
  - **⚙️ Apply** reads the whole board fresh, puts every job of a type that's set on the list, and turns each one off or on to match, in one run, after a confirm that says how many go each way and how many are already as set. Jobs of other types aren't touched. The cards show both ways (turned off, turned on, already off, already on).
  - **＋** next to a type adds its jobs to the list.
  - A job on the list whose setting doesn't match its type's is marked **⚠️** (*⚠️🔔*), the line above the buttons says how many, and **⚙️ Match job types** turns just those to match.
- Tests: new `tests/test_plan_modes.py` and `tests/test_notify_types.py`. The router test board can set a new time for an Unassigned job; the Job Notifications test board can give jobs job types.

## 2.2

- **New in 🧭 Tech Router: 🎯 Place a job** (the first tab). Press 🖱️ and click a job (on the board, or a row in the Jobs Tray), or type its number. Every field tech who does that kind of job is tried, the job put where it fits best in their day the way 🗺️ Plan the day puts one: its arrival window (late OK up to Late OK), the least extra driving, a little for each job they already have, their shift, the sales rule, and a time the customer asked for (its summary and notes). Mapbox's drive times for the best few.
  - **One line says what to do:** ✅ *Put it on Dustin J* (with when they'd get there and the extra driving), ✓ *It's in a good place on …* (a job already on a tech, when no one would do it with much less driving), 🔁 *Better on Pat P* (and how far out of the current tech's way it is), 📅 *RS it: Wed, Nov 4 with Sam S*, or 📅 *Book it* for a hold (with the number to call). ➡️ *Assign to …* fills in 🔀 Move Jobs (nothing changes until Move there).
  - **The best few techs, each with why:** when they'd get there and between which stops, ✓ in its window or how late, the customer's time request, who did these jobs in the last 4 weeks, how many other jobs they have, when they'd be home (or how far past their shift), a skill they don't have, the sales goal, no shift on the board. For an Unassigned job it says when its booked time isn't when they'd get there (*🕐 booked 11 AM: move it to ~8 AM*). **Left out** folds away who couldn't take it and why (other departments, off, too far, no room, can't get there near its window).
  - **RS:** when no one can take it well on its day (late past Late OK, not what the customer asked, other stops made late, a skill missing, more than 45 minutes out of the way, a long day), it reads the **next 6 days' schedules** as they stand and shows each day's best tech: closed days (no one working) and techs not working that day are left out. The soonest good day is picked. **📱 Text: reschedule** opens 📱 Customer Texts in its 📅 Reschedule folder with the job picked, and **📝 RS note** opens 📝 Notes in its 📅 Reschedule folder (nothing is sent or added by itself). A hold opens the ⏸️ Holds folder. **📅 Other days (RS)** looks at the next days for any job.
  - A job already on a tech keeps its time when it moves (🔀 Move Jobs changes only who does it), so the techs are compared getting there at its booked time. Its own day is the board's day, or a later day's Unassigned list. Phone calls and jobs underway are left alone. It only reads.
- **New in ✨ Optimize: 🔁 Trade jobs**, a better schedule for the whole board. Jobs another tech is better placed for **at the same time**: each job keeps its time (only who does it changes), and goes to a field tech who's free then (no other job, meeting or time off, inside their shift), does that kind of job and has its skills. Two jobs at the same time on two techs can **swap**. A trade must save 15 minutes or more (driving, lateness and time past a shift, as 🗺️ Plan the day counts them), make no stop later than Late OK and no one's day much longer, and never take a tech's last job; giving a job to someone with more jobs counts against it. Each trade shows the driving before and after, who's free, and who gets home sooner. **➡️ Send to Move Jobs** (or ➡️ Just this one) hands them over as a plan: Review, then Assign. Only Scheduled jobs with one tech and one visit that day are traded.
- **The Toolbox reads the board lighter and quicker.**
  - The board's list of techs is kept 2 minutes, so a fresh read of the board only reads the day's schedule again. ServiceTitan answered that list first, before the schedule could be asked for, so each fresh read waited for two answers in a row; now one. 🔀 Move Jobs' review still reads the list fresh.
  - Today's history (Dispatched, Working, Done…) is only asked for on today's board or an earlier one: a later day's is always empty.
  - A job's summary and the skills it needs come in one answer from ServiceTitan; 🧭 Tech Router now reads it once for both (it was read twice for the same job).
  - 📞 Fill a spot uses the board's own Unassigned list for the board's day instead of reading it again, and the pages of a long Unassigned list are read at the same time.
  - On the test board, a Tech Router session (open, Fill a spot twice, Optimize, Plan the day) went from 6 reads of the tech list and 5 of today's history to 2 and 0.
- **🗺️ Plan the day, more reliable.**
  - **Fixed:** with ＋ Fit in holds ticked, if the Hold list couldn't be read the whole plan stopped with *Cannot access 'holdNotes' before initialization*. It's planned as usual now, saying the Hold list couldn't be read (on its own line, not under *Some zip codes couldn't be looked up*).
  - **Skills:** a planned job that needs a skill its tech doesn't have (the check 📞 Fill a spot and 🔀 Move Jobs make) is planned again among the techs who have it, or left not planned, saying which skill.
- 🔀 Move Jobs: a plan from 🧭 Tech Router shows each job's new tech beside it (jobs on the board too).
- Tech Router's five tabs are each as wide as their name, so all of them show in full.
- Tests: new `tests/test_place_job.py`, `tests/test_trades.py` and `tests/test_board_reads.py`. The fake board can have other days' schedules (`other`), and `board_router.html` has the six days after its own (a weekend in the middle).

## 2.1.9

- **Quicker 💬 Tech Messages on the new board.** Sending took noticeably longer per tech than on the old board. The new board only draws the rows on screen, and every scroll draws its names again without their menus for about 1.5 seconds (Oct 29 2026). Tech Messages centered each tech's row before opening their menu, which nearly always scrolled, so most techs cost that 1.5 seconds, on top of the 1.2-second pause after each send and a fixed 0.4 seconds for the message panel. On the test board, 8 techs in a row went from 21.5 to 9.9 seconds, and 5 techs already showing from 12 to 5.5 seconds.
  - **A tech whose name is already showing isn't scrolled to.** One that isn't is brought in near the top of the board's list, not the middle, so the techs after them are showing too and usually need no scroll (8 techs in a row: one scroll instead of five).
  - **The next tech is got ready during the pause after a send:** their row is brought into view and their menu waited for meanwhile. The message panel still isn't switched to them until 1.2 seconds after the last send, as before.
  - **The message panel:** instead of a fixed 0.4 seconds after it opens, the Toolbox waits until it has stopped sliding in (at once when it's already open from the tech before). That also fixes the Toolbox ending up over the panel for the first tech: it used to move out of the way while the panel was still sliding in, to a spot the panel then slid under.
  - **Checks run more often** (every 0.05–0.1 seconds instead of every 0.25) for the tech menu, the panel showing the right person, the box clearing after Send, and the message showing in the chat.
  - The checks themselves are the same on every send: 🛡️ settings read again, the right person in the panel, nothing covering the box, an empty box, the send confirmed. **Stop** during the pause after a send stops before the next tech's panel is opened.
- Tests: new `tests/test_message_speed.py` (run on its own, as it times things). The fake board counts its scrolls and its message panel can slide in.

## 2.1.8

- **Fixed: 📅 Move a tech's day still stopped after one job.** On Nov 1 2026, a job on Nov 2 with its window dated Nov 2 moved to Nov 30 and ServiceTitan kept the window dated Nov 2. ServiceTitan keeps a window's date for any time change (a drag on the board too; many jobs' windows are dated the day they were first booked), so it's not a reason to stop. Every job moves now, and the run ends with how many windows still show the old date. The window times are the same.

## 2.1.7

- **Fixed: 📅 Move a tech's day stopped after the first job.** On Nov 1 2026, moving 70 jobs from Mon, Nov 2 to Mon, Nov 30 stopped after one, saying ServiceTitan *kept its arrival window on Thu, Oct 22*. That window was already dated Oct 22 before the move (the day the job was first booked; a drag on the board leaves it the same way), so the move hadn't changed it. Now the run only stops for a window that was on the job's own day and got left behind, and that kind of job goes first. Windows already dated another day are left as they are.
- Tests: `tests/test_move_day.py` checks jobs whose windows are already dated another day all move, with no stop.

## 2.1.6

- **🔀 Move Jobs: new 📅 Move a tech's day to another day.** Pick the tech (**From**), the **Day** to move to (it starts as the day after the board's), and, if the jobs should go to someone else, the tech in **To** (**Same tech** unless picked). Every open job of theirs on the day the board shows goes to that day, at the same time and the same length.
  - **To another tech:** the job's time moves first, then the new tech goes on it and the old one comes off (added first, as always, so a job is never left in Unassigned). Anyone else on a job stays on it, and it moves for them too (a warning to tick).
  - **Review** checks everyone who'll be on each job on the new day for being **already booked** then (other jobs, time off, meetings, every branch and team); the day's jobs don't count as booked for each other. Also skills (for a new tech), managed techs, jobs that aren't Scheduled, and a new time outside the job's arrival window (by time of day). Done and Canceled appointments are left alone.
  - **The arrival window:** moving a job to another day uses the same request the board sends when a job is dragged to another time, and it's not yet checked live that ServiceTitan moves the arrival window with it. So one job (one with a window) goes first, and the rest only go once ServiceTitan shows its window on the new day too. If the window stayed on the old day, the run stops there and says so (↩ Put back undoes that job).
  - The board's own day and a day that has passed are refused. A job changed since the review is left alone, a time that doesn't take leaves the job as it was (its techs too), and a lost answer is checked by reading the job.
  - **↩ Put back** sets the times back, and the techs too.
- Tests: new `tests/test_move_day.py`; the Move Jobs fake board now takes new times (and moves arrival windows with them, or not).

## 2.1.5

- **🧭 Tech Router → ✨ Optimize, recalibrated.** It could suggest a much longer day to keep arrival windows: on Nov 1 2026 it suggested an 11-hour route, and moving one job by hand made it 5. A stop late past Late OK counted 4 minutes of driving for every minute late, so keeping one window was worth hours on the road. At AirSouth windows are suggestions, so:
  - **A late stop counts for at most about 1½ hours of driving** (90 minutes), and past that an eighth as much, so it still matters how late (a late stop isn't left for last). The same goes for a customer's time request it can't keep. Late stops are still marked ⚠️ on the route.
  - **The sales rule counts:** a salesperson's driving past 5 hr 30 min counts double, as in 📞 Fill a spot and 🗺️ Plan the day.
  - **Days with more than 8 jobs** are checked from four starting orders (the board's, the windows', nearest stop next, and nearest stop next within each window), and besides moving one job it also tries swapping two and turning a stretch of the route around. The best wins.
  - Example: an 8-12 and a 12-5 in Columbia and in Laurel. Keeping every window crossed the map twice (5 hr 8 min of driving suggested); now it does Columbia, then Laurel (3 hr 39 min), with the Laurel 8-12 marked late.
  - 🗺️ Plan the day and 📞 Fill a spot weigh lateness as before.

## 2.1.4

- **✨ Optimize → ➡️ Set this order in Move Jobs: jobs touch.** 2.1.3 kept each of the day's slots, so a gap on the board stayed a gap. Now the jobs stack back to back like a hand-built board: the first starts at the day's first job time, and each next one starts the moment the one before it ends (a 12 / 1 / 2:30 day becomes 12 / 1 / 2).
  - A gap is left only when a job can't start yet: its arrival window hasn't started (a 12-5 job after a morning that ends at 10 goes to 12), a job with no window would be more than 30 minutes before its booked time, the customer asked for later, or (today) the time has passed. Then it starts on the next half hour.
  - Each job keeps its length. Jobs underway, and jobs whose time doesn't change, aren't sent.

## 2.1.3

- **🧭 Tech Router → ✨ Optimize → ➡️ Set this order in Move Jobs is neater.** It used to give each job the minute the route gets there (to the nearest 5 minutes), so a day came out spread out, with times like 1:05 PM and 2:40 PM. Now the day keeps its own time slots (the start times its jobs have on the board) and the jobs fill them in the better order: a 12 / 1 / 2:30 day stays 12 / 1 / 2:30, with only which job is in which slot changing.
  - A job starts later than its slot only when it has to: the job before it hasn't ended yet, its arrival window hasn't started (a 12-5 job in an 8 AM slot goes to 12), a job with no window would be more than 30 minutes before its booked time, the customer asked for later, or (today) the slot has passed. Then it goes to the next half hour.
  - Each job keeps its length, and jobs sit back to back the way the board has them. Jobs underway, and jobs whose time doesn't change, aren't sent.

## 2.1.2

- **Fixed: 🧭 Tech Router counted phone calls as stops.** A *PHONE CALL ONLY* job on a tech's day was routed like a visit, driving to the customer's address, so ✨ Optimize's score, its suggested order and drive times were off. Phone calls aren't part of a route now, in ✨ Optimize, 📊 Score every tech and 🗺️ Plan the day: they aren't scored, moved, sent to 🔀 Move Jobs or put in 🗺️ Google Maps, and keep their time. ✨ Optimize says how many it left out (*📞 1 phone call isn't part of the route*). A phone call also isn't used as where a tech's day starts from.

## 2.1.1

- **🧭 Tech Router: new ✨ Optimize tab.** Is a tech's route in the best order it can be, with the jobs already on it? Pick the tech (the list, 🖱️ and their name on the board, or a row in 📊 Score every tech) and it checks right away. The tabs have short names now so four fit: 📞 Fill, 🗺️ Plan, ✨ Optimize, 🔎 Closest (the full names are in their tips).
  - **A route score from 0 to 100%.** 100% means no other order of the same jobs is better. Below that, the further from 100%, the more a better order would save: 100 × (1 − saved ÷ (what the board's order costs + 30)), all in minutes.
  - **"Better" is the same as in 🗺️ Plan the day:** arrival windows from the job's tag (8-12s, then 12-5s, then 5-9s), with late OK up to the Late OK time set in 🗺️ Plan. After that comes least driving, then home on time. Between orders otherwise as good, the one that gets them home sooner wins, then the one that moves the fewest jobs (two jobs at the same place aren't swapped for nothing).
  - **What it checks:** the jobs on their board for the day the board shows, from home to home. Today it starts from now and the job they're working or last finished, without the jobs they've finished. Jobs they're working or driving to stay first, and appointments on hold aren't counted. A job with no arrival window stays near its booked time: no more than 30 minutes before it, and late after 2 hours.
  - **How it finds the best order:** up to 8 jobs, every order is tried. With more than 8, it moves one job at a time to its best place until nothing gets better. Drive times between every two stops come from Mapbox (the Toolbox's key, or your own in ⚙️ Drive times), kept for 15 minutes.
  - **What it shows:** the score, then what the better order changes, late stops first (*1 fewer late stop, saves 58 min of driving, gets them home at 3:07 PM instead of 4:05 PM*, and what it costs, if anything). Then *What changes*: each job that moves, ⬆️ or ⬇️, from its place to its new one (👥 when the job has another tech too). Last is the route, ✨ Suggested or As it is now: arrival times, windows, drives, late stops and when they're home, with the moved jobs in purple. 📋 Copy suggested order copies it.
  - **📊 Score every tech:** every field tech with two or more jobs, lowest score first, with Mapbox drive times, the same way as checking one tech, so the scores match. To keep it to a few requests, the routes' places are packed together, up to 25 places per Mapbox request (about one request for every 3 or 4 techs). Click a tech for the details; their drive times are already had, so Mapbox isn't asked again. If Mapbox can't be reached, those scores use straight-line miles and are marked ~.
  - **🗺️ Google Maps:** opens the route shown (✨ Suggested or As it is now) as driving directions: from where their day starts (home, or today the job they're working or last finished), through each job's address in order, and back home. **📋 Maps link** copies it, to send to the tech. Only the addresses go in the link (no names). Google takes 9 stops at a time in a link (3 in a phone's web browser), so a longer route comes as Part 1, Part 2…, each starting where the one before ends.
  - **➡️ Set this order in Move Jobs** opens 🔀 Move Jobs with each job's new time. Each job starts at its suggested arrival, but not before its arrival window starts, nor before the job before it ends plus the drive between them. Times go to the nearest 5 minutes, and each job keeps its length. Only the jobs whose time changes are sent; jobs underway aren't. Nothing changes until you Review and press **Set times**.
- **🧭 Tech Router → 🗺️ Plan the day: ＋ Fit in holds too.** Off unless ticked (remembered). After the Unassigned jobs are planned, jobs from the Hold list (your board's branches) are fitted into the room left in each route: up to 2 per tech, within 15 miles of their route and no more than 30 minutes of extra driving, without making any stop late or their day longer, and only kinds of jobs they do. Best fit first across every route; Urgent and High holds and ones waiting longest a little sooner. A hold's window is its arrival-window tag, if it has one.
- **🔀 Move Jobs: new times (a better order from ✨ Optimize).** A new kind of run, opened from ✨ Optimize. Each picked job shows its new time beside it (*→ 1:05 PM*).
  - It sends the same request the new board sends when you drag a job to another time on the same tech: a new start and end, with the techs and the arrival window left as they are. It was checked live on Oct 31 2026, on a quote job 3 days out, and put back exactly. Moving a time doesn't text the customer.
  - **Review** reads each job fresh. A job left alone: it's no longer on that tech, it's Done or Canceled, or it's already at that time. A warning to tick: it isn't Scheduled; other techs are on it (it moves for them too); the new time is outside its arrival window; or the tech is already booked then. The order's own jobs don't count as booked for each other.
  - **Set times** reads each job again right before (left alone if its time or techs changed since the review), sends the new time, and reads it back until ServiceTitan has it. The usual one more try applies for a problem.
  - **↩ Put back** sets the times back, unless a job's time changed since.
- **Customers' time requests, from the job summary and notes** (all of 🧭 Tech Router). A time the customer asked for in a job's summary (or the appointment's special instructions) is kept to, like its window. On Oct 29 2026, 78 of 1,342 Unassigned and Hold jobs had one. What counts:
  - after a time: *after 2pm*, *anytime after 1:30*, *not home until 3*, *works until 3*, *gets off at 4*, *after lunch*;
  - before a time: *before 11*, *no later than 3*, *leaves at 11am*, *must be done by noon*;
  - a range: *between 1 and 3*, *1-3pm*, *wants us at 2pm*, *morning only*, *afternoon only*;
  - first or last: *first call*, *1st appointment*, *last stop*.

  Where it's read:
  - the job's summary and the appointment's special instructions;
  - the job's own notes;
  - the customer's and the location's notes, from the last 30 days, or pinned.

  The newest note with a request wins, then the summary; the chip's tip says which one it came from (*A customer note from Oct 30 says: "…"*). Notes are read 6 at a time and kept 10 minutes. 📞 Fill a spot reads the notes of the jobs it lists, and 🗺️ Plan the day those of the Unassigned jobs, the holds near a route and the jobs on the routes that change.

  An hour with no am/pm is a working hour (7–11 morning, 12 noon, 1–6 afternoon). Not counted: numbers that aren't times (*15 years*, *3 ton*), calling (*call before 10am*), and a sentence with a date or weekday that isn't the day (*requested Aug 15th at 8am*). The request shows as a 🕑 chip whose tip quotes the summary; it's a red **⚠️ asked:** when the route doesn't keep it.
  - **✨ Optimize** and **📊 Score every tech** read the summaries of the tech's jobs (4 at a time, kept 10 minutes). The tech waits rather than arrive before *after*; arriving after *before*, or a *first*/*last* stop elsewhere, counts heavily, and the better order keeps it (*A better order keeps a customer's time request*). When the request is outside the window, the request counts.
  - **🗺️ Plan the day:** an Unassigned or Hold job's request is kept to while planning. The board's jobs keep their order; for the routes that change, their summaries are read, each new job is put in its best place again with them counted (a job asked to be the first call stays first), and a request the board's own order breaks is marked.
  - **📞 Fill a spot:** a job whose request the open time can't give (*after 3pm* for a 10–1 opening) is marked ⚠️ and ranks an hour lower. **📍 Next job** shows it.
- **Arrival windows: the appointment's first.** On Oct 29 2026, about a third of the board's jobs had a window tag that didn't match the appointment's arrival window, nearly always because the job had been moved (an *8-12* tag on a job now in the 12–5 window); on the Unassigned list they nearly always match. The appointment's window moves with the job and is what ServiceTitan tells the customer, so it's the window now, with the tag beside it when it differs (*12-5 · tag 8-12*). With no window on the appointment (or one that can't be a window), the tag's.
- **Jobs measured to their street address.** Jobs on the board (and Unassigned or Hold jobs without a map point) are looked up by street address with Mapbox's geocoding, 100 at a time in one request, instead of the middle of their zip code (which can be miles off in the country). Only the address is sent (street, town, state, zip), and the answers are kept only while the page is open. An answer Mapbox isn't sure of, or one more than 25 miles from the zip code's middle, isn't used; the zip code's middle is. Points go to Mapbox to about 10 meters now (they were rounded to about half a mile).
- **🗺️ Plan the day: 🗺️ Google Maps** on each route when it's open (▾), the same as in ✨ Optimize, with the new jobs and holds in their places.
- The board's jobs now carry their street address and state (for Google Maps), and the Unassigned and Hold lists theirs (*Street*, *State*); techs' homes their address from their tech profile.
- Holds show on the routes as ⏸️ stops (an orange chip on the tech's card, and in the route with the customer's phone number, *call to book it*), and the summary says how many holds there are to call. They aren't sent to Move Jobs: a hold needs a call and a new time first. 📋 Copy routes lists them with their numbers.
- Tests: `tests/test_tech_router.py` checks holds are left out unless ticked, a hold fitted into a route with room (with its number), a hold too far from everyone left out, and holds never sent to Move Jobs. It also checks ✨ Optimize:
  - a zig-zag day scores under 100% with the better order and what moves;
  - a day already in the best order scores 100%;
  - a late 8-12 put first, and a job with no window kept near its booked time;
  - nothing to put in order (no jobs, one job, today's jobs done or underway);
  - 📊 Score every tech, lowest first;
  - picking the tech on the board;
  - a 10-job day (one job at a time);
  - 🗺️ Google Maps (addresses in the order shown, as it is now, in parts past 9 stops, and on Plan the day's routes);
  - Score every tech from one Mapbox request with the same score as checking one tech, and marked ~ when Mapbox is down;
  - customers' time requests (*not home until 11am* waited for, *last stop* and *first call* kept, a request for another day not counted, in Plan the day and Fill a spot too);
  - the appointment's window over a tag that differs, shown with the tag;
  - jobs looked up by street address in one request with no names, measured to it, and no address or summary read twice;
  - notes: a pinned job note from months ago counts, a customer's 2-month-old note doesn't, and an Unassigned job's customer note from yesterday counts in Plan the day;
  - ➡️ Set this order in Move Jobs: each job's new time beside it, the review, Set times (same length, no overlap, time to drive, the same request as the board's drag), then ↩ Put back to exactly as it was;
  - nothing changed.

- Tests: `tests/test_move_safety.py` waited for words that can still be on screen from the run before ("signed you out"), so now and then it checked a review before the review was done. It now waits for the review itself (its Stop checking button gone).

## 2.1

- **New: 🧭 Tech Router (Beta).** Its name says Beta, and each time it's opened a one-line warning says it isn't finished, so suggestions should be checked before calling a customer or moving a job. It only reads: nothing changes unless a job is taken to 🔀 Move Jobs and the button pressed there. Three tabs: 📞 Fill a spot, 🗺️ Plan the day and 🔎 Closest. Departments show without the manager's name (*Project Coordinator*, not *Project Coordinator - Dustin J*).
- **📞 Fill a spot**, for a tech whose day is already planned and needs one more job. Pick the tech (the list, or 🖱️ and their name on the board) and press Find. It finds their open time on the day the board shows: their shift on the board (8 AM–5 PM when there isn't one), less their jobs, meetings and time off, 30 minutes or more, and from now on if the board shows today. Then it looks through the **Unassigned list for that day and the next 14 days** and the **Hold list** (your board's branches) and lists the best few jobs for each open time, with the customer's phone number, to call and offer the earlier time:
  - **The right kind of job**, learned from the **last 4 weeks of schedules** of every team in your board's branches: the job types the tech did (2 or more) or their department did (3 or more). A project coordinator gets quotes, not electrical or plumbing ones. A job type too rare to go by is matched by the start of its name (*Quote - Lead Turn Over - …*); one with nothing to go by is shown with ⚠️ and ranks lower. The counts are kept in the browser for the day, so only the first search reads the 4 weeks (about 2 seconds).
  - **It fits:** the job's length plus the driving to it and on to their next job fits the open time. A job more than 90 minutes out of the way is left out.
  - **Least extra driving** first: from their job before (or home, first thing) to it and on to their next job (or home, at the end of the day), compared with going straight there. Then Urgent and High priority, a job that's already on that day's Unassigned list (best of all one whose time already fits), and jobs waiting longest.
  - **Skills:** each job it suggests is checked for skills the tech doesn't have (as Move Jobs does); one that needs one is marked ⚠️ and ranks lower.
  - **Sales rule** (Sales/ Service and Project Coordinators): a job that would take a day of driving past 5 hr 30 min is marked ⚠️ and ranks lower.
  - Each open time is a tab (🌅 First, 🕛 Mid-day, 🌇 End, with how many jobs fit); the first with any is showing. Each suggestion is a short card: the customer and the extra driving, the job, then chips for where it is now (🗓️ Unassigned that day, 📅 a later day: call to move it up, ⏸️ on hold: call to book it), ✓ its time fits, why it suits them, ⭐ priority, ⚠️ a missing skill or the sales goal, and how long it's been waiting, then the phone number with 📋, 🔎 Open job, and ➡️ Assign for a job already on that day's list. Left out: how many jobs other departments do (and which), and which were too long or too far. 📋 Copy list copies it all.
  - Appointments on hold on a tech's board aren't part of their day.
- **🗺️ Plan the day**: a tech and a route for every job on the Unassigned list for the day the board shows, from the board as it stands (each tech's jobs, shift, meetings and time off; today, from now and the job they're working or last finished). Holds aren't planned, and appointments on hold aren't part of anyone's route.
  - **Arrival windows** from the job's tag (8-12 MORNING, 12-5 AFTERNOON, 5-9 EVENING), else its appointment's window: each route goes 8-12s, then 12-5s, then 5-9s. Late is OK up to the time you pick (1 hour to start; 30 minutes to 2 hours) and counts only a little; later counts a lot, and a job is never put where it would be more than 2 hours past that. 5-9s count lightly. Urgent jobs get no grace and High half, so they go early.
  - Jobs already on a tech's board keep their order; Unassigned jobs go in between where they cost least: the least extra driving, each job a tech already has counting 15 minutes (spreads the work), time past the end of their shift (no more than 1½ hours past it, except for a 5-9), and the sales rule for Sales/ Service and Project Coordinators.
  - The right department, from the last 4 weeks of schedules, field techs only. **Plan for** picks who gets jobs: All departments, Sales & Project Coordinators, or one department (remembered); the other departments' jobs are left on the Unassigned list. Phone-call-only jobs aren't planned.
  - At a glance: how many jobs it planned, then one card per tech who gets jobs: +new jobs, their driving, when they're home, and the new jobs as chips (arrival time, customer, window; mornings yellow, afternoons orange, evenings purple, ⚠️ red when late). A card opens to the whole route (▾ Show every stop opens them all): when they leave, each stop with its arrival time, window and drive (new ones in purple, ⭐ Urgent and High, late stops marked), and when they're home. **Not planned** lists the rest, with why. **➡️ Send to Move Jobs** hands over the plan (each job to its own tech): Review, then **Assign** there. 📋 Copy routes copies them all.
- **🔎 Closest techs** is back from 1.8 on the new board: a zip code or a job number (or 🖱️ and a job on the board), the techs closest by drive time from where they are now (today) or from home, by department, field techs only. For a job with a tech, **📍 Next job** lists the Unassigned jobs nearby that tech could take after it.
- Where things are: Unassigned and Hold jobs by their map point in ServiceTitan, jobs on the timeline by the middle of their zip code (the US Census's point, saved in the browser), techs' homes from their tech profile. Every point is rounded to about half a mile before it's sent to Mapbox for drive times, and nothing else about a job is sent anywhere. If drive times can't be had, straight-line miles are used and marked ~.
- 🔀 Move Jobs can take a job and a tech handed over by Tech Router (Move to a tech, filled in), or a whole plan (each job to its own tech, then **Assign**). Nothing changes until Review and the button.
- Tests: new `tests/test_tech_router.py` and `tests/board_router.html`; the fake board now has shifts, meetings, job types, zip codes and the past 4 weeks.

## 2.0.2

- **Fixed: 💬 Tech Messages skipped every tech** with *their name on the board has no menu* (Oct 29 2026; nothing was sent). When the board scrolls a tech's row into view it first draws a plain name with no menu, and the real one (with its menu button and the `data-hover-popover-trigger` mark the Toolbox looked for) about 1.5 seconds later. The Toolbox looked a quarter second after scrolling, so it saw the plain name. It now waits for the menu button (up to 6 seconds), then opens the menu the way you would: a right-click, then a left click, whichever worked last first.
- If the menu never opens, the run stops at the first tech with the yellow bar instead of skipping everyone one by one. If it opened for others, a tech without one is skipped, with why.
- **Fixed: *something is covering the message box*.** After Send Message the message panel slides in for about half a second, and the Toolbox checked at about half a second (sometimes too soon on a busy computer). It now gives the box up to 2.5 seconds to show, and if something really does cover it, the log says what.
- The tech menu stays open after Send Message, and an Escape on the page doesn't close it: the Toolbox now closes it with an Escape on the menu itself, after each tech and before opening the next one. Send Message is looked for in that tech's own menu first.
- The Toolbox slides out of the message panel's way again (the panel's outer element has no size of its own on the new board, so it never moved).
- Send Message in the menu is found by its words if its label ever changes.
- Tests: new `tests/test_tech_menu.py`; the fake board's tech menu opens like today's real one.

## 2.0.1

- **No sideways scrolling.** Lists and boxes always fit the Toolbox's width. A long tag name in ＋ Jobs with a tag… used to make Move Jobs and Job Notifications scroll sideways.
- **Wider or narrower:** drag the Toolbox's left edge or its bottom-right corner (300 to 900 px, never off the screen). The width is remembered in the browser; double-click either one for the usual width. A smaller browser window keeps the Toolbox inside it.
- **Animations**, short and quiet (0.15–0.2 seconds), and only in the Toolbox, never on the board: it fades in when opened and out when closed, a tool slides in from the right and the menu from the left, **–** folds it down (and back up) smoothly, menu tiles lift a little on hover, buttons dip when pressed, the green, yellow and red bars drop in, and ＋ Whole board, ＋ Everyone on the board, Load holds and ＋ All Unassigned show a spinner while they load. Nothing waits on an animation: closing, folding and switching tools take effect at once. Computers set to reduce motion get none of it.
- Tests: new `tests/test_panel_size.py` and `tests/test_animations.py`.

## 2.0

ServiceTitan replaced the Dispatch board on Oct 27 2026, and every tool stopped working. 2.0 is rebuilt for the new board.

- **The new Dispatch board, Day view.** The Toolbox reads the new board directly: the day it shows, your branch filter, the techs and teams in the board's order, the day's jobs (with tags), today's dispatch history, and each tech's status. On the Week view the Toolbox asks you to switch to Day; on any other page it says to open the board.
- **Picking on the new board:** job cards on the timeline, tech names, and rows in the **Jobs Tray** under the board (Unassigned, Hold and the other tabs). While 🖱️ Pick on board is on, a click picks the job and the board's own job panel doesn't open. Picked jobs and techs are outlined on the board as before. **+ All in the list** is now **+ Tray page** (the tab and page that are open).
- **Job lists show more:** each picked job shows its tags as colored chips and how its day is going (🗓️ the appointment time, 🚚 Dispatched 10:20 AM, 🔧 Working, ✅ Done), from the board's data. **＋ Jobs with a tag…** adds every job with one tag (the timeline plus the Unassigned list).
- **The whole day in one request.** ＋ Whole board (🔕 Job Notifications), ＋ Everyone on the board and ＋ A department… (📱 Customer Texts) read the day the way the board does, so they're quicker and never miss a job scrolled out of view. Canceled appointments on the timeline are counted and left out, and their jobs aren't added from the Unassigned list either.
- **💬 Tech Messages:** opens each tech's Send Message panel from the new board's tech menu, and checks the panel shows the right person before typing. New quick picks **＋ 🔧 Working (n)** and **＋ 🚚 Dispatched (n)** add every tech ServiceTitan shows with that status; each picked tech shows it too. Idle isn't used (it can mean too many things).
- **📱 Customer Texts:** ＋ A department… takes the teams from the board's data, so a board filter can't hide them; techs without a team are under *Other (no team)*. `{when}` uses the new board's day.
- **🔀 Move Jobs:** the review reads the board fresh, and after a run the Toolbox presses the board's own Refresh (no page reload). Appointment and tech ids always go to ServiceTitan as numbers. If the tech list can't be read, the board's techs are used, and a priced job is left alone rather than guessing whether its tech is managed.
- **🩺 Check** looks at the new board: the day, the branch filter, the job cards and tech names, the Refresh button, and a test read of the day. *Everything is where it should be* now shows in green.
- **Signed-in check:** ServiceTitan's permission settings started answering 400 on Oct 27, which made 🔕 Job Notifications say ServiceTitan was slow. The Toolbox now asks for the signed-in user first and only falls back to the old check.
- **New look**, matching the new board: a navy title bar with the version, menu tiles with a line about each tool, the board's day and branch at the top of the menu, and **–** to fold the Toolbox down to its title bar (remembered). Buttons, lists, chips and cards are restyled to match. What's new now has a ✕ and stays until you close it or 40 seconds pass.
- **Install page** redesigned: the bookmark to drag, the three steps, what's new in 2.0 and each tool, with the copy-and-paste steps folded away.
- Tests: new `tests/newboard.js`, a fake new board (inside its own shadow root, answering the board's data requests). Every fake page now uses it, and every suite runs against it.

## 1.7.2

- **📱 Customer Texts: ＋ A department…** next to ＋ Everyone on the board. It lists each team on the board (Level 1 Service, Installers… in the board's order) with how many jobs it has on the day the board shows, plus the **Unassigned list**. Picking one adds that team's jobs (canceled appointments left out); pick another to add it too, and take anyone off with ✕. A job with two techs on different teams is in both. Jobs only in the board's data (scrolled out of view) are found too.
  - The team is the team header above each tech's row. Each tech's team is remembered once seen (the same list 💬 Tech Messages keeps), so a board filter that hides the headers doesn't lose them. Techs whose team can't be told are under *Other (team not showing)*.
  - 📥 Check replies already looks only at the jobs in the list, so texting one department and checking replies stays on that department.
- Shared: the board's whole-day loader now gives each job its teams (🔕 Job Notifications' ＋ Whole board is unchanged).
- Tests: new `tests/test_departments.py`; `tests/board_texts.html?teams` lays the board out with team headers like the real one.

## 1.7.1

- **📥 Check replies: earlier confirm texts about the same appointment count.**
  - **A C stays a yes.** Someone who answered C to Saturday's text for Monday and then got another reminder Sunday is confirmed if all they said after their C was another yes, *I already confirmed*, *Already did*, *Done*, or just *Thanks*. A question, a change of plans or anything else after it still goes to Needs a look, with what they said. *Thanks* with no yes before it is still Needs a look.
  - **Texts that name only the weekday** (a coworker's *…your appointment Monday…*, sent Thursday or Saturday) count for the next one, however early they went out. Before, only texts with a date counted from before the last weekday before the board's day.
  - **A text naming another day doesn't count**, even if it was sent recently: Friday's *…your appointment Saturday…* is no longer read as a confirm for Monday. Texts naming no day (or more than one weekday) work as before.
- Tests: new `tests/test_older_texts.py` (the board on the next Monday, so it works any day of the week).

## 1.7

- **🔕 Job Notifications, reworked to be quicker to use.** The two modes (*A tech's jobs* / *Jobs I pick*) are gone: there's one list, and every way of adding jobs fills it.
  - **Click a tech's name on the board** (with 🖱️ Pick on board on) to add their whole day; click it again to take it off. Clicking jobs, the Unassigned / Hold list, **+ All in the list** and typed job numbers work as before.
  - **＋ Whole board**: every job on the day the board shows, the timeline plus the whole Unassigned list (all pages, your board's branches), the same set 📱 Customer Texts' ＋ Everyone on the board uses (now shared code). Holds, canceled appointments and other days are left out. The message says how many came from each.
  - **＋ A tech's jobs…** list: picking a tech adds their day to the list. Counts and jobs come from the board's own data plus the bubbles showing, so a job scrolled out of view isn't missed. The list updates itself when you point at it.
  - **Each job's setting is read as soon as it's added** (a few at a time, from ServiceTitan's job data, no pages opened): 🔔 or 🔕 next to it in the list, and a **gray dashed** outline on the board for jobs that are off (orange for on). A line adds it up: *🔔 11 on · 🔕 3 off*. A job taken off the list forgets its reading, and a reading older than 10 minutes is read again. Jobs that can't be read show ❔.
  - **The buttons count what they'd change:** *🔕 Turn off (11)*, *🔔 Turn on (3)*, and stay grayed out when there's nothing to change. The confirm says how many are already that way (left alone), how many haven't been read yet, and about how long it will take.
  - **Turning off / on works exactly as before:** every job is read fresh at the start, only the ones that need it are opened one at a time, the switch is flipped and checked against ServiceTitan's data, and problem jobs get one more try at the end.
  - **Results are customer cards** (the shared cards from 📥 Check replies, without the phone line): ⚠️ Problems first, each with **🔗 Open job** (opens it in a new tab), then *Turned off*, then *Already off*. Long sections start folded. **↻ Try the problem jobs again** reruns the list (finished jobs are only read). The step-by-step log is under **📜 Details**; **Copy results** copies the cards and the log.
  - **Jobs stay on the list after a run**, showing their new setting, so the board shows at a glance what's off. **Clear** starts over.
  - **↻ Check** replaces *Check jobs (changes nothing)*: reads every job again and lists them as cards (opening a job only if its data can't be read).
  - **No permission to open job records:** the tool says so as soon as the jobs are read, and the turn buttons stay off.
  - The tool scrolls when a long list and the results are taller than the window.
- **Shared pieces:** the job picker can take tech-name clicks, show a mark next to each job and add its own board highlighting; the customer cards can leave out the phone line; ＋ Everyone on the board's loading moved to shared code (📱 Customer Texts behaves the same).
- Tests: `tests/test_job_notifications.py` rewritten for the new tool, with a whole-board section; `tests/board.html?full` adds the board's own data (the day, assignments with their techs, a job not drawn, canceled and next-day appointments, and the Unassigned list).

## 1.6.5

- **📱 Customer Texts: `{when}` fill-in.** It becomes **today**, **tomorrow**, or the date (**on Friday, October 30**) by comparing the appointment's day on the board with today's date when the text goes out. Today and tomorrow stay plain words; anything later is the date. Jobs on the board's day (the timeline, or **＋ Everyone on the board**, which also adds that day's Unassigned list) use the board's day; a job picked from another tab of the job list or typed in gets its next appointment read from ServiceTitan (the same list the job panel shows). Holds are skipped with the reason, and so is a day that has already passed.
- **✅ Confirm Appt uses it:** *…remind you of your appointment you have with us {when}…*, so one message works the day before, the morning of, or a week ahead. Anyone with the 1.6.4 message saved unchanged gets it updated once; a message you changed is left alone.
- **📥 Check replies reads dates.** A confirm text that names a date (*on Friday, October 30*, *Oct 30th*, *10/30*, or ServiceTitan's reminder with its date) counts for that day only, however long before it was sent, so a reminder sent a week ahead counts and one for a different appointment doesn't. A text without a date counts when it was sent since the last weekday before the day, as before, except that one saying *today* only counts if it was sent on the day itself, and one saying *tomorrow* doesn't if it was (each is about another appointment). **Not texted** now says which day: *no confirm text for Fri, Oct 23*.
- **📥 Check replies cards say why there's no ✅ Add to confirm:** a customer whose appointment is already confirmed in ServiceTitan (a C to ServiceTitan's own reminder, or a coworker confirmed it) now shows *☑️ Already confirmed in ServiceTitan* instead of just having no button. Every card on the Will confirm list has **↩ Take off** (before, only the ones you added); taking off someone who answered yes puts them under Needs a look, saying so.
- Tests: new `tests/test_when.py`. The Check replies tests' texts no longer depend on the time of day they run.

## 1.6.4

- **📱 Customer Texts: ✅ Confirm Appt folder** (new default; added once for anyone who already saved their folders). Its message: *Hey, this is {dispatcher} with AirSouth… remind you of your appointment you have with us tomorrow… Reply 'C' to confirm. Thank you!* Same-message-today repeat rule. Send it with the board on tomorrow and **＋ Everyone on the board**.
- **📥 Check replies and confirm** (in Confirm Appt, or any folder with **✅ Customers confirm by replying C** ticked in 📁 Edit folders). It never sends anything. For each customer on the board's day (or only the jobs you picked) it finds the confirm texts sent since the last weekday before that day (a Monday's reaches back to Friday; an older text was for an earlier appointment), and every reply after the first one. A confirm text is any text asking them to reply C to confirm, however it's worded: a Confirm Appt message (only letters and numbers are compared, so "Air South" / "AirSouth" and "&" / "and" don't matter), a coworker's own wording, or ServiceTitan's automatic reminder. (ServiceTitan confirms a C to its own reminder by itself, so those show as already confirmed; anything else said to it is read like any other reply.)
  - **Only C, Yes, OK, Confirmed, 👍 and the like** (with or without "thanks", and iPhone 👍/❤️ reactions): their appointments that day are confirmed when you press Confirm, with the same request as the job panel's ⋮ → Confirm, then read back to make sure it stuck.
  - **Anything else** (a question, "C but…", STOP, a yes followed by something else), a confirm text that failed, a Done or canceled appointment, or a confirm that didn't stick: listed under **⚠️ Needs a look**. Nothing is tagged or changed for them. Each one is a card with their name, job number, full phone number and everything they replied (never cut short), with **📋 Name**, **📋 Phone** and **💬 Open chat** (their conversation in a new tab) buttons.
  - **No reply yet** and **Not texted** are listed too.
  - **✅ Add to confirm** on Needs a look, No reply yet and Not texted cards: when you decide they're a yes ("C call before you come…", or they confirmed by phone), the card moves to **Will confirm** (marked *Added by you*), with **↩ Take off** to put it back. Nothing is confirmed until you press Confirm, and a card you added is still looked at once more first: a message that came in since the check stops it.
  - **The whole report is customer cards**, in sections that fold open or shut (Needs a look and the ones to confirm start open). Each card: name, job numbers, full phone number, what happened, everything they replied, and **📋 Name**, **📋 Phone** and **💬 Open chat** buttons. Color-coded: amber needs a look, green yes / confirmed, blue already confirmed, gray no reply or not texted. **Copy results** copies all of it as text. The cards are a shared piece, ready for other tools later.
  - Right before a customer is confirmed, their conversation is looked at once more; a message that came in since the check sends them to Needs a look instead (you or a coworker reading their reply doesn't). An appointment moved to another day since the check isn't confirmed. Stopping lists every appointment it didn't get to.
  - Unread conversations stay unread. Reading the data shouldn't mark them read, but the first unread one is checked right after, and if ServiceTitan did mark it read, no other unread conversation is read that time (they're listed instead).
  - Replies to other folders' texts (OutReach, Holds…) are never read as a confirmation.
- Tests: new `tests/test_confirm_replies.py`. The fake board now has appointment numbers, the confirmed flag, and the job panel's confirm request.

## 1.6.3

- **Safer with two tabs open (💬 Tech Messages and 📱 Customer Texts).** Each tab used to load your 🛡️ *Who can be messaged* and 🚫 *Never text* lists once, when the Toolbox opened. So with the Toolbox open in two tabs:
  - someone blocked in tab A could still be messaged or texted from tab B, and
  - opening 🛡️ or ⚙️ Settings in tab B and pressing Save **erased** the blocks made in tab A (it saved tab B's old list over them).

  Now both tools read the lists as saved right now: when showing who's picked, when picking on the board, on the check before sending, when opening 🛡️ / ⚙️ Settings, and again right before each person. Someone blocked mid-run (in another tab) is skipped at their turn with *on your 🚫 never-text list* or *blocked by your 🛡️ settings*, and their conversation is never opened. If the saved list can't be read, the tool keeps the list it already had rather than an empty one (for 🛡️ teams, damaged settings block everyone).
- **📱 Customer Texts no longer fills the Back button.** Every conversation a run opened was a new step behind the browser's Back button (a 150-text OutReach run left 150+). Now each page the run opens takes the place of the one before, ending back on the board, so Back works the same after a run as before it.
- **💬 Tech Messages puts the Toolbox back.** During a run it slides the Toolbox to the left so it doesn't cover the message panel; it now goes back where it was when the run ends (unless you dragged it somewhere during the run).
- **Job and tech numbers only.** Clicking a job or tech on the board only ever picks a real number, and only numbers go into the highlight styling. (ServiceTitan's IDs are always numbers, so this is a guard, not a fix you'd notice.)
- **📱 STOP / START at the same moment.** If a customer's STOP and START replies have the same time (or no time), they're read in message-number order instead of whatever order the list came in.
- Tests: new `tests/test_review_fixes.py` and `tests/board_send.html` (a fake Send Message panel, so Tech Messages' sending is tested for the first time). The fake Chat Center data can now set a message's number.

## 1.6.2

- **Faster 🔀 Move Jobs: up to three jobs at once.** Moving a job off one tech and onto another waits on six answers from ServiceTitan (a fresh look, the booked check, the add, a reading to confirm it, the take-off, a reading to confirm that), where a job from Unassigned waits on four. Done one job after another, that's what made tech-to-tech moves slow. Now up to three jobs are worked on at once, so the waiting overlaps. On the test board with ServiceTitan answering in 0.3 s, 6 jobs from one tech to another went from about 15 s to 4 s, and 6 from Unassigned from about 11 s to 3 s (with the quicker ending below).
  - **Each job is still done the same careful way**, in the same order: a fresh look right before, the checks again, the new tech added and confirmed from ServiceTitan's data, and only then the old tech taken off and confirmed. A job is never left with no tech halfway.
  - **Two visits of the same job are never worked on at the same time** (they go one after the other).
  - **If a job has a problem, it goes back to one job at a time** until a job goes through, to go easy on ServiceTitan when it's slow or failing. Problem jobs still get one more try at the end, one at a time.
  - **Stop** starts no new job and lets the jobs already started finish (the button says *Stopping after the jobs in progress...*), so nothing is still changing after the run says it's done. Closing the Toolbox during a run waits for them too.
  - **Swap two jobs' techs** still goes one job after the other (it's both jobs or neither). **Swap whole day** and **↩ Put back** use the three-at-once runs.
  - **Already booked, with several jobs at once:** every job the run will do counts as the run's own from the start (not only the ones already done), so the jobs being stacked or swapped onto a tech never count as "booked" for each other, whatever order they finish in. Anything else at that time (another job, time off, a meeting, a job your board's filters hide) still does. Jobs worked on at the same time share one read of the day's full schedule.
  - **A run ends as soon as the board shows the changes.** It used to always wait 2.5 seconds before checking. Now it checks every 0.2 seconds and finishes the moment every moved job shows its new tech (usually within a second). If the board still hasn't caught up after 2.5 seconds, it refreshes the board as before.
  - **Signed out mid-run:** a change ServiceTitan refused because you were signed out isn't listed for Put back (nothing changed on it). A change that went through before the sign-out still is.
- Tests: new `tests/test_move_speed.py` (three at once and never more, add confirmed before every take-off, two visits one after the other, slowing down after a problem, signed out with several jobs on their way, a whole-day swap and its Put back). The stop test now uses nine jobs, and the "booked mid-run" tests hold back the later job's own check until the earlier jobs have changed, which is what mid-run means when jobs run side by side.

## 1.6.1

- **New in 📱 Customer Texts: ＋ Everyone on the board.** Under **Who → 🖱️ Jobs I pick**, it adds every job on the board for the day it shows:
  - every job on the timeline (with your board's filters), and the whole Unassigned list for that day (all pages, for your board's branches), even jobs not showing at the bottom of the board;
  - one text per customer, as always (a customer on the timeline and in Unassigned counts once);
  - canceled appointments are left out, and so is anything from another day;
  - holds aren't included (the Hold list has its own choice under Who);
  - the picked list shows everyone, so you can take anyone off with ✕ before pressing Start. All the usual checks still run before anything is typed.
- **New folder: 📣 OutReach**, for reminders to customers on the board. Its repeat rule skips anyone who got the same message in the last 30 days, and it starts with a **🔥 Heater reminder** you can edit. The starter text is a plain reminder ending in *Reply STOP to opt out*, with no phone number, offer or "call us" (that's what makes a reminder read as a sales text). If you already saved your own folders, OutReach is added once at the end of your list; delete it and it stays deleted. If you already have a folder called Outreach, you don't get a second one.
- **Faster big runs (about 15% faster per text, measured on the test board with slow ServiceTitan answers):**
  - The full fresh look at the next customer (a new reply, a STOP, blocked in ServiceTitan) now happens while the current text is being typed and sent. At their turn, one quick read of their conversation confirms nothing has changed since and that you're still signed in; if anything changed, the full look is done again. A look more than 15 seconds old (Type only, while you take your time) is done again, and holds always get the full look at their turn. The open conversation is still checked right before typing, every time.
  - It notices a loaded conversation and a sent text sooner (checks every 0.1 to 0.15 seconds instead of every 0.25 to 0.3).
- Added tests (`tests/test_customer_texts.py`, `tests/test_outreach.py`, `tests/board_texts.html`).

## 1.6

- **New: 🔀 Move Jobs.** Move jobs between techs without dragging on the board:
  - **➡️ Move to a tech** (replace everyone, or just one tech on a two-tech job), **➕ Add a tech**, **⬅️ Unassign**, **🔄 Swap two jobs' techs** and **🔁 Swap two techs' whole day**.
  - **＋ All Unassigned** loads the whole Unassigned list for the day the board shows, so every unassigned job can go on one tech at once.
  - **Review (changes nothing)** shows every job and every warning first, with the same checks the job panel makes before assigning: a skill the tech doesn't have, a tech already booked at that time, and a managed tech on every job with a price. Jobs with a warning are only done if you tick that warning's box.
  - The new tech is always added before the old one comes off, so a job is never left in Unassigned halfway. Unassigning a job from another branch (which would drop off your board) needs its own tick.
  - Each job gets a fresh look right before it changes, each change is confirmed from ServiceTitan's data, problem jobs get one more try, and **↩ Put back** undoes the last run.
  - **🔕 Notifications for these jobs…** hands the moved jobs to Job Notifications.
  - **↩ Put back is saved in your browser for a day**, so it still works after the Toolbox is closed, the page is reloaded, or a new copy is loaded, and from any day on the board. A job someone changed since the move is still left alone.
  - **The board refreshes itself** if it hasn't shown a move after a couple of seconds (the board's own refresh: same day and filters, no page reload). Only if that doesn't work does it say to press F5.
- **Move Jobs safety fixes (from a code review, each with a test in `tests/test_move_safety.py`):**
  - **Swap two jobs is both jobs or neither.** One side with an unticked warning, a Done job, or a change since the review means nothing is swapped. Both jobs are read again right before. If the second fails after the first changed, it says *half swapped* and Put back can undo the first.
  - **Lost answers:** if a change goes through but ServiceTitan's answer never arrives, the Toolbox reads the job to see what happened instead of saying "Nothing changed". Put back always returns jobs to where they were before the run touched them, even after a retry, and keeps a job that changed just before a sign-out.
  - **Swaps check bookings:** time off, meetings, recurring events and other jobs now count for both swaps. Only the job each tech is leaving doesn't.
  - **Stacking:** the review says when jobs going on one tech overlap. During the run, the run's own jobs don't count as booked, but a real new booking still stops that job.
  - **Fresh checks:** the tech list (skills, managed techs) is read every review, and a review over 5 minutes old has to be done again.
  - **Status:** ServiceTitan now sends appointment status as a number, so Done appointments weren't being recognized. Fixed, and a job that isn't Scheduled (on the way, working, on hold) now gets a warning you have to tick. The fresh reading decides, never the board's word, so a board that's behind can't hide a Dispatch or a cancellation. All six status numbers were checked on the live account (Scheduled, Dispatched, Working, Hold, Done, Canceled); Done, Canceled and any status the Toolbox doesn't know are always left alone, even with the warning ticked.
  - **Managed tech:** a tech who isn't in the tech list is no longer counted as managed. A priced job with no known managed tech is left alone for you to check.
  - **Jobs your board's filters hide count too:** when three or more overlapping jobs go onto one tech (or a whole-day swap involves a tech with overlapping jobs), ServiceTitan's own check can't leave out all of the run's jobs, so the Toolbox reads the day's full schedule for every branch and team (the same data the board loads, without its filters) and looks for any other job at that time. Stacking still works. If that schedule can't be read, the job is left alone and the results say why.
  - **Answers in a shape the Toolbox doesn't know** (a renamed booked check, a missing job total or status) stop that job and show the yellow warning bar, instead of being read as "free" or "$0".
  - **Stop checking** stops a slow review.
  - **Put back checks too:** a tech going back on a job who's been booked elsewhere since the move gets the booked warning (undoing a swap doesn't count the swapped jobs), and a job that's no longer Scheduled needs a tick.
  - **Exact match before every change:** if a job's techs aren't exactly what the review saw, it's left alone with "changed since the review", for every mode including Put back.
- **All tools:** the "are you still signed in?" check now gives up after 8 seconds, and a check that doesn't answer is treated as ServiceTitan being slow, not as signed out. Before, it could hang a run forever.
- Closing the Toolbox during a run now waits until the run has really stopped. Business Unit's confirm step counts clock time.
- Job Notifications can now take a list of jobs from another tool.
- Added tests for Move Jobs (`tests/test_move_jobs.py`, `tests/test_move_safety.py`, `tests/board_moves.html`). The fake board now answers the way ServiceTitan did when checked live in Oct 2026.

## 1.5.4

- **New: 🔕 Job Notifications can turn notifications back ON.** Next to *Turn off notifications…* there's now **Turn on notifications…**, for a tech's jobs or jobs you pick. It works exactly like turning off, in reverse:
  - It asks first, and the confirm says those customers will get ServiceTitan's automatic job notifications again.
  - Jobs that are already on are skipped without opening them (on a fresh reading, in case someone changed one meanwhile).
  - Each change is confirmed from the job data. A switch that snaps back off is reported, tried once more, and stays on your picked list.
  - Picked jobs that end up on come off the list, the same as turning off.
- **Job Notifications without job-record access:** if your login can't open job records, it now stops right away and says so, instead of opening every job and blaming a ServiceTitan change.
- **Fix: 📱 Customer Texts said "ServiceTitan has signed you out" while you were signed in**, and sent nothing. Since October 2026 many dispatcher logins can't open the job record, and ServiceTitan refuses that the same way it refuses a signed-out session. Customer Texts read phone numbers from the job record, so it stopped every run.
  - Phone numbers now come from the **customer** (the same list as the customer page's Contact Methods panel), which those logins can still see. Who gets texted, landline-to-mobile, STOP, unread replies and the repeat rules all work as before.
  - When ServiceTitan refuses something, the Toolbox now checks whether you're still signed in. It only says "signed out" if you really are; otherwise it says your login doesn't have permission to see that. This applies to every tool.
  - Without job-record access, a typed job number that isn't on the board can't be looked up, so it says to pick the job on the board or from the Hold list instead.
  - Without job-record access, holds booked since the Hold list was loaded can't be spotted. The check screen says so; reload the Hold list if it's been a while.
- Added tests for a login without job-record access (`tests/test_no_permission.py`).

## 1.5.3

- **Fix: 📝 Notes opened a "This Page Could Not Be Found" page** and showed the yellow "Can't find the Add Note button" warning. When you click a job, ServiceTitan's job panel first shows a blank link to customer #0 for about a second while the job loads. Notes followed that blank link if you picked the note first, or picked it right after clicking the job. Notes now waits for the real customer (it says "Job loading..." meanwhile).
- If ServiceTitan really can't open a customer (for example a merged or deleted record), Notes now says so within a second instead of waiting 20 seconds and blaming a ServiceTitan change.
- The "job panel doesn't show the customer link" warning no longer fires while a job panel is still loading.
- Added tests for Notes (`tests/test_notes.py`).

## 1.5.2

Steadier when ServiceTitan or the board changes during a run. Nothing works differently when everything is normal.

- **Stop works right away**, even while Job Notifications, Business Unit or Customer Texts is still reading jobs. Cancel on Customer Texts' check screen stops the checking too (before, it finished in the background).
- **Signed out?** If ServiceTitan's session ends, a run stops and says "ServiceTitan has signed you out" instead of opening every job onto a sign-in page or reporting it as a ServiceTitan change. Nothing more is changed or sent.
- **ServiceTitan slow or failing:** the Toolbox drops to one request at a time, and after 4 slow or failed answers in a row it stops asking. Job Notifications and Business Unit then open the remaining jobs one at a time (the old way); Customer Texts lists who couldn't be checked so you can try again.
- **The board can change mid-run:** jobs are read all at once at the start, but a job is only left alone ("already off", "already on that branch", locked) on a reading from the last few seconds. Otherwise it's read again at its turn, in case someone changed it meanwhile.
- **📱 Customer Texts re-checks holds:** a job from the Hold list that has been booked (or cancelled) since the list was loaded is skipped, both when checking and right before its text.
- Added tests for all of this (`tests/test_concurrency.py`): slow and timed-out answers, sign-out, failing answers, Stop and Cancel mid-read, and the board changing during a run.

## 1.5.1

Faster and steadier. Nothing works differently for you except that it's quicker and tells you more.

- **Check jobs is much faster** in 🔕 Job Notifications and 🏢 Business Unit. It reads ServiceTitan's job data directly (the same data the job page shows) instead of opening every job, so 50 jobs take a few seconds instead of a couple of minutes.
- **Changes skip what's already done.** Turning off notifications skips jobs that are already off, and changing Business Units skips jobs already on that branch or locked, without opening them. After saving, the change is confirmed from the job data, which is quicker than re-opening the job.
- **📱 Customer Texts checks everyone before it starts.** The confirm screen now shows exactly how many texts will go out and who is skipped and why (STOP, unread reply, texted recently, no mobile, same number, blocked in ServiceTitan). Auto-send asks for the number of texts. Skipped customers no longer cost a page load each, and a conversation with an unread reply is never opened, so it stays unread for you.
- **Customer Texts confirms delivery in the background.** A few seconds after each text it checks ServiceTitan really sent it, and lists any that failed, even ones that fail a little after sending. Less waiting between texts.
- **ServiceTitan's "blocked" flag** on a conversation is now respected, as well as STOP replies.
- Customer Texts decides what counts as an automatic message (reminders, confirmations, surveys…) exactly the way the Chat Center page does, so a text a tech sent from his phone still counts toward the repeat rule. It also sees up to 100 messages of history, where the page shows the latest 25.
- **One picking system for every job tool**: Job Notifications, Business Unit and Customer Texts all have 🖱️ Pick on board, **+ All in the list** and typed job numbers, and work the same way.
- The Hold list loads its pages in parallel. Tech Messages counts jobs per tech in one pass.
- If ServiceTitan's data can't be read for a job or conversation, the tool opens the page and checks it the old way, so nothing is missed.
- Added automatic tests (`tests/`) that run every tool on a fake Dispatch board.

## 1.5

- **📱 Customer Texts** (new): text customers a saved message through the Chat Center.
  - Folders: **⏸️ Holds** (free-quote follow-up), **🚚 Tech Updates** (running late) and **📅 Reschedule**, plus your own. ✏️ Edit messages and 📁 Edit folders.
  - **Hold list:** loads every hold at once from the board's Hold tab, grouped by job type (Quote, Non Operational, Maintenance…) with counts. Tick groups or single job types. Or pick jobs on the board / type job numbers.
  - **Numbers:** Bill To primary, or their first mobile if the primary is a landline. Option to text every mobile on the Bill To.
  - **Fill-ins:** `{dispatcher}` (your first name from your login), `{first}` (customer), `{tech}` (tech on the board).
  - **Repeat rule per folder** (Holds: 7 days; Tech Updates and Reschedule: same message today). Always skips STOP replies, unread replies, the never-text list and numbers already texted in the run.
  - **Type only** (you press Send; it notices and moves on) or **Auto-send** (type the count to confirm; each text is checked; stops if one can't be confirmed or 3 fail in a row). Stop button and copyable results.
- **🔕 Job Notifications** can now work on **jobs you pick** as well as a tech's jobs: click jobs on the board or in the Unassigned / Hold list, add a whole list tab with **+ All in the list**, or type job numbers. The tech picker works the same as before.
- **🏢 Business Unit** and **📱 Customer Texts** can pick jobs from the Unassigned / Hold list at the bottom of the board too.
- **💬 Tech Messages**: new **🖱️ Pick on board**. Click techs' names on the board to add them, click again to take them off. The picked techs show in a list with ✕ on the main screen and are outlined on the board. 👥 Choose techs and 🛡️ Who can be messaged work as before, and blocked techs can't be added.
- Picking fixes: picking deep in the Unassigned / Hold list no longer jumps the page back to the top, pressing a job while picking can't start a drag, and each tool's highlights only show while that tool is open.

## 1.4

- **🏢 Business Unit** (new): switch the Business Unit on the jobs you pick to a branch, **Mendenhall Branch** by default. The list only offers branches, not departments.
  - Pick jobs by clicking them on the Dispatch board (they get a blue outline), or type job numbers.
  - **Check jobs** shows each job's Business Unit now and changes nothing.
  - **Change to …** asks first, then opens each job's Edit page, picks the branch, saves, and re-opens the job to confirm it stuck. Jobs already on that branch are left alone; locked jobs are skipped.
  - **↩ Put back** undoes the last run. Problem jobs get one more try. Stop button, copyable results, 50 jobs per run.
  - If ServiceTitan asks a question after Save, the run stops and leaves it for you.

## 1.3.1

- Tech Messages: the per-run limit is now **57** people (was 50).

## 1.3

- **Quick Notes is now 📝 Notes, with folders.** Opening Notes shows the folders first: **📞 Updates** (no answer, left a voicemail and so on), **🚚 Techs** (tech on the way, arrived, running late, finished) and **📅 Reschedule**. Open a folder to see its notes; adding a note to a job works the same as before.
- **Your notes carried over**: the notes you already had are in **Updates**. Techs and Reschedule start with a few notes you can change.
- **✏️ Edit folders** (on the folder list): add your own folder with its own name, rename, reorder or delete folders. Deleting a folder that has notes in it asks first. Also has **Reset to original**, and **Copy all** / **Paste all** to move everything to another browser (an old Quick Notes "Copy list" can be pasted too; it becomes its own folder).
- **✏️ Edit notes** (inside a folder): same as before, plus **Move to** on each note to put it in another folder.
- **Shortcuts follow the screen**: on the folder list, Alt/Option + 1–9 opens that folder; inside a folder, it adds that note.
- Notes reopens the folder you were last in.

## 1.2.5

- **Safer closing**: closing the Toolbox (✕ or the bookmark) while Job Notifications or Tech Messages is running now asks first. **Stop it and close** stops the run cleanly, then closes. Before, the panel closed but the run kept going out of sight.
- **Tech Messages is lighter on the board**: it remembers where ServiceTitan's message panel is instead of searching the whole page over and over.
- **Quick Notes rests while you use other tools**: leaving Quick Notes cancels a note that was waiting for a job click. Using an Alt/Option + number shortcut from another tool opens Quick Notes so you can see what it's doing (ignored while another tool is running).
- ✏️ Edit notes and ✏️ Edit messages now share the same editor behind the scenes. They look and work the same.
- Small fix: a damaged saved setting can no longer stop Tech Messages from starting.

## 1.2.4

- **Job Notifications retries problem jobs**: if a job fails during a run (switch not found, didn't turn off, flipped back on, or an error), the tool goes back to it once after the rest of the run is done.
- Retry lines show in the results as "retry:", and the final count uses each job's latest result. Anything that still fails is listed at the end.
- Pressing Stop skips the retries.

## 1.2.3

- **Fix for board filters**: a team or people filter hides the team headers, which made Tech Messages warn "can't find team names" / "can't tell which team each tech is on". Tech Messages now remembers each tech's team whenever the board is unfiltered and uses that while a filter is on, so the warning doesn't appear and picking works the same as always.
- Blocked teams and the never-message list still apply while filtered.
- A tech the Toolbox has never seen on an unfiltered board can't be picked until it has. The picker says how many, and clearing the filter once fixes it.

## 1.2.2

- **Back to the 1.2 picker**: choose techs one by one or by team, exactly like before. 1.2.1's change to the picker is undone.
- **Board filters work**: with the Dispatch board filtered by team or people, anyone the filter hides is labeled "hidden by board filter" in the picker and skipped during a run. It no longer stops the run or shows the "ServiceTitan may have changed" warning.
- If a tech's menu is slow to open, it tries once more before warning.
- The health check looks at a tech who is showing on the board.

## 1.2.1

- **Fix**: filtering the Dispatch board by team or people no longer sets off the "ServiceTitan may have changed" warning or stops a Tech Messages run.
- Tech Messages only lists and messages techs that are showing on the board. Techs you picked who are filtered out stay picked, and the "To:" line says how many are being left out.
- The health check now looks at a tech who is showing, and skips its checks if a filter is hiding everyone.

## 1.2

- **Health check**: when the Toolbox opens on the Dispatch board it quietly checks that the things each tool relies on are still there. If ServiceTitan has changed something, a yellow bar says which tool is affected and what's missing, with a **Copy report** button.
- The same warning appears if a tool runs into a missing piece while working (for example the Add Note button, the notification switch, or the message box). Tech Messages stops the whole run when that happens.
- **🩺 Check** button in the menu to run the check any time.

## 1.1

- **Tech Messages** (new): send a saved message such as Good Morning or ETA to the techs you pick, one at a time through each tech's Send Message panel.
  - Editable messages, with `{first}` for the tech's first name.
  - Pick techs by team, search, or "only techs with jobs today".
  - **Type only** mode (you press Send for each person) or **Auto-send** mode (you confirm by typing how many people it will message).
  - Safety: only teams you approve can ever be messaged (new teams start blocked), a never-message list for individual people, a check that the panel shows the right person and nothing is covering it before typing, a 50-person limit per run, and it stops if a send can't be confirmed.

## 1.0.1

- Test update.

## 1.0

First version.

- **Quick Notes**: adds a ready-made note to a job's customer in one click, in either order (job then note, or note then job). Retries the Add Note button if the page is slow and checks the note was really typed. Editable notes, time stamp option, Alt/Option + number shortcuts.
- **Job Notifications**: pick a tech from a list of techs with jobs that day, then check or turn off notifications on their jobs, with live progress, a Stop button and copyable results.
- Menu layout: pick a tool from the main menu; Quick Notes reopens where you left off.
- Works in Chrome, Edge, Firefox and Safari.
- Loads the newest version every time the bookmark is clicked, and shows what's new after an update.
