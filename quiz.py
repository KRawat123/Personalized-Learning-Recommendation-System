"""quiz.py - 5-Question Adaptive Quiz Engine.

Manages question loading, evaluation, scoring, level progression, and
remediation topic analysis strictly complying with PRD and AGENTS.md rules.
"""

from __future__ import annotations
import copy
import random
from typing import Any, Dict, List, Optional, Tuple

import dataset

# Centralized Configuration (from AGENTS.md Section 34)
BASIC_PASS_PERCENTAGE: float = 80.0
INTERMEDIATE_PASS_PERCENTAGE: float = 85.0
ADVANCED_PASS_PERCENTAGE: float = 80.0

QUIZ_SIZE: int = 5

LEVEL_ORDER: List[str] = ["Beginner", "Intermediate", "Advanced"]


def calculate_score(correct_answers: int, total_questions: int) -> float:
    """Calculate the percentage score given correct answers and total questions.
    
    Safe against division by zero.
    """
    if total_questions <= 0:
        return 0.0
    return round((correct_answers / total_questions) * 100.0, 1)


def can_unlock_next_level(level: str, score: float) -> bool:
    """Determine whether the next learning level is unlocked based on score.
    
    Rules (AGENTS.md Section 8):
    - Basic / Beginner: Score >= 80% (4/5 or 5/5) -> Intermediate unlocked.
    - Intermediate: Score >= 85% (strictly requires 5/5 = 100%) -> Advanced unlocked.
    - Advanced: Final level; no higher level exists to unlock.
    """
    normalized = dataset.normalize_level(level)
    if normalized == "beginner":
        return score >= BASIC_PASS_PERCENTAGE
    elif normalized == "intermediate":
        return score >= INTERMEDIATE_PASS_PERCENTAGE
    return False


def get_next_level(current_level: str) -> Optional[str]:
    """Return the name of the next level if one exists, otherwise None."""
    norm = dataset.normalize_level(current_level)
    if norm == "beginner":
        return "Intermediate"
    elif norm == "intermediate":
        return "Advanced"
    return None


def get_questions(
    subject: str,
    level: str,
    size: int = QUIZ_SIZE,
    randomize: bool = False,
    seed: Optional[int] = None,
) -> List[Dict[str, Any]]:
    """Retrieve exactly `size` questions for a subject and level.
    
    Returns clean copies so caller mutations do not alter database cache.
    """
    raw_questions = dataset.get_questions(subject, level)
    if not raw_questions:
        return []

    questions = copy.deepcopy(raw_questions)
    if randomize:
        rng = random.Random(seed)
        rng.shuffle(questions)

    return questions[:size]


def evaluate_quiz(
    questions: List[Dict[str, Any]],
    user_answers: Dict[int, str],
    level: str,
) -> Dict[str, Any]:
    """Evaluate submitted student answers against the question key.
    
    Parameters:
    - questions: List of question dicts (each containing 'question', 'answer', 'topic', 'explanation')
    - user_answers: Dict mapping question index (0 to len-1) to chosen option string
    - level: Current level being assessed ('Beginner', 'Intermediate', 'Advanced')

    Returns:
    Dict containing:
    - correct_count: int
    - total_questions: int
    - score_percentage: float
    - passed: bool
    - unlocked_next_level: bool
    - next_level_name: Optional[str]
    - question_results: List[Dict] with details per question
    - weak_topics: List[str] of topics where student answered incorrectly
    """
    total = len(questions)
    correct_count = 0
    question_results: List[Dict[str, Any]] = []
    weak_topics: List[str] = []

    for idx, q in enumerate(questions):
        expected = q.get("answer", "").strip()
        selected = (user_answers.get(idx) or "").strip()
        is_correct = bool(selected and selected == expected)

        if is_correct:
            correct_count += 1
        else:
            topic = q.get("topic", "General Concept")
            if topic not in weak_topics:
                weak_topics.append(topic)

        question_results.append(
            {
                "index": idx + 1,
                "question": q.get("question", ""),
                "selected_answer": selected if selected else "(No Answer)",
                "correct_answer": expected,
                "is_correct": is_correct,
                "topic": q.get("topic", "General Concept"),
                "explanation": q.get("explanation", ""),
            }
        )

    score = calculate_score(correct_count, total)
    unlocked = can_unlock_next_level(level, score)
    next_lvl = get_next_level(level)

    # Level pass logic: for beginner >= 80, intermediate >= 85, advanced >= 80
    norm_lvl = dataset.normalize_level(level)
    if norm_lvl == "beginner":
        passed = score >= BASIC_PASS_PERCENTAGE
    elif norm_lvl == "intermediate":
        passed = score >= INTERMEDIATE_PASS_PERCENTAGE
    else:
        passed = score >= ADVANCED_PASS_PERCENTAGE

    return {
        "correct_count": correct_count,
        "total_questions": total,
        "score_percentage": score,
        "passed": passed,
        "unlocked_next_level": unlocked,
        "next_level_name": next_lvl if unlocked else None,
        "question_results": question_results,
        "weak_topics": weak_topics,
        "current_level": level,
    }


def get_quiz_result(subject: str, level: str, eval_data: Dict[str, Any]) -> Dict[str, Any]:
    """Format evaluation data with human-friendly guidance for dashboard presentation."""
    score = eval_data["score_percentage"]
    passed = eval_data["passed"]
    unlocked = eval_data["unlocked_next_level"]
    next_lvl = eval_data["next_level_name"]
    weak = eval_data["weak_topics"]

    if passed:
        if unlocked and next_lvl:
            status_message = f"🎉 Outstanding! You scored {score}%. You unlocked the {next_lvl} level!"
            action_prompt = f"Proceed to {next_lvl} concepts and resources or take the next quiz."
        else:
            status_message = f"🏆 Mastered! You achieved {score}% in Advanced {subject}!"
            action_prompt = "Work on the Advanced Capstone Project to complete this subject."
    else:
        status_message = f"Keep Learning! Your score: {score}%. The next level is still locked."
        action_prompt = "Study the recommended remediation resources below and retry the quiz."

    return {
        "subject": subject,
        "level": level,
        "score": score,
        "passed": passed,
        "unlocked": unlocked,
        "next_level": next_lvl,
        "weak_topics": weak,
        "status_message": status_message,
        "action_prompt": action_prompt,
        "correct_summary": f"{eval_data['correct_count']} / {eval_data['total_questions']}",
    }
