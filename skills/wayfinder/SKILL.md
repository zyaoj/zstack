---
name: wayfinder
description: Plan an effort too big for one session as a map of decision tickets on the issue tracker, then resolve one ticket per session until nothing is left to decide. Plans only and builds nothing.
disable-model-invocation: true
---

Find the way to a goal that is too big for one session. Chart it as a map of decision tickets. Then resolve one ticket per session until nothing is left to decide.

Plan only. Each ticket ends in a decision, not a deliverable. When the pull to start building is strong, the map is done. Hand it off.

Where the map lives, and how to create, link, claim, and close tickets, is in [trackers.md](references/trackers.md). Read it first.

## The map

The map is one issue. It is an index. Each decision lives in its ticket, and the map gives a one-line gist and a link. The map does not list open tickets. Find them by query.

```markdown
## Destination

<One or two lines. The spec, decision, or change this effort ends in.>

## Notes

<Standing preferences for this effort, and skills each session reads.>

## Decisions so far

- [<ticket title>](<link>). <the answer in one line>

## Fog

<In scope, but not sharp enough to ticket yet. Write it as loosely as you see it.>

## Out of scope

- [<ticket title>](<link>). <why it is past the destination>
```

## Tickets

A ticket is a child of the map. Its body is one question that one session can resolve. Its type label says how to resolve it.

| Type | Who | Resolve it with |
| --- | --- | --- |
| grilling | The user and you | [grill-with-docs](../grill-with-docs/SKILL.md). This is the default. |
| research | You alone | [dig](../dig/SKILL.md) |
| task | You, or the user from your checklist | The work a decision waits on, such as getting access or moving sample data. |

Read the linked skill's file before you resolve its type. Never answer the user's side of a grilling ticket.

There is no prototype type yet. When the question is how something should look or behave, make it a grilling ticket.

A ticket is blocked until every ticket that blocks it is closed. The frontier is every open ticket that is not blocked and not claimed. The assignee is the claim. Other sessions can work the same map at the same time, so claim a ticket before any other work.

Refer to a map or ticket by its title, with the link on the title. Do not write a bare number.

## Fog or ticket

Make a ticket when you can state the question sharply now, even if you cannot answer it yet. Otherwise, write it under Fog. Do not cut fog into ticket-sized pieces in advance.

Fog is in scope. Work past the destination goes under Out of scope and never becomes a ticket. When a ticket turns out to be past the destination, close it and add its line under Out of scope.

## Chart the map

The user gives a loose idea.

1. Settle the destination with grill-with-docs. The destination fixes the scope, so settle it first.
2. Grill breadth-first for the open decisions across the whole effort. If you find no fog and the work fits one session, the effort needs no map. Say so and ask how to go on.
3. Show the draft map and its tickets as the plan to confirm. Write nothing to the tracker before the user confirms.
4. Create the map. Then create each ticket. Link the blocking in a second pass, after every ticket has an id.
5. Stop. Charting resolves no ticket.

## Work the map

The user gives a map, and can name a ticket.

1. Read the map. Read a ticket body only when you need it.
2. Take the named ticket, or else the first ticket on the frontier. Claim it.
3. Resolve it by its type. Also read the skills that the map's Notes name.
4. Post the answer as a comment on the ticket, with the decisions that would otherwise live only in the chat. Close the ticket and add its line under Decisions so far.
5. Create the tickets that the answer made sharp, and remove that fog. Update or close the tickets that the answer made wrong.

Resolve one ticket per session. Research tickets are the exception. Start dig on every research ticket on the frontier, and record each answer when it returns.

## Done

End with a table of the open tickets, with the type of each, what blocks it, and who claimed it. Then name the next ticket on the frontier.
