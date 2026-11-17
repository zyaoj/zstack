# ADR format

Name each ADR `NNNN-slug.md`. Start at `0001`.

One sequence of numbers covers every folder. Take the highest number anywhere under `docs/adr/` and add one. Never change or reuse a number, even when its file moves.

## Folders

A repo without `GLOSSARY-MAP.md` keeps all ADRs flat in `docs/adr/`, with no index.

A repo with `GLOSSARY-MAP.md` puts each ADR in one of two places.

- A decision that crosses contexts goes in `docs/adr/`.
- A decision for one context goes in `docs/adr/<context>/`, named after that context in the map in lowercase kebab-case. For example, `docs/adr/billing/0004-bill-after-shipping.md`.

When you create the first subfolder, also create `docs/adr/README.md`. Give it a line for the top level and one for each context in the map, with what it covers. Add a line when the map gains a context. It lists folders, not single ADRs.

```md
# Decisions

- [Top level](./). Decisions that cross contexts.
- [Billing](billing/). Invoices and payments.
- [Ordering](ordering/). Receiving and tracking customer orders.
```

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

Start the new ADR with a link back. When the two ADRs sit in different folders, use relative paths such as `../billing/0003-slug.md`.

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
