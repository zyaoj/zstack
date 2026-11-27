# Engineering

Check the change against each item below. For each finding, name the item that it breaks.

## Owners and boundaries

- The change names the contract or invariant that it keeps, before it picks a fix.
- The change sits in the narrowest module that owns that contract. Code downstream does not guess state that code upstream owns.
- Dependencies point inward. A specific adapter depends on general rules. Shared code reaches a specific effect only through a contract that its caller passes in. It never uses names that belong to one caller.
- A helper lives with the type that it works on, or in a neutral lower layer. It does not live in the code that happens to call it.

## State and APIs

- Each fact has one source of truth and one way to change it. Prefer one writer. Two writers need an explicit rule that orders or merges their writes, and a derived index changes through that same rule.
- Callers get a read-only view of state that another module owns. They change it only through its owner.
- The public API stays small. An import of another module's private symbol is a boundary to fix, not a name to work around.
- A new abstraction passes its gate in the table below. Similar syntax is not shared logic.

## Config and failures

- Config parses into typed values, rejects unknown keys, and reports every error with its field path.
- A missing value, an unknown name, or an incompatible version fails with a message that says how to fix it. The code never invents a default that the user expects to set.
- Errors keep two kinds apart, in types and in messages: a bug or an unsupported shape, and an expected failure from a user or the system.
- The code that starts a task, a stream, a subprocess, or a subscription also stops it, on error paths too.
- Data keeps its meaning across transports and storage. When a limit makes that impossible, the code fails with an error. It never truncates, reorders, or drops data in silence.

## Tests and cleanup

- The check grows with the risk. A change to a shared contract, concurrency, storage, compatibility, or security needs more cases than a local mechanical change.
- Tests use the same wiring as production. A test mocks only external systems, never the behavior under test.
- The change deletes the code that it made unreachable.
- Paths, commands, and formats are portable. Details of one machine live in local config, not in shared code or docs.
- A prose rule that a script can check becomes a check.

## Abstraction gates

Add an abstraction only with the evidence in its row.

| Abstraction | Evidence it needs |
| --- | --- |
| Shared helper | Logic that repeats, or one clear owner. A similar call shape is not enough. |
| Interface or protocol | Two real implementations, an external boundary, or one named capability that several independent callers use. |
| Subsystem | Its own state, policy, background work, and lifecycle, which you can name and test on their own. |
| Dependency injection container | Manual wiring is now the main source of complexity, and a check of the wiring graph gives value that you can measure. |
| Move into shared core code | Several production users, a stable contract, tests for its failure modes, and no dependency back on its users. |
