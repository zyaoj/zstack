# ADR format

Name each ADR `docs/adr/NNNN-slug.md`. Take the highest number in the folder and add one. Start at `0001`.

```md
# {Short title of the decision}

{One to three sentences. The context, the decision, and why.}
```

One paragraph is enough. The value is the record that the decision was made and why.

Add these only when they help.

- `status` frontmatter, one of `proposed`, `accepted`, `deprecated`, or `superseded by ADR-NNNN`, when the decision may be revisited.
- **Considered options**, when a rejected option is worth remembering.
- **Consequences**, when an effect downstream is not obvious.

## Supersede

When a new ADR reverses an old one, change only the status of the old one. Leave its text as it was.

```md
---
status: superseded by [ADR-0007](0007-slug.md)
---
```

Start the new ADR with a link back.

```md
---
status: accepted
supersedes: [ADR-0003](0003-slug.md)
---
```

## What qualifies

- The shape of the system, such as a monorepo or an event-sourced write model.
- How contexts talk to each other.
- A technology that would take months to swap out. Not every library.
- Who owns which data, and what is out of scope.
- A deliberate step away from the obvious path, so nobody "fixes" it later.
- A limit the code does not show, such as compliance or a partner's latency contract.
- A rejected option that someone would otherwise suggest again.
