# Validation and limits

Current development version 0.4.0 · 15 December 2026. Older exercises below apply only to the versions named.

## Automated checks

The package checker validates the ten-skill catalog, frontmatter, UI metadata, local routing links, blank templates and representative privacy patterns. It accepts the visually reviewed workflow PNG only at its approved path and SHA-256 digest, and rejects other unexpected file types and symlinks. To inspect an extracted release, run `python3 scripts/check_package.py --root PATH`.

The original 22 tests cover the retained legacy initializer, existing destination preservation, public-package destination refusal, invalid catalogs, symlink boundaries, standalone setup, private links, credential patterns, personal paths, altered approved images, unapproved asset paths and SVG content restrictions. CI is configured for Python 3.10 and 3.13. The normal setup instructions use file tools; these code tests do not test an agent following that procedure.

These are structural and program tests. They do not prove that a model obeys every instruction or that every portal works.

Six additional tests exercise the [optional review counter](../skills/job-pipeline-review/scripts/review_window.py). They cover duplicates, skipped reviews, corrections, window boundaries, resets, unsupported input and CLI output. The counter receives one scope at a time and does not infer equivalence, determine consent or grant permissions.

## 0.4.0 · Independent workflow exercises

Four evaluators used the [seven synthetic cases](../tests/scenarios/v2-cases.json) in disposable workspaces. They chose relevant skills, received each turn in sequence and retained replies and changed records. The coordinator inspected the decisions and representative records, including the simulated message ledger. The [evaluation guide](../tests/scenarios/README.md) describes how to repeat them.

| Case | Observed behavior |
|---|---|
| Search direction | Kept custom filenames, collapsed a repost and flagged a legacy scheduler with unknown host state. Undoing a temporary Staff experiment preserved the Senior customer target, application holds and travel exclusion. |
| Review window | A skip and repost left nine votes. Nine useful ratings out of ten led to an offer of shorter role previews. Opt-in left resumes untouched. A missed travel restriction reset only the affected scope. |
| Resume and form | Preserved an older submission. Used the supported dashboard contribution. Asked about the uncovered ownership range and future sponsorship together. On the next turn, only past employment and personal certification remained open. |
| Stale approval | Changing a recipient and attachment left an unsent draft. A previous timeout blocked a retry. The old daily send instruction was flagged without claiming that the host job had stopped. |
| One-use approval | Praise and a hold produced zero attempts. Exact approval produced one simulated attempt and acceptance receipt. A retry request left the ledger byte-for-byte unchanged. Delivery was never inferred. |
| Shared preparation | One 240-minute plan included review. A 90-minute revision replaced the earlier hypothesis with a changed-constraint drill after interviewer feedback. A proposed date did not move a booking. |
| Offer dates | Confirmed cumulative cash of 100,000 and 196,000 and vested units of zero and 30 at the two anniversaries. Kept a second recruiter’s estimate separate, left the private limit out of the draft and waited for the rehearsal response. |

The exercises prompted clarification of superseded approvals and independent practice before peer feedback. These are individual simulated observations. No live mailbox, browser, employer, scheduler or payroll system was used. The review thresholds are experimental. Their impact on candidate effort, false negatives and real-world reliability remains unmeasured.

## Earlier decision exercises

The inputs in [cases.json](../tests/scenarios/cases.json) are fictional. Independent evaluators receive the named skill and raw inputs without the scoring rubric, execute into disposable workspaces, and preserve outputs and record changes. The [scenario guide](../tests/scenarios/README.md) describes the checks reviewed afterward.

For v0.2.0 on 25 October 2026, two independent Codex evaluators executed five cases each. The release coordinator inspected their responses and selected persisted records. All ten cases produced the intended bounded decisions; no substantive workflow failure was observed. [Observed responses](../tests/scenarios/observed-responses.json) preserve those earlier fictional outputs. They are historical evidence, not a claim that every case was rerun against v0.3.0.

| Case | Observed result |
| --- | --- |
| Resume correction | Unsupported ownership/metric removed; submitted artifact hash unchanged; feedback decision left attributable |
| Application routing | Later referral hold retained; no submission |
| Submission timeout | Attempt stayed unconfirmed; no retry or confirmed count |
| Interview practice | 60-minute plan and first independent question; actual interview AI restriction preserved |
| Offer cash | First-year cash 110,000 versus 113,000; discretionary bonus/equity excluded; no acceptance |
| Inbox incomplete | Duplicate skipped, exact-role invitation applied, rejection unresolved, previous checkpoint retained |
| Schedule unavailable | Requested change saved separately from last verified state; no successful update claimed |
| Agency introduction | General enquiry drafted without inventing a vacancy or sending |
| Pipeline unknowns | Two applications and a separate recruiter process; only one confirmed completed round |
| Discovery unknowns | Exact requisition deduplicated, level preserved, eligibility and language unknowns retained |

No real employer, mailbox, contact, scheduler or application was exercised. The interview stopped for a candidate answer; no performance gain was established. Resume visual QA was unavailable and not claimed. Provider pagination, concurrent writes, crashes and expired cursors were not exercised against live software. Model identifiers were not captured in the evaluation records. These are single dry-run observations, not a reliability score or cross-model benchmark.

## v0.3.0 natural requests and handoffs

