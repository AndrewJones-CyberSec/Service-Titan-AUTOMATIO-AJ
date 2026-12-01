# ServiceTitan Toolbox

A small panel of time-savers for the ServiceTitan Dispatch board. It runs from a browser bookmark, works in Chrome, Edge, Firefox and Safari, and updates itself: everyone who installs it gets the newest version the next time they click the bookmark.

## Built to last (3.0)

3.0 keeps the Toolbox working, and fixable, without the person who built it. Every tool and button is where it was.

- **One tool breaking doesn't take the others down.** If ServiceTitan changes something a tool needs, that tool's tile says *🛠️ Didn't start* and the rest keep working. If the Toolbox can't start at all, a red card says why, with a report to copy.
- **📋 Report** (bottom of the menu) copies everything needed to fix a problem: the version, what's showing in the yellow bar, and a short log of the Toolbox's own recent errors. Send it to whoever looks after the Toolbox.
- **💾 Back up / 📂 Restore** (bottom of the menu) saves your notes, messages, folders, rules and filters to a file, and puts them back: for a new computer, or to set up a new dispatcher the same way.
- **A blue bar** brings news from whoever looks after the Toolbox: a message, a tool paused while it's fixed, or a new address to reinstall from. They do it by editing `control.json`, no code needed.
- **A fresh look** (a deeper title bar, the menu's tools as cards, softer shadows, crisper buttons) and **faster Tech Router planning** on a full day.

**Looking after the Toolbox?** Start with [HANDOFF.md](HANDOFF.md).

## The new Dispatch board (2.0)

Version 2.0 works on ServiceTitan's new Dispatch board, on its **Day** view. On the Week view the Toolbox asks you to switch to Day.

- **Jobs you pick show more:** their tags (12-5 AFTERNOON, Total Care Club Member…) and how their day is going: 🗓️ the appointment time, 🚚 Dispatched 10:20 AM, or 🔧 Working. It comes from the board's own data, nothing is opened.
- **＋ Jobs with a tag…** under every job list adds every job on the board (and the Unassigned list) that has that tag.
- **The whole day in one request:** ＋ Whole board, ＋ Everyone on the board and ＋ A department… read the day's jobs, techs and teams the way the board does, so they're quicker and don't miss jobs scrolled out of view.
- **The Jobs Tray** under the board (Unassigned, Hold and the other tabs): click jobs in it to pick them, or **+ Tray tab** to add the tab and page that are open.
- **A new look**, matching the new board. **–** folds the Toolbox down to its title bar; click it again to open it back up.
- **Make it wider or narrower** by dragging its left edge, **taller or shorter** by dragging its bottom edge, or both with the bottom-right corner. It remembers the size; double-click a grip to go back to the usual size. Nothing inside scrolls sideways.
- **Never off the screen (2.7):** when a tool fills up (a long list, a run's results), the Toolbox moves up to stay on screen, and if it's taller than the screen the tool inside scrolls, so its buttons can always be reached.
- **Techs stay up to date (2.7):** new hires and people who've left show up by themselves, without redoing the bookmark. The Toolbox hears whenever the board reloads its techs, and checks the tech list every few minutes (and when you come back to the tab). When someone was added or removed it refreshes the board, says who in the bar at the top, and takes anyone who left off 💬 Tech Messages' saved picks.
- **Quick animations** (fading in and out, tools sliding in, smooth folding, loading spinners). If your computer is set to reduce motion, they're turned off.

## Tools

**New to the Toolbox?** Press **📖 Guide** in its title bar for a one-minute tour, or **❔ Help** (the same button, inside any tool) for how that tool works, with **▶ Walk me through it**. You can leave either at any time with ✕ or Esc.

**📝 Notes**
Ready-made notes sorted into folders: **📞 Updates** (no answer, left a voicemail and so on), **🚚 Techs** (tech on the way, tech arrived) and **📅 Reschedule**. Open a folder, then click a job on the Dispatch board and click a note (or pick the note first, then click the job). The Toolbox opens that job's customer, clicks **Add Note** and types the note in. It stops there so you can check it and click **Add Note** to save.

- Keyboard shortcuts: **Alt + 1–9** (**Option + 1–9** on a Mac) follow what's on screen: on the folder list they open a folder, inside a folder they add that note.
- Optional time stamp at the start of each note
- **✏️ Edit folders** to add your own folders, rename, reorder or delete them. **Copy all** / **Paste all** moves your folders and notes to another browser.
- **✏️ Edit notes** (inside a folder) to change, add, remove or reorder its notes, or move a note to another folder.
- Edits are saved in your own browser. Notes from before folders were added are in **Updates**.

**🔕 Job Notifications** (and **⚡ Dispatch Pro**)
At the top, pick the switch the tool works on: **🔔 Job Notifications** or **⚡ Dispatch Pro** (the switch right below Job Notifications on the job page). Everything below works the same for both, with ⚡ on / ⭕ off for Dispatch Pro; each keeps its own readings and its own 🗂️ By job type settings, and the choice is remembered. Turning Dispatch Pro off or on needs permission to change it in ServiceTitan: without it, the job page's switch is grayed out, and the tool stops at the first job, says so, and changes nothing. A done job has no Dispatch Pro switch, so it's shown as a problem instead of being changed.

One list of jobs, filled any way you like (picked jobs get an orange outline on the board):

- **🖱️ Pick on board**: click jobs on the timeline or in the Jobs Tray under the board. Click a **tech's name** to add their whole day (click it again to take it off).
- **＋ Whole board**: every job on the day the board shows, the timeline plus the whole Unassigned list (all pages, your board's branches), read in one go. Holds and canceled appointments aren't included.
- **＋ A tech's jobs…**: pick a tech from the list (only techs with jobs that day, with how many).
- **+ Tray tab** (the Jobs Tray tab and page that are open), **＋ Jobs with a tag…**, or type job numbers.

Each job's setting is read as soon as it's added, without opening anything: **🔔 on** or **🔕 off** shows next to it in the list, and on the board off jobs get a **gray dashed** outline instead of orange. The line above the buttons adds it up (*🔔 11 on · 🔕 3 off*).

**🗂️ By job type** lists the job types on the board's day with how many jobs each has. Set any of them to **🔔 on**, **🔕 off** or **—** (left alone); it's remembered in this browser. **＋** adds a type's jobs to the list. **⚙️ Apply** puts every job of a type that's set on the list and turns each one off or on to match, in one run, after you confirm (jobs of other types aren't touched). A job on the list whose setting doesn't match its type's gets a ⚠️, and **⚙️ Match job types** fixes those.

- **🔕 Turn off (11)** / **🔔 Turn on (3)**: each button says how many jobs it would change. The confirm says how many are already that way (left alone) and about how long it takes. Every job is read fresh, and only the ones that need it are opened, one at a time, to flip the switch and make sure it stuck. Turning on means those customers get ServiceTitan's automatic job notifications again.
- **↻ Check**: reads every job again and lists them (changes nothing). If ServiceTitan's job data can't be read, it opens each job instead.

Results come back as cards: **⚠️ Problems** first (with **🔗 Open job** to look at it yourself), then what was turned off or on, then what was already that way. Any job that has a problem gets one more try after the rest of the run, and **↻ Try the problem jobs again** runs it once more. Jobs stay on the list showing their new setting; **Clear** starts over. **📜 Details** shows the step-by-step log, and **Copy results** copies everything.

Your ServiceTitan login needs permission to open job records. Without it, the tool says so and changes nothing.

**↩ Unconfirm appointments** (in its own box in the same tool, for the day the board shows):

- **↩ Whole board**: every confirmed appointment on the timeline and in the whole Unassigned list.
- **↩ Unassigned**: only the confirmed appointments in the Unassigned list (UA).
- **↩ Jobs on the list**: only the jobs on the list.

It reads the board fresh and says how many it would unconfirm (and how many aren't confirmed) before anything changes. It's the same as ⋮ → Remove confirmation on the job panel: only the ✅ Confirmed mark comes off, and nothing is texted. Done, canceled and already-unconfirmed appointments, and ones moved to another day, are left alone; each one is checked afterwards, and one that didn't stick is a ⚠️ card.

**💬 Tech Messages**
Send a saved message (for example Good Morning or ETA) to the techs you pick. It opens each tech's Send Message panel, types the message, and either waits for you to press Send (**Type only**) or sends it for you (**Auto-send**).

- **✏️ Edit messages** to change or add messages. Use `{first}` for the tech's first name.
- **👥 Choose techs** by team, by name, or only techs with jobs on the board.
- **＋ 🔧 Working (n)** and **＋ 🚚 Dispatched (n)**: add every tech ServiceTitan shows as working a job, or on the way to one, in one click. Each picked tech shows that status too. (Idle isn't offered: it can mean too many things.)
- **🖱️ Pick on board**: click techs' names on the Dispatch board to add them (click again to take one off). They show in a list with ✕, and get a purple outline on the board. Techs your 🛡️ settings block can't be added.
- **🛡️ Who can be messaged**: tick the teams that are OK to message and add anyone to a never-message list (for example the owner). Nothing can be sent until this is set up, and any new team starts blocked.

Safety checks on every send: it re-checks your 🛡️ settings, closes any open job panel, confirms the message panel shows the right person and nothing is covering it, skips anyone whose message box already has text, and stops the whole run if a send can't be confirmed. Auto-send asks you to type how many people it will message, and there's a limit of 57 per run.

**🏢 Business Unit**
Switch the Business Unit on one job or many to a branch: **Mendenhall Branch** unless you pick another. Only branches are offered, not departments.

- **🖱️ Pick on board**, then click jobs on the Dispatch board, or in the Jobs Tray under it, to add them (click again to take one off). Picked jobs get a blue outline. **+ Tray tab** adds every job in the Jobs Tray tab that's open (Unassigned and Hold: the whole tab, every page, read from ServiceTitan even if it isn't all showing; other tabs: the page showing), and you can type job numbers, which works for jobs on other days.
- **Check jobs**: shows each job's Business Unit now, and whether it's locked. Changes nothing. It reads ServiceTitan's job data directly, so it takes seconds.
- **Change to …**: after you confirm, it picks the branch on each job's Edit page, presses **Save**, then makes sure the change stuck. Jobs already on that branch, or locked, are left alone without opening them.
- **↩ Put back** returns the jobs from the last run to the Business Unit each one had before.

If ServiceTitan locks a job's Business Unit, the job is skipped and listed. If ServiceTitan pops up a question after Save, the run stops there and leaves the question on screen for you to answer. Up to 50 jobs per run.

**📱 Customer Texts**
Text customers a saved message through ServiceTitan's Chat Center. Messages are sorted into folders, **⏸️ Holds**, **🚚 Tech Updates**, **📅 Reschedule**, **✅ Confirm Appt**, **📣 OutReach** and **📲 Offer times**, plus any you add.

- **Who:** the **Hold list** (every hold on the board's Hold tab loads at once; tick the kinds to text, such as Quote or Non Operational, or open a kind to tick single job types; then **🔎 Filter** narrows it to your 📍 areas, tags, a state, a hold reason, holds created between two dates and more, the same filter as 📋 Quick Job Info's Holds to call, with 📌 saved filters), or **jobs you pick** on the board, in the Jobs Tray under it (or a whole Tray tab with **+ Tray tab**), by tag, or by job number. **＋ Everyone on the board** adds every job for the day the board shows: the timeline plus the whole Unassigned list (holds and canceled appointments aren't included). One text per customer. **＋ A department…** next to it adds just one team's jobs that day (the team names on the board, like Level 1 Service or Installers, with how many jobs each has), or just the Unassigned list; pick another to add it too. A job with two techs on different teams is in both. Teams come from the board's own data, so a board filter doesn't hide them; a tech with no team is under *Other (no team)*.
- **Checked before it starts:** pressing Start checks every customer first, without opening their conversation (a few seconds for a big list). The next screen shows exactly who will be texted and who is skipped, and why. Right before each text it takes one more quick look, in case something changed (a reply, a STOP, or a hold that has been booked since).
- **Which number:** the Bill To's primary number. If that's a landline, their first mobile number. In ⚙️ Settings you can text every mobile number on the Bill To instead.
- **Fill-ins:** `{dispatcher}` is your first name from your ServiceTitan login (or the name in ⚙️ Settings), `{first}` the customer's first name, `{tech}` the tech's first name (jobs on the board), `{when}` when their appointment is: **today**, **tomorrow**, or the date (**on Friday, October 30**), from the appointment's day and today's date. Jobs on the board's day use the board's day (the easiest way is **＋ Everyone on the board**); a job from another tab or typed in gets its own next appointment read. Holds are skipped for `{when}`, and so is a day that has already passed.
- **Repeat rules per folder:** Holds skips anyone who got a text from us in the last 7 days. Tech Updates and Reschedule skip anyone who already got that same message today. OutReach skips anyone who got that same message in the last 30 days. Change them in 📁 Edit folders. Automatic notifications and texts that failed don't count.
- **📞 PHONE CALL ONLY jobs are never texted** (a call, not a visit): they're skipped and listed with why. A customer with a phone call and a visit gets texted about the visit.
- **✅ Already confirmed:** ✅ Confirm Appt (any folder with *Customers confirm by replying C*) doesn't text a customer whose appointments that day are all confirmed in ServiceTitan already (by a coworker, a call, or ServiceTitan's own reminder). It's checked on the check screen and again right before each text. One confirmed and one not, and they're still texted. Other folders text confirmed jobs as before.
- **🌙 Late jobs:** ＋ Everyone on the board and ＋ A department… leave out jobs starting at 6 PM or later (⚙️ Settings: 4 PM to 9 PM, or Off). A late job you click on the board or type in yourself is still texted.
- **Skipped every time:** anyone who replied STOP or is blocked in ServiceTitan, anyone with an unread reply (listed so you can read it; their conversation isn't opened, so it stays unread), numbers on your 🚫 never-text list, and a number shared with another customer in the same run (texted once).
- **Type only:** it opens each conversation and types the message. You press Send and it moves on by itself. **Auto-send:** you confirm by typing how many texts it will send, and it checks each text went out. A few seconds after each text it also checks ServiceTitan really delivered it, and lists any that failed. It stops if a text can't be confirmed or 3 fail in a row. If a conversation opens with no message box (someone else has it open), that customer is skipped and listed under Needs a look, and the run goes on; only 3 in a row stops it.
- **✅ Confirm Appt and 📥 Check replies:** with the board on tomorrow, send **✅ Confirm Appt** to **＋ Everyone on the board**, or one department with **＋ A department…** (it asks customers to reply C). Later, press **📥 Check replies and confirm** in that folder. It reads each customer's replies to any text asking them to reply C (yours, a coworker's in their own words, or ServiceTitan's automatic reminder) and shows (nothing is sent, and unread conversations stay unread):
  - **✅ Answered yes:** they replied only C, Yes, OK, Confirmed, 👍 or similar (with or without "thanks"). Their appointments on the board's day get confirmed when you press **Confirm**, the same as ⋮ → Confirm on the job panel, and each one is checked afterwards. A C to an earlier text about the same appointment (Saturday's for Monday, say) still counts after a newer reminder went out, as long as all they said after it was another yes, "already did" / "I already confirmed" or "thanks".
  - **⚠️ Needs a look:** anything else (a question, "C but…", STOP, a reply after their yes), a confirm text that didn't go through, or a confirm that didn't stick. Each is a card with their name, job number, full phone number and everything they replied, plus **📋 Name**, **📋 Phone** and **💬 Open chat** buttons so you can follow up.
  - **💤 No reply yet** and **Not texted** (no confirm text about the board's day): nothing changes for them. A text that names the day, by its date or just its weekday (*Monday*, sent Thursday or Saturday), counts however early it was sent; one naming another day doesn't. A text that names no day counts if it was sent since the last weekday before the board's day (a Monday's reaches back to Friday); an older one was for an earlier appointment, so a C to it doesn't count.
    The report is a card for every customer, in sections that fold open or shut (Needs a look and the ones to confirm start open), each with their name, job numbers, full phone number, what they replied, and copy / open-chat buttons.
  **✅ Add to confirm** on a Needs a look, No reply yet or Not texted card puts them on the list to confirm (for a reply that's really a yes, or someone who confirmed by phone); **↩ Take off** puts them back.
  Picked jobs: only those are checked; nothing picked: everyone on the board. Right before a customer is confirmed their conversation is looked at once more; if a new message came in, they go to Needs a look instead (someone just reading their reply doesn't count). Canceled and Done appointments, and ones moved to another day since the check, are never confirmed.
  Which folders count is the **✅ Customers confirm by replying C** box in 📁 Edit folders (on for Confirm Appt only). Replies to any other folder's texts, like OutReach, are never read as a confirmation.
- **📲 Offer times and 📥 Check replies to offers:** text customers on hold a couple of openings to reply 1 or 2 to, each customer their own.
  - **🗓️ Times to offer** (in that folder): add the openings you want filled, each a day, an arrival window (8 AM–12 PM, 12–5 PM, 5–9 PM) and how many spots. ＋ / − change the spots, ✕ takes one off.
  - **Who gets which:** a time of day their summary asks for is kept to (*prefers afternoons*, *no mornings*, *not home until 2*); a day we already have a job in their city or zip code comes first, and the text says so (*we'll already be in Magee that day*); no opening goes to more customers at once than its spots times **each spot to up to** (3 unless changed); two different days when there are two. **Offer each customer** 1, 2 or 3 times.
  - **Fill-ins:** `{options}` is that customer's times (*1 for Wednesday, November 11 between 12 and 5 PM, or 2 for …*); `{about}` is what the hold is, from its job type (*your water heater quote*, *your AC repair*), and works in any folder.
  - **Review each text:** after the usual check, every customer is a card: why they got those times, the times (change one and the text is written again), and the text to type over. **✕ Leave out** skips them. Nothing goes until you press Start or type the count.
  - **📥 Check replies to offers** (nothing is sent, unread conversations stay unread): **✅ Picked a time** (*2*, *the first one*, *Thursday works*, *either*; more picks than spots is flagged), **⚠️ Needs a look** (anything else, with their words; **→ 1** / **→ 2** sets it yourself), **💤 No reply yet**, **🚫 Said no or opted out**, and **📗 Off the Hold list** (booked or closed in ServiceTitan since: taken off by itself).
  - **Nothing is booked by the Toolbox.** 🔎 Open job, book it in ServiceTitan, then **✓ Booked** takes them off the list and one spot off that opening.
  - Which folders offer times is the **📲 Offers times** box in 📁 Edit folders. What's been offered to whom is kept in this browser for 45 days.
- **✏️ Edit messages**, **📁 Edit folders** and **⚙️ Settings** are saved in your own browser. About 3 to 4 seconds per text (the next customer is checked while the current text goes out); keep the tab on screen while it runs.

**🔀 Move Jobs**
Move jobs between techs without dragging, from the Dispatch board. It works on the day the board shows. Pick what to do:

- **➡️ Move to a tech**: the picked jobs go to the tech you pick. **From** can be **Anyone on the job** (the new tech replaces everyone) or one tech, for jobs with two techs.
- **➕ Add a tech**: puts another tech on the jobs and keeps whoever is on them.
- **⬅️ Unassign**: takes everyone, or one tech, off the jobs.
- **🔄 Swap two jobs' techs**: pick two jobs and they trade techs. It's both jobs or neither: if one can't go (a warning you don't tick, a Done job, a change since the review), nothing is swapped. If the second job fails after the first changed, it says it's half swapped.
- **🔁 Swap two techs' whole day**: every open job of Tech A's goes to Tech B, and every one of B's goes to A.
- **📅 Move a tech's day to another day**: pick the tech, the **Day** to move to, and (if they should go to someone else) the tech in **To**. Every open job of theirs on the day the board shows goes to that day at the same times. With another tech in To, each job's time moves first, then the new tech goes on and the old one comes off; anyone else on a job stays on it. The review checks who's already booked on the new day. One job goes first, and the rest only go once ServiceTitan shows its arrival window on the new day too; if the window stayed behind, it stops there. ↩ Put back sets the times and techs back.
- **📅 Move picked jobs to another day (same techs)**: pick the jobs on the board, from the Unassigned list or by typing them (any techs, e.g. all the day's phone calls), and the **Day** to move to. Each one goes to that day at the same time and length, with everyone who's on it now. Nothing about its techs changes. Review warns about anyone already booked then; ↩ Put back puts the days back.
- **New times** (from 🧭 Tech Router → ✨ Optimize → ➡️ Set this order in Move Jobs): each job gets the time shown beside it, on the same tech and in the same arrival window (the same request as dragging a job to another time on the board; it doesn't text the customer). The review warns about a new time outside the arrival window, other techs on the job (it moves for them too), or a tech already booked then; ↩ Put back sets the times back.

Pick jobs with **🖱️ Pick on board**, **+ Tray tab**, **＋ Jobs with a tag…**, typed job numbers, or **＋ All Unassigned**, which loads the whole Unassigned list for the day (all pages) for your board's branches. That's the quick way to put every unassigned job on one tech.

- **Review (changes nothing)** checks every job first and lists what will change. It makes the same checks ServiceTitan's job panel makes before assigning: a **skill** the tech doesn't have, a tech **already booked** at that time, and a **managed tech** on every job with a price (that one ServiceTitan doesn't allow, so those jobs are left alone). It also warns about a job that isn't **Scheduled** (the tech is on the way, working, or it's on hold). Jobs with a warning are only done if you tick that warning's box. Done and Canceled appointments, and any status the Toolbox doesn't know, are left alone (the job's fresh status decides, not the board's label). **Already booked** counts other jobs, time off, meetings and recurring events; for swaps it doesn't count the job each tech is leaving, and when several jobs go on one tech at the same time (stacking) the review says so and the run's own jobs don't count. Jobs your board's filters hide still count: when it needs to, the Toolbox reads the day's full schedule for every branch and team. A review is good for 5 minutes, and the tech list (skills, managed techs) is read fresh every review. **Stop checking** stops a slow review.
- **Never left in Unassigned halfway:** the new tech is always added before the old one comes off, and only once ServiceTitan shows the new tech on the job.
- **Another branch's job:** unassigning a job that isn't in your board's branch sends it to that branch's Unassigned list, where it drops off your board. Those are listed with a warning and only unassigned if you tick that box.
- Right before each job it takes one more look: if its techs aren't exactly what the review saw, it's left for you to look at. Each change is confirmed from ServiceTitan's data, problem jobs get one more try, and there's a Stop button and a copyable list of results. If ServiceTitan's answer gets lost, the Toolbox reads the job to see what really happened instead of guessing.
- **↩ Put back** returns the jobs from the last run to exactly the techs they had before the run touched them (even after a retry or a lost answer). It's reviewed like any move: a tech booked elsewhere since, or a job that's no longer Scheduled, gets a warning to tick. A job someone changed since is left alone, and one whose change couldn't be confirmed is listed for you to check. It's saved in your browser for a day, so closing the Toolbox or reloading the page doesn't lose it.
- After a run, Move Jobs presses the board's own **Refresh** so it shows the changes (same day and filters, no page reload). The review reads the board fresh too.
- **🔕 Notifications for these jobs…** opens Job Notifications with the moved jobs added to its list, to turn their notifications off. That part needs permission to open job records.

It sends the same requests the job panel's ⋮ → Assign/Unassign sends. Up to three jobs are worked on at once (each one step by step: checked, new tech added and confirmed, old tech taken off and confirmed), so a run takes a fraction of a second to a couple of seconds per job, where clicking through the panel takes several. Two visits of the same job, and a two-job swap, go one after the other. Up to 300 jobs per run.

**🧭 Tech Router (Beta)**
Still being built: it says so each time it's opened, so check its suggestions before you call a customer or move a job. It only reads; nothing changes unless you take a job to 🔀 Move Jobs and press the button there.

- **🎯 Place a job**: where should this job go? Press 🖱️ and click a job (on the board, or a row in the Jobs Tray), or type its number. Every field tech who does that kind of job is tried, with the job put where it fits best in their day (the way 🗺️ Plan the day puts one), and one line says what to do: ✅ put it on someone, ✓ it's in a good place where it is, 🔁 it's better on someone else, or 📅 RS it (or book it, for a hold).
  - The best few techs, each with why: when they'd get there, its window, the extra driving, who did these jobs in the last 4 weeks, their other jobs, when they'd be home, skills, the sales goal, and whether its booked time needs moving. **Left out** says who couldn't take it and why.
  - **RS:** when no one can take it well on its day, it reads the next 6 days' schedules as they stand (closed days and techs not working left out) and picks the soonest good day. **📱 Text: reschedule** and **📝 RS note** open Customer Texts and Notes in their 📅 Reschedule folders with the job; nothing is sent or added by itself.
  - **➡️ Assign** fills in 🔀 Move Jobs (nothing changes until you press Move there). A job already on a tech keeps its time when it moves.
- **📞 Fill a spot**: for a tech whose day is already planned. Pick the tech (the list, or 🖱️ and their name on the board) and press Find. It finds their open time (each one a tab: 🌅 First, 🕛 Mid-day, 🌇 End) on the day the board shows (their shift less their jobs, meetings and time off; 8 AM–5 PM if the board has no shift for them) and lists the best jobs to fill it from the **Unassigned list** (that day and the next 14) and the **Hold list**, with the customer's phone number to call and move them up.
  - Only the kinds of jobs the tech or their department did in the **last 4 weeks of schedules**, so a project coordinator gets quotes, not electrical or plumbing ones.
  - The job and the driving must fit the open time; least extra driving first (from their job before, or home, to it and on to their next job, or home). Then Urgent and High priority, jobs already on that day, and jobs waiting longest. Over 90 minutes out of the way is left out.
  - Jobs that need a skill the tech doesn't have, and (for Sales/ Service and Project Coordinators) jobs that would take a day of driving past 5 hr 30 min, are marked ⚠️ and rank lower.
  - 📋 Phone, 📋 Name, 🔎 Open job on each, ➡️ Move Jobs for a job already on that day's Unassigned list, 📋 Copy list for all of them.
- **🗺️ Plan the day**: choose what it plans: **＋ Unassigned** (the Unassigned list into the board as it stands), **📋 The board** (re-plan who does each job already on the board, and in what order, for less driving and fewer late stops) or **Both**. Tick **🕐 Set times too** for each planned job's new time, inside its arrival window, back to back as on the board (Move Jobs sets them; ↩ Put back undoes them); unticked, jobs on the board keep their times and only who does them changes. Jobs underway, shared, or with two visits that day never move, a job keeping its time only goes to a tech free then, and no one loses their last job. Customers' time requests are kept for every job it plans: the Unassigned jobs' and, planning the board, the board's jobs' (their summaries and notes are read first). It places the jobs with the fewest good places first, then keeps making the plan better a move at a time (moving jobs, and swapping two at the same time between techs), checks it with Mapbox's drive times, and shows **before → after** (driving, late stops, time past shifts). The rest works as before: a tech and a route for every Unassigned job on the day the board shows. Each route goes 8-12s first, then 12-5s, then 5-9s (by the job's arrival-window tag); a little late is OK (up to 1 hour to start, which you can change), and Urgent jobs go first. Jobs already on a tech's board keep their order and new ones go in between, in the right department, with the least extra driving, spreading the work and keeping to the sales rule. **Plan for** picks everyone, Sales & Project Coordinators, or one department. Holds aren't planned unless you tick **＋ Fit in holds too**: then a couple per tech from the Hold list are fitted into the room left (close by, nobody made late), as ⏸️ stops with the number to call and book; they aren't sent to Move Jobs. You see one card per tech with their new jobs as chips (time and window), open a card for the whole route with arrival times (late stops marked), and what couldn't be planned, then **➡️ Send to Move Jobs**, Review and **Assign** there.
- **✨ Optimize**: is a tech's route in the best order it can be, with the jobs already on it? Pick the tech (the list, or 🖱️ and their name on the board) for a **route score from 0 to 100%**: 100% is already the best order of those jobs, and the lower it is, the more a better order would save. "Better" is as in 🗺️ Plan the day: windows kept (8-12s, then 12-5s, then 5-9s), then least driving and home on time. It shows what the better order changes (fewer late stops, driving saved, home sooner), which jobs move (⬆️ ⬇️), and the route ✨ Suggested or As it is now with arrival times, using Mapbox drive times. A job with no arrival window stays near its booked time. **📊 Score every tech** lists every field tech's score, lowest first. **🔁 Trade jobs** looks at the whole board for jobs another tech is better placed for at the same time (each job keeps its time; only who does it changes), and two jobs at the same time that should swap techs: only to techs free then, in the right department, with the skills, never someone's last job, and only when it saves 15 minutes or more without making anyone late. ➡️ sends them to Move Jobs as a plan. **🗺️ Google Maps** opens the route shown as driving directions (home, each job's address in order, home), and **📋 Maps link** copies it to send to the tech; open routes in 🗺️ Plan the day have it too. Google takes 9 stops per link, so a longer route comes in parts. **➡️ Set this order in Move Jobs** gives each job its new time (same length, same tech, same arrival window): Review, then Set times; ↩ Put back undoes it.
- **🔎 Closest techs**: a zip code or job number (or 🖱️ and a job on the board): the techs closest by drive time, from where they are now (today) or from home. For a job with a tech, **📍 Next job** lists the Unassigned jobs nearby that tech could take after it.
- **🚫 Customers who don't want calls:** if a job's summary or notes (the job's, customer's or location's, any age) say *do not call*, *doesn't want calls from us*, *stop calling*, *remove from call list* or *DNC*, it isn't suggested to call: 📞 Fill a spot and 🗺️ Plan the day's ＋ Fit in holds leave out their hold (and Fill a spot an Unassigned job of theirs on a later day), and 🎯 Place a job says not to call instead of a day to book it. A time to call (*don't call before 10am*) or which number (*don't call the house phone*) doesn't count.
- **🚫 Holds not suggested:** 🚫 on a hold (in 📞 Fill a spot, 🗺️ Plan the day or 🎯 Place a job) means Tech Router won't suggest it again, for a hold you've already called about. **🚫 Holds not suggested (n)** at the bottom lists them, with ↩ to suggest one again. Saved in this browser.
- **Customers' time requests:** a time the customer asked for (*after 2pm*, *not home until 11*, *first call*, *between 1 and 3*) in the job summary, the job's notes, or the customer's or location's notes (last 30 days, or pinned) is kept to like the window, shown as a 🕑 chip that says where it came from (red ⚠️ when a route doesn't keep it).
- **Windows:** the appointment's arrival window (it moves with the job and is what the customer is told), with the window tag beside it when it says something else; the tag when the appointment has no window.
- Drive times come from Mapbox (a public key is built in; ⚙️ Drive times can use your own). Jobs are measured to their street address (looked up with Mapbox; only the address is sent, and kept only while the page is open), else the middle of their zip code. No names or anything else about a job are sent. If drive times can't be had, straight-line miles are used and marked ~.

**🧪 Experimental tools**
Tools still being built and tested (marked Beta, now 🧭 Tech Router) sit at the bottom of the menu under **🧪 Experimental tools**. Tap it to fold them open; it remembers. They can be wrong or change, so check what they suggest.

**📋 Quick Job Info**
Everything about one job, at a glance. It only reads: it never changes a job, sends a text or adds a note by itself.

- **Pick the job:** open the tool on the Dispatch board and **🖱️ picking is already on**. Click any job on the board (or a row in the Jobs Tray, on any tab, holds too), then the next one: the card follows. Or type a job number and press **🔎 Look up** (works for jobs on other days and old jobs too).
- **The card:** the job number and customer (📋 copies the number), the job type, branch and status, and its tags in ServiceTitan's colors. Then one line that says **what to do next** (🚫 don't call, read their unread text first, they already have another job booked, answer their text, they called us, wait until the day they named, check the part is in, already called today, try a text, try another time of day, call to book it…), and the **watch-outs** as chips:
  - **📵 Hard to reach (n tries)**: since we last spoke with them, our calls of 40 seconds or less (from their call log) and notes that say we didn't reach them. A call of a minute or more, a call from them, or a text back counts as speaking with them.
  - **☎️ Called us** (in the last 2 weeks), **💬 Texts back**, **🗓️ Another job booked**, **🚫 Don't call**, **🕑** a time they asked for, **⭐** high priority, plus what the notes, the summary and the tags say: 🔥 no heat or AC, 🧓 elderly or health need, 😠 upset, 🔁 same problem again, 🛡️ warranty, 💬 prefers texts, 🗣️ Spanish, 🔑 gate code or dog, ⭐ club member, ✅ ready, ❌ may not want it, 📦 parts, 🏦 financing, 🗣️ talking it over, 💲 the price.
- **📋 At a glance:** where it stands, why a hold is waiting, its hold reason, the tries that didn't reach them (and when), the last time we spoke, their texts, a call-back day, someone else to ask for, and their other open jobs.
- **⏸️ The hold / 🗓️ Appointment:** created, hold reason, call-back day; or the day, window and techs. Priority, total, campaign, a recall or warranty of another job, its visits, and the last tech out.
- **📍 Address and phone:** the address (opens Google Maps; 📋 copies it) and every phone number on the customer (📋 copies each).
- **📝 Summary** (the whole thing), **🗒️ Notes** (the job's, customer's and location's, newest first, pinned on top), **💬 Texts** and **☎️ Calls**.
- **🏠 Customer:** read fresh from their customer page's data every time, with nothing to press: a customer since, how many jobs, what they've paid us in all, canceled jobs, their active club, who usually goes, their last job done, their own tags, the **equipment** at the house (and how old it is), and **📜 every other job** they've had.
- **Buttons:** **🎯 Place** (Tech Router's best tech and day), **📱 Text** (Customer Texts with the job picked), **📝 Note**, **🔀 Move** (Move Jobs with the job picked), **🔎 Open job**, and **📋 Copy job info** (the whole card as plain text, to paste into a note or a message).
- **⏸️ Holds tab:** the Hold list, best to call first (a call-back day that has come, ready to book, its chance, high priority). Holds that say not to call, and ones marked 🚫 in Tech Router, are left out. Each hold shows its watch-outs, and the call logs of the holds showing are read too (📵 hard to reach, 📞 called today, ☎️ called us). **📋 Info** opens one; **← Holds** goes back.
- **🔎 Filter (on the Holds tab):** only the holds you want. Make **📍 your areas** (＋ New area: a name, a color like 🔴 Red or 🟡 Yellow, and its cities or zip codes), then pick one or more. Or filter by **🏷️ tags**, **🧰 job types**, **🧠 what the summary says**, **🗺️ state**, **🗂️ hold reason or status**, **📅 created between two dates**, **⭐ high or urgent**, or **⏳ age**. The same filter and areas are in 📱 Customer Texts' Hold list. **📌 Save this filter** keeps it as a button.
- **👎 Read something wrong? (teach it):** ✕ on a chip it got wrong, then keep the words that made it look that way; or pick a sentence it missed, what it means, and the words that say it (*"pt on order"*, *"TCC"*, *"waiting on tax refund"*). It reads those words that way on every job from then on, and a phrase taught as 🚫 Doesn't want calls counts in 🧭 Tech Router too.
- **🔮 Chance it books:** it watches the Hold list (each time it's read) and finds out which holds got booked and which were lost, from the customer's own job list. Once it has seen 20, it gives each hold a chance, and how holds of the same type went (*31 of 48 got booked, usually within 9 days*). A 📥 report (⚙️ More) gets it there sooner.
- **⚙️ More:** **📥 Add a report (CSV)** and **🗑️ Forget what it kept**.
- A conversation with an **unread** reply isn't read, so it stays unread for you.

**🩺 Health check**
If ServiceTitan changes something a tool relies on, a yellow bar at the top of the Toolbox says which tool is affected and what's missing, instead of the tool failing quietly. Use **Copy report** to pass the details along, or **🩺 Check** in the menu to check any time.

If ServiceTitan signs you out during a run, the run stops and says so. If ServiceTitan is slow or failing, the Toolbox eases off and stops asking after a few failed answers in a row, and the **Stop** button always works right away.

**👁️ Route View** (Beta, under 🧪 Experimental tools)
See techs' routes for a day, left to right like the board. It only reads.

- **Pick who:** tick a tech in the list (type to find them, or pick a team to narrow it; **＋ All shown** adds everyone listed), or turn on **🖱️ Pick on board** and click their name, or one of their jobs, on the board. Click again to take them off. The first tech picked opens the window by itself; picks are remembered in this browser.
- **The window** is its own, wide, along the bottom of the screen at first (drag it by its title bar, resize it from its corner; it remembers). It stays open while you use the other tools.
- **⏱️ Timeline:** each tech a row on an hour ruler with every job at its time, colored by how it stands (🗓️ Scheduled, 🚚 Dispatched, 🔧 Working, ⏸️ Hold, ✅ Done): the time, customer, job type, town, tags, and 👥 who else is on it. Two jobs at the same time stack. Their shift is white, 🌴 time off and 📌 events (meetings) are marked, and a red line shows now. **−** / **+** make the hours narrower or wider.
- **➡️ In order:** each tech's jobs one after another as numbered stops, with the time between them (*back to back*, *1 hr open*, or *⚠️ overlaps 30 min*), from their shift's start to its end. 📞 Phone calls show but aren't numbered.
- **Several techs** show one under another, in the board's order, like a small board of just them.
- **◀ ▶** looks at the days before and after the board's (the same techs); **📅 Board's day** goes back.
- Click a job for **📋 Quick Job Info**; **🔎** opens it in a new tab. Click a tech's name to find them on the board. **🗺️ Map** opens their stops in Google Maps, in order (phone calls left out, the first 10).
- It keeps up with the board, and reads it again every 2 minutes while the window is open (**↻** for right now).
- **📌 Real route** (on to start, in the window's title bar): ⚡ Dispatch Pro takes jobs off the board every few minutes, so hold a job's spot with an **event on the tech's row with the job number in it** ("Hold 12345678"). The job shows in their route at the event's time, dashed and marked 📌, with where it really is: **⤴ In Unassigned**, **↪ Now on** another tech, or **❓** not found. A job still on their own route isn't shown twice (the event says *✓ on route*). Held jobs count as stops in ➡️ In order and 🗺️ Map. Turn it off to see only what's on the board.
- **📥 Unassigned** (the bar under the title bar): how many jobs are in the Unassigned list for the day shown, by department (worked out from the last 4 weeks of who does which job types, like 🧭 Tech Router). Pick your department once (it's remembered) to see how many of its jobs are in UA, how many are **📌 held on a route** by an event and how many **🚫 aren't on any route**. **▾ List** shows them; click one for 📋 Quick Job Info.

## Adding a report (Quick Job Info)

A CSV report gives the 🔮 chances more holds to learn from, and fills in hold reasons for the 🔎 filters:

1. In ServiceTitan, open **Reports** and make (or open) a **Jobs** report for the date range you want (a year or more is fine).
2. Add the columns it can read: **Job #** (the only one it needs), Customer Name, Customer ID, Location ID, Job Type, Job Status, Hold Reason, Job Summary, Created Date, Completed Date, Jobs Total, Technician, Business Unit, Tags, City, Zip. It finds them by name, in any order.
3. Export it to **CSV**. For an Excel file, open it in Excel and use Save As → CSV.
4. In 📋 Quick Job Info, open **⚙️ More**, press **📥 Add a report (CSV)** and pick the file.

It says how many jobs were new, updated or already known. Adding the same report again (or a newer one) never makes copies. Rows with a Hold Reason and a final status (Completed, Canceled…) teach it which holds get booked. Phone numbers and emails in the file are never kept.

## Install

Open the project's install page (the GitHub Pages address for this project) and drag the **🧰 Toolbox** button onto your bookmarks bar. The page also has copy-and-paste steps for each browser.

## Tests

The `tests` folder has automatic checks that run the Toolbox on fake copies of the Dispatch board (nothing touches ServiceTitan). Run `python3 tests/run_all.py` before releasing an update. GitHub also runs them on every change (the **Actions** tab). See `tests/README.md`.

## Files

| File | What it is |
|---|---|
| `toolbox.js` | The Toolbox itself |
| `index.html` | The install page |
| `CHANGELOG.md` | What changed in each version |
| `control.json` | Messages and off switches for every copy, edited on GitHub (see HANDOFF.md) |
| `HANDOFF.md` | How to look after the Toolbox: releasing, rolling back, fixing, moving it |
| `next/toolbox.js` | The next version, for a tester or two before everyone (see HANDOFF.md, part 4) |
| `.github/workflows/tests.yml` | Runs the tests on GitHub for every change (on both copies) |
| `.github/workflows/promote.yml` | 🚀 Promote next to everyone (a button in GitHub's Actions tab) |
| `.github/workflows/rollback.yml` | ⏪ Roll back: puts `toolbox.js` back one change (a button in GitHub's Actions tab) |
| `tests/` | Automatic checks (see above) |
| `LICENSE` | MIT License |

## Notes

- The Toolbox only works in your own browser while you're signed in to ServiceTitan. It doesn't collect or send any data anywhere.
- Notes never saves a note by itself; you always click **Add Note** in ServiceTitan.
- Tech Messages only sends on its own in Auto-send mode, after you confirm.
- Business Unit only saves jobs after you confirm, and checks each one afterwards.
- Customer Texts only sends on its own in Auto-send mode, after you type how many customers it will text. 📥 Check replies never sends anything, and only confirms appointments after you press Confirm. 📲 Offer times shows every text before it goes, and never books a job: 📥 Check replies to offers only reads.
- 📋 Quick Job Info keeps a little in this browser (IndexedDB): the holds it has seen on the Hold list, the summaries and notes' key sentences of jobs looked up, and any CSV you add, for the 🔮 chances. No phone numbers or emails. Nothing is sent anywhere, and 🗑️ Forget what it kept wipes it. A customer's history is read fresh each time, never stored. It never reads a conversation with an unread reply.
- Not affiliated with or endorsed by ServiceTitan.

## License

MIT. See [LICENSE](LICENSE).
