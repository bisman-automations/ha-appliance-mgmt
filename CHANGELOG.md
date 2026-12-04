# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.2.5] - 2026-12-04

### Fixed

- **A short dropout no longer ends a running cycle.** When an appliance went unavailable for a moment in the middle of a cycle (a cloud reconnect or a Wi-Fi blip), Appliance Mgmt treated the cycle as over: it sent the final notification and ended the Live Activity while the appliance was still running. A cycle now waits up to 10 minutes for the appliance to come back before it ends.

## [2.2.4] - 2026-12-01

### Fixed

- **The phone repair passes Home Assistant's checks.** A repair you can fix shows its explanation on the fix step, so the separate description 2.2.3 added (which Home Assistant's checks reject) is gone; the fix step now explains what's wrong as well as what to pick.

## [2.2.3] - 2026-12-01

### Fixed

- **Fix a phone that can't get alerts from its repair.** The "can't send to" repair now has a **Submit** step where you pick the phone to send to instead. It takes the old phone's place, also for alerts nobody dealt with, and the appliance picks it up straight away. Leave it empty to just stop sending to the old phone.
- **A deleted phone is named plainly.** When the phone has been removed from Home Assistant, the repair says "a phone that's no longer in Home Assistant" instead of showing a long ID.
- **The repair goes away when the phone does.** Taking a phone out of an appliance's settings now clears its repair, instead of leaving it behind.

## [2.2.2] - 2026-11-27

### Changed

- **The dashboard opens faster.** Your browser now keeps the Appliance Mgmt dashboard's script instead of downloading it again every time you open the page. After an update it loads the new one, as before.
- **Idle appliances rest.** Every appliance used to check itself once a minute, and every fridge and door every 15 seconds, even with nothing going on, updating its sensors each time. Now a washer, dryer, dishwasher or oven only checks on the clock while a cycle runs, a delayed start counts down, a laundry reminder is still to come or the cooktop is on, and a fridge or door only while a door is open. Everything else still reacts the moment the appliance reports a change. **Cycles this week** still counts down on its own when a cycle drops out of the day or the week.
- **Quieter fridge, filter and probe checks.** The water filter, refill and meat probe checks no longer run on a timer at all (they follow their sensors), the fridge and freezer temperature check runs on the clock only while a zone is too warm, and the oven's kitchen timer updates the status sensor only when its minutes change.
- **Lighter fridge trends.** The dashboard read the whole last day of fridge temperatures and door history again every five minutes. It now reads the day once and afterwards only what changed since its last look.

## [2.2.1] - 2026-11-15

### Changed

- **A lighter dashboard.** The Appliance Mgmt dashboard used to redraw every appliance card, drawing and all, whenever anything in Home Assistant changed. It now redraws only when one of that appliance's own sensors changes.
- **Quiet when nobody's looking.** In a hidden browser tab or on a switched-off screen, the dashboard stops refreshing and stops reading fridge history, and catches up once when it's seen again.
- **Idle monitors rest.** The cooktop, leak and blocked-vent checks used to start work every 30 to 60 seconds. They now only run their timed check while there's something to watch: the cooktop is on, a sensor is wet, the vent is blocked, or an alert still has to be cleared.

## [2.2.0] - 2026-11-14

### Added

- **Pick how each appliance is drawn.** **Change the drawing** in a card's **⋯** menu shows every drawing for that kind of appliance, drawn as it is right now. Washers: front load or top load. Dryers: front load or stacked on a washer. Dishwashers: built-in or drawers. Ovens: range, wall oven or double wall oven. Fridges and freezers: French door, side by side, top freezer, bottom freezer, fridge only, upright freezer, chest freezer or mini fridge. Doors: a door, a garage door or a sliding door. Each one moves like the others: a chest freezer's lid lifts, a garage door rolls up, a top-load washer's drum turns under its glass lid.

### Changed

- **Freezers look like freezers.** Until you pick a drawing, a fridge whose name says freezer (or that only has a freezer temperature) is drawn as an upright freezer, one whose name says chest as a chest freezer, and a door whose name says garage as a garage door.

## [2.1.0] - 2026-11-14

### Added

