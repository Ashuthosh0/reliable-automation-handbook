# Go-live checks for a workflow

Name of workflow: ____ Version no.: ____ Owned by: ____ Reviewed by (someone other than the builder): ____ On: ____

## When things fail

- [ ] While testing, we received a genuine alert
- [ ] While testing, we disconnected each linked system once
- [ ] The systems are compared with one another every day
- [ ] Someone is alerted if nothing happens
- [ ] A named person gets each error, along with a link to the record

## The process itself

- [ ] We took out every step that serves nobody
- [ ] One sentence says what "finished" means
- [ ] Where systems share a field, a single one is in charge of it
- [ ] All the exceptions we know of lead to a default, a question or a halt

## Repeats and further attempts

- [ ] Every event carries a key, and a repeat can't be stored
- [ ] We sent one event two times and got a single set of records
- [ ] 5xx, 429 and timeout errors are tried again, up to a limit
- [ ] Faulty data is never retried and goes to the review list
- [ ] After a failure, a rerun picks up at the step that failed

## Choices people make

- [ ] A person approves any deletion, payment, contract or access
- [ ] Every approval comes with a time limit, a nudge and a stand-in
- [ ] Silence is treated as a refusal
- [ ] Rules and set lists are used to check whatever AI produces

## Protection

- [ ] The accounts behind connections are the company's, not an individual's
- [ ] No connection can do more than its job requires
- [ ] Webhooks reject callers without a signature or secret
- [ ] Exports, notes, code steps and URLs are free of secrets
- [ ] Personal data is kept out of alerts and logs unless needed

## Passing it on

- [ ] Its inventory row has no gaps
- [ ] The handover page covers the manual method
- [ ] Without assistance, the stand-in has stopped it and started it again
- [ ] We exported this version and filed it
- [ ] The next review is on the calendar

---

From the Reliable Automation Handbook by [HexPilot AI](https://hexpilotai.com). CC BY 4.0 applies.
