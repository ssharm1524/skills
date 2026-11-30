---
name: ui-session
description: Change how a screen looks or moves with a non-technical teammate watching a live preview, from their request to a merged pull request, with no ticket.
disable-model-invocation: true
---

# UI session

A teammate sees something on a screen and wants it to look or move differently.
This skill takes that from a conversation to a merged change with no ticket, and keeps the safeguards a ticketed change has: a fresh verification, an independent review, the hosted checks, and the normal merge path.

The person is not technical.
Talk about screens, buttons, and what they will see; never ask them to read code, choose a file, or judge a test.
Show rather than describe: every change they approve, they have seen running.

## The fence

A UI session changes how screens look and move: layout, spacing, wording, colors and spacing values in the design system, icons and images, the order of things, which screen a button opens, showing or hiding an existing element, and animation.
It keeps what a screen sends to the server, and when, exactly as it is: saving, loading, retries, idempotency keys, and who can see what.
On billing, payment, sign-in and sign-up, and role and permission screens it changes presentation only.

When a request crosses the fence, say so in one plain sentence and keep any part inside the fence as this session's change.
Offer to shape the rest with `/grill-with-docs` and then `/to-tickets`, labelled so the maintainer sees it before anything is built.

## 1. Check the machine

Confirm that the repository is on a recent default branch, `gh auth status` shows the person's own GitHub account, and the app's dependencies match their lockfiles.
Confirm that the simulator or browser runs the project's own development build, pointed at a staging or local backend and signed in with a test account, never a real one.
On a machine other sessions share, give this session its own simulator and its own dev-server ports.

Done when every check passes.

## 2. Understand the request

Ask which screen, and for a screenshot if they have one.
Open that screen in the simulator or the browser and show it back, so you both start from the same picture.
Then pick the lightest way to settle the look:

- Change the real screen and show it; most requests stop here.
- When there are two or three reasonable looks, draw quick sketches of them in the conversation and let the person pick.
- When the options need to be seen at full size, build one throwaway page showing them side by side and open it in the browser.
- When it needs a working `/prototype`, it is larger than a UI session: say so and offer `/grill-with-docs` and `/to-tickets`.

Done when the person has said, in their words, what should change and on which screens.

## 3. Start the change

Make a fresh worktree from the default branch with a short name for the change, such as `ui-map-labels`.
Open a draft pull request early, titled with what changes for someone using the app.

Done when the draft pull request exists.

## 4. Make the change and show it

Make the change from the worktree, and run the app from it.
Before trusting what the app shows, confirm the dev server serves this worktree and not another checkout.
Show the person the changed screen live, for them to tap through, and before-and-after screenshots in every theme and at the largest text size.
Change it again until they are happy, and quote their approval in the pull request.

Done when the person has said it looks right, having seen it running.

## 5. Make it read as planned

Step 4 builds the look by trying things live, and each try lands on top of the last, so the diff carries the iteration: leftovers of rejected looks, the same thing built twice, logic wherever it was quickest to try.
Once the person has approved the look, rewrite the change as if a ticket had asked for the final look from the start.
When the person approved the first version shown, read the diff once for the list below and skip the rest of this step if nothing is found.

Read the whole change against the default branch as one diff, and go through every file for:

- **Leftovers:** code, styles, design values, helpers, constants, and tests that served a rejected look; debug output and commented-out code; a number tried while tuning becomes a named design value or goes.
- **Duplicates:** anything built twice during iteration becomes one module, used by both places.
- **Placement and shape:** the project's rules for where screen logic lives; read `codebase-design` before adding or reshaping a module.
- **Design rules:** an approved value that breaks a rule in the project's design system goes back to the person in step 4 with the rule beside it; only the maintainer adds a new rule, and an exception the person keeps is named in the pull request.
- **Comments:** a comment that tells the change's history ("now", "instead of the old") goes.
- **Tests:** a test that pins an in-between look goes.

The rewrite keeps the look exactly; when it changed any file, show the person the screen again.
List in the pull request what was merged into one module or removed.

Done when every file in the diff has passed the list above and, if the rewrite changed anything, the person has seen the screen unchanged.

## 6. Tests

Apply `test-design`.
Change any existing test that states wording or a layout this change replaced; a look has no source of truth but the screen the person approved, so add a test only where the change holds logic that can break below a whole user flow.
Run the type check, the lint, and the tests of each package the change touches.

Done when those pass.

## 7. Verify

Hand the screens to a fresh subagent with the approved look as its scenario: every theme, the largest text size, and the loading, empty, and error states the screen has.
On a billing, payment, sign-in, or role and permission screen, a second fresh subagent then tries to break it.
Show the person the verifier's screenshots.

Done when the verifier passed and the person has seen what it saw.

## 8. Review

Get a fresh reviewer for the final commit.
Tell the reviewer the code came from live iteration, so it checks the diff for the leftovers and duplicates step 5 names; fix each one before merging.

Done when a passing review exists for the exact commit that will merge.

## 9. Merge

Mark the pull request ready and wait for the hosted checks on that commit, then merge through the project's normal path.
If the default branch moved and another change touched the same screen, resolve the conflict when both sides only change how things look, show the person a fresh preview, and merge again; otherwise stop and leave a note for the maintainer.
Tell the person where it lands: on the web after deploy, and on phones with the next app build.

Done when the pull request is merged.

## 10. Clean up

Stop any dev server running from the worktree first; one left on a deleted worktree fails every reload with a missing-module error.
Remove the worktree, update the main checkout, and start the dev server again from it, so the person's device shows the merged change.

Done when the worktree is gone and the dev server runs from the main checkout.
