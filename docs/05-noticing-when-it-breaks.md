# Noticing when it breaks: errors and monitoring

When people do a job by hand and it goes wrong, you hear about it. A workflow can die late on Friday, and on Monday everything still looks peaceful. There are three ways for it to let you down, and each one needs an alarm of its own.

1. **It stopped with an error**, perhaps because an API refused the call. An error alert picks this up.
2. **It didn't start**, because a token ran out or somebody turned the trigger off. A heartbeat or a volume check picks this up.
3. **It finished and got it wrong**, such as the correct record in the wrong currency. Only reconciliation picks this up.

The usual setup covers the first and nothing else.

## Errors: write alerts that say what to do

Whoever receives the alert should be able to fix the problem, not go looking for it. Try this pattern:

> **"Create billing profile" stopped: new client setup is incomplete**
> Deal 4821 (link), run (link).
> Cause: there is no tax number.
> Finished: project, CRM. Outstanding: message to the team, billing.
> Next step: fill in the tax number and choose Rerun.
> For: Finance. This is the third one this week.

Don't put personal data in it. Link to the record, where access is already controlled.

### Know your tool's habits

**n8n.** An error workflow can be linked to yours. It begins with an Error Trigger node, has to be published, and stays idle during manual test runs. See [the Error Trigger page](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.errortrigger/).

**Make.** You can attach error handlers which retry, skip, commit, roll back or put in a substitute. When a scheduled scenario keeps failing it gets turned off, after three runs unless you change the default. For scenarios with an instant trigger, this happens at once. See [Make's guide to handling errors](https://help.make.com/Overview-of-error-handling).

**Zapier.** You can replay a failed run manually. Having it replayed for you calls for a paid plan. See [the help page on replays](https://help.zapier.com/hc/en-us/articles/8496241726989-Replay-Zap-runs).

We checked all three in December 2026. Take special care with Make. A single error with no handler is enough to turn off a scenario fed by a webhook, after which new events may be queued or lost. Any step that could fail should have a handler.

n8n holds a surprise as well. Tell a node to carry on after an error, and the run is recorded as successful, so no error workflow starts. Our [n8n file](../examples/n8n-enquiry-intake.json) gets round this. It answers the caller and then finishes that branch on a **Stop and Error** node, which makes the alert go out. To stay simple, it answers "try later" to every kind of CRM error. For live use, separate the 4xx errors and send them to review, as [the retrying chapter](03-repeat-events-and-retrying.md) recommends.

## Silence: check that it ran at all

You can catch most of these with two modest checks.

**A heartbeat.** At the end of each scheduled run, the workflow stores the time in a table. Something separate reads that table and raises the alarm over any time that is too far back. Run the reader on another platform if you can. When both share one tool, a single outage silences them together.

**A volume check.** Set today's total beside those for the same day in the last few weeks. Some hypothetical settings:

- *Leads from the website:* 15 to 40 on a normal weekday. Alert after 4 working hours without one.
- *Invoice sync:* 60 to 90 on a normal weekday. Alert when fewer than 30 have gone through by 5 pm.
- *New client setup:* 0 to 3 on a normal weekday, which is too few for a volume check to mean anything. Send a test record through every week.

Work out your own ranges from one month of runs. Be strictest with leads, since a form that has gone quiet is losing you sales. We describe what is at risk in [our article on answering enquiries in 60 seconds](https://hexpilotai.com/blog/speed-to-lead-60-second-response-ai).

## Wrong results: compare the systems

Pick one question, put it to both systems every day, and see if they agree.

- The CRM says 4 deals were won yesterday. There are 4 new projects, but 3 billing profiles.
- Report the absent one, with a link to it.

Totals alone can mislead, because a duplicate hides a gap. Match the identifiers too, and where money is involved, match the sums. No other check is as good at turning up faults that nobody saw coming. If the business has [a dashboard that updates live](https://hexpilotai.com/solutions/live-analytics-dashboard), show the number of mismatches there.

## One list for everything unfinished

A chat thread is a poor place to track work. When a workflow gives up on an item, it should add a row to a table with these six columns:

- **Workflow and step**, so that patterns stand out
- **Link to the record**, so that it can be opened
- **Reason, in everyday language**, so that it can be fixed
- **Date added**, so that you can see how old it is
- **Owner**, so that it is someone's job
- **Status**: open, fixed or ignored

Set a limit on age, for instance one working day. Once an item passes it, the owner's manager is told. A list that only gets longer is telling you to change the workflow. Waiting won't help.

## Protect people from alert fatigue

- Interrupt someone only when they have to act immediately. Everything else can wait for the daily summary.
- Merge duplicates. Nobody needs 42 messages when one can say "42 failures, same cause".
- Keep track of which alerts got a response. If it's a small share, remove the alert or make it less sensitive.
- Once a month, fire a test alert. The channel itself can fail.

Google gives similar advice for systems on a far bigger scale. According to the [monitoring chapter of its SRE book](https://sre.google/sre-book/monitoring-distributed-systems/), a page is only justified if it is actionable and takes a human to deal with.

## Thirty minutes, once a month

1. For every workflow, note how many runs there were, how many failed and how many items went to review.
2. Find the three commonest causes of failure, and remove one of them.
3. Look for workflows that never ran. Learn why, or retire them.
4. List credentials that will expire within 60 days.
5. Compare the units you have used with your plan's allowance.

Write the outcome in the [automation inventory](../templates/automation-inventory.csv). Perhaps other people would like to see the figures too. If so, read [how a live page can take over from monthly spreadsheets](https://hexpilotai.com/blog/live-kpi-dashboard-replace-monthly-reports).

Continue with [logins, records and passing it on](06-logins-and-passing-it-on.md).
