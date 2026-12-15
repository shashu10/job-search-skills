# Timeline and review status

## Make the next week visible

Read the candidate’s actual availability and target dates. For each active process extract the latest verified round, deadline, requested action and source. Distinguish desired offer date, response deadline, notice, start date, proposed appointment and confirmed booking. Preserve named time zones. Flag conflicts before proposing options. A target cannot establish a booked date.

Show the earliest consequential deadline, what to do next and what must wait. Work backward from confirmed rounds. Subtract unavailable blocks and shared preparation once. Do not multiply a total by days or allocate a weekly budget separately to each employer. Reserve a realistic retry or review block. For example, with six hours remaining and a two-hour independent design exercise shared by two interviews, allocate only four more hours across both processes.

Replan when a date moves. Show the old block, the new block and what to drop or postpone. If the minimum practice no longer fits, present a lean plan and offer a draft request for time. No calendar change, reply, automatic extension or scheduling is implied. Use `job-interview` for the focused roadmap and `job-inbox` for requested reconciliation.

When no dates exist, offer a movable 12-week sketch. Begin discovery and baseline practice together, replace general study with targeted drills when rounds arrive, and reserve time for comparisons and negotiation. Treat this as a planning exercise. When giving market benchmarks, distinguish the full search through first offer from one employer’s interview cycle. Cite dated source definitions and explain selection effects. Avoid a promised date.

## Review the workload

Read the mapped review rules, current preferences and only the relevant item records. Report by task and comparable scope. A useful line might be “8 of 9 reviewed openings were useful. One more review is needed before I can suggest shorter previews. Two unreviewed openings are waiting.”

For a reliable count use the [optional local counter](../scripts/review_window.py) when Python 3.10+ is available, or follow the same rules directly. Run `python3 scripts/review_window.py` from the installed `job-pipeline-review` skill directory, or pass the script’s absolute path. No setup or persistent copy is required. Supply an ephemeral JSON projection on standard input with opaque IDs and events in chronological order. Omit personal content. Use the last relevant reset as the lower boundary when assembling the projection. Only pass user-reviewed, distinct material units. Group reposts and cosmetic changes under their original ID. Keep audit rows separate.

```json
{"task":"role","scope":"product-r2","events":[
  {"item":"r1","rating":"useful"},
  {"item":"r2","rating":"missed"},
  {"item":"r3","rating":"skip"}
]}
```

Use tasks `role`, `resume`, `contact` or `answer`. Map an accepted accurate variant or correct mapping to `useful`. Include `{"reset":true}` at a material failure or incompatible change. Later explicit re-ratings replace a vote in its original position. A skip adds nothing. The counter only checks the numerical window. Verify scope, identity, quality, consent, prior declines and sampling separately. If evidence is incomplete stay in full review.

For a requested friction audit compare minutes per reviewed artifact, avoidable repeat questions, material corrections, skipped reviews and excluded roles worth reconsidering. Mark missing measurements unknown. Do not treat lighter previews or positive ratings as hiring success or authorization to act.