- **Every appliance is drawn, and the drawing moves.** Each card on the dashboard shows a drawing of the appliance in its color that follows what it's doing: the drum turns while a washer or dryer runs, the oven window glows and pulses while it preheats, the burners light up while the cooktop is on, a dishwasher bubbles, and a fridge, freezer or door swings open when it's open. Readings sit right on it: time left on the display, the oven's temperature on the glass, and the fridge and freezer temperatures on their doors, outlined in red when too warm.
- **A tidier card.** Update Live Activity, Mute for today, Recent cycles and the device page are now in the card's **⋯** menu.
- **Progress for every running appliance.** Appliances that don't report their progress get a progress bar estimated from their usual cycle length.
- **Done, still full.** The card says **Done, still full** or **Move it to the dryer** while a finished load is still inside (and **Clean dishes inside** for a dishwasher), with how long it's been waiting. Those appliances now count as needing attention.
- **Upkeep reminders.** Run a tub clean, clean the dryer vent, clean the dishwasher filter, clean the oven, and replace the fridge's water filter and clean its coils: each shows on the card when it's coming up or due, with a **Done** button. Filter reminders are left out when the appliance reports its filter itself.
- **Fridge and freezer trends.** Their temperatures over the last 24 hours, with the too-warm limit, and how many times the doors were opened today and for how long (doors show their opens too).
- **Cycles per day.** A small chart of the last week's cycles; tap a day to see its cycles.
- **Mute for today.** From the ⋯ menu: no regular alerts and no Live Activity for that appliance until midnight. Critical alerts (a water leak, a fridge too warm, a door left open, the cooktop left on, a blocked dryer vent) still come through.
- **Energy per cycle.** Pick a smart plug's power or energy sensor, and optionally the price of a kWh, under **Configure** → **Energy**. Each finished cycle then shows the energy it used and what it cost.

### Changed

- **The sidebar page is now called Appliance Mgmt** (it was Appliances). Its address stays the same, so bookmarks and notification links still work.

### Removed

- **Appliance pictures.** Uploading a picture is gone now that every appliance is drawn. Pictures uploaded before are deleted when you update.

## [2.0.2] - 2026-11-14

### Changed

- **Renaming an entity keeps it running.** From Home Assistant 2026.11, when you change one of this integration's entity IDs, the entity moves to its new ID in place instead of being removed and added again, as Home Assistant now expects. Everything keeps working the same.

## [2.0.1] - 2026-11-13

### Fixed

- **Upgrading from Appliance Live Activity, step by step.** The Marketplace won't update across the rename, and it won't remove Appliance Live Activity while your appliances are set up. Don't press **Delete and uninstall** when it offers it: that deletes your appliances. Instead, put Appliance Mgmt in place by hand once and restart, as the README's **Upgrading from Appliance Live Activity** section shows; everything then moves across by itself. From a terminal with access to your configuration folder (for example the Terminal & SSH add-on):

  ```sh
  cd /config/custom_components
  mkdir appliance_mgmt
  curl -L -o /tmp/appliance_mgmt.zip https://github.com/bisman-automations/ha-appliance-mgmt/releases/latest/download/appliance_mgmt.zip
  unzip /tmp/appliance_mgmt.zip -d appliance_mgmt
  rm -r appliance_live_activity
  ```

  Then restart Home Assistant. In the Marketplace, **Remove** Appliance Live Activity and **Download** Appliance Mgmt, so it offers you updates from now on.

## [2.0.0] - 2026-11-13

### Changed

