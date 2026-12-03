# Problem 2: Exam Prep Tutor Agent

OfEd Agent Engineering Hackathon 2026: Data, Evals & Optimisation. Starter pack.

Make your own copy with **Use this template** (top right), keep it public, and run the evals from the repo's top folder. Hackathon page: https://ofed.app/hackathon

## The problem

A student gets a practice question wrong. A good tutor does three things:
explains the right answer, names the actual mistake the student made, and picks
what to practise next. Build that tutor. It must never say a wrong option is correct.

## What's in the pack

- `data/questions.jsonl`: 30 practice MCQs in three sets: TNPSC Group 4 general studies style, GATE CS style, and placement aptitude. Each has options, answer, topic and a short explanation.
- `data/attempts.jsonl`: 20 simulated student attempts. Each has the wrong option chosen, the student's own note, the labelled mistake and recent results by topic.
- `agent/agent.py`: the starter agent. Returns `explanation`, `mistake_named` and `next_topic`.
- `evals/cases.jsonl`: 20 cases built from the attempts.

## How to run

You need Python 3.10 or newer. No packages, no API key, no internet.

```
python evals/run_evals.py
```

Use `python3` if `python` is not found.

It prints one line per case, then `SCORE: <passed>/<total> = <pct>%`.
Details for every case are saved in `evals/last_run.json`.
The starter agent scores **9/20 = 45.0%**. That is your baseline.

The agent uses `common/mock_llm.py`, an offline mock model. To try a real
model, read the `call_llm` adapter at the bottom of that file. It is off unless
you set the environment variables. Real calls may cost money.

## What to change

Start in `agent/agent.py`. The docstring at the top lists its known weaknesses.

- Read the student's note and the option they chose. Name the real mistake (for example, "used the new price as the base").
- Pick the weakest topic by accuracy (correct / attempted), not by raw count.
- Keep the explanation honest: only the correct option is ever called correct.

## The rule

**If you can't measure it, you didn't improve it.**

- Run the evals before you change anything. Write down the baseline.
- Change one thing at a time. Run the evals again.
- You may add cases. Do not delete or weaken the 20 starter cases.
- The agent must not read label fields (expected verdicts, mistakes, categories) at run time. That is cheating, not improving.
- If you add a check type, add it to `common/ofed_eval.py` and explain it there.

## How to report

Put this at the top of your project README:

```
Baseline: 9/20 = 45.0%  (starter agent)
Improved: <passed>/<total> = <pct>%  (your agent, same 20 cases)
Extra cases: <n> added, <passed>/<n> pass
What changed: <three short lines>
What still fails: <case ids and why>
```

Attach your final `evals/last_run.json`.

## Data note

All data here is synthetic or public. Sources are listed.
- All 30 questions are practice questions in the style of these exams, written for OfEd. They are not past papers and are not copied from any paper.
- Facts in the TNPSC-style set (Article 17, Plassey 1757, GST from 1 July 2017, and so on) are standard textbook facts. Check them against your state board or NCERT textbook before you reuse them (check before use).
