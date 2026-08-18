# Scrape

Scrape is a music-analysis concept project for comparing a user-uploaded audio track against a curated reference corpus and surfacing actionable feedback.

The current focus is on artist-style comparison workflows, beginning with a Madlib-inspired reference model. The system is designed to rank the closest reference tracks by musical similarity and explain where a user track differs from the nearest matches.

Key ideas:
- compare user audio against a precomputed reference corpus
- weigh features such as key, mode, tempo, timbre, syncopation, and rhythmic density
- rank reference tracks by closest match rather than collapsing the corpus into a single averaged profile
- surface actionable feedback tied to musical categories
- do not retain raw audio files; store only extracted feature vectors

Documentation:
- [docs/architecture.md](docs/architecture.md)
- [docs/music-comparison-spec.md](docs/music-comparison-spec.md)
- [docs/data-contract.md](docs/data-contract.md)

This repository currently captures the design and architecture decisions for the product direction and implementation planning.
