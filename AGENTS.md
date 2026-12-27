# AGENTS.md — Personalized Learning Recommendation System

## 1. Project Identity

**Project:** Personalized Learning Recommendation System  
**Primary language:** Python  
**UI framework:** Streamlit  
**Initial data storage:** JSON  
**Future storage:** SQLite-compatible architecture  
**Target:** 2nd-year engineering project / educational recommendation application

This file is the implementation contract for AI coding agents working on this repository.

The system must provide a personalized learning experience based on:

- Student Name
- Career Goal
- Interests
- Quiz performance
- Saved learning progress
- Subject prerequisites

The core product loop is:

```text
Student Profile
      ↓
Recommendation Engine
      ↓
Recommended Subjects
      ↓
5-Question Quiz
      ↓
Performance Analysis
      ↓
Learning Resources / Next Level
      ↓
Progress + Points + Badges + Streak
      ↓
Updated Recommendations
```

---

# 2. Non-Negotiable Technology Rules

## 2.1 Python-only application

Use Python for all application logic.

Allowed:

- Python
- Streamlit
- Python standard library
- Python packages installed through `requirements.txt`
- JSON files
- SQLite later if needed

Do NOT introduce:

- React
- Angular
- Vue
- Node.js
- PHP
- Java
- C++
- Separate JavaScript application logic
- Separate frontend frameworks

Streamlit widgets and Python-based Streamlit styling are preferred.

External URLs may point to YouTube, notes or PDF resources. This does not change the Python-only application requirement.

---

# 3. Product Goals

The implementation must:

1. Collect a student profile.
2. Recommend relevant subjects.
3. Assess knowledge using 5-question quizzes.
4. Support Basic, Intermediate and Advanced levels.
5. Unlock levels according to the defined score rules.
6. Recommend resources when the student fails.
7. Adapt recommendations using performance and saved progress.
8. Provide level-specific learning paths.
9. Track progress.
10. Award points and badges.
11. Track daily learning streaks.
12. Present the system through a clear Streamlit dashboard.
13. Keep the implementation modular and explainable.
14. Remain easy for a student developer to understand and demonstrate.

---

# 4. Supported Subjects

The initial system contains exactly these core subjects:

```python
SUBJECTS = [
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
```

New subjects may be added later through the data layer without rewriting the recommendation engine.

---

# 5. Recommended Repository Structure

Use this structure unless there is a documented reason to change it:

```text
personalized_learning_system/
│
├── app.py
│
├── dataset.py
├── quiz.py
├── recommendation.py
├── progress.py
├── resources.py
├── gamification.py
│
├── learning_database.json
├── student_progress.json
│
├── requirements.txt
└── README.md
```

## Responsibilities

### `app.py`

Owns:

- Streamlit UI
- Navigation
- Page/section rendering
- Form handling
- Calling business logic
- Displaying results

Do not put the complete recommendation, quiz or persistence logic inside `app.py`.

### `dataset.py`

Owns:

- Loading learning data
- Reading subject data
- Validating data structure
- Returning subjects and learning content

Suggested functions:

```python
load_data()
get_subjects()
get_subject()
get_questions()
```

### `quiz.py`

Owns:

- Question retrieval
- Quiz generation
- Answer evaluation
- Score calculation
- Level pass/fail logic
- Quiz result formatting

Suggested functions:

```python
get_questions(subject, level)
evaluate_quiz(questions, answers)
calculate_score(correct, total)
can_unlock_next_level(level, score)
get_quiz_result(...)
```

### `recommendation.py`

Owns:

- Recommendation scoring
- Career relevance
- Interest matching
- Performance scoring
- Prerequisite scoring
- Ranking subjects

Suggested functions:

```python
calculate_recommendation_score(...)
recommend_subjects(...)
get_recommendations(...)
```

### `resources.py`

Owns:

- Videos
- Notes/PDFs
- Key concepts
- Examples
- Case studies
- Projects

Suggested functions:

```python
get_videos(subject, level)
get_notes(subject, level)
get_concepts(subject, level)
get_project(subject, level)
```