- **Appliance Live Activity is now Appliance Mgmt.** It does more than Live Activities now (alerts, reminders, the Appliances page), so the name, the repository (`ha-appliance-mgmt`) and the integration (`appliance_mgmt`) changed. Search the Marketplace or HACS for **Appliance Mgmt**.
- **Everything moves across by itself.** On the first start, each appliance is set up again under Appliance Mgmt with the same name, settings, phones and picture, and its entities move with it: the same entity IDs, so history, statistics, dashboards and automations that use them keep working. A name or area you gave the device comes along too. The old Appliance Live Activity entries are then removed.
- **Remove the old folder first.** While the Appliance Live Activity folder is still installed, nothing moves (both would run and you'd get every alert twice). Remove Appliance Live Activity from the Marketplace or HACS, or use the repair **Remove the old Appliance Live Activity folder**, which deletes it for you, then restart.

### Removed

- **The `appliance_live_activity.update` action.** It's now `appliance_mgmt.update`. Automations and scripts that call the old action need the new name.

## [1.14.4] - 2026-11-13

### Changed

- **Smoother updates.** Each kind of entity now tells Home Assistant how many updates it can take at once, as Home Assistant recommends. Nothing changes in how anything looks or works.

## [1.14.3] - 2026-11-10

### Changed

- **Install from the Marketplace by searching for Appliance Live Activity.** Home Assistant 2026.11 renames HACS to the Marketplace, so the install steps start by searching the Marketplace. Searching HACS stays for Home Assistant 2026.10 and older, and adding the repository as a custom repository remains the fallback.
- **Ruff 0.17.4.** Linting uses the current Ruff release.

## [1.14.2] - 2026-11-04

### Fixed

- **Every appliance loads, and the Appliances page stays.** 1.14.0 registered the sidebar page once for each appliance, so Home Assistant rejected every appliance after the first and only one of them loaded. 1.14.1 registered the page at startup, then removed it when the last appliance was reloaded or removed and did not put it back. The page is now registered once for the whole time Home Assistant is running. Adding, reloading or removing an appliance no longer drops the page or stops the others from loading, and the page lists every appliance that is set up.

## [1.14.1] - 2026-11-02

### Fixed

- Panel is only registered once, before Panel was trying to register for eac appliance in the config.

## [1.14.0] - 2026-11-01

### Added

- **Appliances dashboard** in the sidebar. Every appliance gets a card with:
  - its picture or icon, and its state (Running, Paused, Delayed start, Done, Idle, or Open and Closed for doors);
  - what it's doing, with a progress bar, time left and when it'll be done;
  - anything that needs you: leaks, a blocked vent, the cooktop left on, low supplies, filters, a fridge or freezer too warm;
  - fridge and freezer temperatures, this week's cycles, the usual cycle length, and the last 10 cycles.

  Running appliances come first, then ones that need attention. You can search, filter and sort, and update an appliance's Live Activity from its card.
- **Appliance pictures.** Admins can add a picture of each appliance on the dashboard, from the phone's camera or photos, and change or remove it later.

## [1.13.0] - 2026-11-01

### Added

- **Matter, through Home Assistant Matter Hub.** Washers, dryers and dishwashers now have a **Power** switch, on while a cycle is running, paused or waiting to start. Map it in Matter Hub as a Dishwasher, Laundry Washer or Laundry Dryer. Matter apps such as Google Home or SmartThings then show the appliance and whether it's running, paused or stopped, and when a cycle finishes. GE appliances can't be started or stopped remotely, so turning the switch on or off is refused with a message.

### Changed

- **Status** for washers, dryers, dishwashers and ovens is now a list of fixed states: Idle, Delayed start, Running, Paused and Complete. They show translated in the UI, and Matter Hub can read them. The stored values are the same as before (`idle`, `running`, …), so automations that check them keep working.

## [1.12.2] - 2026-10-30

### Fixed

- **Keeps working on Home Assistant 2026.11.** The Live Activity device for an appliance that is linked to its own device is now set up in a way that still works when Home Assistant 2026.11 changes how device details are passed. Nothing changes for you on earlier versions.

## [1.12.1] - 2026-10-30

### Changed

- **Install from the Marketplace.** The README now explains how to install from the Marketplace that replaces HACS in Home Assistant 2026.11, with its own button. The HACS steps stay for Home Assistant 2026.10 and older, and an install you already have moves over by itself.

## [1.12.0] - 2026-10-28

### Changed

- **Requires Home Assistant 2026.8 or newer.** Linked devices, one config entry per device, are how an appliance and its Live Activity stay connected. Home Assistant 2026.7 is no longer supported.
- **Entity names follow the device, entity IDs stay short.** Status, Time Left, Probe Target, the cycle or door event and Update Live Activity are named for what they are, and Home Assistant shows the device name in front ("Kitchen Dishwasher Live Activity Status"). A newly created entity id is the appliance name plus that name: `sensor.kitchen_dishwasher_status`, `sensor.kitchen_dishwasher_time_left`. It is not `sensor.kitchen_dishwasher_live_activity_status`, and it is not the doubled `sensor.kitchen_dishwasher_live_activity_kitchen_dishwasher_status`. Entity IDs you already have are not changed, because the unique IDs did not change. Rename one in **Settings → Entities** if you want a different id.
- One-time repairs of an existing appliance (GE sensors learned since it was set up, a dishwasher filter that was stored as a supply, and options Configure used to wipe) run once when Home Assistant migrates the entry, instead of on every start.
- The README follows the same layout as the other bisman-automations integrations: a button that opens it in HACS, a button that starts setup, and troubleshooting steps for debug logs and diagnostics.
- Each release now includes `appliance_live_activity.zip` for installing without HACS.
- The changelog no longer keeps an Unreleased section.

### Fixed

- **Delayed start**: when the delay countdown reached 0 a moment before the washer started, the Live Activity briefly showed "Scheduled" without a start time.
- Reloading or removing an appliance cancels the pending removal of a "resolved" notification, and that timer is tied to the config entry so it cannot keep running after the appliance is gone.
- If setting up an appliance's entities fails part way, its listeners and timers are cancelled instead of being left behind.

### Security

- **Diagnostics redact personal data.** Downloaded diagnostics no longer include phone names, whether someone is home, notification services named after a phone, picture URLs (they carry an access token), or the phones and custom titles stored on the appliance. Appliance sensor ids and what the appliance is doing are still included, so a bug report stays useful.

### Removed

- Support for Home Assistant 2026.7.

## [1.11.0] - 2026-10-24

### Added

- **Oven light follows the oven**: pick a light in **Configure → Cooking →
  Oven light** and it turns on when the oven starts and off when the oven
  turns off. An on/off light or switch follows the oven; a setting with
  levels such as GE's Oven Light (Off / High / Dim) is set to High, and any
  level other than Off counts as on. A light that was already on, or that
  you turned off while cooking, is left alone, and a brief "unavailable"
  from the oven doesn't touch the light. Nothing happens until a light is
  picked.

## [1.10.1] - 2026-10-17

### Changed

- **Ready for Home Assistant 2026.12**: saving Configure now reloads the
  appliance through Home Assistant's built-in options reload instead of a
  config entry update listener. Home Assistant warns about an update listener
  combined with Reconfigure's save-and-reload and changes that behaviour in
  2026.12. The coordinator also passes its config entry explicitly.

## [1.10.0] - 2026-10-12

### Changed

- **Linked service entry**: the Live Activity device entry is marked as a
  service while retaining the shared identifiers and connections that keep it
  linked to the appliance under **Linked devices**.
- **Manual Live Activity refresh**: each appliance now has an **Update Live
  Activity** button to re-send the current activity after it has been
  dismissed from the notification center.

## [1.9.5] - 2026-10-10

### Changed

- **Linked devices instead of merged entities**: 1.9.4 put this
  integration's sensors on the GE (or other brand's) device, where they
  looked like helpers and nothing showed the device was tied to this
  integration. Each appliance now has its own device again — named
  "<Appliance> Live Activity" — that shares the appliance device's
  identifiers and connections, so on Home Assistant 2026.8+ each device page
  lists the other under **Linked devices** ("These devices share hardware
  with this device and are managed by other integrations"), like UniFi
  Network's client devices. Entities are moved onto it on the next start;
  entity IDs don't change. Renaming either device still renames the Live
  Activity, and tapping it still opens the appliance's page.

## [1.9.4] - 2026-10-09

### Fixed

- **Still two devices per appliance on Home Assistant 2026.9+**: since
  2026.9 a device belongs to a single integration, and the way 1.9.3 joined
  the appliance's device is deprecated there (it silently kept the separate
  device). The integration's entities are now *linked* to the appliance's
  device the way Home Assistant now asks for, which works on older versions
  too. On the next start the separate "Kitchen Oven" / "Kitchen Dishwasher"
  devices are removed and their entities moved over; entity IDs don't change.

