---
title: 'Cloudflare security-audit-skill (Dec 2026 Overhaul): Costs, PR Review & Caveats'
description: Cloudflare's security-audit-skill runs no code by default, costs $15-$100 in model spend per audit and returns leads, not proof. How to set up and read it.
date: 2026-12-11T11:20:00+08:00
lastmod: 2026-12-11
verified: '2026-12-11'
category: software
tags:
- Software
cover:
  image: '/images/covers/workspace-code-desk.jpg'
  alt: 'A laptop showing code on a desk in a quiet office'
  hidden: false
answer: 'Cloudflare''s security-audit-skill turns your coding agent into a repository auditor that runs none of your code by default and costs an estimated $15–$100 in model spend per full audit, with measured samples of $17–$51 and about a fifth of that for an incremental run. Treat the report as leads, not proof: one run found roughly half of what repeated runs find in total, so important code gets two runs. Checked 11 December 2026.'
read_note: The blog post, the repository README and skills/security-audit/UNIT-REVIEW.md and SKILL.md were read on 11 December 2026 at HEAD b76cf16; 84,258 stars is the GitHub API reading of the same day; costs come from the blog's estimate and the README's measured table and shift with model prices.
related:
- github-student-pack-rejected
aliases:
- /en/guides/cloudflare-security-audit-skill/
- /guides/cloudflare-security-audit-skill/
---

