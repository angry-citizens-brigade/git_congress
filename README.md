# Git Congress

Git Congress mirrors the documents Congress and congressional offices release. Flock Congress is the visual board; this repo is the evidence behind it.

## Start here

- [Release catalog](catalog/releases.json): exact document commit, official source, dates, and Flock record.
- [Cross-document comparisons](catalog/relationships.json): compare named sections without implying a Git merge or undisclosed authorship.
- [Pilot notes](docs/pilot.md): what's included and what still needs verification.

## How to read an author

A Git author marked **[mirror]** identifies the entity that released the mirrored version. It does not identify a line's writer. A committee roster describes membership, not who wrote, signed, or voted for the version. Where an official roll call is available, member votes are separate evidence. The importer is the Git committer.

The catalog distinguishes an official release timestamp from a dated official edition with no published clock time. Git requires a time: for date-only editions the author date uses 12:00 UTC as a technical placeholder, not evidence of release at noon. Flock should render the explicit date/precision fields. Retrieved at/by records the completed fetch, not the release.

Clerical corrections are additive and point back to the prior record. Corrected official text gets a new release record.

## Compare PDF releases as text

The untouched PDF and its SHA-256 are the evidence. Compare and blame the UTF-8 text companion, never the PDF bytes. Open a PDF release’s `text_path` at `comparison_commit` in the catalog; the official source remains pinned at `commit`. See [extraction and review rules](docs/pilot.md#pdf-releases).
