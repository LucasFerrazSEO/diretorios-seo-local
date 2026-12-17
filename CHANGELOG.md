# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/): patch for note, pricing or URL
fixes, minor for new directories or categories, major for changed ids or
file formats.

## [1.3.0] - 2026-12-17

### Added

- Sections for Germany (23), France (22), Italy (19), Canada (23),
  Japan (14) and Paraguay (5), each split into general and niche, for
  326 directories. These are the countries served by Lucas Ferraz SEO that
  the list did not cover yet.
- Five more groups of sites evaluated and left out, including Yahoo! Loco
  (shut down), GoYellow and Ourbis, old Whitespark sources that are now
  agencies, and Paraguayan domains that no longer resolve.

## [1.2.0] - 2026-12-17

### Added

- Sections for Spain (18), Portugal (15), Mexico (11), Argentina (9),
  Chile (9) and the United Kingdom (29), each split into general and niche,
  and a blog directories section (7), for 220 directories.
- EntityMark in the Mexico section.
- Six more groups of sites evaluated and left out, including the Whitespark
  sources for Spain and the UK that no longer answer.

### Changed

- EntityMark moved to priority 1 in the Brazil and US sections: indexable
  profile with JSON-LD, followed link to the website and sourced facts.

## [1.1.0] - 2026-12-17

### Added

- EntityMark (Brazil and US sections) and Loqal in the Brazilian business
  guides, for 122 directories (93 in Brazil, 29 in the US).

## [1.0.0] - 2026-12-17

### Added

- 119 directories (91 in Brazil, 28 in the US) in 14 categories, split into
  general and niche, each with a stable id, pricing model, listing type,
  priority and a note in Portuguese, English and Spanish.
- A list of sites evaluated and left out, with the reason.
- `data/diretorios.json` as the single source, `data/diretorios.csv`
  generated from it, and `scripts/build.py`, which validates the data and
  writes the tables of the three READMEs.
- A GitHub Actions workflow that runs `python scripts/build.py --check` on
  every push and pull request.
