# tts_data_utils

Utilities for working with 2D data: a pandas-backed `TtsDataFrame` plus the containers and tools built on it.

## Pages

- [Developer guide](developer-guide.md): the design and how to extend `TtsDataFrame`.
- [Lorem ipsum](lorem_ipsum_feature.md): generating dummy data for prototyping and tests.
- [Roadmap](roadmap.md) and [ADRs](adr/001-tts-data-frame-pivot.md): project direction and design decisions.
- [Core](core/data_container.md): `DataContainer`, `DataItem`, generic containers, diffs, and history.
- [Multimission](multimission/eha.md): EHA, EVR, EVR gaps, expected LAD, and planning rule containers.
- [Invulnerable data manager](invulnerable_data_manager/invulnerable_data_manager.md): the data manager and its utilities.
- [Agent skills](agents/README.md): per-repo instance data for agent skills.

## Building the docs

Built HTML is never committed to a branch. `site/` is gitignored.

```
mkdocs build --site-dir site
```

CI runs the build and then `tts-docs-publish` on every push that changes the docs, which publishes the site to `gh-pages` under the branch's folder.
