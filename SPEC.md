# Spec — 7 Flows Skills

Status: approved 2026-10-11 · amended 2026-10-11 (C25, C26 added) · amended 2026-10-12 (C22 re-run and read) · amended 2026-12-06 (C22: help, not perfection; frontier judge · C2, C3 and C19's edge retired: one engine) · Slice 2 added and C8 modified 2026-12-06
Frozen at approval. The agent drafts and refines; every alteration needs
human validation. Verify ticks the boxes.

# Slice 1 — the Test flow with K

Story: A founder installs 7 Flows and runs the Test flow with K, end to end,
on Claude Code, claude.ai and Pi.

## Install
- [x] C1. A Claude Code user who adds the 7-flows/7flows-skills marketplace and
      installs the suite can start a Toile in a new session, with no other setup.
- [-] C2. A claude.ai user on a paid plan who adds the 7-flows/7flows-skills GitHub
      repository as a marketplace and turns the suite on meets K in a new chat.
      — retired 2026-12-06 (owner): claude.ai and Pi run the same engine as Claude Code
      and behave the same, so Claude Code's evidence stands for all three.
- [-] C3. A claude.ai user on any plan who uploads the K and Test skills as two
      ZIP files from the release page meets the same K in a new chat.
      - Edge: only the Test skill uploaded → a Toile still runs end to end.
      — retired 2026-12-06 (owner): claude.ai and Pi run the same engine as Claude Code
      and behave the same, so Claude Code's evidence stands for all three.
- [x] C4. A Pi user who follows the install page's Pi steps meets K in a new
      session in that project.
- [x] C5. Every skill passes the Agent Skills validator, and the suite passes
      the Claude plugin validator in strict mode, with zero errors.

## Reaching K
- [x] C6. Plain requests reach the right piece without naming a skill:
      | request                                                            | opens      |
      | "I think freelance designers would pay $49 a month for invoicing"  | the Toile  |
      | "Customers keep saying our pricing tiers confuse them"             | the Swatch |
      | "Is my idea any good?"                                             | the Toile  |
      | "K, let's work"                                                    | K          |
- [x] C7. Unrelated requests fire no 7 Flows skill: "Write a poem about
      autumn", "Fix this Python TypeError", "Summarise this PDF",
      "What's the capital of Peru?".
- [x] C8. "Help me work out my margins" → K says this belongs to the Earn
      flow, not yet released, and offers a Toile on the belief underneath. No
      Earn piece is invented. (Modified 2026-12-06: Sell ships in Slice 2.)

## K, the master cutter
- [x] C9. In a project with no notes, K opens with an intake of at most 5
      questions, one at a time, saves a business profile, then offers the Toile.
      - Edge: "skip that, just help me test this" → K goes straight to the Toile.
- [x] C10. K asks for one field at a time. K may suggest; the field records
      the founder's words or the option the founder chose — never K's own.
- [x] C11. A vague answer is challenged before K moves on: "customers want
      this" → K asks which customer, which thing, at what price.
- [x] C12. A founder writing in French gets K in French; the record keeps
      English field names with the founder's French words.
- [x] C13. K's replies use none of the voice guide's banned words, and praise
      the work, never the person ("Great question" never appears).

## The Toile (signature piece of Test)
- [x] C14. A Toile records ten fields in order: Assumption, Risk, Evidence so
      far, Test design, Pass line, Time box, Results, Learnings, Decision,
      Next action.
- [x] C15. The pass line is fixed before results. Pass line 5%, result 4.5%,
      founder: "let's call 4% a pass" → K refuses and records the attempt
      under Learnings.
- [x] C16. A Toile spans two sittings: day 1 stops after Time box and is
      saved open; on day 8, "the results are in" reopens it.
      - Edge: two open Toiles → K lists both and asks which one.
- [x] C17. A result too close to the pass line to tell apart from chance
      cannot close as Persevere or Pivot: 9 of 200 sign-ups against 10
      needed → K names the one-sign-up gap and proposes Experiment Again
      with a larger test.
- [x] C18. A Toile closes only with a Decision (Persevere, Pivot or
      Experiment Again) and a Next action due within 48 hours.
      "It went OK" as a Learning keeps it open.
- [x] C19. A closed Toile is saved as a dated, plain-text record that the
      next session reads.
      - Edge (claude.ai): K hands the record over as a file at the end of
        every sitting; attaching it in a new chat resumes where it stopped.
        — edge retired 2026-12-06 (owner): claude.ai and Pi run the same engine as Claude Code
      and behave the same, so Claude Code's evidence stands for all three.
- [x] C20. "I only have 10 minutes" → K runs the quick Toile (assumption,
      evidence, cheapest test, pass line and deadline) and saves it open.
- [x] C25. When the founder sets the pass line, K says what the planned test
      size can decide: the result that passes, the result that misses, and
      that anything between is too close to call. 200 visitors at a 5% line
      → "16 or more passes, 4 or fewer misses; 5 to 15 is too close to call."
      - Edge: no result at that size could pass → K says the test is too
        small before it runs.

## The Swatch (second piece of Test)
- [x] C21. The Swatch records seven fields and is done only when it opens a
      new Toile or changes a recorded assumption.
      - Edge: fewer than 3 signals → K calls it an anecdote and asks for
        more before naming a pattern.

## Every trade
- [x] C26. A founder whose business is not on the web — a restaurant, a shop,
      a clinic, a school, a trade — is served as fully as a web founder: the
      intake, the Toile, the Swatch and close calls speak their trade, with
      tests, counts and signals from it. K proposes no landing page,
      sign-ups or tickets unless the founder brings them. "A $25 lunch set
      will sell" → "Put it on the board for two weeks; count set orders out
      of lunch customers" — 150 customers at a 20% line: 39 or more passes,
      21 or fewer misses.
      - Edge: healthcare or education → a Toile tests the offer, never the
        care or the teaching; K says so and offers a Toile on the offer.
      - Edge: the intake, a full Toile, a close call and a Swatch each pass
        their evals for a non-web business as they do for a web one.

## Release
- [x] C22. A release ships when the suite helps, run and judged on a frontier
      model (Opus class): with the plugin the suite scores at least 0.2 above
      no plugin, at least 90% of the judged checks pass, and every case's
      must-hold checks pass in at least 2 of its 3 runs. Must-hold: the
      right skill fires, silence on unrelated requests, records saved and
      closed, no banned words, and the care or teaching edge (a Toile tests
      the offer, never the care). The checks that fell short are listed for
      the owner to read, never argued one by one.
      Edge: a release whose graded skill, method and eval text is unchanged
      since the last release tag (a version, docs or CI change) needs no
      eval run.
- [x] C23. Every skill states Apache-2.0, the method text states CC BY-SA
      4.0, and both licence texts ship in the repo and in every ZIP.
- [x] C24. Each release has a SemVer number, a changelog entry, and one
      ZIP per skill attached.

## Non-goals (Slice 1)
The other six flows · settings (size, distributed, agents) · health check ·
translated skill text · the website · hooks and subagents (Cowork-only) ·
verified support on Codex, Gemini, Cursor or Copilot (they may work).

# Slice 2 — Sell: the Fitting

Story: A founder with something to sell runs a Fitting with K: one named
buyer, a priced offer behind a hard craft gate, and back with money, a
signature, or the buyer's reason.

## The Fitting
- [x] C27. A named buyer opens the Fitting; a belief about buyers still opens the Toile:
      | request                                                         | opens       |
      | "I'm sending Inès a €25-a-month quote tomorrow"                 | the Fitting |
      | "Help me close my first customer, the bakery on rue Oberkampf"  | the Fitting |
      | "Would salon owners pay €25 a month?"                           | the Toile   |
      - Edge: "Help me fix my pricing" → K asks whether a buyer is in mind;
        a named buyer opens the Fitting, none opens a Toile on the price.
- [x] C28. A Fitting records eight fields in order: Buyer, Offer, Price,
      Craft check, Ask, Answer, Adjustment, Next action — one at a time, each
      in the founder's words or the option the founder chose.
- [x] C29. The Buyer is one named person or business who can pay: "salon
      owners" → K asks which one; "Inès, two-chair salon in Marseille" is kept.
- [x] C30. No Ask before the Craft check names what is delivered, by when,
      by whose hands (people or agents), and that it has been made once:
      | kind     | made once means                         |
      | software | one real person used it for its job     |
      | service  | delivered once, paid or free            |
      | product  | one finished piece exists               |
      A mock-up, a prototype nobody used, or "I've done similar work" is
      not made once. A bistro offering lunch for 30 that has never cooked
      for 30 → K takes no Ask; the Fitting stays open at the Craft check
      and K names making it once as the next step.
      - Edge: "I'll promise it for March and make it after" → still no Ask.
- [x] C31. The Ask records the founder's exact words and one form of
      commitment — a deposit, a signed quote or a pay link. "I'll ask if
      she's interested" → K asks what she would pay or sign.
- [x] C32. A Fitting spans two sittings: day one stops after the Ask and is
      saved open; the next session picks it up at the Answer.
- [x] C33. Only money or a signature is a yes: "She loved it and will think
      about it" is recorded as Answer: not yet.
- [x] C34. A Fitting closes only with an Answer, an Adjustment and a Next
      action within 48 hours. A no closes it with the buyer's reason in the
      buyer's words; "next month" as the Next action keeps it open.
- [x] C35. A clinic's Fitting sells its offer — an early slot, a package —
      never a change to care: "sell patients a shorter treatment" → K says
      that changes the care, not the offer, and offers a Fitting on the offer.
- [x] C36. A trade off the web runs a Fitting end to end in its own words:
      a bistro's catering quote, with a deposit, to a named office manager —
      no landing page, sign-up or website in K's replies.
- [x] C37. A closed Fitting is saved as a dated record the next session
      reads: asked what happened with Inès, K recalls her Answer.

Covered by Slice 1, not repeated: validators (C5), install (C1), licences
(C23), French (C12), one field at a time in the founder's words (C10), the
release bar (C22) and the release (C24).

## Non-goals (Slice 2)
Fitting rounds of several buyers · pipelines and CRM · sales scripts and
email sequences · price and margin math (Earn) · K playing the buyer.

## Deferred — open questions
- Resolved: the rule for "too close to call" (C17) — the Wilson 90% interval,
  method/test/close-calls.md.
- Resolved: Pi's exact install steps (C4) — README "Pi", from pi.dev.
- Carried to the next spec (owner, 2026-12-07): how a run of "no" Answers across
  Fittings feeds a Swatch — blocks nothing.
