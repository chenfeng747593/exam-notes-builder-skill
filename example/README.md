# Example — Style Reference & Benchmark

## Purpose

The `example` directory holds the **style analysis** extracted from the reference document
(`高等数学下册_考点大全.pdf`). It is not a Skill, a workflow, or a prompt. It is the
**evidence base** behind every rule in `style/STYLE_GUIDE.md`.

What this directory cares about:

- Heading hierarchy and visual weight
- Knowledge organization patterns
- Key-point emphasis and star-rating systems
- Table structure and formatting
- Formula presentation (inline vs. display, symbol annotation)
- Source marker placement
- Overall reading rhythm and printability

What it does **not** care about: course content, formulas, theorems — those belong to the
source materials, not to this project.

## Relationship with STYLE_GUIDE.md

```
reference-excerpts.md          STYLE_GUIDE.md
(concrete observations)         (abstract rules)
         │                            │
         └──────────┬─────────────────┘
                    │
                    ▼
              template/ rule/ check/
              (consumers of style rules)
```

`STYLE_GUIDE.md` is the abstract specification. `reference-excerpts.md` is the concrete
evidence — every rule in the style guide can be traced to an observation in the reference
document. When modifying `STYLE_GUIDE.md`, consult `reference-excerpts.md` to ensure the
new rule remains consistent with the reference.

## Usage

- **Developing new style rules**: Check `reference-excerpts.md` first. If the reference
  document does it, codify it. If the reference document avoids it, question whether the
  new rule is necessary.
- **Modifying existing rules**: Verify the modification does not contradict the reference.
- **Adding a new reference document**: Append a new analysis file. Do not store the PDF
  itself — store only the analysis and a path reference to the document location.

## Future Plan

When new high-quality reference documents are identified (e.g., a well-formatted CS exam
guide with a different style), their analyses can be added to this directory. Each analysis
file should follow the same format: observation → STYLE_GUIDE mapping → template impact.

No large binary files (PDFs) are stored in this repository. Reference document locations
are noted as filesystem paths for local development, or as citations for published materials.
