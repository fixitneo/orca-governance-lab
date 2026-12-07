# Anthropic application draft

**Status: NOT SUBMITTED.**

Audit verdict: **INELIGIBLE**. See [OSS_ELIGIBILITY_AUDIT.md](OSS_ELIGIBILITY_AUDIT.md).

Do not paste this file into the program form while section 2.3 of the [Claude for Open Source Terms](https://www.anthropic.com/claude-for-oss-terms) still requires a GitHub account at least two years old. The account `fixitneo` was created on 2026-09-28. Submitting the form is an application. A duplicate later may be disregarded. This draft exists so the reasoning is on the record, not so it can be filed as a workaround.

The terms describe the form at `https://claude.com/open-source-max` (GitHub sign-in, email, a brief description of intended use, and at most 500 words on why the applicant qualifies). The marketing page is `https://claude.com/contact-sales/claude-for-oss`. This session did not open an authenticated form and did not create an application.

## Field 1 — Why you qualify

Word-limit target: at most 500 words, per section 3.1. Counted on 2026-12-07: 411 words in the qualification text below, excluding this note. The honest answer is that the applicant does not qualify.

I am not eligible under the current Claude for Open Source Terms, and this text is not a submitted application.

Section 2.3 requires a GitHub account in good standing that is at least two years old, together with either the Maintainer Track or the Ecosystem Impact Track. The account fixitneo was created on 2026-09-28. On 2026-12-07 it was seventy days old. The program page invites an explanation when the numeric thresholds are missed. The terms still require every general condition in section 2.3. I am not asking for a waiver, and I am not filing the form.

The maintainer numbers are also unmet. On that date the public repositories were personal_env_for_Yang, which has no LICENSE file; ReadEat, under AGPL-3.0, with zero stars, and not recorded as a GitHub fork; and a GPL-3.0 fork of streetwriters/notesnook, also with zero stars. A search of merged pull requests I authored returned twenty-six, all in repositories I own. None were merged into a repository someone else owns. Pull request 10655 to streetwriters/notesnook, a layout fix for Android pop-up windows, was open and unmerged. I did not find dependent repositories, registry download totals, or a published OpenSSF criticality score at or above 0.4. Names on the notesnook fork include upstream authors from the forked history. I do not count them as external contributors to my fork.

There is a private body of engineering work. It includes a shadow resource broker that can refuse an audit, a written rule that a refused job is not a pass, and product trees for reading, notes, tasks, research, and a site whose release was blocked. A 2026-12-06 checkpoint recorded 173 passing tests in a private development tree and 31 in a gateway slice. The independent audit in that same checkpoint did not run. Those facts are internal development. They are not evidence that the open-source ecosystem depends on me.

The new public repository orca-governance-lab is an MIT reference model of a rule I want to keep. A worker cannot release its own change. Release requires a recomputed revision pin and a human decision on that pin. A refused lease is recorded as not run. The repository is not the private broker. Creating it does not satisfy section 2.1 or section 2.2. If later evidence shows real downstream use, or enough merged work in other people's repositories, I can apply under the terms then in force.

## Field 2 — How the subscription would be used

The terms ask for a brief description and do not state a separate word cap on this field. This is the text that would be used only after a future audit says the general requirements are met.

If I were eligible, six months of Claude Ultra would be review time, not a substitute for the gate. I am an independent student builder on one workstation. I would use the subscription for architecture review of the public reference gate, for security and regression tests I can publish, for a harness that keeps infrastructure failures distinct from model failures, and for small upstream fixes such as the open notesnook pop-up layout change. I would not use it to manufacture activity, to publish private session logs, or to turn a private broker's enforcement on. The six-month public plan is the same plan I will follow without the subscription: extract only clean components, publish an evaluation harness with scores I actually re-run, document resource admission without bypassing refusals, land real upstream fixes, and write a report that still labels anything I did not re-run.

## Field 3 — Other information

The terms do not define a third box. This identity block is here because the publication directive asked for it. It should stay out of the 500-word qualification field so it is not read as a claim of eligibility.

Junhee Choi. AI Semiconductor Engineering, Yonsei University, South Korea. Independent systems builder. GitHub: https://github.com/fixitneo. Portfolio: https://for-jun.com. Flagship public repository: https://github.com/fixitneo/orca-governance-lab. Existing public work: GPL-3.0 fork of streetwriters/notesnook, upstream pull request 10655 still open; ReadEat, public AGPL-3.0, no recorded fork relationship and no dependents found in this audit; personal_env_for_Yang, public and unlicensed, not offered as an OSI project.
