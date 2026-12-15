# Agent reference

## Install and update

Use the host's supported skill installer to install the folders under `skills/`. The repository also includes plugin metadata for compatible clients. Installation support varies by host; check the actual capabilities before reporting success.

Setup uses ordinary file tools and the [blank templates](../skills/job-search-setup/assets/workspace/AGENTS.md). Follow [job-search-setup](../skills/job-search-setup/SKILL.md) to create a private workspace or map existing records. No Python installation step is required.

Use the host’s installer or file tools for updates. Follow the [upgrade procedure](../skills/job-search-setup/references/upgrade.md) in each existing workspace. Preserve custom instructions, source mappings and history. Review old scheduled prompts separately. Local files cannot change a host job. The ten skill IDs remain stable. A host may display all ten even though the README leads with four.

## Skill map

| Entry point | Stable ID |
| --- | --- |
| [Find and Apply to Jobs](../skills/job-research/SKILL.md) | `job-research` |
| [Find and Request Referrals](../skills/recruiting-outreach/SKILL.md) | `recruiting-outreach` |
| [Interview Coach](../skills/job-interview/SKILL.md) | `job-interview` |
| [Offer Negotiator](../skills/job-offer/SKILL.md) | `job-offer` |

The first two flows can hand approved actions to available host tools. A portal application needs a valid grant for that role or bounded batch. Outgoing messages including application emails follow [one-use approval](../skills/recruiting-outreach/references/message-review.md). Recurring outreach may only prepare private drafts. A review-first instruction overrides prior grants.

| Task | Skill |
| --- | --- |
| Map or create a private workspace | [job-search-setup](../skills/job-search-setup/SKILL.md) |
| Select or tailor materials | [job-resume](../skills/job-resume/SKILL.md) |
| Complete authorized applications | [job-application](../skills/job-application/SKILL.md) |
| Reconcile recruiting messages | [job-inbox](../skills/job-inbox/SKILL.md) |
| Review progress and next actions | [job-pipeline-review](../skills/job-pipeline-review/SKILL.md) |
| Configure requested recurring work | [job-search-schedule](../skills/job-search-schedule/SKILL.md) |

## Review and learning records

Use the [review rules](../skills/job-search-setup/assets/workspace/references/reviews.md) for role ratings, resume variants, contacts and form answers. Each item owns its feedback. The [preferences record](../skills/job-search-setup/assets/workspace/references/preferences.md) holds current choices and undo history. For numerical checks, the optional [window counter](../skills/job-pipeline-review/references/timeline.md) takes only an ephemeral projection of one comparable set of reviews. Python is optional. No review count grants external permission.

Use the [answer guide](../skills/job-application/references/answers.md) to match each new question to a fact, the [roadmap](../skills/job-interview/references/roadmap.md) to allocate one budget across rounds, and the [negotiation guide](../skills/job-offer/references/negotiation-and-scenarios.md) to check actual dates and distinguish evidence from assumptions.

## Records and tools

The private `AGENTS.md` maps facts, preferences and live records. Each role has one authoritative history; outreach has a separate linked record. Preserve submitted resumes and receipts. Dashboards and summaries read these sources rather than creating another tracker.

Local files support drafts, coaching and supplied records. Current role research needs search access; resume visual checks need document tools. Applications, inbox checks and scheduled work need the corresponding host capabilities and authorization. Report missing access honestly.

There are no bundled accounts, connectors, telemetry or automatic background jobs. Skills provide instructions; they do not enforce permissions across every host or guarantee hiring outcomes. See [validation](VALIDATION.md) for what was tested.
