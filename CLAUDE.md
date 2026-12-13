# CLAUDE.md — greek-brain-drain

## What this repo is
"Six in ten came back": what does that number mean, and is Greece unusual next to Portugal, Spain, Italy and Ireland?

You (Claude Code) write the code. I'm a beginner: explain simply, one small step at a time.
Interpretation and decisions happen in my claude.ai chat, not here. If a choice would change the question, the measure, the countries, the years or the conclusion, stop and tell me to take it to the chat.

## Rules (follow every session)
- Public data only (Eurostat; ELSTAT and OECD for definitions). No employer data, private data or unpublished research.
- Follow notes/design.md. Don't change it after seeing results. If something must change, write a dated amendment with the reason first.
- Never ask me to predict. Claude's prediction is already in notes/predictions.md; don't edit it after a run.
- Ask before downloading data, installing anything, or any git push.
- Stop at each STOP. At the end of each session, write what happened in PROGRESS.md in plain words, so the chat can read it.
- Label anything decided after seeing results as "post-hoc".
- Commit with my GitHub no-reply address, never a real email.
- Keep it tiny: no dashboard, no model, no extra countries.

## Sessions
1. Setup (git, .venv, .gitignore), download the two Eurostat tables, check the Greek totals against notes/design.md. STOP.
2. Check comparability (flags and Eurostat country metadata), then compute the measure for both windows and Greece year by year. STOP.
3. One chart, one table, five plain sentences, README. STOP. Ask before pushing.
