# Top Five Skills Finder

Top Five Skills Finder is a reusable skill for Muse AI. Give it a topic and it searches for existing skills, checks whether each one works on ChatGPT, Claude, or both, scores the candidates, and returns the top five with ready-to-paste prompt templates and sources.

It is designed for prompt writers and developers who need to repeat the same search on different topics without editing the skill between runs.

## What it returns

For each of the top five skills:

- Title
- One-line description
- Platform compatibility: ChatGPT, Claude, or both, with the reason
- Use case
- Prompt template, ready to paste
- Source, or “unverified” when no search access was available
- Scores for relevance, usefulness, and clarity, plus the total out of 15

Broad or ambiguous topics receive a one-line `[Assumption]` statement followed by the narrower search phrases used. Every run closes with one line stating what the topic search did not return.

## How ranking works

Each candidate that passes the platform-compatibility filter is scored from 1 to 5 on:

1. **Relevance** to the interpreted topic and intended output
2. **Usefulness** of the result the skill produces
3. **Clarity** of its instructions

Candidates are ranked by total score. Ties are broken by relevance, then usefulness, then clarity.

The skill must work only from skills it actually finds or accurately knows. It must not invent skills, sources, prompt templates, or compatibility claims.

## Repository layout

```text
top-five-skills-finder/
├── .claude-plugin/
│   └── plugin.json
├── skills/
│   └── top-five-skills-finder/
│       └── SKILL.md
├── examples/
│   └── usage.md
├── scripts/
│   └── validate_skill.py
├── CHANGELOG.md
└── README.md
```

## Install as a Claude Code plugin

Clone the repository, then load it as a plugin directory:

```bash
git clone https://github.com/almaajimtranslation-eng/top-five-skills-finder.git
claude --plugin-dir ./top-five-skills-finder
```

Validate the plugin structure with:

```bash
claude plugin validate ./top-five-skills-finder
```

## Use the skill directly

Copy `skills/top-five-skills-finder/SKILL.md` into the skill directory used by your host, or paste its contents into a system prompt or project instruction field.

Then run it with a topic:

```text
Use Top Five Skills Finder on: email marketing for small businesses
```

More examples are in [`examples/usage.md`](examples/usage.md).

## Validate this package

Run the included validator from the repository root:

```bash
python3 scripts/validate_skill.py
```

It checks that `SKILL.md` has YAML frontmatter with `name` and `description`, that the required output fields are present, and that `.claude-plugin/plugin.json` is valid JSON with the required plugin fields.

## Version

Current version: **1.1.0**

## Licence

No licence has been selected yet. Add a licence before publishing this repository publicly if you want other people to reuse or redistribute the skill.
