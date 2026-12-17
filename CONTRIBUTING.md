**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

Thanks for helping keep this list accurate. New directory suggestions,
pricing or URL fixes and reports of sites that went offline are welcome
through [GitHub Issues](https://github.com/LucasFerrazSEO/diretorios-seo-local/issues)
or a pull request.

## Inclusion criteria

A directory enters the list only if all of this is true:

1. It shows the **business name and at least the phone or the address** on
   a page of its own, or it is an **official register** of a profession.
2. It **serves businesses in Brazil**, or in the US for the US section.
3. It **answers** in a browser on the day of the suggestion.
4. It has **an audience or a function of its own**: people use it to find
   businesses, it feeds data to other services or it confirms a
   professional registration.

Mass-produced city page networks, bookmarking sites, link directories and
publishing platforms (Medium, Quora, Issuu and the like) are not accepted.

## How to suggest a directory

Open an issue or a pull request with:

- the name and the URL of the sign-up page or the homepage;
- the category (one of the README sections, or a new one with a short
  reason);
- the pricing model as shown on the site (free, freemium, paid, commission,
  partners only, official);
- the listing type (manual, claim, automatic, official record, editorial);
- one sentence on who it serves and what sets it apart.

## Pull requests

1. Edit only `data/diretorios.json`. The README tables and the CSV are
   generated.
2. Use a new kebab-case `id`. Existing ids do not change.
3. Write the note in all three languages (`pt`, `en`, `es`), with no `|`
   character.
4. Run `python scripts/build.py` and commit the files it changes.

## Rules for notes

- Say what the directory is and who it serves. Do not promise rankings, AI
  citation or any other result.
- No affiliate, agency or consultant links.
- Write in your own words, without copying the directory's own copy.

## Corrections

If a site went offline, changed domain or started charging, open an issue
with a link that shows it. Directories that stop meeting the criteria move
to the evaluated and left out list in the next review.