### `progress.py`

Owns:

- Loading student progress
- Saving student progress
- Updating subject progress
- Recording quiz results
- Recording learning activity

Suggested functions:

```python
load_progress()
save_progress()
create_student()
get_student_progress()
update_progress()
```

### `gamification.py`

Owns:

- Points
- Badges
- Streaks
- Achievement calculations

Suggested functions:

```python
calculate_points()
get_badge()
update_streak()
get_achievement()
```

---

# 6. Architecture Rules

Use a layered architecture:

```text
┌──────────────────────────────┐
│       Streamlit UI           │
│            app.py            │
└──────────────┬───────────────┘
               ↓
┌──────────────────────────────┐
│      Application Logic       │
│ quiz / recommendation /      │
│ resources / gamification     │
└──────────────┬───────────────┘
               ↓
┌──────────────────────────────┐
│          Data Layer          │
│ dataset.py / progress.py     │
│ JSON files                   │
└──────────────────────────────┘
```

Keep UI code separate from business logic.

The following dependency direction is preferred:

```text
app.py
  ↓
business modules
  ↓
data layer
```

Avoid circular imports.

---

# 7. Student Profile Requirements

The profile must contain:

```json
{
    "name": "Student Name",
    "career_goal": "AI Engineer",
    "interests": [
        "Python",
        "Machine Learning"
    ]
}
```

## Validation

- Name must not be empty.
- Career goal must be selected.
- At least one interest should normally be selected.
- User-friendly validation messages must be shown.
- Do not crash because of missing profile values.

Suggested career goals:

```text
Software Developer
AI Engineer
Data Scientist
Web Developer
Cybersecurity Engineer
Cloud Engineer
Backend Developer
```

---

# 8. Quiz Requirements

Every level contains exactly 5 questions in the MVP.

Levels:

```text
Basic
Intermediate
Advanced
```

## Basic Rule

```text
Score >= 80%
    ↓
Intermediate unlocked
```

With 5 questions:

```text
5/5 = 100%
4/5 = 80%  → PASS
3/5 = 60%  → FAIL
2/5 = 40%  → FAIL
1/5 = 20%  → FAIL
0/5 = 0%   → FAIL
```

## Intermediate Rule

```text
Score >= 85%
    ↓
Advanced unlocked
```

Because five questions produce 20-percentage-point score increments, the strict `>= 85%` condition requires:

```text
5/5 = 100%
```

Do not silently change this rule to 80%.

## Advanced

Advanced is the final level in the MVP.

---

# 9. Quiz Flow

Implement:

```text
Select Subject
      ↓
Select Current Level
      ↓
Load 5 Questions
      ↓
Student Answers
      ↓
Submit
      ↓
Evaluate Answers
      ↓
Calculate Score
      ↓
Pass?
   ┌──┴──┐
 YES    NO
  ↓      ↓
Unlock  Resources
next    + Retry
level
```

After submission show:

- Score
- Correct answers
- Incorrect answers
- Percentage
- Current level
- Next-level status
- Recommended next action

Do not reveal correct answers before the student submits the quiz.

---

# 10. Failure / Remediation Rules

When a student fails:

```text
FAIL
 ↓
Keep next level locked
 ↓
Identify current level
 ↓
Show weak/relevant concepts
 ↓
Show videos
 ↓
Show notes/PDFs
 ↓
Show practice/project
 ↓
Allow retry
```

The failure screen must NOT simply say "Failed."

Preferred messaging:

```text
Keep Learning!

Your score: 60%

The next level is still locked.

Recommended for you:
• Loops
• Functions
• Basic problem solving

Study the recommended resources and retry the quiz.
```

---

# 11. Recommendation Engine

The recommendation engine must be explainable and rule-based in the MVP.

Use:

```text
Recommendation Score =
    Career Relevance
  + Interest Match
  + Performance
  + Prerequisite Relevance
```

Suggested weights:

```text
Career relevance:       +5
Interest match:         +4
Performance:            +3
Prerequisite relevance: +2
```

