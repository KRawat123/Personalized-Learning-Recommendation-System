"""gamification.py - Points, Badges, and Daily Streak Management.

Strictly follows rules from AGENTS.md Section 17 & 18 and PRD Section 10.10 & 10.11:
- Points for quiz completion, passing levels, resources, and projects.
- Milestone badge evaluations without duplication.
- Robust date-based streak calculations with injectable dates for testing.
"""

from __future__ import annotations
import datetime
from typing import Any, Dict, List, Optional, Set, Tuple

# Points Awarded per Action (AGENTS.md Section 17)
POINTS_COMPLETE_QUIZ: int = 50
POINTS_PASS_BASIC: int = 100
POINTS_PASS_INTERMEDIATE: int = 150
POINTS_PASS_ADVANCED: int = 250
POINTS_COMPLETE_RESOURCE: int = 20
POINTS_COMPLETE_PROJECT: int = 300

# Badges Catalog with criteria and display metadata
BADGE_CATALOG: Dict[str, Dict[str, str]] = {
    "Beginner Learner": {
        "description": "Passed Basic level in at least one subject",
        "icon": "🌱",
        "category": "milestone",
    },
    "Intermediate Learner": {
        "description": "Passed Intermediate level in at least one subject",
        "icon": "🚀",
        "category": "milestone",
    },
    "Advanced Learner": {
        "description": "Mastered Advanced level in at least one subject",
        "icon": "👑",
        "category": "milestone",
    },
    "Quiz Master": {
        "description": "Achieved a perfect 100% score on any quiz",
        "icon": "🎯",
        "category": "achievement",
    },
    "Knowledge Seeker": {
        "description": "Explored and completed 3 or more learning resources",
        "icon": "📖",
        "category": "achievement",
    },
    "Project Builder": {
        "description": "Successfully completed a hands-on coding project",
        "icon": "🛠️",
        "category": "achievement",
    },
    "3-Day Streak": {
        "description": "Maintained a continuous 3-day learning streak",
        "icon": "🔥",
        "category": "streak",
    },
    "7-Day Streak": {
        "description": "Maintained a continuous 7-day learning streak",
        "icon": "⚡",
        "category": "streak",
    },
    "30-Day Streak": {
        "description": "Maintained an epic 30-day learning streak",
        "icon": "🌟",
        "category": "streak",
    },
}


def calculate_points(action: str) -> int:
    """Return points for a specified action key."""
    action_map = {
        "complete_quiz": POINTS_COMPLETE_QUIZ,
        "pass_basic": POINTS_PASS_BASIC,
        "pass_intermediate": POINTS_PASS_INTERMEDIATE,
        "pass_advanced": POINTS_PASS_ADVANCED,
        "complete_resource": POINTS_COMPLETE_RESOURCE,
        "complete_project": POINTS_COMPLETE_PROJECT,
    }
    return action_map.get(action, 0)


def update_streak(
    last_learning_date_str: Optional[str],
    current_streak: int,
    today: Optional[datetime.date] = None,
) -> Tuple[int, str]:
    """Calculate the updated streak based on the last learning date.
    
    Logic (AGENTS.md Section 18):
    - Same day: keep streak unchanged.
    - Next consecutive day: streak += 1.
    - Gap greater than one day or first session: streak = 1.

    Parameters:
    - last_learning_date_str: "YYYY-MM-DD" or None
    - current_streak: current streak integer (e.g. 0, 1, 7)
    - today: optional datetime.date (defaults to datetime.date.today())

    Returns:
    - (new_streak: int, today_str: str)
    """
    if today is None:
        today = datetime.date.today()
    today_str = today.strftime("%Y-%m-%d")

    if not last_learning_date_str:
        return 1, today_str

    try:
        last_date = datetime.datetime.strptime(last_learning_date_str.strip(), "%Y-%m-%d").date()
    except ValueError:
        # Malformed date string fallback
        return 1, today_str

    delta_days = (today - last_date).days

    if delta_days == 0:
        # Same day: streak unchanged (minimum 1)
        return max(1, current_streak), today_str
    elif delta_days == 1:
        # Next consecutive day: streak increases by 1
        return max(0, current_streak) + 1, today_str
    else:
        # Gap > 1 day: reset streak to 1
        return 1, today_str


def check_badges(student_data: Dict[str, Any]) -> List[str]:
    """Evaluate earned badges from student's current progress and activity.
    
    Derives badges purely from actual documented conditions (AGENTS.md Section 17).
    Does not duplicate badges.
    """
    progress = student_data.get("progress", {})
    streak = student_data.get("streak", 0)
    completed_resources = student_data.get("completed_resources", [])
    completed_projects = student_data.get("completed_projects", [])
    perfect_quiz_recorded = student_data.get("has_perfect_quiz", False)

    earned: Set[str] = set(student_data.get("badges", []))

    # 1. Level progression badges
    has_basic = False
    has_intermediate = False
    has_advanced = False
    has_perfect = perfect_quiz_recorded

    for subj, data in progress.items():
        basic_score = data.get("basic_score", 0)
        intermediate_score = data.get("intermediate_score", 0)
        advanced_score = data.get("advanced_score", 0)
        level = data.get("level", "Beginner")

        if basic_score >= 80 or level in ["Intermediate", "Advanced"]:
            has_basic = True
        if intermediate_score >= 85 or level == "Advanced":
            has_intermediate = True
        if advanced_score >= 80:
            has_advanced = True

        if basic_score == 100 or intermediate_score == 100 or advanced_score == 100:
            has_perfect = True

    if has_basic:
        earned.add("Beginner Learner")
    if has_intermediate:
        earned.add("Intermediate Learner")
    if has_advanced:
        earned.add("Advanced Learner")
    if has_perfect:
        earned.add("Quiz Master")

    # 2. Activity badges
    if len(completed_resources) >= 3:
        earned.add("Knowledge Seeker")

    if len(completed_projects) >= 1:
        earned.add("Project Builder")

    # 3. Streak badges
    if streak >= 3:
        earned.add("3-Day Streak")
    if streak >= 7:
        earned.add("7-Day Streak")
    if streak >= 30:
        earned.add("30-Day Streak")

    # Return list sorted according to catalog order
    return [b for b in BADGE_CATALOG.keys() if b in earned]
