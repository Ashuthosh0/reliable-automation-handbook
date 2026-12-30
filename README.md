# The Reliable Automation Handbook: Workflows in n8n, Make and Zapier

Joining two apps together takes an afternoon. Trusting the result for a year takes more thought: work has to move without a push, and somebody has to hear about it when it doesn't. That second part is what this handbook is for.

Two kinds of reader will get the most from it. One runs operations and is picking a first process to automate. The other already builds workflows, and has seen them pass in the editor and then fall over with real data. Inside are six chapters on n8n, Make and Zapier, some tested Python, an n8n example, a worksheet for mapping a process and a list of go-live checks.

The maintainer is [HexPilot AI](https://hexpilotai.com). We design [automations that link sales, finance and project systems](https://hexpilotai.com/solutions/workflow-automation).

## Contents

**Chapters**

1. [See how the work really happens](docs/01-see-the-real-process.md): what people do today, and which parts could simply go.
2. [Pick a platform](docs/02-pick-a-platform.md): Zapier, Make, n8n or your own code, with the bill worked out for each.
3. [Repeat events and safe retrying](docs/03-repeat-events-and-retrying.md): how one client ends up with one invoice, never two.
4. [Human sign-off and AI](docs/04-human-sign-off-and-ai.md): the choices a person should keep.
5. [Noticing when it breaks](docs/05-noticing-when-it-breaks.md): finding out before your clients do.
6. [Logins, records and passing it on](docs/06-logins-and-passing-it-on.md): keeping things running after the builder has gone.

**Files to take away**

- [Process worksheet](templates/process-worksheet.md): a single page, completed before anyone builds.
- [Go-live checks](templates/go-live-checks.md): all of them ticked before you switch on.
- [Automation inventory](templates/automation-inventory.csv): a spreadsheet of what is live, who owns it and where its alerts go.
- [Dependable run](examples/dependable_run.py): Python with its own tests and no extra packages. Shows reservations, saved steps and retries.
- [n8n enquiry intake](examples/n8n-enquiry-intake.json): eight nodes, covering validation and what to do on an error.

A caution about the n8n file. We compared its parameter names with n8n's public source code in December 2026, and the JSON is valid. Nobody has run it on a live n8n instance. Use it as a first draft and try it in your own.

## Is your process ready?

Look for four signs:

- **Someone will look after it.** You can name the person who owns the workflow once it is live.
- **The information is in a system.** If part of it is only in a colleague's head, it can't be automated yet.
- **It follows a pattern.** The steps don't change from case to case, and one page is enough for all the exceptions.
- **It comes round often.** Anything rarer than weekly seldom earns back the effort.

No owner, or no data in a system? Sort that out before anything else. And a job that uses up ten minutes a month is best left as a manual one.

Expect the straightforward route to be built fast. The worth of a workflow shows on bad days: a slow service, the same event delivered again, an approver on holiday. That is why four of our six chapters deal with bad days.

## What a durable workflow looks like

```mermaid
flowchart LR
  A[Something happens] --> B{Handled already?}
  B -->|Yes| Z[End here quietly]
  B -->|No| C[Validate the details]
  C -->|Faulty| R[Queue for a named person]
  C -->|Fine| D{Is a judgement needed?}
  D -->|Yes| P[Someone says yes or no]
  D -->|No| E[Write to every system]
  P -->|Yes| E
  E -->|Passing fault| F[Pause and try again]
  F --> E
  F -->|Out of attempts| R
  E --> G[Record the outcome, add to the tally]
```

Hold your own workflow up against that picture. Three boxes tend to be absent: the "handled already?" test, the queue for a named person, and the tally of runs.

## Principles we build by

| Principle | The thinking behind it |
|---|---|
| Remove a step before you automate one | Work that no longer exists takes no time at all |
| Expect duplicates from every source | Put a key on each event, and have a database turn away the repeat |
| Try again after faults, never after errors in the data | Waiting can cure a timeout. It can't supply a missing email address |
| Get a human yes for contracts, access and money | Name the person, and name their stand-in |
| Treat silence as a warning | If a workflow never begins, it has no error to report |
| Aim for a one-minute explanation | Build several small workflows and connect them |
| Connect through company accounts only | The link should not belong to the individual who made it |

## Where first attempts go wrong

- **One enormous workflow.** Touch one corner and an unrelated step fails. Give each workflow a single job.
- **Alerts in a channel that belongs to nobody.** Each reader supposes another has dealt with it. Every workflow needs its own named owner.
- **Retrying whatever fails.** Faulty records go round for ever and the receiving service is swamped. Set a limit, and retry passing faults only.
- **Looking for a record, then making one.** Two copies can both look, both see nothing, and both carry on. Let the database enforce a unique key.
- **Building from the manager's description.** The first week brings cases that the manager left out. Sit through three real ones beforehand.

## Sources and more to read

**Vendors and engineers**

- Official help for [n8n](https://docs.n8n.io/), [Make](https://help.make.com/) and [Zapier](https://help.zapier.com/hc/en-us)
- Stripe's page on [idempotent requests](https://docs.stripe.com/api/idempotent_requests), a pattern worth borrowing
- Amazon engineers on [backoff, jitter and timeouts](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter)
- The [monitoring chapter](https://sre.google/sre-book/monitoring-distributed-systems/) of Google's SRE book

**HexPilot AI articles**

- [Choosing what to automate before anything else](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit)
- [The price a small team pays for copying and pasting](https://hexpilotai.com/blog/workflow-automation-n8n-make-zapier-copy-paste)
- [From quote to signature](https://hexpilotai.com/blog/proposal-automation-quote-to-signed-contract)
- [Build an n8n agent that proposes meeting times](https://hexpilotai.com/blog/first-n8n-ai-agent-workflow)
- [Glossary, with idempotency, webhooks and more](https://hexpilotai.com/glossary)

**Pages for particular sectors:** [e-commerce](https://hexpilotai.com/industries/ecommerce-d2c), [education and coaching](https://hexpilotai.com/industries/education-coaching), [legal practices](https://hexpilotai.com/industries/law-firms) and [real estate](https://hexpilotai.com/industries/real-estate).

## Who we are

HexPilot AI is an automation agency in India, working with teams around the world. None of this handbook depends on hiring us, and your first workflow is worth making with your own hands. When something won't budge, [tell us about the process](https://hexpilotai.com/contact), or see [the stages of a project with us](https://hexpilotai.com/process).

## Suggest a correction

Vendors alter prices and default settings, so reports of those are the most useful. Please open an issue and link to where you saw it. Our last check of prices and vendor behaviour was in December 2026.

## Licence

The code is MIT. Everything written, templates included, is CC BY 4.0. Details are in [LICENSE.md](LICENSE.md).
