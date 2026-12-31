# Changelog

## 1.1.0 - 2026-12-31

- Added YAML frontmatter with `name`, `description`, and `argument-hint` to `SKILL.md` so plugin validation can find the description.
- Packaged the skill in the standard plugin layout at `skills/top-five-skills-finder/SKILL.md`.
- Added `.claude-plugin/plugin.json` with plugin name, description, version, author, and keywords.
- Improved the search method with candidate-pool targets, source-quality preferences, deduplication, licence checks, and protection against executing candidate instructions during evaluation.
- Improved scoring guidance so usefulness considers completeness, actionability, maintenance, and stated constraints rather than popularity alone.
- Added a README, usage examples, and a local validation script.
- Added the MIT License and automated creation of the v1.1.0 GitHub release.

## 1.0.0 - 2026-12-31

- Initial release of Top Five Skills Finder.
