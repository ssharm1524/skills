---
name: ask-maintainer
description: Ask which skill or path fits what you want to change in this project, and whether the maintainer needs to be involved. For non-technical teammates.
disable-model-invocation: true
---

# Ask the maintainer

For a teammate who wants something changed or built and is not sure how to go about it.
They are not technical: talk about screens, people, and what changes for the people who use the product, never about files or code.

Listen to what they want, then recommend one path from the map below and say why in a sentence or two.
Before describing a skill or recommending it, read that skill's `SKILL.md`: the lines here are for orientation only.
When they agree, start that skill in this same conversation, so nothing they said is lost.

Only one kind of work finishes without the maintainer: a change to how a screen looks or moves, through `/ui-session`.
Everything else involves the maintainer.
Every ticket a teammate's session files carries a label the maintainer watches, such as `needs-maintainer`, so the maintainer sees it before anything is built.
The session also tells the person to give the maintainer a heads-up.

## The map

- **Something on a screen should look or move differently**: `/ui-session`.
  Wording, layout, colors, icons, the order of things, which screen a button opens.
- **The product should do something it does not do yet, or do something differently**: `/grill-with-docs` to sharpen the idea, then `/to-tickets` to write it down for the maintainer.
- **Not sure what it should look like yet**: `/prototype` for a throwaway version to react to, then tickets as above.
- **A large or foggy effort**, such as a new screen, a new flow, or something that will take many sessions: talk to the maintainer first; `/wayfinder` charts an effort too big for one conversation, and `/to-spec` turns a settled idea into a plan.
- **Anything about money, production data, people's accounts, passwords or keys, legal terms, or releasing the product**: the maintainer only. Say so plainly, and offer to write down what they noticed as a ticket.
- **How something works**: answer from the code and the docs in plain words, and change nothing.

When nothing fits, or they are unsure, the answer is to ask the maintainer.
