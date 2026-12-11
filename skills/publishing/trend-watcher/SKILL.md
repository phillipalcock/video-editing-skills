---
name: trend-watcher
description: Scan what looks, formats, and motions are rising on TikTok, Reels, and Shorts right now, and draft new hub styles from them for the user's approval. Triggers on "what is trending," "find new styles," "trend scan," "what should we add to the hub."
---

# Trend Watcher

This skill runs when asked. It is research plus drafting: nothing it finds enters the hub's styles until the user approves the draft.

## Workflow

1. **Scan.** Search current sources for rising short-form looks: trending filters and aesthetics, viral format breakdowns, editing technique posts, and new effects in the major editors. Prefer sources that show examples and numbers (views, saves) over opinion lists.
2. **Filter for teachable, buildable styles.** A trend qualifies if: it is a construction (look, motion, format) rather than a single creator's persona; it can be built from hub skills or a named gap; and it is not already in the catalogue under another name.
3. **Draft, do not publish.** For each qualifying trend (maximum 5 per scan), draft a style file in the hub format in a `drafts/` folder: the look, the evidence (source links, example view counts where the source states them), the skills it needs, and the gaps.
4. **Present the shortlist.** One line per draft: the style, why it is rising, what it would let the user make. The user picks which drafts become real styles.
5. **Promote on approval only.** Approved drafts move into `styles/` and the catalogue. Rejected drafts are deleted, not kept as clutter.

## Rules

- Every claim about a trend carries its source. "Everyone is doing X" without a source and an example does not qualify.
- Dates matter: state when each source was published or checked. A look from 18 months ago is a classic, not a trend, and is labelled as such.
- No style is drafted from a trend the user has already rejected in an earlier scan.