These values should be constants/configuration, not scattered magic numbers.

Example:

```python
CAREER_WEIGHT = 5
INTEREST_WEIGHT = 4
PERFORMANCE_WEIGHT = 3
PREREQUISITE_WEIGHT = 2
```

## Recommendation requirements

The engine must:

- Accept student profile.
- Consider career goal.
- Consider interests.
- Consider saved progress.
- Consider quiz performance.
- Consider prerequisites.
- Produce a score per subject.
- Sort subjects by score.
- Return personalized recommendations.

Do NOT hard-code one fixed subject list for every student.

---

# 12. Recommendation Example

Input:

```text
Career Goal:
AI Engineer

Interests:
Python
Machine Learning
Artificial Intelligence
```

Possible recommendations:

```text
Python
Machine Learning
Artificial Intelligence
Data Structures & Algorithms
DBMS
```

The exact order must come from the scoring algorithm.

Do not describe the result as an objectively "best" career choice. The system is recommending learning content based on documented matching rules.

---

# 13. Learning Levels

## Beginner

Include:

- Introduction
- Basic concepts
- Simple examples
- Starter videos
- Beginner notes
- Basic quiz
- Simple project

## Intermediate

Include:

- Practical concepts
- Coding examples
- Case studies
- Intermediate videos
- Intermediate notes
- Intermediate quiz
- Practical project

## Advanced

Include:

- Advanced concepts
- Real-world applications
- Advanced resources
- Case studies
- Capstone project
- Advanced quiz

The content shown must correspond to the student's current level.

---

# 14. Learning Database Schema

Recommended structure:

```json
{
    "Python": {
        "beginner": {
            "concepts": [],
            "videos": [],
            "notes": [],
            "quiz": [],
            "project": ""
        },
        "intermediate": {
            "concepts": [],
            "videos": [],
            "notes": [],
            "quiz": [],
            "project": ""
        },
        "advanced": {
            "concepts": [],
            "videos": [],
            "notes": [],
            "quiz": [],
            "project": ""
        }
    }
}
```

Quiz question structure should be consistent:

```json
{
    "question": "What is a variable?",
    "options": [
        "A storage/reference for a value",
        "A loop",
        "A function",
        "A compiler"
    ],
    "answer": "A storage/reference for a value",
    "topic": "Variables"
}
```

Resource structure:

```json
{
    "title": "Python Basics",
    "url": "https://example.com",
    "type": "video"
}
```

Do not assume every resource exists. Handle missing/empty resource lists safely.

---

# 15. Student Progress Schema

Recommended:

```json
{
    "name": "Rahul",
    "career_goal": "AI Engineer",
    "interests": [
        "Python",
        "Machine Learning"
    ],
    "progress": {
        "Python": {
            "level": "Intermediate",
            "basic_score": 80,
            "intermediate_score": 100
        }
    },
    "points": 450,
    "badges": [
        "Beginner Learner"
    ],
    "streak": 7,
    "last_learning_date": "2026-09-24"
}
```

Progress must be derived from actual activity.

Do not ask the student to manually type:

- Quiz scores
- Current level
- Points
- Streak
- Completion percentage

Those values belong to application state.

---

# 16. Progress Rules

At minimum, store:

- Subject
- Current level
- Quiz scores
- Points
- Badges
- Streak
- Last learning date

Progress should survive application restart.

If JSON is used, writes must be safe and structured.

When updating data:

1. Load existing data.
2. Modify only the required fields.
3. Preserve unrelated fields.
4. Save valid JSON.
5. Handle file errors gracefully.

---

# 17. Gamification Rules

Points:

```text
Complete quiz       +50
Pass Basic          +100
Pass Intermediate   +150
Pass Advanced       +250
Complete resource   +20
Complete project    +300
```

Avoid awarding the same completion reward multiple times accidentally.

Suggested badges:

```text
Beginner Learner
Intermediate Learner
Advanced Learner
3-Day Streak
7-Day Streak
30-Day Streak
Quiz Master
Knowledge Seeker
Project Builder
```

