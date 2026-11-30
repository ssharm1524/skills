# Test helpers on each stack

Fill this file in for your project, one section per stack.
Read the helper before adding one; most setups a test needs already exist.

For each stack, name:

- the shared builders or fixtures for the usual rows or objects;
- the fake for each outside service at the network edge, especially any service with money behind it;
- how a test pins the clock;
- the parametrise form (`pytest.mark.parametrize`, `it.each`, and so on);
- for a UI stack, the helper that renders the whole app with the server faked behind `fetch`, and how a test states the server's answer (a reply builder, never a mock's return value).

Worked examples that several stacks must agree on can live in one shared fixtures folder, so a rule that must hold everywhere reads its cases from one place.
