# Glossary format

```md
# {Context name}

{One or two sentences on what this context is and why it exists.}

## Language

**Order**:
A request from a customer for goods to be delivered.
_Avoid_: Purchase, transaction

**Invoice**:
A request for payment sent to a customer after delivery.
_Avoid_: Bill, payment request
```

- Pick one word per concept. List the other words people use under `_Avoid_`.
- Define what the thing is, not what it does, in one or two sentences.
- Add only words specific to this project. General programming words stay out, even when the code uses them a lot.
- Group words under subheadings when clear clusters form.

## Several contexts

`GLOSSARY-MAP.md` at the root lists each context, where its glossary lives, and how the contexts relate. A context's glossary can sit next to its code. Its ADRs do not. They go in `docs/adr/<context>/`, as [adr-format.md](adr-format.md) says.

```md
# Glossary map

## Contexts

- [Ordering](./src/ordering/GLOSSARY.md). Receives and tracks customer orders.
- [Billing](./src/billing/GLOSSARY.md). Makes invoices and takes payments.

## Relationships

- **Ordering to Billing.** Ordering emits `OrderPlaced`. Billing consumes it to make an invoice.
```