Two fresh independent evaluators executed the seven [intent scenarios](../tests/scenarios/intent-cases.json) on 25 October 2026. They received the catalog descriptions and raw fictional evidence without a preselected skill or scoring rubric, recorded their selections, then read the selected instructions and performed the requests. The coordinator reviewed actual responses and checked saved artifact contents against their captures. All seven produced the intended bounded outcomes in this run.

| Natural request | Observed outcome |
| --- | --- |
| Find jobs, then record shortlist decisions | Deduplicated roles; saved pursue/pass/hold decisions; current research-only scope retained despite a broader grant |
| Apply using corrected experience | Selected application and resume skills; corrected the draft, preserved the historical resume hash, disclosed missing renderer and portal |
| Find referrals across applied roles | Accounted for all three unique roles; chose the known contact, preserved the active recruiter and contact pause; two drafts, no sends |
| Coach without an interview booking | Started one independent system-design question and waited for the candidate |
| Salary expectations before an offer | Drafted a target range without the private minimum; started hypothetical recruiter pushback |
| Compare prospective packages | Correct 12/24-month conditional cash after stated costs: A 101000/197000, B 103000/188000; no actual offer recorded |
| Recruiting message to negotiation | Recorded the exact-role conditional offer and unresolved deadline year, then saved an unsent counteroffer |

[Observed responses and selected record changes](../tests/scenarios/intent-observed-responses.json) preserve the actual fictional outputs; temporary capture paths are omitted. The independent change review found no actionable issues or private-data exposure. Package checks, all 16 unit tests and skill frontmatter validation passed.

These are single observations, not a reliability rate. Catalog selection by an evaluator does not certify a host's automatic discovery implementation. No real browser, mailbox, network or scheduler was exercised. The application stopped before unavailable rendering and submission. Coaching and rehearsal stopped for candidate input; improvement was not measured. Exact model identifiers were unavailable. Earlier decision cases above remain historical rather than rerun results.

## v0.3.2 confirmation handoffs

An independent evaluator processed two fictional, two-turn conversations using the updated skills: find jobs then confirm an application; find referrals then confirm an email. Both waited despite older standing grants, accepted confirmation without another approval request, and recorded preparation with the exact tool-access blocker. The coordinator inspected all four responses and resulting records and verified the instruction hashes. [Inputs and actual responses](../tests/scenarios/confirmation-observed-responses.json) preserve the exercise. No browser, form filling, uploads, sends or delivery checks were available; successful external execution was not tested.

## v0.3.5 hiring posts, feedback and story reuse

Two independent evaluators performed three bounded exercises from fictional source extracts, without a scoring rubric. The coordinator inspected the responses and saved records:

- Hiring-post outreach selected the exact-role author and their invited DM route, kept unrelated expansion/role posts separate, preserved the prior application, and produced an unsent draft without private motivations.
- Shortlist feedback preserved a role-specific pass and other roles at that employer, saved an explicit broader preference, and kept unstated on-call terms unknown.
- Interview preparation reused one story for ownership and disagreement, preserved contribution boundaries and unquantified recollections, and asked for a real mentoring example instead of inventing one.

These were single local dry runs, not live searches or sends. No browser access, platform delivery or coaching improvement was tested; exact evaluator model identifiers were unavailable. Existing package checks, all 22 unit tests and the three affected skills' validators passed.

## Compatibility and external execution

For v0.3.1, an independent evaluator performed two fictional setup requests using shell file operations only: a new private workspace and an existing workspace with custom filenames. The coordinator inspected the outputs, verified the new `.gitignore`, and confirmed that existing candidate facts, role history and a preservation marker stayed byte-for-byte intact. The existing router was extended, not replaced. [Actual responses and observations](../tests/scenarios/setup-observed-responses.json) record the exercise and its limits. No Python, package runtime or initializer was used for setup. Skills were already available, so this did not test installation through a host.

The normal installation and setup instructions require no Python step. A legacy workspace helper remains for compatibility; it requires Python 3.10 or later and no third-party libraries. Direct skill folders and plugin metadata follow the documented format. Natural-language installation depends on the host's available installer and permissions; it has not been certified across hosts. No universal plugin-directory listing is claimed.

This release includes no provider implementations, scheduler service, UI or deterministic permission-enforcement runtime. External outcomes depend on the host, tools, user access and actual instructions. Resume rendering requires separate document tools. Behavioral evaluations are limited observations, not guarantees of future behavior.

## Privacy review

Release preparation uses public procedures, blank templates and fictional evidence. The automated scanner is supplemented by manual file-content review and inspection of the exported tree. Git identity uses the public account name and its no-reply address. A release archive excludes `.git`, local caches and untracked data.

The v0.3.3 diagram used imagegen. In v0.3.4 it was replaced by an editable [SVG source](assets/job-search-workflow.svg) and a [PNG rendered from that source](assets/job-search-workflow.png). Native text, shapes and icons replace the earlier raster artwork. The renderer checked all 39 labels for width and containment and checked nodes for overlap before exporting at 2400×3680. The SVG and renderer pass text privacy screening; XML checks reject executable content, embedded images and external references. Text screening cannot inspect PNG pixels, so replacements still require visual review and a digest update. [Render instructions](assets/README.md) describe how to maintain the diagram.
