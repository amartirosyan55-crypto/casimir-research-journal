# Casimir Effect in Curved Spacetimes & Nontrivial Topology

**An open, daily-updated theoretical physics research notebook and live knowledge base.**

This repository tracks ongoing research into open problems at the intersection of **quantum field theory in curved spacetime (QFTCS)**, **topological Casimir effects**, **semiclassical gravity**, **quantum information**, and **analogue condensed-matter systems**—seeded by [ProblemsActual2.pdf](sources/ProblemsActual2.pdf).

Every day, an automated research workflow ingests new literature, performs bounded analytical derivations and Python numerical checks, refines testable conjectures, logs progress to `journal/`, and publishes the updated knowledge base automatically to the live website via GitHub Pages.

## Repository Map

| Path | Purpose |
|---|---|
| `STATUS.md` | Living executive summary of current research state and active priorities |
| `QUEUE.md` | Prioritized task backlog driving daily automated runs |
| `FEEDBACK.md` | Steering notes, critiques, and questions from collaborators (checked at the start of every run) |
| `RESEARCH_PLAYBOOK.md` | Operating rules, rigor standards, verification workflow, and commit protocol |
| `roadmap/` | Full taxonomy of Sections 1.1–1.17 and comparative project plans |
| `projects/` | Research tracks for the 5 flagship projects + Section 1.13 experimental analogues |
| `literature/` | Master bibliography (`INDEX.md`), published Markdown reading notes (`notes/`), and local PDF cache (`papers/`, gitignored) |
| `methods/` | Reference sheets for the 8 core analytical methods + numerical verification scripts |
| `conjectures/` | Living registry of conjectures, hypotheses, and falsification tests |
| `journal/` | Dated daily research entries published to the live site and RSS feed |
| `code/` | Reproducible Python (`SymPy`, `SciPy`, `mpmath`) scripts for verifying equations and generating plots |
| `src/` | Astro static site source that renders this entire knowledge base with KaTeX math and search |

## Local Development

```bash
npm install
npm run dev      # Local preview at http://localhost:4321
npm run build    # Production static build (includes Pagefind search index)
```

## Public Repo Policy for PDFs

Full paper PDFs downloaded during literature review are stored locally in `literature/papers/` (gitignored) to respect publisher copyrights and keep Git lightweight. The public repository and website publish original structured reading notes in `literature/notes/` along with direct links to official arXiv preprints and DOIs.
