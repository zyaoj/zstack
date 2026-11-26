# Bug fix

1. Reproduce the bug the way the user hit it. If it does not show, narrow the conditions or add logging until it does. If it shows only sometimes, repeat the trigger until it fails often. Ask the user only for what you cannot reach.
2. Write a check that shows the bug. Assert what a user or caller sees, at the smallest public boundary. Take the expected value from the report, not from the code under test. Build the check on the same setup and wiring code as the product, because a check with its own copy can pass while the product fails.
3. Run the check. Confirm that it fails for the reported reason, not for a setup error or an unrelated crash. Make it fast, with the same result on each run.
4. Shrink the reproduction until each part of it matters. When you remove any one part, the check passes.
5. List three to five guesses for the cause, most likely first. Give each guess a result that would prove it wrong. Show the list to the user, and go on without waiting.
6. Test one guess at a time, with one change at a time. Tag each debug log with one prefix. If the bug came between two known versions, or a path got slow, measure both versions and bisect.
7. Fix the cause where it starts. Make the smallest change the evidence supports. Undo each change that you made for a guess the evidence ruled out.
8. Run the check and the reproduction from step 1 again. Both pass. Delete the tagged debug logs. Report what broke, the cause that proved true, and the fix, with the failing and the passing output, as the [prove-it](../prove-it/SKILL.md) skill says. Read that file first.
