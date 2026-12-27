"""dataset.py - Learning Data Access and Validation Layer.

Loads and queries educational data from learning_database.json.
Provides defensive parsing and validation against missing or malformed data.
"""

from __future__ import annotations
import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

# Constants
DEFAULT_DATA_PATH = Path(__file__).parent / "learning_database.json"

SUPPORTED_SUBJECTS: List[str] = [
    "Python",
    "Java",
    "C++",
    "Data Structures & Algorithms",
    "DBMS",
    "Operating Systems",
    "Computer Networks",
    "Web Development",
    "Machine Learning",
    "Artificial Intelligence",
    "Cloud Computing",
    "Cybersecurity",
]

LEVELS: List[str] = ["beginner", "intermediate", "advanced"]
LEVEL_MAP: Dict[str, str] = {
    "basic": "beginner",
    "beginner": "beginner",
    "intermediate": "intermediate",
    "advanced": "advanced",
}

_DATA_CACHE: Optional[Dict[str, Any]] = None


def normalize_level(level: str) -> str:
    """Normalize level naming (Basic/Beginner/Intermediate/Advanced) to lowercase schema key."""
    if not level:
        return "beginner"
    norm = level.strip().lower()
    return LEVEL_MAP.get(norm, norm)


def validate_database(data: Dict[str, Any]) -> List[str]:
    """Validate structure of loaded learning database.
    
    Returns a list of error strings if any issues are detected.
    """
    errors: List[str] = []
    if not isinstance(data, dict):
        return ["Database root must be a dictionary."]

    for subject in SUPPORTED_SUBJECTS:
        if subject not in data:
            errors.append(f"Missing supported subject: '{subject}'")
            continue

        subj_data = data[subject]
        if not isinstance(subj_data, dict):
            errors.append(f"Subject '{subject}' must contain a level dictionary.")
            continue

        for lvl in LEVELS:
            if lvl not in subj_data:
                errors.append(f"Subject '{subject}' missing level '{lvl}'.")
                continue

            lvl_content = subj_data[lvl]
            if not isinstance(lvl_content, dict):
                errors.append(f"Subject '{subject}' level '{lvl}' must be a dictionary.")
                continue

            # Validate quiz
            quiz = lvl_content.get("quiz", [])
            if not isinstance(quiz, list):
                errors.append(f"Subject '{subject}' level '{lvl}' quiz must be a list.")
            else:
                for idx, q in enumerate(quiz):
                    if not isinstance(q, dict):
                        errors.append(f"Subject '{subject}' level '{lvl}' question #{idx+1} is not a dict.")
                        continue
                    if "question" not in q or not q["question"]:
                        errors.append(f"Subject '{subject}' level '{lvl}' question #{idx+1} missing 'question'.")
                    if "options" not in q or not isinstance(q["options"], list) or len(q["options"]) < 2:
                        errors.append(f"Subject '{subject}' level '{lvl}' question #{idx+1} needs at least 2 options.")
                    if "answer" not in q or q["answer"] not in q.get("options", []):
                        errors.append(f"Subject '{subject}' level '{lvl}' question #{idx+1} answer not in options.")

            # Validate resources
            for key in ["videos", "notes", "concepts"]:
                if key in lvl_content and not isinstance(lvl_content[key], list):
                    errors.append(f"Subject '{subject}' level '{lvl}' '{key}' must be a list.")

    return errors


def load_data(filepath: Optional[str | Path] = None, force_reload: bool = False) -> Dict[str, Any]:
    """Load the learning database JSON.
    
    Uses caching to avoid repeatedly reading the JSON file within one run.
    """
    global _DATA_CACHE
    if _DATA_CACHE is not None and not force_reload and filepath is None:
        return _DATA_CACHE

    target_path = Path(filepath) if filepath else DEFAULT_DATA_PATH
    if not target_path.exists():
        logger.error(f"Learning database file not found at {target_path}")
        raise FileNotFoundError(f"Database file not found: {target_path}")

    try:
        with open(target_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        logger.error(f"Malformed JSON in learning database {target_path}: {e}")
        raise ValueError(f"Malformed JSON in learning database: {e}") from e

    errors = validate_database(data)
    if errors:
        logger.warning(f"Database validation warnings ({len(errors)}): {errors[:3]}")

    if filepath is None:
        _DATA_CACHE = data
    return data


def get_subjects() -> List[str]:
    """Return all available subject names."""
    data = load_data()
    return [s for s in SUPPORTED_SUBJECTS if s in data]


def get_subject(subject_name: str) -> Optional[Dict[str, Any]]:
    """Return the entire data dictionary for a specific subject."""
    data = load_data()
    return data.get(subject_name)


def get_level_data(subject_name: str, level: str) -> Optional[Dict[str, Any]]:
    """Return specific level content ('beginner', 'intermediate', 'advanced') for a subject."""
    subj = get_subject(subject_name)
    if not subj:
        return None
    normalized = normalize_level(level)
    return subj.get(normalized)


def get_questions(subject_name: str, level: str) -> List[Dict[str, Any]]:
    """Return the raw list of questions for a subject and level."""
    level_data = get_level_data(subject_name, level)
    if not level_data:
        return []
    return level_data.get("quiz", [])
