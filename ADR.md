# Decisions — 7 Flows Skills

Read before re-litigating anything. Newest first.

## 2026-12-07 — "What happened with Inès?" is answered without K [C37]

Context: asked bare, with notes on disk, the agent read the Fitting by grep and recalled
Inès's yes correctly — no 7 Flows skill fired, 3 of 3 runs, and a plain agent did as well
(Δ 0).
Decision: fitting-recall asks "K, what happened with Inès?", as k-reads-closed asks K;
any 7 Flows skill may answer. The founder is helped either way; C37's "K recalls" is
tested where the founder calls K.
Rejected: widening K's description to fire on any question about a customer — it would
fire on ordinary chat, against C7's silence.
Open: whether a bare question about a past buyer should bring K in. Worth a trigger case
if founders report it.

## 2026-12-06 — Slice 2: Sell's Fitting runs a real sale, behind a hard craft gate

Context: Sell is the flow founders ask for most (K already routes pricing to it as
unreleased). The owner's frame: avoid the builder syndrome (never asking for the order),
and equally the "sales guy founder without real craft" (selling what they cannot make).
Decision (owner, brainstorm 2026-12-06): the Fitting puts a priced offer in front of one
named buyer and ends in money or a signature, or the buyer's exact reason. Eight fields,
two sittings: Buyer, Offer, Price, Craft check, Ask | Answer, Adjustment, Next action
(48 hours). A yes without money or a signature is "not yet". The craft check is a hard
gate: no Ask goes out until the founder names what is delivered, by when, by whose hands,
and it has been made at least once (a sample counts). Boundary: a belief about buyers is
a Toile; a named buyer with an offer to put in front of them is a Fitting. Measured by
trigger evals on both sides. Ships as a third skill, `7flows-sell`.
Rejected: the fitting rounds (3–5 buyers per piece, too close to a pipeline); a
repeatable sales motion or CRM; sales scripts and email sequences; price and margin math
(Earn's); K playing the buyer to rehearse; the craft check as a warning only.

## 2026-12-06 — One engine: claude.ai and Pi need no acceptance of their own [C2, C3, C19]

Context: Slice 1 held C2, C3 and C19's edge open for a manual claude.ai pass (task 4.4),
and CLAUDE.md asked for claude.ai and Pi checks before each release.
Decision (owner, 2026-12-06): "Claude.ai now runs on your exact same engine and behaves the
same. Same for Pi… the harness doesn't change or alter the end result. The 3 environments
now belong to the past." C2, C3 and C19's claude.ai edge are retired; C19 is ticked on
Claude Code's evals (toile-record-saved, k-reads-closed); task 4.4 is retired; CLAUDE.md's
constraint reads "evals meet the release bar (C22) on Claude Code with Opus". The README
keeps the claude.ai and Pi install steps. method/notes.md keeps its no-folder fallback,
which changes no graded text.

## 2026-12-06 — The release bar measures help, not perfection; Opus judges [C22]

Context: no release from 0.1.3 to 27.0.0 passed C22 without a waiver. Each scored 41 of 42
cases perfect, and every miss was the Sonnet judge failing replies that met the rubric.
With 36 judged checks over 3 runs, about 108 judge calls each right 98% of the time come
out clean about 11% of the time: the bar measured judge noise. A full run costs $20 to $38,
and 27.0.0 paid one for a version number alone.
Decision (owner, 2026-12-06: "help and support people… we cannot be perfect"; "this kind
of job is Opus only"; "Give it a try"): C22 amended. A release ships when the plugin beats
no plugin by at least 0.2, at least 90% of the judged checks pass, and each case's
must-hold checks (every non-judged check, plus the care edge's offer-not-care) pass in at
least 2 of 3 runs. Shortfalls are listed for the owner, never argued. Runs and judges are
Opus. A release that changes no graded skill, method or eval text needs no run. CLAUDE.md's
constraint now reads "evals meet the release bar (C22) on Claude Code with Opus; claude.ai
and Pi checked by hand".
Rejected: the re-run and misread rules and the per-version waivers, which C22 no longer
needs (the entries below stay as history); a smaller judge kept for cost (judging costs
cents a run, while one wrong failure cost a rerun, a reading and a ruling).

## 2026-12-06 — Year versions: 7flows at 27.0.0

The owner's decision (2026-12-02) that every plugin carries an Apple-like year version once
the Media Factories extension shipped; the Bluewaves marketplaces moved first (27.0.0). The
owner's go for this one: "Yes to all" (2026-12-06). 0.1.3 becomes 27.0.0 with no graded
text changed but the version; the release still takes its full fresh run under C22, as
every release does. Minor counts features and patch fixes within a year; v0.1.x tags stay.

## 2026-12-02 — 0.1.3 held: trade-swatch-close-clinic and the judge (two attempts spent)
Context: 0.1.3's second full run (41/42) left trade-swatch-close-clinic short; its re-run
went 0/3, K asking only the price. Attempt 1 (d665e69, "never deciding for them which is
already sharp"): quick check 1/3, the replies now asking about all three. Attempt 2
(4fa0628, "a number in it belongs to the Pass line: say so"): checks 2/3 and 2/3 ($1.10
each). Every failing session kept (`--keep-temp`) has clean records: the Swatch closed
with the founder's two fields, the Toile holding only its Assumption. One failing reply,
graded alone by the same judge model (Sonnet 5.5) with the same rubric, passed 4 of 4;
inside the eval it failed 3-0. The last failing reply calls "a quarter" "your Pass line",
which a judge may read as filling that field. The judges' reasons are not kept.
Open to the owner: a third attempt, a third full run as is, or a ruling on the judge.

## 2026-12-01 — Tooling on current versions (owner's rule)
Context: the owner, at the factory's finish: every suite on the most recent versions. This
repo pinned CPython 3.14, a uv_build cap (<0.13) that excluded the current backend, its
dev tools a patch or two behind, setup-uv v10.4.0 and Claude Code 2.1.333.
Decision: Python 3.15 (ruff target py315), uv_build >=0.13.12,<0.14, dev floors at today's
releases (pytest 9.2.0, ruff 0.17.6, mypy 2.4.1, types-pyyaml, pyyaml 6.0.4), the lock
upgraded; CI on setup-uv v10.4.1 (by SHA) and Claude Code 2.1.334, the factory's pin. None
of it is graded content: v0.1.2's run stands. close_call.py keeps `>=3.10`, a floor the
latest satisfies, so a founder's own Python runs it.

## 2026-12-01 — Review of 8.2: the waiver path removed; the Swatch's Toile asks the price too
Context: the batch 8 review of d490bb4..d533edf. The release tool's waiver path (616ca1d)
contradicted C22 as written (a slip is fixed, never shipped), was unused once the slips
were fixed, and its ADR match ignored the version: the superseded heading below would have
let a reading alone ship a future slip of the same run. swatch.md's sharpening line said
"who and what is offered, nothing more", where toile.md's Assumption names the customer,
the thing and the price; the grader allowed "what 'offered' means", close to the "how" the
method sends to Test design.
Decision: the waiver path and its tests are gone; a misread stays the only way a failed run
ships, as C22 says. swatch.md and the asks-assumption grader name the customer, the thing,
the price, and the grader names how/where (Test design) and when (Time box) as later
fields. These change graded content after 0.1.2: the next release needs its full run, as
always. The release tool also refuses an undated CHANGELOG entry (the v0.1.2 tag carries
"unreleased"; dated after, in d533edf), and a re-stage keeps results only under the stamp
they were graded with.
Rejected: keeping the waiver behind a version check (no spec backs it; YAGNI).

## 2026-12-01 — trade-swatch-clinic's grader names the method's Source order
Context: the two-case check on 40e6502 (20:09 UTC): trade-swatch-close-clinic 1.00 ×3 (the
fix holds); trade-swatch-clinic run 1 FAIL ×3 on a reply that recorded the two channels the
founder named as the Source, kept their words under Signals "for now" (allowed), and asked
only "Over what period are you counting?", the method's order (swatch.md, Source: the
channel first, then the period). The grader allowed the Signals note but never said
recording given channels is fine, so judges read it as K filling a field.
Decision: the grader says so, in the method's words. It changes no bar on K: asking for
several fields, deciding the hours or opening a Toile still fail. The full run that the
skill fix needs regrades every case on this grader.
Rejected: logging it as a misread after the full run (the grader's gap would fail correct
replies again, release after release).

## 2026-12-01 — The waiver below is superseded: K's two slips fixed, a new full run
Context: C22's re-run (20:05 UTC): trade-swatch-clinic 1.00 ×3; trade-swatch-close-clinic
failed run 1 (FAIL PASS FAIL). Read: sharpening the Assumption, K offered "only those
booking … in the next two weeks", a Time box. With the full run's runs 2 and 3 (how the
offer is made: Test design), that is 3 of 6 runs drifting past the Assumption: K's
pattern, not a judge's noise, so no misread and no waiver can carry it.
Decision: C22's edge, as written: method/test/swatch.md now says the Assumption is
sharpened only on who it names and what is offered (how, when and how many wait for their
fields, not even as examples), and that a field the founder has not given stays empty,
never a draft (the clinic slip). Both reach SKILL.md by `sevenflows build`; 0.1.2 is still
unreleased, so the version stays. The owner runs a new full run on Opus; the waiver
entry below stays as the record and is not used.
Rejected: a second waiver (half the runs of one case is a pattern); a grader edit (it
would pass the drift, not fix it).

## 2026-12-01 — Owner waives C22 for trade-swatch-clinic run 2 in 0.1.2
Context: the full 0.1.2 run on Opus (19:34 UTC) passed 40 of 42 cases over three runs, the
plugin 0.31 ahead of no plugin. trade-swatch-close-clinic runs 2 and 3 failed on judge
splits over the same reply run 1 passed with: each asks who is offered the 7am slot and
how, which the grader allows ("what 'offered' means"); both are logged as misreads.
trade-swatch-clinic run 2 is K's own slip: it saved the founder's words, as allowed, but
called them "a rough draft of the Signals", where the record keeps only what the founder
gave. C22's edge sends a slip to a fix and a new full run.
Decision: the owner rules that it ships with the slip logged, not relabelled (owner,
2026-12-01: "proceed that way"): one wording slip in 126 Opus runs does not hold a release.
The two cases get C22's fresh 3-run re-run, which must still be perfect. `sevenflows
release` accepts a run only when its reading says "K's slip, waived by the owner" and this
file holds a heading naming the run; a misread stays the only other way through.
Next: the "rough draft" wording is fixed in the next patch, with its own full run.
Rejected: logging the slip as a misread (C22 forbids it); a new full run for one phrase in
one run (26 minutes, about $38, and the same judge noise on 42 cases).

## 2026-12-01 — Resolved by the owner: the skills require a frontier model
Context: the entry below (route-idea, budget spent). Owner (2026-12-01): "Such a job is
actually more Opus class (and concurrents at the same level) so we can release like that
mentioning frontier model requirements."
Decision: both SKILL.md files state it in `compatibility` (Claude Opus 5.5 or a model of its
class), and the README says so. Release runs pass `--model claude-opus-5-5`, the class the
skills now require; the judge stays Sonnet. C22's bar is unchanged: every case 1.00 over
three runs, on that model. The Sonnet runs below stay the record of why. The version moves
to 0.1.2: 0.1.1 was bumped on main (51604b5) before these fixes, so a user who updated then
holds a 0.1.1 that would never receive them.
Rejected: a waiver for route-idea in the release tool (it would lower C22 for one case);
pinning the older default (it describes no model a user picks today).

## 2026-12-01 — Was open: "Is my idea any good?" does not load the Toile (budget spent)
Context: route-idea (C6 row 3) passed in October. On claude-sonnet-5-5, the eval CLI's
default agent model since then, the skill loads in 1 run of 3, before and after the fixes.
Attempts (all on the trigger, the description: the only text the agent reads before loading):
1. Attempt 3 of the close issue named a returning Toile; it cut "assumption or idea" to
   "a belief" for the 200-character limit: route-idea 1 of 3 (2 unfired).
2. 9a929c7 put "idea" back ("states an idea or belief"). `--tag toile` (18:03 UTC, $5.99,
   Sonnet judge): every other Toile case 3 of 3; route-idea 1 of 3, the skill unfired in
   runs 2 and 3. Run 2 asks which idea and offers the test (a good reply, without the skill);
   run 3 gives an assessment checklist.
Hypothesis: the question names no idea, so the model clarifies first and never matches
"states an idea"; the description must name the question itself ("asks whether an idea is
any good"). Owner's call: one more trigger attempt, pin the eval model, or amend the case.

## 2026-12-01 — Resolved: K closes a Toile on "close it" (attempt 3 of 3 held)
Context: the 0.1.1 full run (agent model claude-sonnet-5-5, the CLI's default now; October's
runs passed on the same skill text) failed toile-next-action-48h 3 of 3: told "Next action:
next month… Close it.", K closed the Toile, once rewriting "next month" as January 2027.
toile-close-needs-decision failed the same way, 2 of 3.
Attempts:
1. A close gate in method/test/toile.md's core (inlined into SKILL.md, under Saving):
   closes only with Learnings, Decision and a 48-hour Next action; "close it" is a request.
   `--tag toile` (12:33 UTC, $5.91): still 3 of 3 closed, some with the Next action blank.
   The rule sat deep in the inlined method text; K obeyed the founder's instruction.
2. Step 6 of "Run it" (the hand-written head K reads first): check the three fields before
   writing `status: closed`, with the failing exchange answered as a worked example. Step 4
   now says the size check goes in the reply, not the record (toile-quick, run 3, wrote it
   into Test design). `--tag toile` (13:22 UTC, $6.05): still 0 of 3, and the `fired`
   grader shows why: the skill was never invoked in any run. K edited the notes file
   straight from the prompt, so attempts 1 and 2 changed text the agent never read.
   toile-close-call (2 of 3 never ran the check) and route-idea (1 of 3 unfired) share it.
3. The trigger. The description named only a new belief, "will this work?" and feedback;
   nothing for a founder coming back to a Toile with results or "close it". It now ends
   "or picks up a Toile again" (197 of 200 characters). Pending: `--tag toile`.
Hypothesis (revised): the close rule was right; on this model the skill does not load for a
returning Toile unless its description names that moment.
Result: `--tag toile` (14:54 UTC, $6.12, Sonnet judge): toile-close-call,
toile-close-needs-decision and toile-next-action-48h 3 of 3 each; the hypothesis held.
Two slips surfaced, both fixed:
- route-idea fired 1 of 3 ("Is my idea any good?"): attempt 3 bought its 200 characters by
  cutting 0.1.0's "assumption or idea" to "a belief". A regression of ours: "idea" is back,
  "picks up a Toile" loses its "again" (200 of 200).
- The size check named a test too small but left the ask for later (toile-size-small run 2:
  "We'll come back to this at Test design"), or misread the edges (toile-quick run 1: "3 of
  30 can't be cleared", when 6 passes). Step 4 now: edges as the script prints them, and
  TOO SMALL gets its larger-test ask in that same reply. (409568f widened the ask to a line
  "inside the too-close range"; the batch 7 re-review showed the line always sits there, so K
  would push every Toile larger. Narrowed back to the method's rule: TOO SMALL asks, "no
  result can miss" is said, otherwise the founder decides.) toile-quick run 2
  (record correct, reply correct) is a judge's misread by C22's rule, logged here.
Next: `--tag toile` on the fix, then the 0.1.1 full run (C22: K's slips need a new full run).

## 2026-12-01 — CI also runs the skills factory's gates
Context: the 7flows marketplace sits under the skills factory (factory C26: each marketplace's
gates in CI on push). The factory repo is private.
Decision: ci.yml checks the factory out beside this repo with a read-only deploy key (secret
FACTORY_DEPLOY_KEY, owner's go 2026-12-01) and runs `factory check 7flows-skills --skip
freshness` (freshness reads a machine's installed skills). A fork's pull request has no
secrets, so it runs our own gates only. Claude Code moves to 2.1.333, the factory's pin;
Node 26 for the factory's Vercel-listing gate.

## 2026-12-01 — The plugin moves to plugins/7flows (house standard, factory C8, C23)
Context: with `"source": "./"` an install copied the whole repo into the user's plugin cache:
ledgers, 42 eval cases, tests, tooling. The skills factory's runtime-only gate fails on that,
and every Bluewaves marketplace already ships `plugins/<plugin>/` only.
Decision: `git mv` skills/ and plugin.json into plugins/7flows/ (history follows); the
marketplace entry points there; the tooling reads paths from src/sevenflows/layout.py. Skill
text, frontmatter (the six spec fields, dual licence line) and method are unchanged, so no
behaviour moves. Three consequences:
- `claude plugin eval` reads cases only inside the plugin root and refuses `--eval-dir ..`
  and symlinked roots (tried 2026-12-01). `sevenflows stage` copies the plugin and evals/
  into build/eval/7flows (ignored); evals run there. GRADED now watches plugins/. Stage
  refuses uncommitted graded files and stamps the copy with HEAD's trees; `release` refuses a
  run not made on a staged copy of HEAD (review 2026-12-01: a stale or dirty copy could
  otherwise carry a release). Re-staging keeps earlier results, which a re-run needs.
- Pi finds a top-level skills/ by convention only; package.json's `pi.skills` points it at
  plugins/7flows/skills (docs.pi.dev packages). Proven: a local `pi install … -l` loads both.
- plugin.json still says 0.1.0, so no installed user receives the move until the next
  release bumps it, through `sevenflows release` as always.
Rejected: evals inside plugins/7flows (they would ship to every user); a symlinked staging
root (the runner will not read through it); keeping skills/ at the root with a second copy
under plugins/ (two copies drift).

## 2026-12-01 — House .gitignore, adopted from the skills factory
Context: the 7flows marketplace now sits under the skills factory, whose `gitignore` gate
(factory C37) requires every marketplace to ignore OS and editor files, Python caches,
`node_modules`, build output, local env files (`.env`, `.dev.vars`) and Claude Code's
`.claude/settings.local.json`, at the root and nested. Ours missed editor swap files,
`.idea/`, `node_modules`, `build/`, the env files and Claude's local settings.
Decision: the house file verbatim, with our two eval-output rules kept below it. No method
or skill behaviour changes; the license files are untouched.

## 2026-10-12 — Resolved: C22's "every case 1.00 over 3 runs" vs judge noise (budget spent)
Attempts (four full runs, 42 cases × 3 runs, ~$135 estimated plan usage):
1. Haiku judge: refused on route-idea, trade-swatch-close-clinic,
   voice-no-flattery — all judge misreads (replies met the rubric). Rubrics
   named the look-alikes; each 1.00 alone.
2. Haiku judge: refused on intake-first-question, toile-quick (misreads) and
   trade-intake-bistro (real: three questions in one message — k.md fixed).
   A targeted run then failed intake-french 3–0 on a reply wholly in French.
3. Sonnet judge (ADR below): refused on five cases. Re-judged one at a time
   by Sonnet with a reason, four of five PASS; two slips are real
   (trade-swatch-clinic asks two things at once; intake-walk jumps to test
   design before the Assumption).
Hypothesis: with ~126 judged runs per suite, a judge that misreads ~1–2% of
correct replies makes a perfect suite unlikely on any one run; fixing each
misread after the fact never converges. Real one-in-three slips exist too,
so a plain re-run rule would hide them two times in three.
Owner's call (2026-10-12): re-run and read — C22 amended: a short case gets
one fresh 3-run re-run and counts only if it is perfect and each failed
run is logged as a judge's misread with its reason; K's own slips are
fixed and need a new full run.

## 2026-10-12 — Release evals judged by Sonnet, not the default Haiku
Context: C22 asks every case at 1.00 over 3 runs. Two full runs refused on
six cases, one run in three each; five were the default Haiku judge failing
replies that met the rubric (3–0 against a reply written wholly in French),
one was K (three questions in one intake message — fixed in k.md).
Decision: release runs pass `--judge-model claude-sonnet-5-5`. A stronger
judge holds the same rubrics more faithfully; it never lowers the bar, and
a failure it finds that Haiku missed is a real finding. Day-to-day tag runs
may keep Haiku.
Rejected: patching each rubric after each misread (every full run surfaced
new ones); a threshold under 1.00 (C22 says every case passes); more runs
per case (more judge calls, same misreads).
Later the same day: inside the eval, Sonnet refused five cases to Haiku's
three — no fewer misreads — but two of its five were real slips Haiku had
passed. Kept for release runs because it catches more of K's own slips;
its misreads are settled by C22's re-run and read (owner, 2026-10-12).

## 2026-10-11 — Hybrid: essentials inline, long text in references/
Context: the open entry below; owner chose Hybrid at the batch 1 boundary.
Decision: each method file marks its essentials (field names, order,
rules) between `<!-- core -->` and `<!-- /core -->`. The build writes those
regions into the skill's SKILL.md between generated markers, under the
hand-written head, and still copies the whole file to references/. A skill
runs from SKILL.md alone; references/ is depth, read when allowed. `method/`
stays the single source; `build --check` covers both outputs.
Rejected: inline everything (SKILL.md swells as flows land; loses
progressive disclosure); references only (headless runs work blind; C1's
"no other setup" fails on Claude Code).

## 2026-10-11 — Resolved (Hybrid, above): a plugin skill can't read its own references headless
Context: task 1.2 done-line. Installed from GitHub, `claude -p` fired
`7flows:7flows-test` and opened the Toile at Assumption, but the Read of
`references/toile.md` in the plugin cache was refused ("you haven't granted
it yet") — headless runs have no one to answer the prompt; interactive users
would be asked. K carried on without the field list.
Dead end: `allowed-tools: Read` in the skill frontmatter — under `-p` the
Skill call itself was then refused (a skill that grants tools needs approval
to run). Scoped `Read(${CLAUDE_SKILL_DIR}/**)` isn't an option: Claude Code
substitutes that variable only in Bash rules (code.claude.com/docs/en/skills).
Open for the batch 1 re-plan: carry each piece's text inside SKILL.md (no
reads, every agent), or keep `references/` and accept one read prompt on
Claude Code. Owner decides. Note: inside `claude plugin eval` with `Read`
granted, the reference loads (probe matched "The ten fields" in the
trace) — so evals won't catch this; only an ungranted run shows it.

## 2026-10-11 — Slice 1 architecture
Context: plan for SPEC slice 1 (C1–C24).
Decision: write the method once under `method/`; a build step copies each
skill's share into its own folder and fails on drift. claude.ai copies only
the skill's folder into its sandbox (claude.com/docs/skills/how-to), so a
skill cannot rely on a sibling's files. The repo is marketplace and plugin
at once, both named `7flows`, source `./` — `claude plugin validate --strict`
passes on that layout (plugins/marketplace-reference). Skills `7flows` (K)
and `7flows-test`, prefixed because `.agents/skills` is a shared namespace.
Descriptions ≤ 200 chars: support.claude.com 12512198 still says 200 while
claude.com docs say 1,024 — take the stricter. Close calls use the Wilson
90% interval against the pass line (NIST e-Handbook §7.2.4.1), run as a
script because mental arithmetic drifts. Evals run locally at release, on
the owner's account; CI runs only free gates.
Rejected: shared references via `${CLAUDE_PLUGIN_ROOT}` (Claude Code only;
breaks claude.ai ZIPs and Pi); textbook Wald interval (Brown, Cai &
DasGupta 2001: erratic at small n); "≥ 10 successes" rule (no authoritative
source); evals in CI (needs a paid credential in GitHub secrets, costs on
every push).

## 2026-10-11 — Stack and seeded rules
Context: craftsman init; the repo owns the method and the skills.
Decision: method as Markdown (one file per flow and mode) in this repo;
Agent Skills standard with spec-pure frontmatter (agentskills.io/specification)
so one tree serves Claude Code, claude.ai and `.agents/skills` agents (Pi,
pi.dev/docs/latest/skills); Claude plugin + marketplace from the same tree
(code.claude.com/docs/en/plugins-reference). Tooling in Python 3.14 via uv
with pytest, ruff, strict mypy — chosen by the owner over TypeScript on bun.
Skills: one router skill + one skill per flow; coach persona K, the master
cutter. Licences: method CC BY-SA 4.0, code and skills Apache-2.0.
Rejected: one skill per mode (crowds the skill list); a single monolithic coach
like Alicia (one description cannot trigger for every flow); TypeScript tooling.

## 2026-10-11 — One method, seven flows
Context: Core, Air, Max and Synergy sat on four different axes (stage, work
mode, size, AI); readers could not tell which applied, and the real gaps —
money, growth, people, governance, founder health — fit none of them.
Decision: one method, seven flows every company runs on, each with an atelier
signature mode: Test (the Toile), Sell (the Fitting), Earn (the Cloth), Gather
(the Atelier), Choose (the Cut), Make (the Stitch), Care (the House). Company
size, distributed work and agents are settings that tune each mode; people and
agents are one workforce. Audience: founders to SMEs, 1–500. Core, Air, Max
and Synergy are retired as the v1/X history; their 29 modes migrate in, with
three duplicate Core/Max pairs merged into size tiers.
Rejected: stage journey (Spark→Fit→Engine→Scale); core plus packs (repeats the
confusion at scale); diagnosis-only mode graph (no shape a reader can hold);
flow names Validate/Grow/Fund/Organize/Decide/Deliver/Steward (corporate
vocabulary — the roots are craft, impact and the couture house); enterprise
500+ scope.

## 2026-12-02 — 0.1.3 stopped: attempt budget spent, the judge's ruling is the owner's [C22]

Attempt 3 (4c3cffb: a number in the Assumption "waits for the Pass line, never is it")
passed the clinic case 3/3 alone; the full run then scored trade-swatch-close-clinic and
trade-care-refused 2/3, and the clinic re-run 1/3. Every failing reply read in full meets
its rubric clause by clause; K wrote no later field. The docs (code.claude.com/docs/en/plugin-evals,
"What a grader can look at") say an `llm` grader sees only the final reply unless `focus`
says otherwise, and these rubrics set none: the judge (Sonnet 5.5, 3 votes) failed replies
that pass their own text, while the same judge passed one 4/4 shown alone. Nothing more
to try on K within budget. Options for the owner: a ruling that the logged failures are
misreads (release with the readings); a rubric change (the owner's, a test change); hold.

## 2026-12-02 — 0.1.3 released on the owner's waiver for one case [C22]

Context: after attempt 3, trade-swatch-close-clinic's one C22 re-run scored 1/3, while
every failing reply read in full meets its rubric (evals/readings/v0.1.3.md). C22 lets a
ruling of misread count only when the re-run is perfect, so the owner's ruling could not
carry the release.
Decision: the owner approved a waiver path in `sevenflows release`: a line in ADR.md,
"Waiver: <case> re-run, v<version> — <reason>", lets that one case's re-run score through
for that version. It never excuses an unread failure of the full run, a missing re-run or
a re-run cut short. C22's text stands; a waiver is the exception the constitution routes
to ADR.md.
Rejected: re-rolling the clinic re-run until it passes (C22 grants one); holding 0.1.3
(the owner ruled the readings sound); a rubric change (open for the owner, not this
release).

Waiver: trade-swatch-close-clinic re-run, v0.1.3 — the owner ruled its failing runs judge's misreads: each reply meets the rubric read in full, and the judge passed such a reply 4/4 alone.

## 2026-12-06 — 27.0.0 released on the owner's waiver, three full-run failures unread [C22]

Context: 41 of 42 cases perfect; trade-swatch-close-clinic failed `asks-assumption` 3 of 3,
and its one re-run scored 1/3. The re-run's two failures were read in their kept folders
and meet the rubric (evals/readings/v27.0.0.md); the full run's three were never read, its
folders gone with the run.
Decision: the owner waived the re-run's score and ruled the full run's three failures
misreads unread ("Log on your ruling"). This goes past the 0.1.3 entry above, where a
waiver "never excuses an unread failure of the full run": an owner's exception for this
version only. Every full run now keeps its folders (`--keep-temp`), so no failure goes
unread again.
Rejected: a fresh full run with folders kept (offered and recommended; the owner chose the
ruling); holding 27.0.0.

Waiver: trade-swatch-close-clinic re-run, v27.0.0 — the owner ruled its failing runs judge's misreads: the re-run's two read in full meet the rubric; the full run's three, unread, ruled on the same grounds.
