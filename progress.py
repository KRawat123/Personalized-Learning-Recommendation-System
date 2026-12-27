"""progress.py - Persistent Student Progress Data Layer.

Safely persists student profiles, quiz scores, level advancement,
gamification points, badges, and learning streaks in student_progress.json.
Supports multiple student profiles while maintaining seamless backward compatibility.
"""

from __future__ import annotations
import copy
import datetime
import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional

import gamification

logger = logging.getLogger(__name__)

DEFAULT_PROGRESS_PATH = Path(__file__).parent / "student_progress.json"

DEFAULT_STUDENT_TEMPLATE: Dict[str, Any] = {
    "name": "Student",
    "career_goal": "Software Developer",
    "interests": ["Python", "Data Structures & Algorithms"],
    "progress": {},
    "points": 0,
    "badges": [],
    "streak": 1,
    "last_learning_date": datetime.date.today().strftime("%Y-%m-%d"),
    "completed_resources": [],
    "completed_projects": [],
    "awarded_milestones": [],  # Avoid duplicate milestone rewards
    "attempt_history": [],
}


def _ensure_valid_container(raw: Any) -> Dict[str, Any]:
    """Ensure data dictionary has proper container structure for students."""
    if not isinstance(raw, dict):
        return {"students": {}, "active_student": None}

    # Backward compatibility: if raw contains a single student profile at root
    if "name" in raw and "students" not in raw:
        name = raw.get("name", "Student")
        return {"students": {name: raw}, "active_student": name}

    if "students" not in raw or not isinstance(raw["students"], dict):
        raw["students"] = {}
    return raw


