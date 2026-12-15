---
name: job-search-schedule
description: Configure explicitly requested job-search reminders, recurring research, inbox checks, outreach drafts or bounded applications with the host scheduler. Scheduled runs never send recruiting messages.
---

# Job search schedule

Configure a requested recurrence using available host tools. The package includes no scheduler, mailbox connector or background service.

## Establish the requested run

Read the selected private workspace's `AGENTS.md`, `roles/INDEX.md`, mapped preferences and relevant authorization records. Defaults are `roles/applications.md` for applications and `outreach/contacts.md` for messaging. Keep schedule state in the private `schedules/automations.md`; existing mappings take precedence. Do not use the installed skill directory for candidate data. If there is no workspace, use supplied records or `job-search-setup` when available.

Schedule only a requested reminder, recurring run or monitor. Reuse a valid request within scope. Research, ratings and lighter review cannot enable submission. Recurring applications require explicit opt-in covering eligible roles, locations, exclusions, approved materials, volume, expiry and how to pause. Recheck exact-role holds and user decisions before each attempt. Defer uncovered declarations, attestations or consents to the candidate.

Scheduled outreach is draft-only, even with legacy send grants or individually approved messages. Never schedule replies, application emails or DMs for automatic sending. If asked to auto-send, offer draft preparation and a review reminder. Confirm any changed purpose before creating a substitute job. Use `recruiting-outreach` outside scheduled runs for exact message review.

Resolve purpose, scope, frequency, start/end conditions, timezone, daily/run ceilings and notification intent from the request and records. Ask only about consequential missing choices. Use an explicit IANA timezone for wall-clock recurrences and verify daylight-saving behavior, including skipped or repeated times when relevant. A fixed UTC cadence differs from “each morning”; do not infer timezone from the machine or candidate's residence.

## Inspect the host and existing schedules

Discover the host's current scheduler tools and inspect their capabilities and instructions. Verify persistent execution, workspace access, required credentials/permissions, notification support and whether runs require the application, host or network to remain available. Use supported scheduler operations rather than inventing a daemon or installation hook.

Inspect existing jobs in the same workspace and scope before creating anything. Prefer updating the matching job, preserving unrelated settings. Read the [run and recovery contract](references/run-contract.md) for prompt composition, changes and migration. Flag incompatible legacy jobs and reconcile actual host state before relying on them. A local edit cannot pause an active job.

If unavailable, offer an on-demand review using supplied material, the proposed recurrence and a reusable prompt. State that no new job was configured and identify unverified existing jobs. Never promise unsupported notifications or silently substitute another service.

## Configure and verify

Save the user request's provenance and precise recurring grant privately. Include allowed actions, exclusions, owner/lane, limits, expiration and revocation rules. The scheduler prompt must reload current grants, holds and records on each run; a saved prompt cannot override later pauses. Refer to mapped private facts and approved materials rather than embedding a resume, credentials or mailbox export in the prompt.

Use the host's supported create/update operation, then verify returned identity, status, recurrence, timezone and next run where available. For an unknown outcome, inspect by stable identity before retrying; never create a second job merely because the first response was lost. Persist the job ID and verified configuration privately. If local recording fails after creation, report the existing job and repair its record without recreating it.

Deliver the confirmed schedule, action limits, relevant running requirements and notification behavior. Distinguish configured, pending verification, paused, failed and completed. For changes or cancellation, verify actual host state before reporting success. If a tool fails or no receipt is available, describe that gap. Scheduled runs can use optional sibling skills when installed; their absence does not expand authority or justify claiming an action ran.
