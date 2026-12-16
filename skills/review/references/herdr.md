# Review in a herdr pane

Use this file only when the user asks for a review in herdr. An agent of another kind reads the diff with another model. A subagent of your own kind cannot do that.

1. Run `test "${HERDR_ENV:-}" = 1`. If the test fails, say that you are not in a herdr pane, and hand off the review without herdr.
2. If no herdr skill is in your context, run `herdr --skill`, and follow its rules for each command below. The installed `herdr` is the authority for its own commands.
3. Use the agent kind that the user names. If they name none, ask for one, and list the kinds that `herdr agent` prints.
4. Split a pane next to yours, in the same folder, and leave the user's focus where it is.

   ```bash
   herdr pane split --current --direction right --cwd "$PWD" --no-focus
   ```

   Use `down` when your pane is narrow. Read the new pane ID from the reply.
5. Start the agent in that pane. If the name `reviewer` is taken, add a number to it.

   ```bash
   herdr agent start reviewer --kind <kind> --pane <pane-id>
   ```

6. Send the review, and wait for the agent to finish. The prompt gives the scope and the path of the review skill's `SKILL.md`. It tells the agent to read that file in full, to review inline with no subagent, and to change no files.

   ```bash
   herdr agent prompt reviewer "<prompt>" --wait --timeout 600000
   ```

7. If the agent stops at a question or an approval, show it to the user. Do not answer it.
8. Read the report.

   ```bash
   herdr agent read reviewer --source recent-unwrapped --lines 200
   ```

   If the report is cut off, ask the agent to write it to a file in the temporary folder, and read that file.

Then go on as the skill says. Confirm that `git status` and `git diff` did not change, and check each finding yourself. Leave the pane open, and tell the user the agent's name.
