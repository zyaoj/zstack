# Figure it out

For large work, such as a migration or a change across many parts, and for any task that the other playbooks do not fit. If the work needs more than one session to plan, plan it first with the [wayfinder](../wayfinder/SKILL.md) skill. Read that file first.

1. Write when the work is done, as one check that can fail, in the form that the [prove-it](../prove-it/SKILL.md) skill gives. Read that file first. Estimate the size of the work, and name what blocks it.
2. Pick the rigor. A step that you cannot undo, or a step that touches much code, gets more checks. A small step that you can undo gets fewer.
3. Split the work into small parts that each land on their own. Put the riskiest unknown first. Build the check before the work, and record what it shows now.
4. Write the steps down, and show them to the user before a long run. Then add them to the todo list.
5. Treat each part as a test of one idea. Make the smallest change, and check it on the real thing. Keep the change if it helped, and undo it if it did not. An unclear result is not a pass.
6. Log each decision in one line as you go. Each line says what you decided, why, the evidence, and the result. Keep the log in the PR description, or in a file the user names.
7. Run the check from step 1 on the real thing. Report the steps you chose, the decision log, what passed, what is still open, and the playbook that zstack-mode should gain for work like this.
