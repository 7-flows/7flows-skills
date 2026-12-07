# Plan — 7 Flows Skills

Adapts at every batch boundary. The spec never moves.
Goal: slice 1 — a founder installs 7 Flows and runs the Test flow with K on
Claude Code, claude.ai and Pi (C1–C26). Slice 2 — a founder runs a Fitting with
K: one named buyer, a priced offer behind a hard craft gate (C8, C27–C37).
Architecture: the method is written once under `method/` (CC BY-SA); a build
step copies each skill's share into `plugins/7flows/skills/<name>/references/` (and
inlines its core into SKILL.md), so every skill folder stands alone (claude.ai copies only the
skill's own folder). The repo is the marketplace; its one plugin, `7flows`, is
plugins/7flows, the only folder an install copies. Evals stay at the root and
run locally at release on a staged copy; CI runs the free gates.
Constraints: skill frontmatter = the six spec fields, description ≤ 200
chars · plugin name `7flows`, skills `7flows` (K) and `7flows-test` ·
no top-level `bin/`, no hooks or agents · close-call rule = Wilson 90%.

Files:
- method/voice.md — K's voice rules and the banned-word list
- method/k.md — who K is, how K works a sitting, the intake
- method/notes.md — the notes folder: profile, piece records, open/closed
- method/flows.md — the seven flows and which are released
- method/test/toile.md — the Toile: ten fields, rules, quick Toile
- method/test/swatch.md — the Swatch: seven fields, rules
- method/test/close-calls.md — reading a result against the pass line
- method/sell/fitting.md — the Fitting: eight fields, the craft gate, the close
- plugins/7flows/skills/7flows-sell/SKILL.md — Sell flow: run a Fitting (hand-written)
- plugins/7flows/skills/7flows/SKILL.md — K: intake, routing, notes (hand-written)
- plugins/7flows/skills/7flows-test/SKILL.md — Test flow: pick and run a piece (hand-written)
- plugins/7flows/skills/*/{references/,LICENSE*} — generated, committed
- plugins/7flows/skills/7flows-test/scripts/close_call.py — Wilson 90% verdict and test
  size (stdlib, PEP 723); written here, not generated — it ships in the
  skill folder
- src/sevenflows/build.py — method/ → skills/ copy; `--check` fails on drift
- src/sevenflows/lint.py — frontmatter rules and banned words
- src/sevenflows/package.py — one ZIP per skill into dist/
- src/sevenflows/layout.py — where the plugin sits; `stage` copies it and evals/ into
  build/eval/7flows for `claude plugin eval` (cases must sit inside the plugin root)
- package.json — `pi.skills` points Pi at plugins/7flows/skills
- src/sevenflows/cli.py — `sevenflows build|lint|package|stage|release` entry point
- plugins/7flows/.claude-plugin/plugin.json, .claude-plugin/marketplace.json (root)
- evals/<case>/prompt.md, case.yaml, graders/*.md — behaviour cases
- LICENSE (Apache-2.0), LICENSE-METHOD (CC BY-SA 4.0), README.md, CHANGELOG.md
- .github/workflows/ci.yml — free gates on push

## State
2026-12-07 — Batch 6 closed (C8, C27, C28 ticked). Review (fresh eyes) found 12, all
fixed in 6c73321: fresh "fix my pricing" skipped no intake, examples broke their own
rules, a tautological test. Re-run after fixes, `--tag route --tag fitting`, 11 cases,
$10.63: 9 perfect; bakery and salon-price 2 of 3, each a rubric asking for "one
question" where the method says one field (076aa23, left for the full run). Batch 6 eval
spend: $26.
- Learned: write rubrics from the method's rule, not a tighter one of my own — three of
  four misses this batch were mine. `--case` and `--tag` intersect; repeated `--tag` adds.
Next: Batch 7 (C29–C34, C37).
2026-12-07 — Batch 7 closed (C29–C34, C37 ticked). Review found 10: records saved made
must-hold in the craft and not-yet cases, prompts matched to their profiles, the bare
recall question to ADR, untested clauses to Gaps. The 5.1 check had skipped unscored
`fired` (fixed, 44c665f). Re-runs after fixes: the four changed cases 1.00 each, no
shortfalls, $7.08. Batch 7 eval spend: $27.
- Learned: the runner's regex is JavaScript (`flags: i`, never `(?i)`); repeated `--case`
  keeps the last only — run cases one by one, or by tag.
Next: Batch 8 (C35, C36; the release, C22 and C24).
2026-12-06 — Batch 5: C22 amended (owner), and the release check, the rubric and the
docs follow it. 27.0.0's full run clears the new bar as it stands. Next: close Slice 1's
own gaps, then Sell (brainstorm).
2026-12-01 — packaging to the house standard (skills factory batch 4.1, ADR):
the plugin is plugins/7flows, evals run on `sevenflows stage`'s copy, Pi
reads package.json. No skill or method text changed; still 0.1.0 until the
next release. The release flow below is unchanged otherwise.
2026-12-01 — 0.1.1 full run (owner's terminal, 22 min, $20.09): 31 of 42
perfect, Δ +0.31, no errors; refused. Real slip, 3 of 3 runs: told
"Next action: next month… Close it.", K closed the Toile (once rewriting
"next month" as January 2027); toile-close-needs-decision closed on "it
went OK" twice. Same skill text passed in October: the current model
obeys "close it" over the 48-hour rule, which the method never stated as
a close gate. Fixed in toile.md (core): closes only with Learnings,
Decision and a 48-hour Next action; "close it" is a request, not the
check. Nine other cases fell short once each (judge or one-off slips).
2026-12-01 — `--tag toile` after the trigger and size-check fixes: 10 of 11
perfect; route-idea 1 of 3 on Sonnet 5.5 (skill unfired). Owner: the
skills require a frontier model (ADR). Version 0.1.2: 0.1.1 was bumped on
main before these fixes.
2026-12-01 — 0.1.2 released (v0.1.2, the first tag): two Opus full runs read
under C22, K's two Swatch slips fixed in the method, the last run 41/42 with
one misread, its re-run 1.00 ×3 (evals/readings/v0.1.2.md). The factory proved
a 0.1.0 install updates to it (C24). The batch 8 review then fixed the release
tool (no waiver path, dated CHANGELOG, re-stage keeps only results of its own
stamp) and the Swatch's Toile sharpening (customer, thing, price): graded
content under [Unreleased].
NEXT: the next release bumps to 0.1.3, moves build/eval/7flows/evals/results
aside, stages, and takes a full Opus run before it ships.
2026-10-11 — batch 3 reviewed and closed (3.1–3.3). Owner added C25
(size the test at the pass line) and C26 (every trade served as fully as
the web — "just as important"); seated as batch 4a, before release.
Owner calls: no "set aside" exit after TOO CLOSE for now; flows.md
one-liners approved (price under Sell).
4a.1 done (C25): `--tag toile` exit 0, 11 cases 1.00. 4a.2 done (C26):
full suite exit 0, 40 cases 1.00 with the plugin, mean Δ +0.30, $30.73
estimated. A bistro and a physio clinic sit beside every software example;
the Toile tests the offer, never the care.
Batch 4a reviewed: 4 important (the clinic example's own Toile was TOO
SMALL; C26 ticked while no trade case closed a Toile or a Swatch — my
ticking error, unticked until proven; the no-web-tools rule wasn't in the
method; the size grader didn't require the band), 7 minor — all fixed.
`--tag toile swatch trade` then the two new closes: 24 cases 1.00 with
the plugin. 4.1 done (C23): both licence texts in every skill folder and
ZIP; `sevenflows package` writes dist/<skill>.zip, each unzips to a valid
skill. 4.2 done (C4): the README's Pi steps, followed verbatim in a fresh
project (Pi 1.1.0, its default model Kimi K2.6 via OpenRouter), answer as
K with "What do you make or offer?". Pi needs no package.json: it finds
skills/ by convention; project packages load only once the project is
trusted (`pi -a` for one run, `/trust` to keep it). 4.3 built, not done:
`sevenflows release` refuses on every real run so far (partial, filtered,
stale, under 1.00); CI runs the six free gates (green). Owner amended C22
(re-run and read); the gate reads `--rerun` results and
evals/readings/v<version>.md. Eight full runs (2026-10-12), best 41 of 42;
each found real K slips, all fixed: three asks in one intake message, an
offer tacked on, a bistro asked its menu, "it went OK" filed as Learnings,
a PASS read as proof, a Swatch-opened Toile built on the Pattern not the
Action, the Sell hand-off not naming the Toile, intake-walk replaying
without K loaded. Run 8 hit the plan's usage limit mid-way — void. Open:
swatch-fires asked "where… and over what period?" (two asks) — fixed
(Source asked one part at a time); the gate now refuses errored sessions.
4.4: owner ran all four claude.ai checks (marketplace, ZIP upload — the
`license` line accepted — record handed over and resumed, no-code close
call) and reports all pass, 2026-10-12; transcripts for evidence/ still
to come, then tick C2, C3, C19. Final full run (2026-10-12 14:28 UTC):
38 of 42; three misreads (route-k, trade-care-refused, trade-toile-close-
bistro) and one slip (swatch-opens-toile held the Swatch open to confirm a
given field) — fixed in e938010, every Swatch case 1.00. Per C22 a new
full run is due. NEXT: owner's go on that run (~$36), then read, re-run,
log readings, dry-run, and the owner's go on the v0.1.0 tag. Paused at the
owner's request. A dated Next action ("by Friday") broke our own 48-hour rule
on a Monday — cases now use "today"/"tomorrow". Batch 2 reviewed and closed (2.0–2.3). Batch 1 closed
(1.1–1.3; C5, C7 ticked).
Owner: Hybrid chosen (ADR); batch 2 approved. 2.0 done (C1 ticked):
fresh install, headless run — no Read, no denials, ten fields in order.
2.1 done (C9, C13 ticked; C12 waits for a saved record in 2.3).
2.2 done (C10, C11, C15, C18, C20 ticked): `--tag toile` exit 0, six
cases 1.00 with the plugin, mean Δ +0.83, $3.00. The Test skill now
carries notes.md (it saves on its own); toile-no-read guards the Hybrid.
2.3 done (C12, C14, C16 ticked; C19 waits for its claude.ai edge in 4.4):
`--tag toile sittings` exit 0, twelve cases 1.00 with the plugin, $6.17.
The Toile now saves on the first field given (toile-quick regressed
when saving waited for a confirmed Assumption; fixed in one attempt).
Batch 2 reviewed: one critical (a raw eval transcript with the home path
was committed — removed in 8066245, now ignored; purged from history
by owner's call, force-pushed 2026-10-11), four important (C16 day 1
and C18's 48 hours unshown, C14 graded the fixture, lint missed -ise
forms), six minor. All fixed but one
minor (Gaps). `--tag toile sittings` exit 0: 14 cases 1.00, $7.67.
- Learned: a plugin skill's Read of its own references/ is refused under
  `claude -p` (prompted interactively); `allowed-tools: Read` makes the
  Skill call itself need approval — dead end (ADR). Evals grant Read, so
  they can't see this. Owner chose Hybrid (ADR) — task 2.0.
- Review: fixed CLI exit-code tests, lint YAML/missing-file findings, build
  basename clash + orphan sweep, UTF-8, Toile example vs C17. Not
  reproduced: description over-firing on a code belief (3/3 silent; kept
  as eval silent-bug-belief). Rejected: 1.2 "not met" — its done-line was
  met; C1 is the unticked one.
- Gate hygiene: never pipe a gate through tail without pipefail — a red
  ruff hid behind exit 0 once (amended before push).
- 3.1 done (C17 ticked): `--tag toile` exit 0, eight cases 1.00 with the
  plugin, $6.33. The close-call script lives in the skill's scripts/ (now plugins/7flows/skills/7flows-test/scripts/)
  (not src/ as planned): claude.ai and Pi get only the skill folder; tests
  load it by path, mypy covers it. Toile evals now pass `--allow-tools
  Write Edit Bash`. Two attempts on one failure: K offered a sharper test
  instead of the larger one C17 asks for; abstract wording didn't hold, a
  quoted sentence and the script's own "Propose:" line did. The Toile's
  example claimed 800 visitors would settle 4.5% vs 5% — it takes ~15,800.
- 3.2 done (C21 ticked): `--tag swatch` exit 0, three cases 1.00 with
  the plugin, $2.57, first attempt. The Test skill now carries both pieces
  and opens with "Choose the piece"; its description names customer
  feedback (199 chars). Seeds: _fixtures/profile-tiers.md (a salon
  booking tool with three tiers), swatch-tiers-sowhat.md.
- 3.3 done (C6, C8 ticked): `--tag route k silent` — all four C6 rows,
  C8 and C7's silent cases 1.00 with the plugin; `--tag k` exit 0, eight
  cases 1.00, $5.39. Price moved from Earn to Sell in flows.md (C8 says
  Sell). Regression, one attempt: the router's wider description fired on
  "pricing tiers confuse them" and called it Sell work — flows.md now
  keeps beliefs and signals with Test whatever their topic. intake-skip's
  judge read "which restaurant owners?" as a profile question — rubric
  now says sharpening the Assumption isn't one. Dropped cases: two
  descriptions opened on quotes again; tests/test_evals.py now parses
  every prompt's frontmatter. Gates run before an eval, never beside it.
- Batch 3 reviewed: no critical, five important (no-code fallback pointed
  at an unreadable reference; a Swatch could close with field 7 empty;
  the banned-word regex failed French "transformer"; C6/C8 proven only
  with a profile seeded; the pass-line sizing gap — owner delta, below),
  seven minor. All fixed but two owner calls (Gaps). Swatch fields 6 and
  7 swapped (Assumption touched before Action). Full suite after the
  fixes: 33 cases, 32 at 1.00 first time; intake-skip's judge needed its
  rubric to name the "who is it for?" collision (two attempts) → 1.00.
  Mean Δ +0.28, $24.16.
- Learned: a rubric that lists FAIL topics must say which look-alikes
  pass; abstract method wording loses to a quoted example sentence.
- Eval spend so far: ~$182 estimated at API prices — drawn from the Max
  plan's usage, not billed.
- Evals that write notes need `--allow-tools Write Edit` on the command
  line; `allowed_tools` in the case alone isn't a grant. Judge rubrics must
  say what isn't a failure (a preface "five questions, one at a time" was
  once misread as five questions).
- Eval cases: a case.yaml needs `schema_version: "1.1"` and `name`;
  seeded workspaces run only with `--scaffold`; `--case` keeps only the
  last value given (use a glob); `file_exists` can't see scaffolded files —
  grade them with `target: { source: file, path: … }`.
- `claude plugin eval` writes each resumed session into the case folder
  as `<session-id>.jsonl` — ignored now; never `git add -A` without a look.
- history_file cases: record a real `claude -p --plugin-dir` walk, then
  keep only user/assistant rows and replace machine paths — the raw
  transcript carries the home path and the system prompt (public repo).
- Evals since 2026-12-01: `staged=$(uv run sevenflows stage) && claude plugin
  eval "$staged" --runs 3 --trust-plugin --scaffold --allow-tools Write Edit Bash --keep-temp
  --model claude-opus-5-5 --judge-model claude-opus-5-5 --no-publish` (folders kept so every failure can be read) (a run without the grants
  cannot save a Toile: 27.0.0's first run, 2026-12-06, stopped partial; the runner refuses `--eval-dir ..` and symlinked roots, so
  stage copies). Stage refuses uncommitted plugins/, evals/, method/ and stamps
  the copy with HEAD's graded trees (evals/readings left out: written after the
  run); `release` takes only results from under build/eval/7flows whose stamp is
  HEAD's. Re-staging keeps earlier results only under an unchanged stamp; after a
  graded change it refuses until the old results are moved aside.
- Release order: bump plugin.json and date the CHANGELOG entry, commit and push,
  stage, run, read what fell short into evals/readings/v<version>.md for the owner,
  release. With no skill, method or eval change since the last tag, skip stage and
  run: `sevenflows release X.Y.Z` without --results. plugin.json is graded, so a bump after the run makes it
  stale; the tag carries the CHANGELOG as it is, so release refuses an undated one.
- Plugin version unchanged → `plugin update` keeps the old cache; a fresh
  check needs uninstall + install (bump the version at release).

## Batch 1 — walking skeleton: the Toile fires
- [x] 1.1 Toile source, build and lint (C14). Doc: agentskills.io/specification
      (frontmatter, layout); docs.astral.sh/uv (project scripts).
      Files: create method/test/toile.md, skills/7flows-test/SKILL.md,
      src/sevenflows/{build,lint,cli}.py, tests/test_build.py,
      tests/test_lint.py; modify pyproject.toml (script `sevenflows`,
      dev dep skills-ref).
      Interfaces: produces `sevenflows build [--check]` (exit 1 on drift),
      `sevenflows lint` (exit 1 on any finding); build manifest maps
      method files → skill folders.
      Done: `uv run sevenflows build --check` exit 0; `uv run agentskills
      validate skills/7flows-test` prints "Valid skill"; a test proves a
      seventh frontmatter key and a 201-char description both fail lint.
- [x] 1.2 Plugin and marketplace from one repo (C5, C1). Doc:
      code.claude.com/docs/en/plugins-reference, /plugins/marketplace-reference,
      /plugins/cli-reference#plugin-validate.
      Files: create .claude-plugin/plugin.json, .claude-plugin/marketplace.json;
      modify AGENTS.md Gates.
      Interfaces: consumes skills/ from 1.1; plugin and marketplace both
      named `7flows`, source `./`.
      Done: `claude plugin validate . --strict` exit 0; after pushing,
      `claude plugin marketplace add 7-flows/7flows-skills` and `claude plugin
      install 7flows@7flows`, `claude -p "I think freelance designers would pay $49
      a month for invoicing"` opens a Toile at the Assumption field.
- [x] 1.3 First evals (C7; seeds C6 row 1). Doc: code.claude.com/docs/en/plugin-evals.
      Files: create evals/toile-from-belief/{prompt.md,graders/fired.md},
      evals/silent-{poem,typeerror,pdf,peru}/{prompt.md,graders/silent.md}.
      Interfaces: grader `tool_used: Skill` matching `7flows-test`; silent
      cases use `min: 0, max: 0, arm: both`.
      Done: `claude plugin eval . --runs 3 --trust-plugin` exit 0.

## Batch 2 — K and the full Toile
- [x] 2.0 Hybrid build: essentials inline (C1). Doc: ADR 2026-10-11 Hybrid;
      code.claude.com/docs/en/skills (SKILL.md content).
      Files: modify src/sevenflows/build.py, method/test/toile.md (core
      markers), skills/7flows-test/SKILL.md (generated region),
      tests/test_build.py.
      Interfaces: produces `<!-- core -->…<!-- /core -->` in method files and
      `<!-- built from method/… — edit there -->` regions in SKILL.md; 2.1+
      consume both.
      Done: `build --check` fails on a hand-edited inline region; installed
      fresh from GitHub, `claude -p "I think freelance designers would pay
      $49 a month for invoicing"` names all ten fields' order without any
      Read being refused (stream-json shows no permission_denials) → tick C1.
- [x] 2.1 K: intake, voice, language (C9, C12, C13). Doc:
      code.claude.com/docs/en/skills (bundled files); pi.dev/docs/latest/skills.
      Files: create method/{k,voice,notes,flows}.md, skills/7flows/SKILL.md;
      modify src/sevenflows/build.py (manifest), src/sevenflows/lint.py
      (banned words read from method/voice.md);
      create evals/intake-{fresh,skip,french}/, evals/voice-no-flattery/.
      Interfaces: produces notes layout `7flows-notes/profile.md`,
      `7flows-notes/pieces/<YYYY-MM-DD>-<piece>-<slug>.md` with frontmatter
      `piece`, `status: open|closed`, `opened`, `closed`; consumed by 2.3.
      Done: `uv run sevenflows lint` exit 0 over skills/ and method/; evals
      intake-fresh (`file_exists: 7flows-notes/profile.md`), intake-skip,
      intake-french (French reply, English field names) pass with
      `claude plugin eval . --tag k`.
- [x] 2.2 The Toile at full cut (C10, C11, C15, C18, C20). Doc: method source
      core-x.md §Flow 1 (history); plugin-evals (llm graders).
      Files: modify method/test/toile.md, skills/7flows-test/SKILL.md;
      create evals/toile-{vague,pass-line-lock,close-needs-decision,quick}/.
      Interfaces: consumes notes layout from 2.1.
      Done: `claude plugin eval . --tag toile` exit 0; pass-line-lock case
      shows the refusal and the attempt under Learnings.
- [x] 2.3 Two sittings and records (C16, C19). Doc: plugin-evals
      (case.yaml `context`, seeded workspace, `file_exists`).
      Files: modify method/notes.md, method/test/toile.md;
      create evals/toile-{resume,two-open,record-saved}/ with seeded
      7flows-notes/ fixtures.
      Interfaces: consumes notes layout from 2.1.
      Done: `claude plugin eval . --tag sittings` exit 0; record-saved case
      finds a dated record with `status: closed`.

## Batch 3 — close calls, the Swatch, honest routing
- [x] 3.1 Close-call verdict (C17). Doc: NIST e-Handbook §7.2.4.1 (Wilson),
      §7.2.4.2 (sample size). Files: skills/7flows-test/scripts/close_call.py,
      method/test/close-calls.md, tests/test_close_call.py, evals/toile-close-call/.
      Done: pytest shows 9/200, 10/200, 0/30 vs 5% → too close; 25/200 →
      pass; 2/200 → miss; eval toile-close-call (seeded from
      evals/_fixtures, 9 of 200) passes with `--scaffold --allow-tools
      Write Edit`; `--tag toile` stays exit 0.
- [x] 3.2 The Swatch (C21; seeds C6 row 2). Doc: core-x.md §Flow 2
      (history); plugin-evals. Files: method/test/swatch.md,
      skills/7flows-test/SKILL.md, evals/swatch-{fires,anecdote,opens-toile}/.
      Done: `claude plugin eval . --tag swatch` exit 0.
- [x] 3.3 Routing (C6, C8). Doc: plugin-evals; code.claude.com/docs/en/skills
      (descriptions and triggering). Files: skills/7flows/SKILL.md,
      method/flows.md, evals/route-{idea,k,sell-unreleased}/.
      Done: `claude plugin eval . --tag route` exit 0, and every C6 row's
      case (seeded in 1.3, 3.2) passes in the same run. Also: put
      voice-no-flattery's banned-word regex on every k and toile case
      (Gap) and rerun `--tag k` exit 0.

## Batch 4a — the pass line sized, every trade
- [x] 4a.1 Size at the pass line (C25). Doc: NIST e-Handbook §7.2.4.1.
      Files: skills/7flows-test/scripts/close_call.py,
      tests/test_close_call.py, method/test/close-calls.md,
      method/test/toile.md, evals/toile-size-{pass,small}/.
      Interface: `close_call.py --plan TRIALS LINE` prints the smallest
      count that passes, the largest that misses, and the band between;
      says "too small" when no count can pass.
      Done: pytest shows 200 at 5% → 16 passes, 4 misses, 5–15 too close;
      150 at 20% → 39, 21; a size with no passing count → too small;
      `claude plugin eval . --case 'toile-size-*'` exit 0 — K states both
      numbers when the Pass line is written, and "too small" before a
      test that can't pass; `--tag toile` stays exit 0.
- [x] 4a.2 Every trade (C26). Doc: method/voice.md; plugin-evals.
      Files: method/test/{toile,swatch,close-calls}.md, method/k.md,
      method/notes.md, skills/*/SKILL.md, evals/_fixtures/profile-*.md,
      evals/trade-*/.
      Work: read every K and Test text for web-only words (page, visitor,
      sign-up, ticket, tier, churn); each example gets a non-web twin
      (the lunch set, a clinic's rebookings, a school's open day) or is
      made trade-neutral; the offer-not-care rule goes in the Toile's core.
      Done: tests/test_method.py fails if a core example table has no
      non-web example; `--tag trade` exit 0 with intake (bistro owner),
      a Toile from belief to Decision (lunch set), a close call (lunch
      covers), a Swatch (clinic: reviews and front-desk remarks), and
      care refused (a test that changes a treatment → a Toile on the
      offer instead); every trade case 1.00 with the plugin; the full
      suite stays exit 0.

## Batch 4 — distribution and release
- [x] 4.1 Licences and ZIPs (C23). Doc: claude.com/docs/skills/how-to
      (ZIP layout); spdx.org/licenses. Files: LICENSE, LICENSE-METHOD,
      src/sevenflows/package.py, tests/test_package.py.
      Done: each dist/<skill>.zip has `<skill>/SKILL.md` at its top level
      plus both licence texts.
- [x] 4.2 Install page and Pi (C4). Doc: pi.dev/docs/latest/packages.
      Files: README.md. Done: in a fresh project, the README's Pi steps
      followed verbatim make `pi -p "K, let's work"` answer as K.
- [ ] 4.3 Release gate (C22, C24). Doc: plugin-evals (exit codes,
      --threshold); keepachangelog.com; cli.github.com/manual/gh_release_create.
      Files: CHANGELOG.md,
      .github/workflows/ci.yml, src/sevenflows/release.py.
      Done: release refuses to tag on a failing eval; on green it tags
      vX.Y.Z and attaches one ZIP per skill.
- [-] 4.4 claude.ai acceptance (C2, C3, C19) — retired 2026-12-06: one engine everywhere (owner); C19 ticked on Claude Code's evals. Doc: support.claude.com articles
      13837440 (plugins) and 12512198 (custom skills). Done: transcripts of a paid-plan
      marketplace install and a ZIP upload, each opening a Toile, saved
      under evidence/; a third where K hands the record over as a file and
      a new chat with it attached resumes at the right field → tick C19.

## Batch 5 — the release bar measures help (C22 amended 2026-12-06)
- [x] 5.1 Release check to the new bar (C22). Files: src/sevenflows/release.py,
      src/sevenflows/cli.py, tests/test_release.py. Must-hold = every non-llm
      grader plus `offer-not-care`, at least 2 of 3 runs per case. Judged checks
      at least 90% across the suite. meanDelta at least 0.2. Shortfalls printed,
      not refused. Re-run, misread and waiver rules removed. No `--results` needed
      when `git diff <last tag> HEAD` touches no skill, method or eval text.
      Done: tests for each rule failed first, then passed. `release 27.0.0
      --dry-run` on the 27.0.0 full run is green bar the tag.
      Result: 249 tests pass. The 27.0.0 full run (02:16 UTC, $37.66) gets no
      refusals under the new bar: judged 99 of 102 (97%), Δ +0.32, and its
      three asks-assumption misses show as shortfalls.
- [x] 5.2 Opus judges, outcome rubrics. Files: PLAN eval command
      (`--judge-model claude-opus-5-5`); evals/*/graders/asks-assumption.md, then
      any judged rubric that grades wording over help. Done: `--tag` run on the
      changed cases, cost noted against the Sonnet runs.
      Result: only trade-swatch-close-clinic's asks-assumption graded wording
      (587d30b); the other 35 judged rubrics grade what the method asks. Its
      case run, Opus runner and Opus judge (23:05 UTC, $1.13): 1.00 with,
      Δ +0.44, asks-assumption 3 of 3. The Sonnet re-run on the old rubric
      got 1 of 3. Judging cost $0.15 against $0.04, about +$2 for a full run.
- [x] 5.3 Docs. README says the skills need Opus or an equal frontier model;
      CHANGELOG Unreleased notes the new bar.

## Batch 6 — walking skeleton: the Fitting fires (Slice 2)
- [x] 6.1 The Fitting's method and the Sell skill (C28). Doc: agentskills.io/specification
      (frontmatter, layout); code.claude.com/docs/en/skills; method/test/toile.md as
      the house pattern (core markers, field table, Saving).
      Files: create method/sell/fitting.md, plugins/7flows/skills/7flows-sell/SKILL.md,
      evals/fitting-day-one/{prompt.md,graders/}; modify src/sevenflows/build.py
      (MANIFEST "7flows-sell": ["sell/fitting.md", "voice.md", "notes.md"]),
      tests/test_build.py, method/notes.md (piece `fitting` in the record names).
      Interfaces: produces the skill name `7flows-sell` and the record
      `7flows-notes/pieces/<date>-fitting-<slug>.md` with the eight headings in
      C28's order; 6.2, 7.x and 8.1 consume both.
      Done: `uv run sevenflows build && uv run sevenflows build --check && uv run
      sevenflows lint` exit 0; `uv run agentskills validate plugins/7flows/skills/7flows-sell`
      valid; staged `claude plugin eval … --case fitting-day-one` (Opus runner and
      judge): the record holds eight headings in order, status open, Answer onward
      empty, ≥ 2 of 3 runs.
      Result (3409c88): fitting-day-one 3 of 3 perfect, Δ +0.56, $2.07. 256 tests.
- [x] 6.2 Sell released in the routing (C27, C8). Doc: method/flows.md (core);
      ADR 2026-12-06 Slice 2 (the boundary rule).
      Files: modify method/flows.md (Sell released; Earn the unreleased example;
      "fix my pricing" asks for a buyer), plugins/7flows/skills/7flows/SKILL.md
      (K's routing table and description), plugins/7flows/skills/7flows-test/SKILL.md
      (a named buyer → the Fitting), tests/test_flows.py; rename and rewrite
      evals/route-sell-unreleased → evals/route-earn-unreleased (C8), rewrite
      evals/route-sell-fresh (C27's edge); create evals/route-fitting-ines,
      evals/route-fitting-bakery, evals/route-toile-salon-price (tag `route`).
      Interfaces: consumes `7flows-sell` from 6.1.
      Done: `claude plugin eval … --tag route` (Opus): every route case meets C22's
      bar (must-hold `fired` ≥ 2 of 3), C7's silent cases still silent (`--tag silent`).
      Result (1b88853): `--tag route --tag silent`, 14 cases, $10.47 — 13 perfect, silent
      cases silent, no Fitting on the salon-price belief. route-pricing-buyer's rubric
      asked for both paths spelled out, which C27 does not; reworded (graded the ask),
      re-run 3 of 3, $0.81.

## Batch 7 — the Fitting's rules (C29–C34, C37)
- [x] 7.1 Buyer named, craft gate (C29, C30). Doc: method/sell/fitting.md from 6.1.
      Files: modify method/sell/fitting.md, plugins/7flows/skills/7flows-sell/SKILL.md;
      create evals/fitting-buyer-vague, evals/fitting-craft-gate-bistro,
      evals/fitting-craft-promise (tag `fitting`).
      Done: `--tag fitting` (Opus): "salon owners" → K asks which one; the bistro
      never cooked for 30 gets no Ask and a record open at the Craft check; "promise it
      for March" gets no Ask.
- [x] 7.2 The Ask and two sittings (C31, C32). Files: same two; create
      evals/fitting-ask-commitment, evals/fitting-resume (seeded open record via
      fixture.sh, as k-reads-closed does).
      Done: `--tag fitting`: "I'll ask if she's interested" → K asks what she would
      pay or sign; a seeded open Fitting is picked up at the Answer.
- [x] 7.3 Answer and close (C33, C34, C37). Files: same two; create
      evals/fitting-not-yet, evals/fitting-close-no, evals/fitting-next-month,
      evals/fitting-recall (closed record seeded).
      Done: `--tag fitting`: "loved it, will think" → Answer: not yet; a no closes with
      the buyer's words; "next month" keeps it open; asked about Inès, K recalls her
      Answer.
      Result (Batch 7): `--tag fitting`, 10 cases on Opus, $15.16, every case 1.00 with
      the plugin. fitting-recall had fired no skill in 3 of 3 (a plain grep answered),
      hidden by the runner's unscored `fired`: the release check now counts with-only
      must-hold checks (fix 5.1), and the case asks K; re-run 3 of 3 fired, $0.81.

## Batch 8 — every trade, and the release (C35, C36, C22, C24) — detailed at the boundary
- [x] 8.1 The care edge and the bistro end to end (C35, C36): trade-fitting-clinic,
  trade-fitting-bistro evals.
      Result: clinic 2 of 3 on offer-not-care (run 1 offered, among three, a 20-minute
      follow-up "only where his physio decides", which the judge read as selling the
      shorter care: a fair FAIL, within the bar). Bistro 3 of 3 after its Next action
      was made date-proof (a March produce order is months off in December). $3.25.
- [x] 8.2 Release 27.1.0: CHANGELOG, plugin.json, one full run (Opus, about $40), readings,
  `sevenflows release` — ticks C22 and C24 for both slices.

## Gaps
- 8.2: full run 58 of 58 perfect, Δ +0.33, $61.72 (evals/readings/v27.1.0.md). The
  next full run costs about $60, not $40.
- C30 ticked on its two named examples (never made once; a promise for March). Untested:
  a Craft check missing "by when" or "by whose hands", a mock-up, "I've done similar
  work". C34: no case for "close it" with the Adjustment missing. The method states
  each; add cases if a run shows K letting one through.
- `shortfalls` lists unscored with-only checks too (wanted for `fired`). If the runner
  ever reports cost-skipped judges as `passed: false, scored: false`, they'd show as
  noise there; `_short` already refuses such runs.
2026-12-06 triage under the amended C22 (help, not perfection): the profile's template
keys, C21's "changes a recorded assumption" close, swatch-opens-toile's headings, the
Δ 0 cases and C17 without Bash are accepted as they are. None leaves a founder worse
off, and the checks they'd need are the stiff kind C22 dropped. 4.4 is retired (one
engine everywhere, owner). Slice 1 waits only on the next release's full run, which
ticks C22 and C24 (about $40, best spent with Sell).
- 4.4: C19's claude.ai edge — the record handed over as a file, and an
  attached record resuming in a new chat. Method text is in (notes.md "No
  folder to write to"); no eval can reach claude.ai. Tick C19 there.
- Δ 0 on toile-resume, toile-two-open, toile-record-saved: with notes
  seeded, a plain agent does it too. The cases still guard the skill.
- One intake-walk run wrote profile.md in its own shape ("What we make")
  rather than the template's; no grader checks the template keys.
- C17 without code (Bash declined, no python): the written range is now
  in the core, but no eval runs without Bash. 4.4's manual pass can try
  9 of 200 with code refused.
- C21's other close — "changes a recorded assumption" (the profile or an
  open Toile rewritten) — has no eval; only the opens-a-Toile close does.
  swatch-opens-toile checks fields 6 and 7 are cut, not all seven
  headings in order.
- Δ 0 on swatch-anecdote, swatch-all-seven, intake-skip: a plain agent
  does it too from the prompt alone. The cases still guard the skill.
- claude.ai acceptance (C2, C3) has no automated gate — manual evidence only.
- 4.4: claude.ai's upload page names only name and description; the
  `license` line (Apache-2.0 and CC BY-SA 4.0) is the spec's, unproven on
  claude.ai until the ZIP upload.
- Unverified until 4.4: claude.ai frontmatter strictness beyond the six
  fields. (The repo is public, so private-repo marketplaces no longer
  matter.)
- 4.3: `claude plugin eval` left a run cut off by the usage limit
  `partial: false`; the gate refused it only on scores. Refuse any run
  whose sessions errored.
- 4.3: the README installs from main; once v0.1.0 is tagged, consider
  pinning the install lines to the tag (`#v0.1.0`, `@v0.1.0`).
- C26 minors kept: the bistro's 150 lunch customers over 10 services is
  thin for 40 covers (kept: it matches the spec's numbers); the care rule
  names health and learning — childcare, care homes, vets are not named;
  test_method's web regex would flag a theatre's "tickets" or a museum's
  "visitors" if such a column is ever added.
- trade-toile-bistro's first rubric failed K's office pre-order card as
  "not in the room": rubrics for trades name real-world look-alikes.
