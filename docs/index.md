# tts_data_utils

Utilities for working with 2D data: a pandas-backed `TtsDataFrame` plus the containers and tools built on it.

## Pages

- [Developer guide](developer-guide.md): the design and how to extend `TtsDataFrame`.
- [Lorem ipsum](lorem_ipsum_feature.md): generating dummy data for prototyping and tests.
- [Roadmap](roadmap.md) and [ADRs](adr/001-tts-data-frame-pivot.md): project direction and design decisions.
- [API reference](api.md): the core containers, the multimission containers, and the invulnerable data manager.
- [Agent skills](agents/README.md): per-repo instance data for agent skills.

## Building the docs

Built HTML is never committed to a branch. `site/` is gitignored.

```
mkdocs build --site-dir site
```

CI runs the build and then `tts-docs-publish` on every push that changes the docs, which publishes the site to `gh-pages` under the branch's folder.
