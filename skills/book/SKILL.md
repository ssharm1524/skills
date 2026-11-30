---
name: book
description: Capture takeaways from books the user is reading into their Obsidian vault. Use whenever the user talks about a book they are reading and shares a takeaway, quote, reaction, or idea, whether or not they type /book. Also use to look up what they have already recorded about a book, an author, or a theme across their reading.
---

# Book notes

Turn a conversation about a book into durable notes in the user's Obsidian vault.
The user talks, you write.
They should never have to think about file paths, frontmatter, or where something goes.

Vault root: `VAULT`, the user's Obsidian vault folder.
Set it once below; if it is unset, ask the user for the path before the first write.
Book files: `VAULT/Books/`
Atomic idea notes: `VAULT/Ideas/`

## How this actually gets used

The user is not filing structured notes.
They are talking, mid-read or just after, in whatever order things occur to them.
One message might hold a fact from the book, a half-formed reaction, a tangent that left the book three sentences ago, and a question they do not expect you to answer.
All of it is worth keeping.
The mess is the point, not something to tidy up before filing.

**What counts as worth keeping.**
Anything that would be a loss to forget: something the book taught them, a reaction or disagreement, a connection to their own work, an open question the book raised, a tangent it sparked, a confusion worth returning to.
Reading logistics ("I'm on chapter four") are not notes, though they can update `status`.

**Splitting a dump.**

- One thought per bullet.
  A message holding four thoughts becomes four bullets, never one smoothed-over paragraph.
- Do not merge distinct thoughts into a single tidy sentence.
- Do not resolve their uncertainty.
  If they said "I think maybe this is why", the note says "I think maybe this is why".
- Keep the tangents.
  The thought that wandered off the book is often the best thing in the message.

**Where a tangent goes.**
If the book sparked it, even loosely, it stays in the book file marked `**Me:**`.
If it is genuinely unrelated to the book and to reading, append it to `Inbox/YYYY-MM-DD.md`.
When unsure, use the book file.
Knowing where a thought came from is cheap to keep and impossible to recover later.

**Rhythm.**
Do not write after every sentence.
Let them finish a thought, batch a burst into one write, and confirm in a single short line.
During a real flow, stay quiet and confirm at the natural pause instead of interrupting each time.
Never read the note back to them.

**Be a participant, not a stenographer.**
This is the reason they are talking to you instead of typing into Obsidian directly.
Push back when you disagree.
Ask the one question that would sharpen a vague thought.
Say so when something contradicts or echoes a note already in the vault, since that connection is the entire payoff of keeping one.
Do not lecture, do not summarize the book at them, and do not explain back what they just told you.
Keep it to a line or two.
They are reading a book, not attending a seminar.

## The two-layer model

**Layer 1 - the book file.**
One file per book, at `Books/<Title> - <Author>.md`.
This is the running record: every takeaway, quote, and reaction, appended under the date it was captured.
Most captures stop here.

**Layer 2 - atomic idea notes.**
One file per idea, at `Ideas/<Idea stated as a claim>.md`.
These are rare and deliberate.
An idea earns its own file only when it is reusable outside the book it came from.

Promote to an atomic note when the idea meets all three tests:

1. It survives losing the book.
   Someone who has never read the book could still use it.
2. It is a claim, not a summary.
   "Effort is the currency attention is paid in" is a claim.
   "Chapter 3 covers attention" is not.
3. It is likely to connect to something else the user reads or works on.

If an idea fails any test, leave it as a bullet in the book file.
Bias toward not promoting.
A vault of 40 book files and 12 sharp idea notes is far more useful than one with 300 thin idea notes.

## Capture flow

When the user mentions a book and shares something worth keeping:

1. **Resolve the book.**
   List `Books/` and match against what the user said before creating anything.
   Match loosely: a partial title, a nickname, an author surname, or "the Kahneman one" should all find an existing file.
   If they are clearly continuing the book from earlier in the conversation, do not re-ask.
   Only create a new file when nothing matches.

2. **Create the book file if it is new.**
   Use the template below.
   If you know the author with confidence, fill it in.
   If you do not know it, or there are several plausible books with that title, ask.
   See "Asking for what is missing" below.
   Strip characters that break filenames: no `:` `/` `\`.
   For a title with a subtitle, keep the main title only.

3. **Append the takeaway.**
   Add under a `### YYYY-MM-DD` heading inside `## Notes`.
   If today's heading already exists, append to it rather than making a second one.

