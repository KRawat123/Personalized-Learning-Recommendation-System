"""test_system.py - Rigorous Test Suite for Personalized Learning Recommendation System.

Implements all testing requirements specified in AGENTS.md Section 24:
1. Input validation (Empty name, valid profile, career goals, interests)
2. Basic quiz thresholds (5/5 pass, 4/5 pass, 3/5 fail, 0/5 fail)
3. Intermediate quiz thresholds (5/5 pass, 4/5 fail - strict >= 85% rule)
4. Unlocking progression (Beginner -> Intermediate -> Advanced)
5. Remediation resources on quiz failure
6. Recommendation engine scoring & explainability (Career, Interest, Perf, Prereqs)
7. Persistent progress storage & update preservation
8. Gamification points, badges, and duplicate reward protection
9. Daily streak calculations (Same day, consecutive day, gap > 1 day)
"""

import datetime
from pathlib import Path
import tempfile
import unittest

import dataset
import gamification
import progress
import quiz
import recommendation
import resources


class TestSystem(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_progress_path = Path(self.temp_dir.name) / "test_progress.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    # ==========================================
    # 1. Profile Validation Tests
    # ==========================================
    def test_student_profile_creation_and_validation(self):
        # Empty name fallback
        st1 = progress.create_student("", "Software Developer", ["Python"], filepath=self.test_progress_path)
        self.assertEqual(st1["name"], "Student")

        # Valid profile
        st2 = progress.create_student("Aarav", "AI Engineer", ["Python", "Machine Learning"], filepath=self.test_progress_path)
        self.assertEqual(st2["name"], "Aarav")
        self.assertEqual(st2["career_goal"], "AI Engineer")
        self.assertEqual(len(st2["interests"]), 2)

        # No career goal fallback
        st3 = progress.create_student("Diya", "", ["DBMS"], filepath=self.test_progress_path)
        self.assertEqual(st3["career_goal"], "Software Developer")

        # No interest documented behavior
        st4 = progress.create_student("Karan", "Data Scientist", [], filepath=self.test_progress_path)
        self.assertEqual(st4["interests"], [])

    # ==========================================
    # 2. Basic Quiz Thresholds (AGENTS.md Sec 8 & 24)
    # ==========================================
    def test_basic_quiz_thresholds(self):
        # 5/5 -> 100% -> Pass
        score_5 = quiz.calculate_score(5, 5)
        self.assertEqual(score_5, 100.0)
        self.assertTrue(quiz.can_unlock_next_level("Beginner", score_5))

        # 4/5 -> 80% -> Pass
        score_4 = quiz.calculate_score(4, 5)
        self.assertEqual(score_4, 80.0)
        self.assertTrue(quiz.can_unlock_next_level("Beginner", score_4))

        # 3/5 -> 60% -> Fail
        score_3 = quiz.calculate_score(3, 5)
        self.assertEqual(score_3, 60.0)
        self.assertFalse(quiz.can_unlock_next_level("Beginner", score_3))

        # 0/5 -> 0% -> Fail
        score_0 = quiz.calculate_score(0, 5)
        self.assertEqual(score_0, 0.0)
        self.assertFalse(quiz.can_unlock_next_level("Beginner", score_0))

    # ==========================================
    # 3. Intermediate Quiz Thresholds (Strict >= 85%)
    # ==========================================
    def test_intermediate_quiz_thresholds(self):
        # 5/5 -> 100% -> Pass
        score_5 = quiz.calculate_score(5, 5)
        self.assertEqual(score_5, 100.0)
        self.assertTrue(quiz.can_unlock_next_level("Intermediate", score_5))

        # 4/5 -> 80% -> Fail (Strict requirement: 80% < 85%)
        score_4 = quiz.calculate_score(4, 5)
        self.assertEqual(score_4, 80.0)
        self.assertFalse(quiz.can_unlock_next_level("Intermediate", score_4))

        # 3/5 -> 60% -> Fail
        score_3 = quiz.calculate_score(3, 5)
        self.assertFalse(quiz.can_unlock_next_level("Intermediate", score_3))

    # ==========================================
    # 4. Remediation on Failure
    # ==========================================
    def test_remediation_resources_on_failure(self):
        qs = dataset.get_questions("Python", "beginner")
        self.assertEqual(len(qs), 5)

        # Submit wrong answers to simulate failure
        wrong_answers = {0: "Wrong", 1: "Wrong", 2: "Wrong", 3: "Wrong", 4: "Wrong"}
        eval_result = quiz.evaluate_quiz(qs, wrong_answers, "Beginner")

        self.assertFalse(eval_result["passed"])
        self.assertFalse(eval_result["unlocked_next_level"])
        self.assertGreater(len(eval_result["weak_topics"]), 0)

        # Get remediation resources
        remediation = resources.get_remediation_resources("Python", "beginner", eval_result["weak_topics"])
        self.assertIn("focus_topics", remediation)
        self.assertIn("videos", remediation)
        self.assertIn("notes", remediation)
        self.assertIn("practice_project", remediation)
        self.assertGreater(len(remediation["videos"]), 0)

    # ==========================================
    # 5. Recommendation Engine Scoring
    # ==========================================
    def test_recommendation_scoring(self):
        profile = {
            "name": "Rahul",
            "career_goal": "AI Engineer",
            "interests": ["Python", "Machine Learning"],
            "progress": {
                "Python": {"level": "Intermediate", "basic_score": 80}
            }
        }

        recs = recommendation.recommend_subjects(profile)
        self.assertEqual(len(recs), 12)

        # Top subjects should be AI/ML/Python related
        top_subjects = [r["subject"] for r in recs[:3]]
        self.assertIn("Python", top_subjects)
        self.assertIn("Machine Learning", top_subjects)

        # Check weights are properly applied
        python_rec = next(r for r in recs if r["subject"] == "Python")
        self.assertEqual(python_rec["career_score"], 5)
        self.assertEqual(python_rec["interest_score"], 4)
        self.assertEqual(python_rec["performance_score"], 3)
        self.assertEqual(python_rec["total_score"], 12)

        # Check prerequisite scoring: Machine Learning has Python as prerequisite
        ml_rec = next(r for r in recs if r["subject"] == "Machine Learning")
        self.assertEqual(ml_rec["career_score"], 5)
        self.assertEqual(ml_rec["interest_score"], 4)
        self.assertGreaterEqual(ml_rec["prerequisite_score"], 1)

    # ==========================================
    # 6. Progress Persistence & Restart
    # ==========================================
    def test_progress_persistence_and_isolation(self):
        # Create student and update one subject
        progress.create_student("Sara", "Web Developer", ["Web Development"], filepath=self.test_progress_path)
        progress.record_quiz_result("Sara", "Web Development", "Beginner", 80.0, True, True, filepath=self.test_progress_path)

        # Update another subject
        progress.record_quiz_result("Sara", "Python", "Beginner", 100.0, True, True, filepath=self.test_progress_path)

        # Simulate restart by reading fresh from file
        reloaded = progress.load_progress(filepath=self.test_progress_path)
        sara_data = reloaded["students"]["Sara"]

        # Verify both subjects preserved
        self.assertIn("Web Development", sara_data["progress"])
        self.assertIn("Python", sara_data["progress"])
        self.assertEqual(sara_data["progress"]["Web Development"]["level"], "Intermediate")
        self.assertEqual(sara_data["progress"]["Python"]["level"], "Intermediate")
        self.assertEqual(sara_data["progress"]["Python"]["basic_score"], 100.0)

    # ==========================================
    # 7. Gamification Points & Duplicate Protection
    # ==========================================
    def test_gamification_points_and_duplicate_protection(self):
        progress.create_student("Vikram", "Software Developer", ["C++"], filepath=self.test_progress_path)

        # 1. Complete quiz (50) + Pass Basic (100) = 150 points
        st = progress.record_quiz_result("Vikram", "C++", "Beginner", 80.0, True, True, filepath=self.test_progress_path)
        self.assertEqual(st["points"], 150)
        self.assertIn("Beginner Learner", st["badges"])

        # 2. Retake basic quiz: score 100% -> Complete quiz (50) added, but pass_basic NOT re-awarded!
        st2 = progress.record_quiz_result("Vikram", "C++", "Beginner", 100.0, True, False, filepath=self.test_progress_path)
        self.assertEqual(st2["points"], 200)  # 150 + 50
        self.assertIn("Quiz Master", st2["badges"])

        # 3. Complete resource (+20)
        st3 = progress.record_resource_completed("Vikram", "C++", "Beginner", "C++ Pointers Tutorial", filepath=self.test_progress_path)
        self.assertEqual(st3["points"], 220)

        # 4. Complete project (+300)
        st4 = progress.record_project_completed("Vikram", "C++", "Beginner", filepath=self.test_progress_path)
        self.assertEqual(st4["points"], 520)
        self.assertIn("Project Builder", st4["badges"])

    # ==========================================
    # 8. Streak Tracking Logic (AGENTS.md Sec 18)
    # ==========================================
    def test_streak_calculations(self):
        d1 = datetime.date(2026, 9, 20)
        d2 = datetime.date(2026, 9, 21)
        d4 = datetime.date(2026, 9, 23)

        # Initial streak
        streak1, date1 = gamification.update_streak(None, 0, today=d1)
        self.assertEqual(streak1, 1)

        # Same day -> unchanged
        streak_same, _ = gamification.update_streak("2026-09-20", 1, today=d1)
        self.assertEqual(streak_same, 1)

        # Next consecutive day -> increment
        streak2, _ = gamification.update_streak("2026-09-20", 1, today=d2)
        self.assertEqual(streak2, 2)

        # Gap > 1 day -> reset to 1
        streak_reset, _ = gamification.update_streak("2026-09-21", 2, today=d4)
        self.assertEqual(streak_reset, 1)


if __name__ == "__main__":
    unittest.main()
