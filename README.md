# ESAT Preparation Project

This repository organises preparation for:
- ESAT Mathematics 1
- ESAT Mathematics 2
- ESAT Physics

The project is designed around:
- paper practice
- timing metrics
- mistake analysis
- weekly review
- targeted improvement

## Core files

| File | Purpose |
|---|---|
| CLAUDE.md | Working instructions for Claude |
| prep.md | Detailed preparation notes and 12-week schedule |
| roadmap.md | High-level weekly milestones |
| error_log.md | Mistake tracking |
| strategy.md | Pacing and exam technique |
| CHANGELOG.md | Record of project updates |
| schedule.md | Full 12-week day-by-day schedule with paper allocation |
| app.py | Streamlit dashboard (run: streamlit run app.py) |

## Paper folders

| Folder | Use |
|---|---|
| papers/esat | ESAT official guides and content specification |
| papers/nsaa | NSAA papers and mark schemes |
| papers/engaa | ENGAA papers and mark schemes |
| papers/tmua | TMUA papers and worked answers |
| papers/pat | PAT papers and solutions |
| papers/uploaded_docs | Uploaded MCQ documents |

> **Note:** Third-party PDFs (NSAA, ENGAA, TMUA, PAT, uploaded docs) are excluded from git.
> Download them from official sources. ESAT guides are included.

## Naming convention

```
EXAM_YEAR_type.ext
```

## Running the dashboard

```bash
pip install streamlit pandas
streamlit run app.py
```

## Basic workflow

1. Complete timed set.
2. Mark answers.
3. Record score and timing.
4. Add mistakes to error_log.md.
5. Review recurring patterns.
6. Adjust next week's plan.
