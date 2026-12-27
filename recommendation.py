"""recommendation.py - Explainable Rule-Based Learning Recommendation Engine.

Implements the multi-factor scoring model defined in AGENTS.md and PRD:
  Recommendation Score =
      Career Relevance (up to +5)
    + Interest Match (up to +4)
    + Performance Score (up to +3)
    + Prerequisite Relevance (up to +2)
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional, Tuple

import dataset

# Centralized Weights (AGENTS.md Section 11 & Section 34)
CAREER_WEIGHT: int = 5
INTEREST_WEIGHT: int = 4
PERFORMANCE_WEIGHT: int = 3
PREREQUISITE_WEIGHT: int = 2

# Supported Career Goals and Priority Subject Mappings
CAREER_SUBJECT_MAP: Dict[str, List[str]] = {
    "Software Developer": [
        "Data Structures & Algorithms",
        "Python",
        "Java",
        "C++",
        "DBMS",
        "Operating Systems",
    ],
    "AI Engineer": [
        "Python",
        "Machine Learning",
        "Artificial Intelligence",
        "Data Structures & Algorithms",
        "DBMS",
    ],
    "Data Scientist": [
        "Python",
        "Machine Learning",
        "DBMS",
        "Artificial Intelligence",
        "Data Structures & Algorithms",
    ],
    "Web Developer": [
        "Web Development",
        "Python",
        "Java",
        "DBMS",
        "Cloud Computing",
        "Computer Networks",
    ],
    "Cybersecurity Engineer": [
        "Cybersecurity",
        "Computer Networks",
        "Operating Systems",
        "Python",
        "C++",
    ],
    "Cloud Engineer": [
        "Cloud Computing",
        "Computer Networks",
        "Operating Systems",
        "Python",
        "DBMS",
    ],
    "Backend Developer": [
        "DBMS",
        "Python",
        "Java",
        "Web Development",
        "Computer Networks",
        "Data Structures & Algorithms",
    ],
}

# Prerequisite Relationships: Subject -> List of prerequisite subjects
# (For subjects with alternatives like DSA, having ANY programming language satisfies the foundation)
PREREQUISITES_MAP: Dict[str, List[str]] = {
    "Machine Learning": ["Python", "Data Structures & Algorithms"],
    "Artificial Intelligence": ["Python", "Machine Learning"],
    "Cloud Computing": ["Computer Networks", "Operating Systems"],
    "Cybersecurity": ["Computer Networks", "Operating Systems"],
    "Data Structures & Algorithms": ["Python", "C++", "Java"],  # At least one
    "Web Development": ["Python", "Java"],                     # Helpful
}


def subject_matches_career(subject: str, career_goal: str) -> bool:
    """Check if a subject directly aligns with the student's chosen career goal."""
    if not career_goal:
        return False
    mapped = CAREER_SUBJECT_MAP.get(career_goal.strip(), [])
    return subject in mapped


def subject_matches_interest(subject: str, interests: List[str]) -> bool:
    """Check if a subject matches any of the student's declared interests."""
    if not interests:
        return False
    norm_subject = subject.strip().lower()
    return any(norm_subject == str(i).strip().lower() for i in interests)


def evaluate_prerequisites(subject: str, student_progress: Dict[str, Any]) -> Tuple[int, List[str]]:
    """Calculate prerequisite relevance score (0 to 2) and explanation.
    
    Awards points if:
    1. The student has cleared prerequisites for this advanced subject (+2 readiness).
    2. OR this subject is an incomplete prerequisite needed for another career goal subject (+2 foundation).
    """
    reasons: List[str] = []
    prereqs = PREREQUISITES_MAP.get(subject, [])

    if not prereqs:
        return 0, reasons

    # Case 1: Checking if student has completed prerequisites for this subject
    # For DSA, having any 1 language passed counts
    if subject == "Data Structures & Algorithms":
        has_lang = any(
            student_progress.get(lang, {}).get("basic_score", 0) >= 80
            or student_progress.get(lang, {}).get("level") in ["Intermediate", "Advanced"]
            for lang in ["Python", "C++", "Java"]
        )
        if has_lang:
            reasons.append("Foundational programming prerequisite satisfied (+2)")
            return PREREQUISITE_WEIGHT, reasons
        else:
            return 0, reasons

    # For other subjects: check how many prereqs are satisfied
    cleared = 0
    for p in prereqs:
        p_data = student_progress.get(p, {})
        if p_data.get("basic_score", 0) >= 80 or p_data.get("level") in ["Intermediate", "Advanced"]:
            cleared += 1

    if cleared == len(prereqs):
        reasons.append(f"All prerequisites satisfied ({', '.join(prereqs)}) (+2)")
        return PREREQUISITE_WEIGHT, reasons
    elif cleared > 0:
        reasons.append(f"Partial prerequisites met ({cleared}/{len(prereqs)}) (+1)")
        return 1, reasons

    return 0, reasons


