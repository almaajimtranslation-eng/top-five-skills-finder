## Top Five Skills Finder v1.1.0

Top Five Skills Finder helps prompt writers and developers discover the best existing AI skills for each topic. This reusable Muse AI skill searches online skills, verifies ChatGPT and Claude compatibility, ranks the top five by relevance, usefulness, and clarity, and returns ready-to-paste prompt templates, use cases, scores, and original sources.

### Highlights

- Searches existing skills for a supplied topic without requiring edits between runs
- Handles broad or ambiguous topics with a one-line `[Assumption]` statement and narrower search phrases
- Checks ChatGPT and Claude compatibility and explains the reason for each decision
- Scores candidates from 1 to 5 for relevance, usefulness, and clarity
- Returns the top five with ready-to-paste prompt templates, use cases, totals, and sources
- Marks memory-only results as unverified when search access is unavailable
- Includes standard plugin packaging, usage examples, a changelog, and a validation script
- Licensed under the MIT License

### Install

Clone the repository and load it as a plugin directory:

```bash
git clone https://github.com/almaajimtranslation-eng/top-five-skills-finder.git
claude --plugin-dir ./top-five-skills-finder
```

Or download the source archive attached automatically by GitHub to this release.
