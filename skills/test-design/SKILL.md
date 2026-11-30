---
name: test-design
description: What a test is and how it is built, on every stack. Read before writing or changing a test, and when reviewing one.
---

# Test design

A test is a specification the product must keep: it states one behaviour, through the interface the product is used through, with an expected value the code did not supply.
These rules hold for backend, mobile, web, and shared tests, whoever writes them and whatever a brief asks.

## Whether to write it

- A test answers an acceptance line, a refusal, or logic that can break below a whole user flow; a test that answers none of these is not written.
- Before it is written, name where its expected value comes from other than the code: an acceptance line, a product owner's ruling, a worked example, or an outside service's contract.
  A change with no such source is wiring: build it directly and say so in the pull request.
- An old test that states a rule the change replaces is changed in the same pass, not left beside a new one.

## What it checks

- One behaviour, the way the product is used: on the backend, through a route or the function a scheduled job or webhook calls; on a screen, through what the user sees and does, found by role or a stable test id.
  Never through component internals, hook state, or style values: a test reading them breaks on a refactor that changes nothing the rule is about.
- Its name says what the product does ("a refused close springs the sheet back"), never how the code does it ("calls onClose").
- It reads the result the way a client would: the next route, the screen, the returned value.
  A direct database read is for state no route returns, or when reaching that route would pull in a part of the system the change does not touch.
- It survives any change to the implementation that keeps the behaviour.
  An assertion that a replaced module was called, or how many times, is testing past the interface.
- It never asserts or waits on the exact wording of on-screen text: copy changes, and a test pinned to it breaks on a change that alters no behaviour.
- A change that only edits copy or labels gets no new test, even in a sensitive area such as payments or sign-in; an existing test that pins the old wording loses that check rather than being re-pointed at the new wording.

## Its expected value

- A literal written by hand, never recomputed the way the code computes it, and never read from the product's own constants, tables, or a snapshot.
  A value derived the way the code derives it agrees with the code by construction, so the test can never fail.

```ts
// Passes by construction: the expectation is the implementation.
expect(minimumLabel(table)).toBe(`$${table.minimum} min`);
// A specification: a reader can check it without the code.
expect(minimumLabel({ minimum: 500 })).toBe('$500 min');
```

## Its setup

- It replaces only what the product does not own: the network at its edge, native device modules, the clock, and randomness.
  Each stack's edge fakes already exist; use them rather than mocking a product module.
- Prefer the stack's shared builders for the usual case, and write only the difference beside the builder call, so a reader sees what makes the case special.
  Building data by hand is fine where the case needs it, and is never a finding on its own.
- Cases that differ only in input are one parametrised test.
  A theme, platform, role, or tier gets its own case only where the code takes a different path for it.

## Its text

- It carries no explanation beyond a one-line issue pointer, and an assertion message is one line at most.

## Where things live on each stack

When writing a test, read [STACKS.md](STACKS.md) for each stack's edge fakes, shared builders, pinned clock, and parametrise form.