## [1.9.3] - 2026-10-09

### Changed

- **One device per appliance**: instead of a second "Kitchen Oven" device
  *connected via* the GE one, this integration's sensors (Status, Progress,
  Time Left, Finishes At, cycle history, the Cycle event, Probe Target) are
  now added to the appliance's own device — the GE appliance, or for other
  brands the device the state sensor belongs to — the same way Home
  Assistant's own helpers attach to their source. Existing setups are moved
  over on the next start and the separate device is removed; entity IDs
  don't change, so dashboards and automations keep working. Appliances whose
  sensor isn't part of a device (e.g. a template sensor) keep a device of
  their own.

## [1.9.2] - 2026-10-09

### Fixed

- **Oven Live Activity stayed on after the oven was turned off** (used
  without a cook timer). Ending a Live Activity is a silent push iOS doesn't
  always act on, so it stayed on the last cooking state. Now the Live
  Activity first updates to **Off** ("Oven off · cooked 45 min") and is ended
  a minute later; turning the oven back on within that minute carries on with
  the same activity. Washers, dryers and dishwashers stopped before finishing
  show **Stopped** the same way.

## [1.9.1] - 2026-10-09

### Added

- **Linked to the appliance**: this integration's device now shows as
  *Connected via* the appliance, so the two device pages link to each other —
  the GE appliance for GE setups, or for any other brand the device the
  state sensor belongs to (e.g. an LG or Samsung washer, or a door's contact
  sensor). It also starts out in the appliance's area (an area you've already
  chosen is kept), and tapping a notification opens the appliance's page.
  Existing appliances are linked on the next start.