def calculate_performance_score(subject: str, student_progress: Dict[str, Any]) -> Tuple[int, List[str]]:
    """Calculate performance score (+0 to +3) and rationale based on prior quiz results."""
    reasons: List[str] = []
    data = student_progress.get(subject, {})
    if not data:
        # Not attempted yet: ready to start
        return 1, ["New subject: Ready for Beginner level (+1)"]

    level = data.get("level", "Beginner")
    basic_score = data.get("basic_score", 0)
    intermediate_score = data.get("intermediate_score", 0)
    advanced_score = data.get("advanced_score", 0)

    # If student mastered basic (score >= 80%)
    if level == "Advanced":
        if advanced_score >= 80:
            reasons.append("Mastered advanced level: Ready for Capstone Project (+3)")
            return PERFORMANCE_WEIGHT, reasons
        reasons.append("Advanced learner: Striving for final mastery (+2)")
        return 2, reasons
    elif level == "Intermediate":
        if intermediate_score >= 85:
            reasons.append("Flawless Intermediate performance (100%): Unlocked Advanced (+3)")
            return PERFORMANCE_WEIGHT, reasons
        reasons.append("Active Intermediate learner: High continuation priority (+3)")
        return PERFORMANCE_WEIGHT, reasons
    elif basic_score >= 80:
        reasons.append("Passed Basic level: Ready for Intermediate (+3)")
        return PERFORMANCE_WEIGHT, reasons
    elif basic_score > 0:
        # Failed or needs remediation
        reasons.append(f"Prior quiz score: {basic_score}%. Remediation recommended (+2)")
        return 2, reasons

    return 1, ["Registered subject: Ready for assessment (+1)"]


def calculate_recommendation_score(
    subject: str,
    profile: Dict[str, Any],
) -> Dict[str, Any]:
    """Calculate the recommendation score and detailed explainability breakdown for a subject."""
    career_goal = profile.get("career_goal", "")
    interests = profile.get("interests", [])
    progress = profile.get("progress", {})

    reasons: List[str] = []

    # 1. Career Relevance (0 to 5)
    career_score = 0
    if subject_matches_career(subject, career_goal):
        career_score = CAREER_WEIGHT
        reasons.append(f"Essential foundation for {career_goal} (+{CAREER_WEIGHT})")

    # 2. Interest Match (0 to 4)
    interest_score = 0
    if subject_matches_interest(subject, interests):
        interest_score = INTEREST_WEIGHT
        reasons.append(f"Matches your personal interest (+{INTEREST_WEIGHT})")

    # 3. Performance Score (0 to 3)
    perf_score, perf_reasons = calculate_performance_score(subject, progress)
    reasons.extend(perf_reasons)

    # 4. Prerequisite Score (0 to 2)
    prereq_score, prereq_reasons = evaluate_prerequisites(subject, progress)
    reasons.extend(prereq_reasons)

    total_score = career_score + interest_score + perf_score + prereq_score

    # Determine current learning level
    subj_prog = progress.get(subject, {})
    current_level = subj_prog.get("level", "Beginner")

    return {
        "subject": subject,
        "total_score": total_score,
        "career_score": career_score,
        "interest_score": interest_score,
        "performance_score": perf_score,
        "prerequisite_score": prereq_score,
        "reasons": reasons,
        "current_level": current_level,
        "progress_data": subj_prog,
    }


def recommend_subjects(
    profile: Dict[str, Any],
    top_n: Optional[int] = None,
) -> List[Dict[str, Any]]:
    """Produce ranked subject recommendations for a student profile.
    
    Input profile schema:
    {
        "name": str,
        "career_goal": str,
        "interests": List[str],
        "progress": Dict[str, Any]
    }
    """
    subjects = dataset.get_subjects()
    recommendations: List[Dict[str, Any]] = []

    for subject in subjects:
        rec_data = calculate_recommendation_score(subject, profile)
        recommendations.append(rec_data)

    # Sort in descending order of total_score, secondary sort by subject name
    recommendations.sort(key=lambda x: (x["total_score"], x["subject"]), reverse=True)

    if top_n is not None and top_n > 0:
        return recommendations[:top_n]
    return recommendations


def get_recommendations(profile: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Alias for recommend_subjects as requested by architecture blueprint."""
    return recommend_subjects(profile)
