# 7 Flows Skills

[![CI](https://github.com/7-flows/7flows-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/7-flows/7flows-skills/actions/workflows/ci.yml) [![7flows version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2F7-flows%2F7flows-skills%2Fmain%2Fplugins%2F7flows%2F.claude-plugin%2Fplugin.json&query=%24.version&label=7flows&color=1F2937)](plugins/7flows) [![Code: Apache 2.0](https://img.shields.io/badge/code-Apache_2.0-blue)](LICENSE) [![Method: CC BY-SA 4.0](https://img.shields.io/badge/method-CC_BY--SA_4.0-lightgrey)](LICENSE-METHOD)
[![Claude Code plugin marketplace](https://img.shields.io/badge/Claude_Code-plugin_marketplace-D97757?logo=claude&logoColor=white)](https://code.claude.com/docs/en/plugin-marketplaces) [![Agent Skills](https://img.shields.io/badge/Agent_Skills-open_standard-111827)](https://agentskills.io) [![npx skills](https://img.shields.io/badge/npx_skills-add-000000?logo=vercel&logoColor=white)](https://github.com/vercel-labs/skills)

The 7 Flows method for founders and the people who act, as Agent Skills.
K, the master cutter, keeps your business notes and works two flows with
you: Test, a belief tried on real people before you build on it, and Sell,
a priced offer put to one named buyer.

Three skills ship today:

- `7flows` — K. Call K, or bring a business problem; K names the next piece.
- `7flows-test` — the Test flow: the Toile tests a belief, the Swatch reads
  what customers keep telling you.
- `7flows-sell` — the Sell flow: the Fitting puts a priced offer in front of
  one named buyer, and never sells what hasn't been made once.

Test and Sell are the first two of the seven flows. Earn, Gather, Choose,
Make and Care are not released yet; K says so when your question belongs to one.

**Models.** The skills are made for frontier models: Claude Opus 5.5 or a model of
its class. A lighter model may answer a founder's question itself instead of opening
the method, so the Toile never starts. Releases are run and judged on that class.

## Install

Pick the place you work. Then say **"K, let's work"**.

### Claude Code

In a session, in your project:

```text
/plugin install 7flows --marketplace 7-flows/7flows-skills
```

Choose a scope when asked. From your shell instead:

```bash
claude plugin install 7flows --marketplace 7-flows/7flows-skills
```

To take a new release, refresh the marketplace, then update:

```bash
claude plugin marketplace update 7flows
claude plugin update 7flows@7flows
```

### claude.ai — from the marketplace

Plugins come with every paid plan (Pro, Max, Team, Enterprise).

1. Open **Customize** in the left sidebar, then the **Plugins** tab.
2. Click **Add**, then **Add marketplace**, then **Add from a repository**.
3. Enter `7-flows/7flows-skills`.
4. On the **Discover** tab, select **7 Flows** and click **Add**.

### claude.ai — upload the skills

On any plan, with **Code execution and file creation** on (Settings →
Capabilities; on Team and Enterprise, an owner turns it on).

1. Download `7flows.zip`, `7flows-test.zip` and `7flows-sell.zip` from the latest
   [release](https://github.com/7-flows/7flows-skills/releases).
2. Open **Customize** → **Skills**, click **+**, then **Create skill** →
   **Upload a skill**.
3. Upload each ZIP, one at a time.

### Pi

In your project:

```bash
pi install git:github.com/7-flows/7flows-skills -l
pi
```

The first time, Pi asks whether to trust this project: say yes, or the
skills won't load. `/trust` keeps that answer for later sessions. For a
one-off run, `pi -a -p "K, let's work"` trusts the project for that run
only.

### Other agents

The skills follow the [Agent Skills](https://agentskills.io) standard. An
agent that reads `.agents/skills/` can use them: run
`npx skills add 7-flows/7flows-skills`, or copy `plugins/7flows/skills/7flows`,
`plugins/7flows/skills/7flows-test` and `plugins/7flows/skills/7flows-sell` into your
project's `.agents/skills/`.
Releases are evaluated on Claude Code; claude.ai and Pi run the same skills alike.
Other agents may work.

## Your notes

K keeps your work in `7flows-notes/` in your project: a profile, and one
record per piece. They are plain Markdown — yours to read, edit and keep.
On claude.ai, where there is no project folder, K hands each record over
as a file; attach it to a new chat to pick up where you left off.

## Licence

The 7 Flows method — everything under `method/` and its copies in each
skill's `references/` and SKILL.md — is licensed under
[CC BY-SA 4.0](LICENSE-METHOD). The skills' code and tooling are licensed
under [Apache-2.0](LICENSE). Every skill folder and every release ZIP
carries both texts.
