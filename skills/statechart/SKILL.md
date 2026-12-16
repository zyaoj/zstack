---
name: statechart
description: Draw how a system moves between states as a Mermaid state diagram, in the reader's words, and check it against the rules it must keep.
disable-model-invocation: true
---

Show how a system moves between states, in the words of the person who reads the chart. That reader decides whether the behavior is right. Draw it with the [napkin](../napkin/SKILL.md) skill. Read that file first.

## Find the states and the rules

- Name each state by what the reader sees or cares about, such as "Paying" or "Waiting for review". Keep variable and code names out of the labels.
- Write each arrow as the reader sees it happen, such as "you press merge" or "the build fails". When a step happens only in some conditions, end its label with the condition in brackets, such as "you merge [after approval]".
- Give one arrow to two steps that end the same way.
- Mark the start with `[*]`, and draw an arrow from each end state to `[*]`.
- List the rules the flow must keep, in the reader's words, such as "a closed PR never merges". Check each state and each arrow against each rule.

## Keep it readable

- Aim for 20 arrows or fewer. Merge states that act the same, and leave out detail that the reader does not need. Never merge two states that break different rules. Do not leave out a state or an arrow on a path that breaks a rule.
- Keep each state reachable from the start. Give each state that is not an end state at least one arrow out.
- When the chart needs parent states, or more states than the tool can draw, as napkin says, draw one flat chart for each parent state and one top chart that joins them.

## Report

Show the chart, with its Mermaid text in a `mermaid` code block. Under it, list each rule and say whether the chart keeps it. For a rule that breaks, give the path from the start to the state that breaks it. Say which steps the chart leaves out.

When the chart describes code, check each arrow against the code, and write a test for each path that breaks a rule. If the test shows no bug, treat the chart as wrong until you find why.
