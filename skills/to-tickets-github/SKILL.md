---
name: to-tickets-github
description: "Break a supplied Drive spec, plan, legacy spec issue, or conversation into approved executable vertical-slice GitHub tickets with native dependencies."
---

# To Tickets (GitHub)

Turn approved feature behavior into executable tickets that each deliver a verifiable outcome.

## 1. Gather context

Read the project's spec policy, issue-tracker conventions, triage-label mapping, and domain glossary, where the project has them.
Read a Drive spec only when the user or active ticket explicitly names it as input for this task, along with its accepted prototypes and linked product-owner decisions.
Use its identified revision when available, otherwise record the snapshot date and approved content used for the breakdown.
Keep archived specs excluded from routine discovery and establish current behavior from the code and tests.
When the source is an issue, fetch its full body and comments and inspect its existing children and native blocking edges.
Legacy specification issues remain valid sources until explicitly migrated under the spec policy.
Use approved conversation context when it is sufficient; a multi-ticket breakdown does not itself require creating a spec.
When the user explicitly requested a spec before ticket publication, complete that authorized planning work first.

Reuse an approved breakdown already present in the conversation.
Inspect existing tickets before creating new ones so a rerun does not duplicate work or discard published dependencies.
Explore the affected code only as needed to ground interfaces, prior art, and test boundaries in the current system.
Use relevant architectural decisions and glossary terms throughout.

## 2. Draft vertical slices

Each ticket cuts a narrow, complete path through the layers needed for its outcome, including persistence, service behavior, interface, and verification where relevant.
A slice must be demoable or independently verifiable and fit a fresh implementation context.
Keep related backend and frontend behavior together when they must agree in one delivered change.
A necessary prefactor may come first when it has an independently verifiable contract and makes subsequent slices safer.
Avoid provider-only, schema-only, or test-only foundations that cannot deliver or verify useful behavior independently.

Carry the approved testing boundaries from the supplied planning context into each relevant ticket.
State public behavior checks and a focused browser or simulator scenario for interactive product changes; use proportionate artifact checks for artifact-only work.
When a screen requires a prototype session with the product owner, give that session its own actionable artifact ticket and block affected implementation on its completed handoff.
The handoff must point to the approved prototype and decisions merged into the shared repository, so another machine can use them.

For a mechanical refactor that cannot land as independent vertical slices, use expand-contract: add the compatible form, migrate callers in bounded green batches, then remove the old form.
If batches require an integration branch, state that explicitly and make them block a final integration-and-verification ticket.

Give each slice only genuine blocking edges.
Distinguish implementation prerequisites from conditions that gate live activation, so test-mode work is not blocked by an unrelated launch-only action.
Keep deferred features separate and preserve their actual prerequisites.

## 3. Approve the breakdown

Present a numbered list with each ticket's **Title**, **Blocked by**, and **What it delivers**.
When the project uses design cards and a ticket changes the shape of code, show the card's delta with the list, unless this session already showed one for the same plan.
Each such ticket carries the approved delta in its `## Interface` section.
Ask whether the granularity and dependencies are right and whether any tickets should merge or split.
Iterate until the user approves the breakdown.
An approval already in the conversation satisfies this step for the unchanged breakdown.
Publish after approval; surface material new scope or dependency decisions for approval before adding them.

## 4. Publish executable issues

Use the configured GitHub command-line workflow and verify its active identity matches the account requested by the user before the first write.
Publish in dependency order using the repository's issue templates when it has them.
Apply the mapped ready-for-agent label, one kind, one priority, and any routing labels the issue-tracker conventions define.
When the product owner must see the built result before it merges, say so in the ticket with the label the project uses for it.
Keep work that needs a person present out of any unattended agent queue, using the project's routing labels.

Each issue is self-contained: copy every outcome, interface, acceptance criterion, testing boundary, and verification step needed to implement and review that slice without reading a spec.
An optional source link may identify the supplied Drive document and relevant section with its snapshot date or available revision for provenance.
A source link alone is not a request to read the spec, and it must not carry requirements omitted from the issue.
Implementation and review must remain possible without Drive access.
If required planning decisions remain under review, keep affected implementation blocked until those decisions are approved and recorded in the ticket.
Link accepted prototype artifacts at durable revisions rather than local files or chat-only previews.
Put implementation detail in the ticket only when needed to make the slice unambiguous; a decision-rich prototype excerpt may be retained with its source.

Create native GitHub `blocked_by` relationships for every dependency and verify each edge immediately.
Use native sub-issues when an existing tracking parent or an explicitly approved grouping applies.
Create an optional thin tracking epic only when grouping helps; it holds a short goal, optional source links, and children, and is excluded from executable work routing.
The Drive spec itself is not an executable issue or a new queue entry.

Preserve existing tickets, parent status and body, and dependency edges unless the user has separately authorized a specific migration or change.
Publishing children is not permission to close or rewrite a legacy specification issue.
On a partial failure, report the created issue identifiers and missing edges so a retry resumes instead of duplicating them.

## 5. Verify the handoff

Read back every published issue and verify its self-contained scope and verification, labels, optional source URL and snapshot date or revision, prototype references, parent relationship, and all intended native dependencies.
Return the ticket links, the eligible starting work, and unresolved blockers.
Implementation follows the repository's own ticket workflow.
