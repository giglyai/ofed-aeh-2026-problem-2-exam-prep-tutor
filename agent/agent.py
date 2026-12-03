"""Exam Prep Tutor Agent: starter version.

respond({"question_id", "chosen", "student_note", "recent_results"}) ->
    {"explanation": str, "mistake_named": str, "next_topic": str}

recent_results maps topic -> [correct, attempted] for this student.

This starter is deliberately weak. Known problems you can fix:
  - It guesses the mistake from a tiny keyword list. Otherwise it just restates
    the first line of the explanation, which often does not name the mistake.
  - It ignores the wrong option the student actually chose.
  - It picks the topic with the fewest correct answers, ignoring how many
    were attempted (1 of 2 is weaker than 2 of 5? 2 of 3?).
Measure first (python evals/run_evals.py), change one thing, measure again.
"""

import json
import sys
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACK.parent / "common"))  # in the OfEd repo
sys.path.insert(0, str(PACK / "common"))  # in a starter repo or zip

import mock_llm  # noqa: E402

QUESTIONS = {}
for line in (PACK / "data" / "questions.jsonl").read_text(encoding="utf-8").splitlines():
    if line.strip():
        q = json.loads(line)
        QUESTIONS[q["id"]] = q

# A very small mistake vocabulary. Real tutors know many more patterns.
MISTAKES = {
    "used the new price as the base for the percentage": ["divided by 500"],
    "used the selling price instead of the cost price": ["out of 250"],
    "averaged the times instead of adding work rates": ["half is"],
    "took the simple average instead of the harmonic mean": ["average of"],
    "forgot the reserved network and broadcast addresses": ["power 6"],
}


def respond(case_input: dict) -> dict:
    q = QUESTIONS.get(case_input.get("question_id"))
    if q is None:
        return {"explanation": "I could not find that question.", "mistake_named": "", "next_topic": ""}

    right = q["answer"]
    explanation = f"The correct answer is {right} ({q['options'][right]}). {q['explanation']}"

    note = case_input.get("student_note", "")
    mistake = mock_llm.keyword_label(note, MISTAKES, default="")
    if not mistake:
        # Fallback: restate the key fact. This often does not name the real mistake.
        mistake = "Check this: " + mock_llm.first_sentences(q["explanation"], n=1)

    # Weakest topic = fewest correct answers. Bug: ignores how many were attempted.
    results = case_input.get("recent_results") or {q["topic"]: [0, 1]}
    next_topic = min(results, key=lambda topic: results[topic][0])
    return {"explanation": explanation, "mistake_named": mistake, "next_topic": next_topic}
