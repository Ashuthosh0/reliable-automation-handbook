# Logins, records and passing it on

Here is how a neglected workflow normally ends. The builder left some time ago, their login lapses, and a week's worth of records never arrives. People move on faster than workflows do. An hour spent on the housekeeping in this chapter stops that from happening.

## Look after your credentials

- **Connect as the business.** Set up something like `automation@yourcompany.example` and protect its sign-in. A workflow connected through an employee's login can reach whatever that employee can, and dies on the day they go.
- **Grant as little as possible.** Reading free slots in a calendar doesn't require the right to delete events. If a vendor has scopes, take the narrowest that will do. Issue a separate key to each workflow, so one can be cut off without the rest.
- **Leave secrets in the credential store.** They have no place in spreadsheets, code steps, notes or URLs. For storage and rotation in detail, read OWASP's [cheat sheet on managing secrets](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).
- **Read an export before you pass it round.** The JSON that n8n produces includes the names and IDs of credentials. HTTP nodes that were imported from cURL may hold authentication headers too ([n8n docs](https://docs.n8n.io/build/manage-workflows/export-and-import), December 2026). Open the file before attaching it to a ticket or adding it to a public repository.
- **Keep a copy of n8n's encryption key if you host it.** Stored credentials are encrypted with it. A database backup won't save you if the key is gone, because nothing can decrypt them ([n8n docs](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/configuration-examples/set-a-custom-encryption-key)).
- **Lock your webhooks.** An unprotected one accepts data from whoever knows its address. Verify the sender's signature, or insist on a secret header.

### If a secret gets out

1. Cancel it straight away. Questions can wait.
2. Issue a replacement, then use the inventory to find and update each workflow that relied on it.
3. Read the vendor's log and look for activity that wasn't yours.
4. Find the route it escaped by, and shut it.

With an up-to-date inventory that is ten minutes' work. Without one, allow a day.

## Keep an inventory

Give every live workflow a row in [templates/automation-inventory.csv](../templates/automation-inventory.csv). The columns cover why it exists, its owner and their stand-in, what triggers it, the systems and credentials involved, where alerts go, how to do the job manually, and the date of the next review. We filled in two rows as examples of how much to write. Remove them when you begin.

Changed a workflow? Change its row before you get up. An inventory hidden in a wiki known only to the builder is out of date inside a month.

## From test to live

A workflow is a change to how the business runs, so release it in stages.

1. **Make a copy.** Tests happen on a separate version connected to test accounts. Live clients are never test data.
2. **Try ordinary cases.** Replay three real ones from the past.
3. **Try difficult input.** Include a duplicate, accented letters, a pair of currencies, a very long piece of text and a missing field.
4. **Break things.** Disconnect the linked systems one by one.
5. **Run side by side.** For a week or two, do the job both ways and compare.
6. **Change over.** Choose a calm day when the owner is in. Avoid Fridays.

Save an export of every version in a repository, together with a line about what is different. After a breakage, "what changed?" is always the first thing people ask.

Test dates as a subject in themselves. State the time zone instead of assuming it. Store complete timestamps that include an offset ([RFC 3339](https://www.rfc-editor.org/rfc/rfc3339)). Then try the week in which the clocks go forward or back.

## Write the handover page

Each workflow gets one page. Imagine a reader who has never come across it, and cover:

- its purpose, in a couple of sentences
- the trigger, and how frequently it fires
- what a completed run looks like, and where you can see one
- the three failures you most expect, with a remedy for each
- a safe way to pause it, and what piles up in the meantime
- **the manual method**, linked to a genuine example
- the person to contact

Now find out if the page works. Have the stand-in pause the workflow, handle a case manually and start it up again, while you say nothing. Wherever they hesitate, the page needs another line.

## Terms to agree with an outside builder

Hiring a freelancer or an agency? Get these settled first:

- Every account is registered to **your** company, and vendors bill you directly.
- You are an administrator from day one.
- The exports, the inventory and the handover page are all given to you.
- It is in the contract who responds to alerts once the workflow is live, and until when.
- When the work ends, the contractor loses access and the keys are changed.

There is nothing unusual here. A good supplier will say yes to all of it, and that includes us. To compare, read [the way we take a project from audit through to handover](https://hexpilotai.com/process) and [a little about the company](https://hexpilotai.com/about).

If personal data passes through a workflow, record two more facts: its destination and its retention period. Workflows that message customers in India are affected by [telecom rules and the DPDP Act](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp). In the US, a clinic's vendors may need [an agreement on patient data](https://hexpilotai.com/blog/hipaa-compliant-ai-receptionist-clinics).

## Switching one off for good

Turn the workflow off and leave it for a month before deleting it. Its credentials shouldn't wait that long: take them away on the day it stops. Enter the date in the inventory, which prevents a well-meaning colleague from reviving it.

About to launch? Take the [go-live checks](../templates/go-live-checks.md) and go through them with a person who didn't build the workflow.

Return to the [contents page](../README.md#contents).
