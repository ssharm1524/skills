---
name: to-spec-drive
description: "Synthesize the approved conversation into a reviewed Google Drive planning snapshot, without another product interview."
---

# To Spec (Google Drive)

Turn the conversation and existing codebase understanding into a Google Drive planning snapshot.
Synthesize settled decisions rather than repeating the interview.

## 1. Gather the contract

Read the project's spec policy and template, its domain glossary, and the relevant architectural decision records, where the project has them.
Read a Drive document or legacy specification issue in full only when the user or active ticket explicitly names it as input for this task, including linked product-owner decisions and the issue's comments.
Keep the archive excluded from routine discovery.
Explore the relevant existing behavior when the conversation has not already established it.
Update the supplied spec when requested, or create the requested target without searching the archive for related plans.

Separate confirmed behavior, out-of-scope work, and unresolved decisions.
Carry source links for product-owner decisions that change the spec.
Record unresolved decisions with the work they block; do not invent an answer or reopen settled decisions.

## 2. Set the testing boundary

Reuse testing boundaries already approved in the conversation or source spec.
When boundaries remain undecided, propose public behavior seams and obtain agreement before finalizing them.
Prefer the highest existing application interface that exercises the owned behavior with real internal collaborators.
Keep external-provider contract checks separate from application behavior and use focused browser or mobile checks for visible interactions.
Describe observable outcomes rather than private methods, internal collaborator mocks, or database-row assertions.
Follow the project's testing contract and module-design guidance for the feature rather than adding a second implementation workflow.

## 3. Write the Drive spec

Use the available Google Drive and Google Docs skills and connected tools to create or update the requested native Google Doc in the project location identified by the spec policy.
If the connected tools or required location are unavailable, report the blocker instead of creating a repository copy or specification issue.
Use the template in the spec policy.
Use the glossary's domain vocabulary and preserve agreed behavior, limitations, policy choices, testing boundaries, and accepted prototype references.
Identify the document as a dated planning snapshot with its source decisions, not evidence of current implementation or a document that must track later changes.
State interfaces and invariants at the product or module boundary instead of listing implementation file paths.
When a prototype encodes a decision more precisely than prose, retain only the decision-rich excerpt and link its durable source.
Distinguish product policy from architecture; reserve architectural decision records for decisions that warrant one.
When the project uses design cards and the plan changes the shape of code, put the card's delta in the spec and show it to the user, unless this session already showed one for the same plan.

Keep the complete specification in the Drive document without adding its body to the repository or GitHub issue queue.
Implementation issues carry every requirement needed for their executable slices; an optional document URL and snapshot date or revision record provenance without requiring Drive access.
An optional tracking epic carries a short goal and links, not a second specification.
For an explicitly authorized legacy migration, preserve the approved content and existing issue relationships under the migration procedure in the spec policy.
Otherwise leave existing issue bodies, status, and dependencies intact.

## 4. Publish the reviewable result

Read the saved document back and verify its decisions, references, and testing boundary match the approved context.
Verify the document URL resolves through the connected tools and inspect its access in the intended project location before reporting completion.
Preserve existing sharing unless a change is authorized; report any access blocker rather than making the document public.
Return the document URL, snapshot date or available revision, approval state, and verified access for ticket generation.
An unapproved document remains identifiable as a draft; explicitly dependent planning work waits for the required decisions to be approved.
Report any unresolved decisions and the exact work they block.
Creating a spec does not itself publish implementation tickets; the user invokes `to-tickets-github` to approve and publish that breakdown.