Badges must be derived from documented conditions.

---

# 18. Streak Rules

Store:

```json
{
    "last_learning_date": "YYYY-MM-DD",
    "streak": 7
}
```

Logic:

```text
Same day:
    keep streak unchanged

Next consecutive day:
    streak += 1

Gap greater than one day:
    streak = 1
```

Use `datetime.date` rather than fragile string arithmetic.

Do not use the system clock in ways that make tests impossible. Prefer injectable/current-date helpers when practical.

---

# 19. Streamlit Dashboard Requirements

The dashboard should contain:

1. Welcome/profile section.
2. Career goal.
3. Points.
4. Badge count/badges.
5. Streak.
6. Recommended subjects.
7. Subject cards.
8. Current learning level.
9. Quiz results.
10. Progress indicators.
11. Resource section.
12. Next action.

Recommended Streamlit tools:

```python
st.title()
st.header()
st.subheader()
st.text_input()
st.selectbox()
st.multiselect()
st.button()
st.radio()
st.progress()
st.metric()
st.columns()
st.tabs()
st.success()
st.warning()
st.error()
st.info()
```

Use `st.session_state` for temporary UI state, but persistent learning progress belongs in the data layer.

---

# 20. UI Design Rules

Use:

- Clear headings
- Consistent icons
- Subject cards
- Progress bars
- Tabs for resources
- Clear locked/unlocked states
- Success/warning/error messages
- Simple navigation

Avoid:

- Dense unstructured text
- Hidden actions
- Excessive animations
- Confusing navigation
- Hard-coded fake progress
- Fake quiz results

The UI should remain understandable to a college student.

---

# 21. Error Handling

Never allow malformed or missing data to crash the entire application unnecessarily.

Handle:

```text
Missing JSON file
Malformed JSON
Missing subject
Missing level
Missing question
Missing answer
Missing resource URL
Invalid student input
Empty recommendation result
File write failure
```

Example pattern:

```python
try:
    data = load_data()
except (FileNotFoundError, json.JSONDecodeError):
    # Show controlled application error
```

Do not hide errors silently during development.

For user-facing errors, provide a useful explanation and recovery action.

---

# 22. Coding Standards

Use:

- PEP 8 style
- Descriptive variable names
- Small functions
- Single-responsibility modules
- Type hints where useful
- Docstrings for important public functions
- Constants for configurable values
- Defensive data validation

Prefer:

```python
def calculate_score(correct_answers: int, total_questions: int) -> float:
    ...
```

over unclear:

```python
def calc(a, b):
    ...
```

Avoid:

- Giant `app.py`
- Duplicate business logic
- Global mutable state where unnecessary
- Magic numbers
- Deeply nested conditions
- Circular imports

---

# 23. Data Validation Rules

Before using learning data:

- Confirm the subject exists.
- Confirm level exists.
- Confirm quiz is a list.
- Confirm each question has required fields.
- Confirm options are available.
- Confirm answer is valid.
- Confirm resource URLs are strings when present.

If invalid content is found, fail gracefully and identify the affected subject/level.

---

# 24. Testing Requirements

At minimum test:

## Input

```text
Empty name → validation
Valid profile → accepted
No career goal → validation
No interest → documented behavior
```

## Basic quiz

```text
5/5 → pass
4/5 → pass
3/5 → fail
0/5 → fail
```

## Intermediate quiz

```text
5/5 → pass
4/5 → fail
```

## Recommendations

Test:

- Different career goals
- Different interests
- Different performance levels
- Empty/missing performance
- Prerequisite relationships

## Progress

Test:

- Save
- Load
- Update one subject
- Preserve other subjects
- Restart application

## Gamification

Test:

- Correct point values
- Badge conditions
- Duplicate reward protection

## Streak

Test:

- Same day
- Consecutive day
- Gap > 1 day

---

# 25. Acceptance Criteria

The feature is complete when:

