# First-source pilot

Tracks the Charlotte Woodward Organ Transplant Discrimination Prevention Act (H.R. 1520), the FY2027 National Defense Authorization Act (House H.R. 8800 and Senate S. 4784, then December House draft H.R. 11244), and the FY2027 Intelligence Authorization Act (S. 4615 and the related Division F text in H.R. 11244).

The three tracks share a catalog, not invented Git ancestry. Normalized official text lives at a stable path on each bill branch. The raw source and its SHA-256 checksum are preserved with each version. Letters and committee reports are linked evidence, not changes to a bill's wording. A source that records an adoption is not by itself a verified text patch; no amendment merge is synthesized in this first pass. The separate FISA bill (H.R. 11245) is referenced by the Rules report but is not imported as if stitched into the defense draft.

Full bill texts are retained; only navigation wrappers and HTML formatting are removed from the reading copy. Check the raw source if spacing, pagination, or the exact official formatting matters. Dates and source identifiers must be checked before release, and no Flock deployment is part of this public pilot.

## PDF releases

Keep the exact official PDF unchanged and record its checksum. Put the extracted comparison text at a stable path for the document. Use that path for Git diffs, blame, and Flock comparisons. Store the extraction method and text checksum. An extraction repair is a mirror correction, not a new congressional release; keep the original release commit and record the comparison commit separately when needed.

For PDFs with a text layer, run `python3 tools/extract-pdf-text.py SOURCE.pdf COMPARISON.txt` on macOS. Use the same extraction and normalization for both sides of a comparison. Check page coverage and reading order, especially columns, tables, and signatures. Page layout and line wrapping can produce text diffs without a change in wording. Line-level attribution points to the mirrored source, not proof of who drafted it. Compare against the original PDF for any consequential claim.

For scans or missed text, review the pages, use OCR or transcription, and label the method and limitations. Never silently treat missing text, an OCR artifact, or a pagination change as a legislative addition or deletion. Do not mark a PDF ready to compare without a checked text companion.