Cloudflare open-sourced security-audit-skill in June 2026 and it now carries 84,000-odd stars; on 9 December 2026 it shipped a rewrite ([Cloudflare blog](https://blog.cloudflare.com/new-security-audit-skill/) / [GitHub repository](https://github.com/cloudflare/security-audit-skill)) that makes the default path a layered review which runs no code, with the six-phase mode kept as a deep option. It audits your own application repository, not a third-party skill you downloaded; checking whether a skill is malicious is the job of tools such as [SkillSpector](https://github.com/NVIDIA/SkillSpector).

## The short answer: leads, not proof

- **What it does**: turns your coding agent into a code auditor that reads the repository, finds defects and suggests fixes; the default audit runs none of your code. See Step 1.
- **What it costs**: the official estimate is about $15-$100 in model spend per full audit, with measured samples of $17-$51; the incremental run costs about a fifth of a full one. See Step 2.
- **How to read the report**: `confirmed`, `unclear` and `not checked` are the second check's verdicts, and `conditional` marks a finding that carries `Holds if: ...`; the default audit never produces `needs_validation`. See Step 3.
- **Why one run is not enough**: Cloudflare measured a single run at roughly half of what repeated runs find in total, so important code gets two runs. See Step 4.

{{< ad >}}

## Step 1: three things to have before installing

Install by copying the repository's `skills/security-audit` into your agent's skills directory, or by handing the README to the agent and asking it to install; the documentation does not list a Cloudflare service signup as a prerequisite, and the scripts pull in nothing beyond Node and git.

- **Runtime**: Node.js 18 or later and git; the scripts have no other dependencies.
- **Coding agent**: one with sub-agents, namely OpenCode, Claude Code, Codex or Pi / oh-my-pi. Copy the skill into `~/.config/opencode/skills/`, `~/.claude/skills/`, `~/.codex/skills/` or `~/.omp/agent/skills/`; copy it with links resolved rather than symlinking, because a skill that changes mid-audit mixes two versions.
- **Model**: no special security model is needed, just a frontier model you already pay for. Use the same model and reasoning effort for the driver and every agent; `medium` keeps the cost down and `high` goes deeper.
- **Accounts**: the documentation lists no Cloudflare account, Workers subscription or API token as a prerequisite, only Node, git and a strong model.

## Step 2: choosing between the three cost tiers

The rewrite made daily work cheap by default and left the expensive reproduction mode as an option. The blog frames day-to-day use as three tiers, and the README's measured numbers are the ones to budget with.

- **Diff review**: one read-only reviewer per merge request, reading only the change; it reports defects the change introduces and never blocks a merge on its own. Output is a comment, SARIF or a Code Quality report.
- **Incremental audit**: the unit review run with `--baseline` and `--stale-only`, so it re-reads only units whose files changed and carries the other findings over. On Cloudflare's runs that was about 13% of the units and 16-20% of the tokens of a full audit, which the blog rounds to about a fifth of the cost.
- **Full audit**: every unit, then an independent second check, then the cross-unit pass and whichever later passes `advise.cjs` lists. This is the default before a release or after a large feature.
- **Six-phase audit**: the retained deep mode, documented at 120-150 agents and 6-9 hours, for reproducing findings when the code can actually run; the blog tells anyone who used the old workflow to ask for a "six-phase audit".

Budget from the measured table rather than the headline range: a 47-unit service took about $17 and 1-1.7 h, a 65-unit one about $20 and 2 h, a 56-unit one heavy in session and token code about $31 and 2.6 h, and a 183-unit framework 225 agents and about $51 in 2.5 h, all at effort `medium`. The blog's own benchmark ran $190 across 10 repositories, about $19 each.

## Step 3: reading the verdicts in the report

Every finding is one model's claim from reading source, checked by a second model that did not find it; the report tells you which of those checks happened, and that distinction is what separates a lead from proof.

- **confirmed**: the second check reproduced the path and the impact is bounded; this is the set worth scheduling a fix for.
- **unclear**: the second check could not settle it, so the report marks it and you treat it as a lead.
- **conditional**: the finding depends on one fact outside the repository and carries `Holds if: ...`; its severity is the one it has when that fact favours an attacker.
- **not checked**: a finding the second check never reached; the final report lists these separately so you can see the gap.
- **needs_validation**: the six-phase verdict for a lead with an exact unresolved fact and no severity, where a lead stays when no sandbox was available; the default audit does not use this word.
- **Refuted and not security**: findings the second check disproved or found to have no security effect, listed with the reason so you can check the checker.

{{< ad >}}

## Step 4: why one pass is not enough

A clean first pass is a baseline, not a clean bill of health. The README is unusually direct about both the coverage gap and the noise, and the tool prints its own price before it starts.

- **One run finds about half**: the README's design principles say that in their test runs a single run found roughly half of the vulnerabilities that repeated runs found in total.
- **How to close the gap**: for important code run the audit twice and merge with `final-report.cjs --also`, or add a second unit pass on the third of units ranked by `advise.cjs --second-pass`, which is cheaper than a second full audit.
- **Noise is concentrated in the middle**: in Cloudflare's measurements most high findings were real and about half of the medium and low ones were noise or overstated, so triage by severity instead of trusting the count.
- **See the estimate first**: `advise.cjs --repo <dir>` prints the steps, the agents, the time and the cost for that repository, which is the number to approve before an audit runs.

## FAQ

- **Do I need a Cloudflare account or a paid plan?**: The documentation does not list a Cloudflare account or paid plan as a prerequisite. It asks for Node.js 18 or later, git and an agent with sub-agents, plus a model you already have; the repository is MIT-licensed and the scripts have no dependencies.
- **What does one full audit cost and how long does it take?**: The blog estimates about $15-$100 in model spend for a typical service; the README's measured medium repositories came in at $17-$51 and 1-2.5 hours at effort `medium`, and small ones at 20-40 minutes.
- **Is this a replacement for a penetration test?**: Not on its own. The default audit executes no code, so anything that depends on deployment settings, runtime state or another service stays a lead that you confirm in staging.
- **How is it different from SkillSpector?**: SkillSpector, NVIDIA's scanner, inspects an agent skill for poisoning and prompt injection before you install it; security-audit-skill audits your application code for defects, so the two look at different layers.
- **Which agents does it support?**: OpenCode, Claude Code, Codex and Pi / oh-my-pi, each with its own skills directory; Codex needs a driver started with `--sandbox danger-full-access`.

## Caveats and open questions

- **The report is a list of unfixed defects**: keep it and the baseline out of public repositories, because they name holes that nobody has patched yet.
- **Six-phase is not the budget option**: the README says it cost several times a full audit and found fewer of the known defects, and without execution most of its results stay `needs_validation`; the 120-150 agents and 6-9 hours are the current README's and SKILL.md's figures, not what the pre-rewrite README said.
- **The sandbox requirement is real**: six-phase reproduction needs an OS-enforced sandbox with networking off, an allowlisted environment and resource limits; without it the workflow refuses to execute and keeps leads as `needs_validation`.
- **Two setup traps**: the Codex row of the README's harness table asks for a driver with `--sandbox danger-full-access`, and for Pi / oh-my-pi the README suggests the native OMP reviewers in `DELEGATION.md` instead of starting reviewers with the OpenCode harness.
- **Numbers move**: the star count, model prices and the measured cost table all change, so re-read the README before quoting a budget to a team.

## Sources

- [Cloudflare blog: Open-sourcing the new security-audit skill](https://blog.cloudflare.com/new-security-audit-skill/): the 9 December 2026 release, the $15-$100 estimate, the $190 across 10 repositories benchmark, the three-tier daily use and the six-phase pointer for users of the old workflow.
- [Repository README](https://github.com/cloudflare/security-audit-skill/blob/main/README.md): the install table and skills directories, the measured cost table, the six-phase row at 120-150 agents and 6-9 h, the one-run coverage note, `advise.cjs --repo` and the output file list.
- [UNIT-REVIEW.md](https://github.com/cloudflare/security-audit-skill/blob/main/skills/security-audit/UNIT-REVIEW.md): the default audit steps, the second check's verdicts of confirmed, unclear or not checked, and the conditional marker.
- [SKILL.md](https://github.com/cloudflare/security-audit-skill/blob/main/skills/security-audit/SKILL.md): the six-phase row and the incremental run of the unit review with `--baseline` and `--stale-only`.
- [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector): the skill scanner this article only uses to draw the boundary.