- [ ] The app launches successfully.
- [ ] Student profile can be created.
- [ ] 12 subjects are available in the data layer.
- [ ] Recommendations respond to profile information.
- [ ] Basic quiz contains 5 questions.
- [ ] Basic 80% threshold works.
- [ ] Intermediate 85% threshold works.
- [ ] Advanced unlock works.
- [ ] Failed quizzes trigger remediation resources.
- [ ] Retry works.
- [ ] Level-specific resources are displayed.
- [ ] Progress is saved.
- [ ] Progress is restored after restart.
- [ ] Points are calculated correctly.
- [ ] Badges are calculated correctly.
- [ ] Streak works correctly.
- [ ] Dashboard displays recommendations and progress.
- [ ] Missing/invalid data does not cause an uncontrolled crash.
- [ ] Core logic is separated into modules.
- [ ] No non-Python application language is required.

---

# 26. MVP Scope

The MVP MUST include:

```text
✓ Streamlit UI
✓ Student profile
✓ 12 subjects
✓ JSON learning database
✓ JSON student progress
✓ Basic quiz
✓ Intermediate quiz
✓ Advanced quiz
✓ Quiz scoring
✓ Unlock logic
✓ Remediation resources
✓ Rule-based recommendations
✓ Beginner/Intermediate/Advanced resources
✓ Dashboard
✓ Progress tracking
✓ Points
✓ Badges
✓ Daily streak
```

Do not delay the MVP for advanced machine learning.

---

# 27. Future Extensions

Future features may include:

```text
SQLite
Authentication
Admin dashboard
Detailed attempt history
Topic-level weakness analysis
Machine-learning recommendation model
Resource ratings
Project submission tracking
Prerequisite graph
Learning analytics
Cloud deployment
```

Future features must preserve the current modular architecture.

Do not introduce an ML model until the rule-based engine works correctly and sufficient learning data exists.

---

# 28. Agent Implementation Workflow

When implementing a new feature, follow this order:

```text
1. Read this AGENTS.md
        ↓
2. Inspect existing project structure
        ↓
3. Identify the correct module
        ↓
4. Inspect current data schema
        ↓
5. Implement the smallest correct change
        ↓
6. Preserve existing behavior
        ↓
7. Add/update tests
        ↓
8. Run the application/tests
        ↓
9. Fix errors
        ↓
10. Verify acceptance criteria
```

Do not rewrite the entire project for a small feature.

---

# 29. Rules for Editing Existing Code

Before changing a file:

1. Understand its current responsibility.
2. Search for callers of functions being changed.
3. Preserve public function behavior unless the change requires otherwise.
4. Update dependent modules when interfaces change.
5. Avoid unnecessary refactoring.
6. Do not delete working functionality to solve an unrelated issue.
7. Keep data schemas backward-compatible where practical.

If a breaking schema change is unavoidable, provide migration/default handling.

---

# 30. Recommendation Engine Safety Rules

The recommendation engine is for educational content personalization.

It must not:

- Claim that a career is guaranteed.
- Promise employment outcomes.
- Make unsupported claims about a student's abilities.
- Hide why a subject was recommended.

Where useful, display explainable reasons such as:

```text
Recommended because:
✓ Matches your career goal
✓ Matches your interests
✓ Supports your current learning path
✓ Builds a required prerequisite
```

---

# 31. Resource Rules

Resources should be stored as data, not hard-coded throughout UI code.

Example:

```python
{
    "title": "Python Variables",
    "url": "https://...",
    "type": "video",
    "level": "beginner"
}
```

Supported resource types:

```text
video
notes
pdf
article
project
```

If a URL is unavailable:

- Do not crash.
- Do not show a misleading clickable link.
- Show an alternative resource if available.
- Otherwise show a clear "resource unavailable" message.

---

# 32. State Management

Use two categories of state:

## Temporary UI state

Use Streamlit session state for:

- Current quiz answers
- Current selected subject
- Current selected level
- Temporary quiz progress
- UI navigation

## Persistent state

Use JSON/SQLite for:

- Student profile
- Quiz results
- Subject progress
- Points
- Badges
- Streak
- Last learning date

