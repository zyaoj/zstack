# Bug fix

1. Reproduce the bug the way the user hit it. If it does not show, narrow the conditions or add logging until it does. Ask the user only for what you cannot reach.
2. Write a check that shows the bug. Assert what a user or caller sees, at the smallest public boundary. Take the expected value from the report, not from the code under test. Build the check on the same setup and wiring code as the product, because a check with its own copy can pass while the product fails.
3. Run the check. Confirm that it fails for the reported reason, not for a setup error or an unrelated crash.
4. Find the cause. Rule out one guess at a time with evidence from the running code, until one cause is left.
5. Fix the cause where it starts. Make the smallest change the evidence supports. Undo each change that you made for a guess the evidence ruled out.
6. Run the check and the reproduction from step 1 again. Both pass. Report what broke, the cause, and the fix, with the failing and the passing output, as the [prove-it](../prove-it/SKILL.md) skill says. Read that file first.