### Fixed

- **Critical alerts could stay on screen after the problem was fixed**
  (cooktop turned off, door closed, dryer vent cleared). They were removed
  with a silent "clear" push, which iOS may handle late, not at all, or before
  an alert sent seconds earlier. They're now replaced with a quiet "✅ Cooktop
  off" / "✅ closed" / "✅ vent clear" notification, which is removed two
  minutes later.
- **Fridge / door Live Activity stuck**: closing and reopening the door
  within the minute "Closed" shows left the Live Activity up for good. A
  reopen now updates the same Live Activity right away, and the next close
  ends it as usual.
- GE fridges: alerts name the door that's open ("Fridge Right Door") instead
  of also listing the overall "Door" sensor.
- Snoozing a door alert replaces it with "🔕 alert snoozed" instead of a
  silent clear.

## [1.9.0] - 2026-10-08

### Added

- **One notification per laundry load**, named after the wash cycle, that
  stays in Notification Center after the Live Activity is gone:
  - Washer done: "✅ Towels: washed — Laundry Room Washer finished the
    Towels cycle. Load it into the dryer."
  - When that load finishes drying, the same notification becomes
    "✅ Towels: load complete — Your Towels load has been washed and dried.
    Please take care of it."
  - Each load has its own notification, so two loads (towels drying while
    darks wash) never replace each other. Loads go into the dryer in the
    order they were washed.
  - Something dried on its own: "✅ Delicates: dry".
  - *Unloaded* on the dryer's notification removes it.

## [1.8.2] - 2026-10-07

### Changed

- Settings only show for the appliances they apply to:
  - **Leak sensors** for washers, dishwashers and fridges (not ovens, dryers
    or doors).
  - **Speaker announcements** only when there's something to announce —
    leaks, a cooktop, the dryer vent or a door left open.
  - **Quiet hours** not for plain doors (their alerts are all critical or
    Live Activities, which never wait).
  - A setting you already use stays visible.