Never confuse temporary session state with persistent learning data.

---

# 33. Performance Guidelines

For the MVP:

- Load static learning data efficiently.
- Avoid repeatedly reading the same JSON file during one UI interaction where practical.
- Keep recommendation calculations simple.
- Avoid unnecessary network calls.
- External resources should normally be represented as links rather than downloaded automatically.

Do not add complex caching until correctness is established.

---

# 34. Configuration

Keep important values centralized:

```python
BASIC_PASS_PERCENTAGE = 80
INTERMEDIATE_PASS_PERCENTAGE = 85

QUIZ_SIZE = 5

CAREER_WEIGHT = 5
INTEREST_WEIGHT = 4
PERFORMANCE_WEIGHT = 3
PREREQUISITE_WEIGHT = 2
```

Gamification values should also be centralized.

This makes the system easy to modify and explain.

---

# 35. Definition of Personalization

The system qualifies as personalized only if recommendations can change based on student-specific data.

Minimum personalization signals:

```text
Career Goal
Interests
Quiz Performance
Saved Progress
```

Preferred additional signal:

```text
Prerequisite completion
```

A static recommendation list must not be presented as personalized.

---

# 36. Final Architecture

```text
                     ┌─────────────────────┐
                     │       STUDENT       │
                     └──────────┬──────────┘
                                ↓
                     ┌─────────────────────┐
                     │   PROFILE INPUT     │
                     │ Name / Goal /        │
                     │ Interests            │
                     └──────────┬──────────┘
                                ↓
                     ┌─────────────────────┐
                     │ RECOMMENDATION      │
                     │ ENGINE              │
                     └──────────┬──────────┘
                                ↓
                     ┌─────────────────────┐
                     │ RECOMMENDED         │
                     │ SUBJECTS            │
                     └──────────┬──────────┘
                                ↓
                     ┌─────────────────────┐
                     │ 5-QUESTION QUIZ     │
                     └──────────┬──────────┘
                                ↓
                           ┌──────────┐
                           │  SCORE   │
                           └────┬─────┘
                              ┌─┴─┐
                            PASS FAIL
                              │    │
                              ↓    ↓
                         NEXT    RESOURCES
                         LEVEL     + RETRY
                              │    │
                              └─┬──┘
                                ↓
                     ┌─────────────────────┐
                     │ LEARNING RESOURCES  │
                     │ Videos / Notes /    │
                     │ Concepts / Projects │
                     └──────────┬──────────┘
                                ↓
                     ┌─────────────────────┐
                     │ PROGRESS + POINTS   │
                     │ BADGES + STREAK     │
                     └──────────┬──────────┘
                                ↓
                     ┌─────────────────────┐
                     │ STREAMLIT DASHBOARD │
                     └──────────┬──────────┘
                                ↓
                         UPDATED PROFILE
                                │
                                └──────→ Recommendation Engine
```

---

# 37. Agent Checklist Before Completion

Before declaring a feature complete, verify:

```text
[ ] Python-only constraint respected
[ ] No unnecessary frontend framework introduced
[ ] Correct module used
[ ] Existing data schema preserved
[ ] Inputs validated
[ ] Errors handled
[ ] Quiz thresholds correct
[ ] Failed quiz keeps next level locked
[ ] Resources shown after failure
[ ] Recommendations use actual profile data
[ ] Progress persisted
[ ] Points calculated correctly
[ ] Badges calculated correctly
[ ] Streak calculated correctly
[ ] Dashboard updated
[ ] Tests pass
[ ] No hard-coded fake progress
[ ] No duplicated business logic
```

---

# 38. Final Instruction to AI Coding Agents

Build this system as a clean, modular, explainable Python application.

Prioritize:

1. Correctness
2. Simplicity
3. Maintainability
4. Explainable personalization
5. Reliable progress storage
6. Clear student experience
7. Testability

Implement the MVP first. Do not over-engineer the project.

When requirements are ambiguous, preserve the PRD's documented behavior and choose the smallest implementation that satisfies the requirement without breaking existing functionality.
