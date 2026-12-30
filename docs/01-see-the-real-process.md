# See how the work really happens

Every company has two versions of a process: the written one, and what people do when Thursday gets busy. Tidy up the second version and automate that. Half a day should cover this chapter.

## Sit beside the person who does it

Choose three genuine cases and watch each one being handled. Take a typical case, one that recently went badly, and the strangest one the person can recall. Keep a note of each screen they switch to.

While they work, ask:

- Would anybody spot it if this step were missed?
- What happens if this box has nothing in it?
- How can you tell that it's correct?
- Where do you get that figure?
- What was your signal to begin?

Pay attention to the answer to the first one, because it shows what can go. There is no point automating a report whose absence would pass unnoticed.

## Put it in a grid

Sketches help a group talk. Builders are better served by a grid, since an empty cell is a question still to be answered. Ours is the [process worksheet](../templates/process-worksheet.md).

**Hypothetical example: a small consultancy takes on a client**

| # | What happens | By whom | Where | Starts from | Leaves behind | Time (min) |
|---|---|---|---|---|---|---|
| 1 | Sees that the deal has been won | Sales | CRM | An email | Nothing | 2 |
| 2 | Opens a project | Operations | Project software | The CRM entry | A link to the project | 8 |
| 3 | Sets up billing | Finance | Accounts package | Sales' email | A client number | 6 |
| 4 | Chases an absent tax number | Finance | Email | Nothing | The tax number | 5, followed by days of waiting |
| 5 | Lets colleagues know | Operations | Chat | The project link | A message | 2 |

Hands-on effort comes to 23 minutes. From start to finish it takes roughly a week, and step 4 accounts for almost all of that. Faster typing could win back 23 minutes per client. Adding a tax number field to the proposal form could win back the week, without any automation software.

So measure two things for each step, **effort** and **delay**. What fixes one rarely fixes the other.

## Decide what to do with each step

- **The output goes unused**, like a weekly export into a folder nobody opens. Remove it.
- **Data is retyped**, like a client's name going from the CRM into the accounts. Automate it.
- **A rule is applied**, such as "has a VAT number been given?" Automate it, and send failures to a review list.
- **Loose text is sorted**, for instance routing an email to the correct team. Let AI propose and, to begin with, have a person confirm.
- **A judgement has consequences**, such as agreeing to 20% off. A person decides. The asking can be automated.
- **A relationship is being built**, as in the opening call with a client. Don't touch it.

A step or two often disappears during this exercise. Count that as a win, even if you go no further.

## Give every field one home

Where a field lives in two places, one copy must be the authority. Settle this for each field before you build.

- *Registered name of the client:* the accounting system decides, and everywhere else may only read it.
- *Email for contact:* the CRM decides, and again the rest only read.
- *How the project is going:* the project software decides, with a copy sent to the CRM daily.

Syncing in both directions looks handy. In practice it produces loops, with each side endlessly overwriting the other. Let each field travel one way. Is it unclear which system owns your customer data? Then begin with [putting the CRM in order](https://hexpilotai.com/solutions/crm-pipeline-automation), before other work relies on it.

## Count the cases that don't fit

Pull up the ten most recent cases. How many went through your grid without a detour?

- **9 or 10:** a strong candidate.
- **6 to 8:** automate the usual route, and hand the remainder to a person.
- **5 or fewer:** you have found more than one process. Separate them, or agree a standard first.

We use these bands as a rough guide. They don't come from research. What counts is having a number in place of an impression.

Then take the exceptions one at a time and pick a response: fall back on a default, put a question to someone, or halt. In a first version, halting and adding the case to the review list is entirely respectable.

## Pick the starting signal

The best trigger can be read in only one way.

- **Strong:** a deal has moved to the Won stage.
- **Poor:** a deal has changed. Every tiny edit will set it off.
- **Dangerous:** the word "won" is in an email's subject line. Replies carry it too.

Sometimes checking on a timer is all that's available. In that case, store the last item you dealt with and go back slightly further than you need to. Seeing an item again does no harm once it has a key, as [the chapter on repeat events](03-repeat-events-and-retrying.md) explains.

## Agree what success means

Write one sentence and get it accepted before building starts. For example: "Within ten minutes, each won deal has a message, a billing profile and a project, or else a named person knows the reason it doesn't." It becomes your test later.

Too many candidate processes? Give each a score, as in [this article on choosing your first automation](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit). Where teams can't agree on how the work is done, an [independent look at your processes](https://hexpilotai.com/solutions/business-automation-audit) may help.

Continue with [picking a platform](02-pick-a-platform.md).
