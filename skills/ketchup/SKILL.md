---
name: ketchup
description: Catch the user up on what changed in this chat since their last message, in tables and diagrams, and list every call waiting on them.
disable-model-invocation: true
---

Catch the user up on what changed in this chat since the last message they wrote. Notifications and agent reports are not their messages. Assume they remember that message and nothing after it.

Only read in this turn. Do not change files, start jobs, or post anything.

## Gather

Collect your own work, agent reports, and messages from anyone else since that message. Check the current state of each PR, CI run, and agent this chat touched, with the tools you have. If you cannot check something, call it "not checked". Never report a state from an old message as current.

A call is a step only the user can take, such as a merge, an approval, a choice, or access you lack. Include every call still open, even one raised before their last message. Work you can do yourself is not a call. Never invent a call.

## Reply

Draw each table and picture with the [visualize](../visualize/SKILL.md) skill. Read that file first.

Use plain words and short sentences. Name each PR or agent the way the user would, and link it.

1. Open with one sentence that says what waits on the user, or that nothing does. If nothing happened and nothing waits, say so and stop.
2. Give a table with one row for each thing the user asked for: what they asked, what came of it, and its state. The state is done, running, waits on you, failed, or not checked. Never mark a row done while it waits on the user.
3. Add a picture only when it shows more than the table, such as how PRs depend on each other, how many tasks got through each stage, or how a fix changes a flow. Never repeat the table as a picture.
4. List each call. Give the call, your pick, the evidence for the pick, and the risk, even when the risk is low. When items share a call, give the call and pick once, then one line per item, riskiest first. When the items must happen in an order, list them in that order. Write "unknown" for a fact you lack. If you have no basis for a pick, say so and do not guess.

Never drop a call, or give a count in place of the list, to make the reply shorter.