def load_progress(filepath: Optional[str | Path] = None) -> Dict[str, Any]:
    """Load persistent progress data from JSON file with defensive fallback."""
    target_path = Path(filepath) if filepath else DEFAULT_PROGRESS_PATH

    if not target_path.exists():
        # Create initial default store
        init_data: Dict[str, Any] = {"students": {}, "active_student": None}
        save_progress(init_data, target_path)
        return init_data

    try:
        with open(target_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return _ensure_valid_container(data)
    except (json.JSONDecodeError, OSError) as e:
        logger.error(f"Error loading {target_path}: {e}. Returning safe empty state.")
        return {"students": {}, "active_student": None}


def save_progress(data: Dict[str, Any], filepath: Optional[str | Path] = None) -> bool:
    """Save progress data to JSON safely with atomic replacement."""
    target_path = Path(filepath) if filepath else DEFAULT_PROGRESS_PATH
    try:
        target_path.parent.mkdir(parents=True, exist_ok=True)
        # Write to temporary file first then rename to prevent corrupt writes
        temp_path = target_path.with_suffix(".tmp")
        with open(temp_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        temp_path.replace(target_path)
        return True
    except OSError as e:
        logger.error(f"Failed to write progress to {target_path}: {e}")
        return False


def get_all_student_names(filepath: Optional[str | Path] = None) -> List[str]:
    """Return a list of all registered student profile names."""
    data = load_progress(filepath)
    return list(data.get("students", {}).keys())


def get_student_progress(
    student_name: Optional[str] = None,
    filepath: Optional[str | Path] = None,
) -> Dict[str, Any]:
    """Get the progress dictionary for a student.
    
    If student_name is None, loads the active student or first available student.
    If no students exist, returns an empty structure with safe default keys.
    """
    data = load_progress(filepath)
    students = data.get("students", {})

    target_name = student_name or data.get("active_student")

    if not target_name or target_name not in students:
        if students:
            target_name = next(iter(students))
        else:
            # Return a safe empty template if no student is registered yet
            empty_profile = copy.deepcopy(DEFAULT_STUDENT_TEMPLATE)
            empty_profile["name"] = ""
            return empty_profile

    data["active_student"] = target_name
    return copy.deepcopy(students[target_name])


def set_active_student(student_name: str, filepath: Optional[str | Path] = None) -> bool:
    """Set the currently active student name in storage."""
    data = load_progress(filepath)
    if student_name in data.get("students", {}):
        data["active_student"] = student_name
        return save_progress(data, filepath)
    return False


def create_student(
    name: str,
    career_goal: str,
    interests: List[str],
    filepath: Optional[str | Path] = None,
) -> Dict[str, Any]:
    """Create or overwrite a student profile and set as active."""
    clean_name = name.strip() if name else "Student"
    data = load_progress(filepath)

    new_profile = copy.deepcopy(DEFAULT_STUDENT_TEMPLATE)
    new_profile["name"] = clean_name
    new_profile["career_goal"] = career_goal.strip() if career_goal else "Software Developer"
    new_profile["interests"] = [i.strip() for i in interests if str(i).strip()]
    new_profile["last_learning_date"] = datetime.date.today().strftime("%Y-%m-%d")

    data["students"][clean_name] = new_profile
    data["active_student"] = clean_name
    save_progress(data, filepath)
    return new_profile


def update_student_profile(
    name: str,
    career_goal: Optional[str] = None,
    interests: Optional[List[str]] = None,
    filepath: Optional[str | Path] = None,
) -> Dict[str, Any]:
    """Update career goal and/or interests for an existing student profile."""
    data = load_progress(filepath)
    clean_name = name.strip()
    if clean_name not in data.get("students", {}):
        return create_student(name, career_goal or "Software Developer", interests or [], filepath)

    student = data["students"][clean_name]
    if career_goal is not None:
        student["career_goal"] = career_goal.strip()
    if interests is not None:
        student["interests"] = [i.strip() for i in interests if str(i).strip()]

    save_progress(data, filepath)
    return student


def record_quiz_result(
    student_name: str,
    subject: str,
    level: str,
    score: float,
    passed: bool,
    unlocked_next_level: bool,
    weak_topics: Optional[List[str]] = None,
    today: Optional[datetime.date] = None,
    filepath: Optional[str | Path] = None,
) -> Dict[str, Any]:
    """Update student progress after a quiz attempt.
    
    Awards:
    - Quiz completion points (+50)
    - Pass milestone points (+100 for Basic, +150 for Intermediate, +250 for Advanced)
      Protected against duplicate milestone awards for the same subject level.
    - Streak updates based on date.
    - Milestone badges.
    """
    data = load_progress(filepath)
    clean_name = student_name.strip()
    if clean_name not in data.get("students", {}):
        create_student(clean_name, "Software Developer", [], filepath)
        data = load_progress(filepath)

    student = data["students"][clean_name]

    # Initialize subject progress entry if missing
    if subject not in student["progress"]:
        student["progress"][subject] = {
            "level": "Beginner",
            "basic_score": 0,
            "intermediate_score": 0,
            "advanced_score": 0,
            "last_attempt": None,
        }

    subj_prog = student["progress"][subject]
    norm_level = level.strip().lower()

    # Record specific level score (keep highest achieved)
    if norm_level in ["basic", "beginner"]:
        subj_prog["basic_score"] = max(subj_prog.get("basic_score", 0), score)
        if unlocked_next_level and subj_prog["level"] == "Beginner":
            subj_prog["level"] = "Intermediate"
    elif norm_level == "intermediate":
        subj_prog["intermediate_score"] = max(subj_prog.get("intermediate_score", 0), score)
        if unlocked_next_level and subj_prog["level"] in ["Beginner", "Intermediate"]:
            subj_prog["level"] = "Advanced"
    elif norm_level == "advanced":
        subj_prog["advanced_score"] = max(subj_prog.get("advanced_score", 0), score)

    subj_prog["last_attempt"] = {
        "level": level,
        "score": score,
        "passed": passed,
        "date": (today or datetime.date.today()).strftime("%Y-%m-%d"),
        "weak_topics": weak_topics or [],
    }

    # Points Calculation
    # 1. Complete Quiz (+50)
    new_points = gamification.calculate_points("complete_quiz")

    # 2. Pass Milestones (protected against duplication per subject)
    awarded_milestones = set(student.get("awarded_milestones", []))

    if passed:
        if norm_level in ["basic", "beginner"]:
            milestone_key = f"{subject}_pass_basic"
            if milestone_key not in awarded_milestones:
                new_points += gamification.calculate_points("pass_basic")
                awarded_milestones.add(milestone_key)
        elif norm_level == "intermediate":
            milestone_key = f"{subject}_pass_intermediate"
            if milestone_key not in awarded_milestones:
                new_points += gamification.calculate_points("pass_intermediate")
                awarded_milestones.add(milestone_key)
        elif norm_level == "advanced":
            milestone_key = f"{subject}_pass_advanced"
            if milestone_key not in awarded_milestones:
                new_points += gamification.calculate_points("pass_advanced")
                awarded_milestones.add(milestone_key)

    student["awarded_milestones"] = list(awarded_milestones)
    student["points"] = student.get("points", 0) + new_points

    # 3. Update Streak
    new_streak, today_str = gamification.update_streak(
        student.get("last_learning_date"),
        student.get("streak", 0),
        today=today,
    )
    student["streak"] = new_streak
    student["last_learning_date"] = today_str

    if score == 100.0:
        student["has_perfect_quiz"] = True

    # 4. Check Badges
    student["badges"] = gamification.check_badges(student)

    # 5. Append to attempt history
    student.setdefault("attempt_history", []).append({
        "subject": subject,
        "level": level,
        "score": score,
        "passed": passed,
        "unlocked": unlocked_next_level,
        "points_earned": new_points,
        "date": today_str,
    })

    save_progress(data, filepath)
    return student


def record_resource_completed(
    student_name: str,
    subject: str,
    level: str,
    resource_title: str,
    filepath: Optional[str | Path] = None,
) -> Dict[str, Any]:
    """Record resource completion (+20 points and updates Knowledge Seeker badge)."""
    data = load_progress(filepath)
    clean_name = student_name.strip()
    if clean_name not in data.get("students", {}):
        create_student(clean_name, "Software Developer", [], filepath)
        data = load_progress(filepath)

    student = data["students"][clean_name]
    res_key = f"{subject}_{level}_{resource_title}"
    completed = student.setdefault("completed_resources", [])

    if res_key not in completed:
        completed.append(res_key)
        student["points"] = student.get("points", 0) + gamification.calculate_points("complete_resource")

        # Update streak on study activity
        new_streak, today_str = gamification.update_streak(
            student.get("last_learning_date"),
            student.get("streak", 0),
        )
        student["streak"] = new_streak
        student["last_learning_date"] = today_str
        student["badges"] = gamification.check_badges(student)

        save_progress(data, filepath)

    return student


def record_project_completed(
    student_name: str,
    subject: str,
    level: str,
    filepath: Optional[str | Path] = None,
) -> Dict[str, Any]:
    """Record project completion (+300 points and updates Project Builder badge)."""
    data = load_progress(filepath)
    clean_name = student_name.strip()
    if clean_name not in data.get("students", {}):
        create_student(clean_name, "Software Developer", [], filepath)
        data = load_progress(filepath)

    student = data["students"][clean_name]
    proj_key = f"{subject}_{level}_project"
    completed = student.setdefault("completed_projects", [])

    if proj_key not in completed:
        completed.append(proj_key)
        student["points"] = student.get("points", 0) + gamification.calculate_points("complete_project")

        new_streak, today_str = gamification.update_streak(
            student.get("last_learning_date"),
            student.get("streak", 0),
        )
        student["streak"] = new_streak
        student["last_learning_date"] = today_str
        student["badges"] = gamification.check_badges(student)

        save_progress(data, filepath)

    return student


def reset_student_progress(
    student_name: str,
    filepath: Optional[str | Path] = None,
) -> Dict[str, Any]:
    """Reset a student's progress and achievements while preserving name and career profile."""
    data = load_progress(filepath)
    clean_name = student_name.strip()
    if clean_name in data.get("students", {}):
        old = data["students"][clean_name]
        data["students"][clean_name] = {
            "name": clean_name,
            "career_goal": old.get("career_goal", "Software Developer"),
            "interests": old.get("interests", []),
            "progress": {},
            "points": 0,
            "badges": [],
            "streak": 1,
            "last_learning_date": datetime.date.today().strftime("%Y-%m-%d"),
            "completed_resources": [],
            "completed_projects": [],
            "awarded_milestones": [],
            "attempt_history": [],
        }
        save_progress(data, filepath)
        return data["students"][clean_name]
    return create_student(clean_name, "Software Developer", [], filepath)
