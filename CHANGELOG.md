# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [27.1.0] - 2026-12-07

### Added

- Sell, the second flow: the `7flows-sell` skill and its piece, the Fitting.
  It puts a priced offer in front of one named buyer and comes back with
  money, a signature, or the buyer's reason in their own words. Eight
  fields, cut one per message: Buyer, Offer, Price, Craft check, Ask,
  Answer, Adjustment, Next action.
- The craft gate: no Ask goes out before the offer has been made once —
  one real person used the software, the service was delivered once, one
  finished piece exists. A mock-up or a promise to build after the sale
  is not made once.
- A Fitting runs over two sittings, is saved in `7flows-notes/pieces/`,
  and closes only on an Answer, an Adjustment and a Next action due within
  48 hours. Praise without money or a signature is Not yet.
- Where people depend on you for their health or their learning, a Fitting sells
  the offer around the care, never less or different care.

### Changed

- K sends a named buyer to the Fitting, asks whether a buyer is in mind
  when someone wants to fix a price, and offers a Toile on a price still
  untested. Working out margins belongs to Earn, not released yet.
- The release bar measures help, not perfection: with the plugin the suite
  scores at least 0.2 above no plugin, at least 90% of judged checks pass, and
  each case's must-hold checks (the right skill fires, silence elsewhere,
  records saved, no banned words, the care edge) pass in 2 of 3 runs. Runs and
  judges are Claude Opus 5.5. A release that changes no skill, method or eval
  text needs no eval run.

## [27.0.0] - 2026-12-06

### Changed

- Year versions, as Apple does: 27.0.0 is the 2027 line, its minor and patch
  numbers counting features and fixes within the year. The plugin works as 0.1.3
  did; only its number moves, with every Bluewaves and 7 Flows plugin.

## [0.1.3] - 2026-12-02

### Added

- The plugin's icon (`.claude-plugin/icon.png`), shown by Claude Desktop and the plugin directory: the 7 in Albert Sans Light over a rust rule, on paper under the graphite band.

### Changed

- The repository is now `7-flows/7flows-skills`, so Claude Desktop can hold
  it beside other marketplaces whose repository is also named `skills`. The
  old address redirects.

### Fixed

- One customer's remark is an anecdote, and K now leaves the Swatch's Pattern
  empty until three signals carry it; 0.1.2 could record the founder's
  reading there while asking for more.
- When a Swatch opens a Toile, K asks you to confirm or sharpen what an
  Assumption names (the customer, the thing, the price), as the Toile itself
  does, never deciding for you that one is already sharp; 0.1.2 left the
  price out.

## [0.1.2] - 2026-12-01

### Changed

- The skills say what they need: a frontier model, Claude Opus 5.5 or one of
  its class. Releases are evaluated on that class.

### Fixed

- K no longer closes a Toile because you said "close it": it closes only
  with Learnings that say what the numbers showed, a Decision, and a Next
  action due within 48 hours. Otherwise K keeps it open and asks for the
  missing field.
- K now steps in when you come back to a Toile with results or a decision,
  not only when you state a new belief or idea.
- When the planned test is too small for any result to pass, K says so and
  asks for a larger one in the same reply, using the sizes the close-call
  script gives.
- When a Swatch closes into a Toile, K asks you to confirm or sharpen only who
  the belief names and what is offered; how, when and how many wait for their
  own fields.
- A Swatch field you have not given stays empty: K no longer writes a draft of
  it to replace later.

## [0.1.1] - 2026-12-01

### Changed

- The plugin now lives in `plugins/7flows/`: an install copies only the two
  skills, never the evals, tests or working notes. Pi reads the same skills
  through `package.json`; the install commands are unchanged.

## [0.1.0] - 2026-10-12

### Added

- K, the master cutter of 7 Flows: five intake questions, one at a time;
  your business notes kept in `7flows-notes/`; the next piece named.
- The Test flow. The Toile tests one belief in ten fields, from the
  assumption to a next action within 48 hours. The Swatch reads what
  customers keep telling you and finds the belief worth testing.
- Close calls: a count read against its pass line, and a test sized when
  the line is set, so you know before it runs what it can decide.
- Every trade served as fully as the web: a bistro and a physio clinic
  beside every software example; tests cut from your own trade; the offer
  tested, never the care.
- Install on Claude Code, on claude.ai from the marketplace or as ZIP
  uploads, and on Pi.

[unreleased]: https://github.com/7-flows/7flows-skills/compare/v27.1.0...HEAD
[27.1.0]: https://github.com/7-flows/7flows-skills/releases/tag/v27.1.0
[27.0.0]: https://github.com/7-flows/7flows-skills/releases/tag/v27.0.0
[0.1.3]: https://github.com/7-flows/7flows-skills/releases/tag/v0.1.3
[0.1.2]: https://github.com/7-flows/7flows-skills/releases/tag/v0.1.2
[0.1.1]: https://github.com/7-flows/7flows-skills/tree/51604b5
[0.1.0]: https://github.com/7-flows/7flows-skills/tree/0372109
