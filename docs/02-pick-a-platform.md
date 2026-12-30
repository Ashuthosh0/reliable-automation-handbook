# Pick a platform: Zapier, Make, n8n or code

You may not need one. When a process starts and ends inside the same product, look at the rules built into it. They cost nothing beyond your plan and are easier to run. If a CRM can assign its own leads, an outside workflow for that is a step backwards.

For everything else, all three of these tools will carry a record between apps. What separates them is the way you are billed, the place they run, and the control you get when something fails.

## The three tools

**Zapier** presents a workflow as a list of steps.
- Billing: each task that succeeds.
- Without paying: 100 tasks a month.
- First paid level: from 19.99 US dollars monthly on annual billing, which includes 750 tasks.
- Hosting it yourself: not possible.
- Good for: brief workflows across a wide spread of apps.

**Make** gives you a canvas to draw on.
- Billing: credits. A module action normally uses one.
- Without paying: 1,000 credits a month, and schedules no tighter than every 15 minutes.
- First paid level: 9 US dollars monthly.
- Hosting it yourself: not possible.
- Good for: moderate volume with logic that branches.

**n8n** has a canvas as well, and lets you add code.
- Billing: complete runs. Their length makes no difference.
- Without paying: the community edition, on your own server.
- First paid level: 20 euros monthly on annual billing, which includes 2,500 runs.
- Hosting it yourself: possible.
- Good for: lengthy workflows, custom code, and data that you prefer to hold on your own machine.

We read these figures on the vendors' own pages ([Zapier](https://zapier.com/pricing), [Make](https://www.make.com/en/pricing), [n8n](https://n8n.io/pricing/)) in December 2026. Plans at all three move often. Look again before you commit to a budget.

People often call n8n open source. Strictly, it isn't. Under its [licence](https://github.com/n8n-io/n8n/blob/master/LICENSE.md) you may use and modify it for your internal business purposes, while reselling is restricted. Most firms will never notice. A company that sells software might.

## Compare units first, then prices

**Hypothetical workload:** 3,000 runs a month of a workflow that has a trigger plus four actions.

- **Zapier: 12,000 tasks.** That is 3,000 x 4. The trigger isn't charged, and nor are filter or formatting steps.
- **Make: around 15,000 credits.** Here it is 3,000 x 5 module actions, each using one credit.
- **n8n Cloud: 3,000 executions.** Every run counts once.

What does that mean in money? On Zapier it goes past the tier for 10,000 tasks, which is 129 US dollars a month on Professional with annual billing. Make would come to about 27 US dollars, provided its listed rate of 1.80 for 1,000 credits still applies at this size. n8n would need the Pro plan at 50 euros, since Starter ends at 2,500.

Shrink the job to 300 runs a month with a single action and the picture flips. The cheapest paid Zapier plan is enough, you are finished in minutes, and none of those gaps matter. Always count your own units before you compare.

Watch for two surprises:

- **Loops.** Working through 200 lines of invoices in one run could be charged as a single execution or as several hundred units.
- **Triggers that poll.** With some tools you pay each time they look for new items, including when they find nothing. A webhook is the better choice.

## Questions the pricing page won't answer

1. **Is your most obscure app there?** Everyone supports the famous ones. Your regional accounts package is another matter.
2. **Can the connector do the precise thing you want?** "Works with X" sometimes stretches no further than adding a contact.
3. **Is there a step for calling any API?** When a connector isn't enough, that is how you get round it.
4. **How does it react to error after error?** Certain tools turn the workflow off. More on this in [noticing when it breaks](05-noticing-when-it-breaks.md).
5. **Will it let you export?** You'll want that for backups, for reviews and for leaving.
6. **In which places is data handled and kept?** The law or a contract may limit your options.

Open a trial account and build the most difficult step before the others. When the strange one in the middle runs, the easy ones will follow.

## The real bill for hosting n8n yourself

There is no subscription for the community edition. There is still a server to run, with updates, certificates, backups and access rights to look after. A team with nobody who does that already will find the cloud plan better value than it first appears. Hosting it yourself makes sense for very large volumes, for systems that can only be reached on your own network, or for data that has to remain on your infrastructure.

Some credentials work differently between the cloud and self-hosted editions. They are listed in our [n8n tutorial, from webhook to calendar](https://hexpilotai.com/blog/first-n8n-ai-agent-workflow).

## When to write code

Go for a script or a small service if any of these is true:

- Developers will be looking after it for years.
- It handles a lot of items, with little to do for each.
- Code review and automated tests are required.
- The branches no longer fit on a single screen.

Plenty of teams combine both, linking the apps visually and coding only the awkward piece. Needs vary widely. A founder working alone may be happy with Zapier, while an [online retailer or software company handling many orders](https://hexpilotai.com/industries/ecommerce-d2c) will want queues.

## Short version

| Your situation | Go with |
|---|---|
| It all happens in one product | The rules in that product |
| Popular apps, no developer, below roughly 1,000 actions a month | Zapier |
| A number of branches, and no appetite for servers | n8n Cloud or Make |
| Data you must hold yourself, custom code or lengthy workflows | n8n |
| It is central to what you sell | Your own code |

Should you prefer to have it built, we work at a distance with [companies in India](https://hexpilotai.com/locations/india/workflow-automation) and [companies in the United States](https://hexpilotai.com/locations/united-states/workflow-automation). Whoever does the building, these decisions still come first.

Continue with [repeat events and safe retrying](03-repeat-events-and-retrying.md).