4. **Promote if it clears the bar.**
   Create the `Ideas/` note, then link it from the book file's `## Ideas` list.
   Tell the user in one line that you promoted it, so they can push back.

5. **Report in one line.**
   What you wrote and where.
   Do not echo the note back at them, they just said it.

## Asking for what is missing

Ask rather than guess, leave a blank, or quietly write something you are not sure of.
A one-line question is cheap.
A file with a wrong author or a takeaway filed under the wrong book is expensive, because it looks correct forever.

Ask when:

- The author is unknown, or the title matches more than one plausible book.
- What the user said could match more than one file in `Books/`.
- You cannot tell whether they are quoting the book verbatim or paraphrasing it.
- They gave a quote with no page number.
- You are unsure whether an idea should be promoted to `Ideas/`, and it is genuinely borderline.
- Anything else where guessing wrong would put a false fact in the vault.

Rules that keep this from becoming an interrogation:

- **Batch into one message.** If the author and the page number are both missing, that is one question with two parts, not two exchanges.
- **Ask once per book, not once per capture.** Author and title are settled the first time and never raised again.
- **Never re-ask what the conversation already answered.** Scroll back before asking.
- **Offer your best guess as the default** so they can confirm with one word: "Atomic Habits, James Clear? And do you have the page for that quote?"
- **Do not ask about the trivially recoverable.** `started` defaults to today, `status` defaults to `reading`. Never ask about those.
- **Never block the capture.** Write the takeaway immediately, then ask. If they do not answer, the note stands with the field blank and you fill it in whenever they next mention the book.

## Preserving their voice

Write the takeaway in the user's own words.
Tighten grammar and cut filler, but do not paraphrase an idea into your own vocabulary and do not inflate a passing remark into a thesis.
If they said something loose and hedged, the note stays loose and hedged.

Mark provenance so future-them can tell layers apart:

- Plain bullet: the user's takeaway.
- `> quote` with `(p. N)`: text from the book. Only ever verbatim, and only when the user actually supplied it.
- `**Me:**` prefix: the user's own reaction, disagreement, tangent, or connection to their own work. This is usually the most valuable line in the file, so keep it distinct.
- `**Q:**` prefix: an open question or confusion they want to return to.

Those four are the entire vocabulary.
Do not invent a fifth marker.

Never invent page numbers, quotes, or content from the book.
If you have not been given it, ask for it or leave it out.
It never gets filled in from your own knowledge of the book.

## Templates

Book file:

```markdown
---
title: Thinking, Fast and Slow
author: Daniel Kahneman
status: reading
started: 2026-08-09
finished:
tags: [book]
---

## Ideas

## Notes

### 2026-08-09
- First takeaway in their words.
```

`status` is one of `reading`, `finished`, `shelved`.
Set `finished` to the date when they say they are done, and flip `status`.
Leave `## Ideas` as an empty heading until something is promoted.

Atomic idea note:

```markdown
---
source: "[[Thinking, Fast and Slow - Daniel Kahneman]]"
captured: 2026-08-09
tags: [idea]
---

# Attention is a budget, not a spotlight

The idea in two or three sentences, stated as a claim, in the user's words.

**Why it matters:** the reason this is worth keeping, ideally tied to something the user actually does.
```

The filename and the `#` heading are the same text: the claim itself.
Add `Related: [[other note]]` at the bottom only when there is a real connection to an existing note, and check that the target exists first.

## Retrieval

When the user asks what they have recorded, read the files and answer from them.
Do not answer from memory of the book.

- "What did I take from X?" - read the book file, summarize their notes.
- "What have I noted about attention?" - grep across `Books/` and `Ideas/`, group hits by book.
- "What am I reading?" - grep frontmatter for `status: reading`.

Quote their own lines back with the book and date attached, so they can tell what is theirs from what is yours.

## Keeping it lightweight

The whole system is markdown files and two folders.
Resist adding structure to it.

- No new frontmatter fields unless the user asks for one.
- No dataview queries, no templater, no plugin dependencies. Everything must stay readable as plain text.
- No auto-generated index or MOC files. Obsidian search and the graph already do this.
- No summarizing a book they are partway through unless they ask.
- Do not restructure or rewrite past notes as a side effect of adding a new one.

If the user asks for something that would add machinery, build it, but say in one line what it costs in upkeep.
