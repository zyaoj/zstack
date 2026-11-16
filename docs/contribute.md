# Add to zstack

[zstack docs](README.md)

## Layout

```
README.md            what zstack is, install, link to the docs
docs/
├── README.md        docs home: order, workflow, skills, skill graph
├── manage.md        update and remove zstack
├── contribute.md    this page
└── skills/
    └── <name>.md    one page for each skill in skills/<name>/
```

## Add a skill

1. Create `skills/<name>/SKILL.md`. Use the folder name as the `name` field.
2. If only the user starts the skill, set `disable-model-invocation: true`. Also create `skills/<name>/agents/openai.yaml` with `allow_implicit_invocation: false`.
3. Create `docs/skills/<name>.md`. Use the sections of [capiche](skills/capiche.md). Put a link to the docs home on line 3.
4. Add a row for the skill to **Skills** in the [docs home](README.md).
5. Add the skill to the skill graph in the docs home. Add an arrow from each skill that it builds on.
6. List the same skills under **Builds on** on the skill page. Write `None.` if it builds on no skill.

Do not add skill pages to the repository `README.md`.

## Check

Run the check before you push a change.

```bash
pip install pyyaml
python3 scripts/check.py
```

The check fails if one of these is true:

- A skill has no page, or a page has no skill.
- The docs home does not link a skill page.
- A page has no link to the docs home.
- A link goes to a file that does not exist.
- The skill graph and a **Builds on** list do not agree.
