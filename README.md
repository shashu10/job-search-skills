# Job Search Workflows

Use the AI agent you already have to find roles, tailor a resume, prepare for interviews and compare offers. Keep your search in a private folder. Change your mind without starting over.

## Get started

Ask an agent that supports installing skills from GitHub to do the following.

```text
Install all the job-search skills from https://github.com/shashu10/job-search-skills
```

Then try this request.

> Start with my resume. Ask what work I want, what would make an offer worthwhile and how much time I have. Save a short brief in a private folder. Show me five relevant openings, including one stretch role if it makes sense. Wait for me to choose.

You can also supply job descriptions or try the [fictional walkthrough](examples/walkthrough.md) with no accounts connected. For an existing search, ask the agent to **upgrade my workspace in place, preserve my records and flag any old jobs that might send messages**. Updating these files cannot stop an existing scheduler. See [upgrading](skills/job-search-setup/references/upgrade.md).

![Job search workflow from career evidence and opportunities through applications, referrals, practice and offers.](docs/assets/job-search-workflow.png)

[Editable SVG](docs/assets/job-search-workflow.svg)

## Find and Apply to Jobs

> Number 2 is a good fit, but put it on hold. For the next two weeks, include team lead roles. Keep my travel limit.

The agent saves each decision separately, explains why the next shortlist changed and can undo a preference. Ask it to show a role it filtered out. Review a tailored resume against your master, including what changed and which claims need evidence.

Confirm an application or set a bounded portal submission rule. The agent reuses covered answers, asks only about missing details and checks for a receipt. For example, an answer about a relative’s current employment does not settle a question about past shareholdings. Personal certifications stay with you.

## Find and Request Referrals

> Check my former teams and the contacts I’ve shared. Find a relevant introduction for each role. Adapt my template and leave the drafts for review.

A former employer can prompt you to recall people outside LinkedIn. The agent distinguishes confirmed relationships from possible introductions. Choose **Edit**, **Wait** or **Approve this message**. Approval covers one exact message, including the account, audience and attachments. Changed drafts need a new decision. Scheduled outreach stops at drafts.

## Ask Interview Coach

> I have four hours total for a design round and a customer demo. Use my study material. Give me a short plan and let me try the first exercise independently.

Use trusted lessons, practice under the actual round’s rules and turn feedback into the next exercise. Ask for a brief you can share with a peer or coach. You can practice without a scheduled interview.

## Ask Offer Negotiator

> Help me rehearse a counter and ask for time. Compare cash and shares I would actually vest at 12 and 24 months. Show what could change my decision.

Distinguish salary benchmarks, recruiter estimates and actual offers. Compare working conditions and growth alongside compensation. You decide what to ask for and whether to accept.

## Decide how much to review

Rate suggestions with 👍, 👎 or plain language. “Good match” and “apply” are separate decisions. The agent can offer shorter previews for one task at a time after enough reviews. You can decline, restore full review or correct a single item. [Review rules and pilot thresholds](skills/job-search-setup/assets/workspace/references/reviews.md)

Ask **“What needs my attention?”** for deadlines, decisions and the next useful action. Reconcile replies from supplied excerpts or an authorized inbox. Request recurring work only if your agent has a scheduler.

Your AI provider may process information you share. These skills give the agent instructions. Your host controls actual access to email, browsers and other tools. For manual sending only, keep send tools disabled. The package requires no new service, MCP server or telemetry.

[Releases](https://github.com/shashu10/job-search-skills/releases) · [Skill map](docs/agent-reference.md) · [Validation](docs/VALIDATION.md) · [Contribute](CONTRIBUTING.md) · [MIT license](LICENSE)