- **Live Activity titles**: the shared washer + dryer Live Activity now shows
  the name of whichever is running ("Laundry Room Washer", then "Laundry Room
  Dryer") instead of "Laundry". Set one title for it under the washer's
  Configure → Laundry, or a title for any appliance under Configure → Live
  Activity title & icon. Titles also follow the appliance if you rename its
  device in Home Assistant.

### Fixed

- **Two loads at once**: a new wash while the last load is drying no longer
  fights the dryer over one Live Activity. Each load keeps its own: the
  second appliance to start gets a Live Activity of its own, and the dryer
  takes over the right load's activity when it's moved in.
- Fridges and doors no longer get a Progress sensor (it was disabled anyway).
- Setting up a fridge by hand now also asks for the fridge / freezer
  temperature and ice bucket sensors.

## [1.8.1] - 2026-10-07

### Fixed

- **Configure didn't save** (1.7.0, 1.8.0): settings inside the grouped
  sections (Laundry, Cooking, Leak sensors, Quiet hours…) weren't shown or
  saved by the Home Assistant frontend, and saving could wipe pickers in
  those sections. Sections now show your saved values and save normally.
- Sensors that setup had found and that were wiped this way (leak sensors,
  dryer, dryer start button, supplies, filter, blocked vent) are restored
  automatically. Settings you picked yourself (speakers, text-to-speech,
  quiet hours, escalation phones and lights) can't be recovered — please
  set them again in Configure.

## [1.8.0] - 2026-10-07

### Added

- **Only alert people who are home** (Configure, off by default): Done
  alerts and reminders go only to phones whose owner is home, by the
  Companion app's location; if nobody is home, everyone gets them. Live
  Activities and critical alerts always go to everyone.
- **Dishwasher "ready to unload"**: when the dishwasher reports clean dishes,
  the Live Activity shows "Dishes Clean · ready to unload" and stays up until
  the door opens. GE's clean sensor is found automatically.
- **Cycle events** for automations: an event entity per appliance —
  `started`, `scheduled`, `finished` (with how long it ran) and `cancelled`
  for appliances, `door_left_open` and `door_closed` for fridges and doors.
- **Cycle history**: *Cycles This Week* (with today and last 30 days) and
  *Average Cycle* (last 10 cycles) sensors.
- **Repairs**: Settings → Repairs shows when a phone can no longer receive
  alerts (e.g. renamed in the Companion app) or a sensor an appliance uses
  no longer exists. Issues clear themselves once fixed.
- **Download diagnostics** on each appliance for bug reports.

## [1.7.0] - 2026-10-06

### Added

- **Grouped settings**: setup and Configure are split into sections —
  Laundry, Cooking, Fridge & freezer, Escalation, Appliance health, Leak
  sensors, Speaker announcements, Quiet hours and Icon — with the less-used
  ones collapsed.
- **Reconfigure** (⋮ on the appliance → Reconfigure): change the sensors an
  appliance uses after setup, or have the GE sensors found again, without
  deleting it.
- **Quiet hours**: set a start and end time and regular alerts — Done,
  laundry reminders, refills, filters — wait until quiet hours end (only the
  latest of each is delivered, and anything dealt with overnight is
  dropped). Live Activities, critical alerts and cooking alerts (preheated,
  kitchen timer, probe) still come through.
- **Dryer unload reminder**: 30 minutes after the dryer finishes, "Unload the
  dryer" — repeated once — until the dryer door opens or you tap
  **Unloaded** (also on the dryer's finished alert). On by default; set the
  time to 0 in Configure → Laundry to turn it off.
- **Fridge / freezer too warm**: a critical alert when the fridge or freezer
  stays above its limit (45 °F / 7 °C and 15 °F / -9 °C by default) for 30
  minutes — a door left ajar or a power cut — repeated hourly, then "back to
  normal". GE fridges' temperature sensors are found automatically.
- **Ice bucket full** notification (off by default — a full bucket is the
  ice maker's normal resting state).

## [1.6.1] - 2026-10-06

### Changed

- **Dishwasher filter** has its own **Filter sensor** field instead of being
  picked with the refill supplies. GE dishwashers' "Reminders Clean Filter"
  is found automatically, and you get a "clean the filter" reminder when it
  turns on. If you'd added it to the refill supplies in 1.6.0, it's moved to
  the Filter field for you.
- Clearer labels for the refill reminder fields.

## [1.6.0] - 2026-10-06

### Added

- **Oven kitchen timer Live Activity**: a timer set on the oven gets its own
  Live Activity counting down on the phone, then a time-sensitive "Timer
  done" alert. Cancelling the timer just ends it.
- **Meat probe Live Activity**: while the probe is plugged in, its
  temperature climbs on a Live Activity. Set a target with the new
  **Probe Target** number entity (GE ovens don't report the one set on the
  oven) to get "128°F → 145°F" with a progress bar and an alert when it's
  reached.
- **Double ovens**: GE double ovens are set up one oven at a time (upper /
  lower), each with its own Live Activity, timer and probe. The cooktop is
  alerted once, by the upper oven.
- **Dryer wrinkle tumble**: when a dryer finishes into extended tumble, the
  Live Activity shows "Dry Complete · tumbling to prevent wrinkles" and
  stays up until the door opens.
- **One Live Activity per laundry load**: the washer and dryer share a
  "Laundry" Live Activity — washing → "move to the dryer" → drying → done —
  instead of two. Opening the washer door keeps it up so the dryer can take
  it over. On by default for washers with a dryer; can be turned off in
  Configure.
- **Blocked dryer vent**: critical alert (a fire risk) while GE reports a
  blocked vent, repeated every 30 minutes, removed when it clears.
- **Refill reminders**: after a cycle, one notification listing what's
  low — washer detergent tank, dishwasher pods / rinse aid, dryer sheets.
  Each is mentioned once until it's refilled.
- **Fridge water filter**: a reminder when the filter needs replacing or has
  expired, and a critical alert if it reports a leak.
- GE appliances set up with an earlier version pick up the new sensors
  automatically.
- Status sensor attributes: `kitchen_timer_minutes`, `probe_temperature`,
  `probe_target`, `vent_blocked`.
- README: **Add to HACS** and **Add integration** buttons.

## [1.5.0] - 2026-10-06

### Added

- **Delayed start Live Activity**: when a washer, dryer, dishwasher or oven
  is waiting on a delayed start, a Live Activity shows "Scheduled · Delayed
  start · starts at 3:45 PM" with a countdown to the start, then turns into
  the normal cycle countdown when it starts (or ends if the delay is
  cancelled). GE delay sensors are found automatically (also for appliances
  set up with an earlier version). Can be turned off in Configure.
- **Buttons on alerts** (on the notification, not the Live Activity — iOS
  doesn't allow buttons on Live Activities):
  - **Start dryer** on the washer's finished alert and move-the-laundry
    reminder: presses the dryer's start button. If the dryer's Remote Start
    isn't on, you get a notification saying so instead. The GE dryer's start
    button is found automatically.
  - **Laundry moved**: stops the reminders and removes the finished alert and
    Live Activity.
  - **Silence until dry** on leak alerts: stops the repeats and announcements
    until the sensor is dry; a new leak alerts again.
  - **Snooze 10 min** on fridge / door critical alerts: pauses the critical
    alerts while the door stays open (the Live Activity stays). The snooze
    length is in Configure; 0 removes the button.
- Status sensor: `delayed` state with a `starts_at` attribute, and a
  `snoozed_until` attribute for doors.

## [1.4.0] - 2026-10-06

### Added

- **Oven preheated alert**: a time-sensitive "Kitchen Oven preheated — it's
  at 350°F, ready to cook" when the oven reaches its set temperature. While
  preheating, the Live Activity shows "Preheating · 275°F → 350°F" with the
  progress bar filling as it heats (updated in 10 % steps so iOS doesn't
  throttle it); once cooking it shows the set temperature. The alert is
  removed when the oven turns off. GE ovens' set-temperature entity is found
  automatically; can be turned off in Configure.
- **Water leak alerts** for any appliance: a critical alert the moment a leak
  sensor detects water, plus an optional speaker announcement, repeated every
  5 minutes until it's dry, then replaced with "leak cleared". Leak sensors
  named after the appliance (e.g. "Kitchen Dishwasher Leak Sensor") are
  picked automatically during GE setup; any moisture sensor can be added.
- **Move-the-laundry reminder** for washers: 15 minutes after a wash
  finishes, a time-sensitive reminder repeats every 15 minutes (up to 3
  times) until the washer door is opened or the dryer starts. The GE dryer is
  found automatically. Set the delay to 0 to turn it off.
- Speaker announcement settings are now available for every appliance.
- Status sensor attribute `leak_detected`.

### Fixed

- Oven "Delayed Start" is treated as idle.
- Clearing an optional picker (leak sensors, speakers, dryer…) in Configure
  now actually removes it instead of falling back to the value found at setup.

## [1.3.1] - 2026-10-06

### Fixed

- **Finished Live Activity didn't clear** after the dismiss delay. After a
  cycle ended, an unrecognised appliance state (e.g. a GE dishwasher showing
  "Control Locked") was treated as a new cycle, which switched the activity
  back to "running" and cancelled the dismissal. Unrecognised states now only
  start a cycle when a timer is actually counting down; during a cycle they
  still count as running.
- **Icon color picker showed black** under Configure for appliances set up
  before 1.2.1 (stored as hex). It now shows the saved color.

## [1.3.0] - 2026-10-06

### Added

- **Tap to open**: tapping a Live Activity or any alert opens the appliance's
  device page in the Home Assistant app — the GE appliance itself (with its
  controls) for GE setups, otherwise the appliance's device in this
  integration. Works on iOS Live Activities and on Android notifications.
- **Time Left** sensor (minutes, duration) and **Finishes At** sensor
  (timestamp) for washers, dryers, dishwashers and ovens — for dashboards and
  automations. Time Left is 0 and Finishes At is unknown when nothing is
  running; Finishes At is unknown while paused.

## [1.2.2] - 2026-10-06

### Added

- Integration icon (light and dark) in `custom_components/appliance_live_activity/brand/`,
  shown by Home Assistant 2026.3+ in Settings → Devices & services and on the
  integration's devices.

## [1.2.1] - 2026-10-05

### Changed

- **Icon color** is now a color picker in setup and **Configure** instead of
  a hex text field. Existing hex values keep working and show up in the
  picker.
- The **Notification tag** field was removed from setup; it's generated
  automatically and no longer repeats the appliance type
  (`kitchen_refrigerator` instead of `refrigerator_kitchen_refrigerator`).

## [1.2.0] - 2026-10-05

### Added

- **Door monitoring** for refrigerators / freezers: after a door has been
  open 30 s, a Live Activity counts up how long it's been open. After 5
  minutes it turns red and **critical alerts** repeat every minute until the
  door is closed. On close the alerts are removed and the Live Activity shows
  "Closed · was open N min" for a minute, then ends. GE fridges get every door
  (fridge left/right, freezer) automatically.
- **Door** appliance type for garage, patio, gate and other doors, using the
  same flow.
- **Escalation** for doors: after N critical alerts, extra phones get the
  alerts, speakers announce it, and chosen lights turn red (restored on close).
- **Cooktop left-on alerts** for ovens (from the "Critical Gas Cooktop Left
  On Alert" blueprint): critical alert after 30 min with an **Acknowledge**
  button, repeating every 15 min, optional speaker announcement, removed when
  the cooktop turns off. GE ovens' cooktop sensor is found automatically.
- Options for all door and cooktop timings, escalation and announcements.

### Changed

- Everything lives in the integration: the repo no longer ships blueprints,
  and the blueprint installer was removed.

## [1.1.0] - 2026-10-05

### Added

- **GE Home Appliances (SmartHQ) automatic setup**: pick the GE device and
  its state, sub-cycle, cycle, time-remaining, end-of-cycle, door and oven
  temperature entities are discovered automatically.
- Native countdown on the phone (`chronometer` / `when` / `when_relative`).
- "Finished" handling: *Done* state, optional time-sensitive alert, and the
  Live Activity is ended when the door opens or after a configurable delay.
- Optional end-of-cycle and door entities for manually configured appliances.
- Options: finished alert and dismiss delay.
- Tests and a CI workflow (hassfest, HACS validation, pytest).

### Changed

- Requires Home Assistant 2026.7+ (Live Activities support).

### Fixed

- **Notifications were never sent**: phones were looked up by notify
  *entities*, but the Companion app registers `notify.mobile_app_<name>`
  services. Phones are now resolved by device name.
- The *Done* notification was re-sent every minute while an appliance sat
  in its completed state.
- Running updates were sent every minute. Updates are now sent only when
  something changes or the time estimate drifts more than 3 minutes, so iOS
  no longer throttles them.
- Remaining time in hours (GE dishwashers / ovens) is converted to minutes.
- State matching is case-insensitive; "Pause" also matches "Paused", and
  unrecognised running states (e.g. GE's "Cycle Active") count as running.
- Ovens: turning the oven off is no longer reported as "complete" unless a
  cook timer had run out.
- Options flow compatibility with current Home Assistant (no longer sets
  `config_entry` itself).

## [1.0.0] - 2026-07-30

Initial release.

- Config-flow based setup: pick an appliance type, its entities, and which
  phones get notified -- no YAML editing required.
- Five appliance plugins: washer, dryer, dishwasher, oven, refrigerator.
- Generic coordinator ported from the original `applianceminder.yaml`
  blueprint.
- Persists total cycle length across HA restarts (no `input_number` helper
  needed).
- Status and Progress sensors per appliance for dashboards.
- `appliance_live_activity.update` service for forcing a manual refresh.

[2.2.5]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v2.2.4...v2.2.5
[2.2.4]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v2.2.3...v2.2.4
[2.2.3]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v2.2.2...v2.2.3
[2.2.2]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v2.2.1...v2.2.2
[2.2.1]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v2.2.0...v2.2.1
[2.2.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v2.1.0...v2.2.0
[2.1.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v2.0.2...v2.1.0
[2.0.2]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v2.0.1...v2.0.2
[2.0.1]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v2.0.0...v2.0.1
[2.0.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.14.4...v2.0.0
[1.14.4]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.14.3...v1.14.4
[1.14.3]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.14.2...v1.14.3
[1.14.2]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.14.1...v1.14.2
[1.14.1]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.14.0...v1.14.1
[1.14.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.13.0...v1.14.0
[1.13.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.12.2...v1.13.0
[1.12.2]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.12.1...v1.12.2
[1.12.1]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.12.0...v1.12.1
[1.12.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.11.0...v1.12.0
[1.11.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.10.1...v1.11.0
[1.10.1]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.10.0...v1.10.1
[1.10.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.9.5...v1.10.0
[1.9.5]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.9.4...v1.9.5
[1.9.4]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.9.3...v1.9.4
[1.9.3]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.9.2...v1.9.3
[1.9.2]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.9.1...v1.9.2
[1.9.1]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.9.0...v1.9.1
[1.9.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.8.2...v1.9.0
[1.8.2]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.8.1...v1.8.2
[1.8.1]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.8.0...v1.8.1
[1.8.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.7.0...v1.8.0
[1.7.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.6.1...v1.7.0
[1.6.1]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.6.0...v1.6.1
[1.6.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.5.0...v1.6.0
[1.5.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.4.0...v1.5.0
[1.4.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.3.1...v1.4.0
[1.3.1]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.3.0...v1.3.1
[1.3.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.2.2...v1.3.0
[1.2.2]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.2.1...v1.2.2
[1.2.1]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.2.0...v1.2.1
[1.2.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/bisman-automations/ha-appliance-mgmt/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/bisman-automations/ha-appliance-mgmt/releases/tag/v1.0.0
