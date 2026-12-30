# Repeat events and safe retrying

Suppose a request times out. Did it fail? You can't tell, because the other side may have finished the job. Suppose also that the same event is delivered to you again, which does happen. Trying again rescues work that was lost, and it is also how duplicates are born. A dependable workflow deals with both sides.

The word for the property you want is **idempotent**: carrying out an operation a second time changes nothing further. Marking an invoice "paid" has that property. Increasing a balance by 100 lacks it. Our [glossary of automation terms](https://hexpilotai.com/glossary) has a brief entry.

## Choose a key for every event

A key should come from a detail of the event that stays fixed.

- **A form is submitted.** Use the submission ID from the form tool. Avoid the email address, as someone may have good cause to submit twice.
- **A deal is won.** Use the deal's ID with "won" added. The ID by itself falls short if other stages will set off work later.
- **A daily report runs.** Use the report's name and the date, not the moment the job began.
- **An invoice is uploaded.** Use the supplier and the invoice number, not whatever the file was called.

The rest is a job for the database. With a unique column, a repeat is turned away even if it lands at the very same moment. "Look first, then create" can't promise this, since two copies may both finish looking before one of them creates anything. No-code users should pick a table or data store with unique keys, then test that a repeat truly gets rejected.

## Which failures are worth another go?

**Try again**

- *The connection dropped or timed out.* The outcome is unknown and may be a success. Use the same key when you repeat it.
- *429.* You have sent too many requests. Pause for the period the service gives you, then repeat.
- *500, 502, 503 or 504.* The problem is on their side. Make a few more attempts.

**Don't try again**

- *400 or 422.* What you sent is faulty. Pass it to the review list.
- *401 or 403.* It concerns permission or credentials. Tell the owner immediately.

**It depends**

- *404.* The item isn't there. Review it in most cases, and retry only where it was created a moment ago.
- *409.* There is a conflict, commonly because the record exists already. Look that record up and continue.

## Space the attempts out

Picture a hundred workflows all knocking again at the same second on a service that is already in trouble. To avoid that, make every wait twice as long as the last, up to a ceiling. Stop after a set number of attempts, and choose the actual moment at random within the wait. The reasons are set out by Amazon's engineers in [their article on jitter, backoff and timeouts](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter). It carries a second warning, too. If each of several layers makes three attempts, the attempts multiply and become a flood.

In n8n, a node's **Retry On Fail** option goes up to five tries, spaced by five seconds at most ([n8n docs](https://docs.n8n.io/integrations/builtin/rate-limits/), December 2026). A brief hiccup will be covered. An outage of ten minutes won't. When a fault lasts, store the item and let a scheduled workflow collect it afterwards.

## The lost reply

Here is the case that surprises experienced builders. Your workflow tells the accounts package to raise an invoice, and it does so. Its answer never reaches you. With nothing on record, your workflow asks again, and now there are two invoices.

Your own database key is no protection, as your side never heard that the first attempt had worked. There are three remedies, and we list the strongest first.

1. **Put an idempotency key on the request.** Where a service accepts one, asking again brings back the original result. [Stripe's explanation](https://docs.stripe.com/api/idempotent_requests) is a good one. Reuse a key and you receive the stored response. Alter the payload and you receive an error. Keys on v1 can be removed after 24 hours.
2. **Store your key inside the record.** An invoice has a reference field, so the deal ID can go there. Look for it ahead of every retry.
3. **Compare the two systems each day.** Match invoices against won deals and report whatever doesn't pair up.

What if a service allows neither of the first two, and a duplicate would cost you money? Then no automatic retry. Let a person deal with it.

## Watch it work

You can see all this in [examples/dependable_run.py](../examples/dependable_run.py). It adds a client to a CRM, opens a project and sets up an invoice. The services are fakes, written to fail.

```bash
python examples/dependable_run.py
```

It runs through six situations, and tests the number of records left by each.

1. *Success after two 503 replies.* The code tries again, with random waits that grow.
2. *An event that comes back.* The run is complete, so the repeat is ignored.
3. *The work is done but the reply goes missing.* Asking again under the same key returns the same record.
4. *Faulty data.* It halts straight away with the status "for review", and carries on after the data is put right.
5. *A service that stays down.* Four tries are made, and the status becomes "try again later".
6. *A process killed in the middle.* Another worker picks it up as soon as the reservation has lapsed.

Most of the protection comes from two mechanisms. A **reservation** that expires prevents two workers from handling the same event. **Storing the result of each step** means that a rerun starts where the last one ended. Reservations here run for five minutes, and yours must outlast your slowest run. The demo uses SQLite in a single process. With more than one server, move to a shared database, PostgreSQL for example.

## Doing the same without code

- Begin by adding the event's key to a table that insists on unique values. Refused? Then end the run.
- Ahead of any "create" step, either look for your reference or include an idempotency key.
- If the app offers "create or update", choose it over plain "create".
- Keep the ID of each new record once an important step is through.
- When you rerun, start at the step that failed and not at the top.

In our [n8n file](../examples/n8n-enquiry-intake.json), the request ID is used to build an `Idempotency-Key` header. This does nothing unless your CRM respects the header, so read its API documentation.

These habits matter wherever customers are on the receiving end, including [phone agents that take bookings](https://hexpilotai.com/solutions/ai-receptionist-inbound-voice-agent), [confirming cash-on-delivery orders](https://hexpilotai.com/blog/cod-confirmation-rto-reduction-d2c) and anything else that sends a message. One text that turns up late is easier to forgive than the same text three times.

Continue with [human sign-off and AI](04-human-sign-off-and-ai.md).
