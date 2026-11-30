---
name: review-queue
description: A batched review of merged work - one local page listing every merged pull request not yet marked reviewed, highest risk first, with its description, tickets, screenshots, recordings, and chosen diffs, plus Approve, Flag, Simulate, and Preview. Use when the user says "review queue", "review what merged", or "/review-queue".
---

# Review queue

The maintainer reviews merged work after it ships, in one sitting, instead of one pull request at a time.
One merged pull request is one item.
An item waits in the queue while it was merged on or after the start date and has no `reviewed` label.
Everything shown is read from GitHub at review time, except screenshots and recordings, which come from an optional media script.

## 1. Offer to unblock tickets first

Count the open tickets that wait on the maintainer, by the labels the project uses for that, such as `needs-info` or `blocked-on-decision`.
When the count is above zero, ask once: "N tickets wait on you. Unblock them first?"
On no, or no answer, go to step 2.
On yes:

1. Read every waiting ticket and all its comments, using helper agents where that is faster.
2. Report each ticket in plain terms: what is wrong, the open decision, your recommendation, any step only a person can take, and what it blocks.
3. Ask the decisions in rounds by priority, as the `grilling` skill does; a question left unanswered takes your recommendation.
4. Look up facts yourself.
   Ask before reading production records about users, and show any production write before making it.
5. When the rounds are done, post each ruling on its ticket, mark tickets that are now ready, and close a ticket as won't-do only on the maintainer's word.
6. List the person-only steps at the end, and offer a `/wizard` for any of them.

## 2. Start the page

Run the server in the background from the repository root, so it keeps running while you talk:

```bash
python3 path/to/review-queue/server.py --since 2026-01-01 \
  --diff "Migrations=db/migrations/" --diff "API description=openapi.json"
```

- `--since`: the first merge date the queue covers.
- `--diff NAME=PREFIX[,PREFIX]`: show changes under these paths in full, under NAME; use it for contracts such as migrations, API descriptions, and shared types.
- `--media-script`: optional; a script with `fetch --pr N --dest DIR` and `retire --pr N` commands, for screenshots and recordings stored outside GitHub.

It prints the page address, `http://127.0.0.1:8765`, and the events file, `.review-queue/events.jsonl`.
Open the page in a browser.
Watch the events file with a monitor that wakes you on each new line, such as `tail -n 0 -f .review-queue/events.jsonl`.
Tell the maintainer how many items wait and how many are high risk, then stay quiet until an event or a question arrives.

The page sorts by the `Risk: low|medium|high` line in the pull request description, highest first, then the oldest merge first.
An item with no risk line shows as `unrated` and sorts after medium.
Media named `primary-phone-before.png`, `primary-web-after.png`, and so on lead as a before-and-after pair; the rest sit in a closed drop-down.

The maintainer may ask a question in the session at any time.
Answer it from the pull request, its tickets, and the code, in product terms.

## 3. Handle each event

Each event line holds `action`, `pr`, and the maintainer's `note`.
A bulk Approve or Flag on selected items writes one line per item, close together; treat a burst of Flags with the same note as one discussion.

**Approve.**
The server already added the `reviewed` label and, with a media script, retired the media.
Do nothing unless the line shows an error.

**Flag.**
The note says what is wrong.
Discuss it until the fix is clear, then pick the cheapest home that stops it recurring:

1. a test or a lint rule, when a machine can check it;
2. the area's standards document, the design system, or the reviewer's instructions, when a reviewer must judge it;
3. agent memory, when it is about how agents should work with the maintainer;
4. `AGENTS.md` or `CLAUDE.md`, only as a last resort, for a rule every session must hold, because every line there costs every session.

A defect in the shipped code becomes a fix in this session or a ticket, as the maintainer chooses.
Draft each change and show it; make it only on approval.
When the follow-up exists, mark the item reviewed with `gh pr edit NUMBER --add-label reviewed`.

**Simulate.**
Let the maintainer use the merged change live, pointed at staging or a local backend, never production.
Run the app from a scratch worktree at the merge commit, take the maintainer to the changed screen, and let them drive.
Remove the scratch worktree when they are done.

**Preview.**
Show what an alternative would look like, from the note.
Build a quick HTML mock from the project's design tokens and the screen's current layout, and open it in the browser.
It is a picture of the idea, not code.

**Preview exact** (the `preview-exact` action).
Patch the real code in a scratch worktree, run the changed screen, and show a screenshot.
Nothing is committed; if the maintainer likes it, it becomes a fix or a ticket as in Flag.

## 4. Finish

When the maintainer stops, stop the server and the monitor, and say how many items were approved, flagged, and still waiting.
