# Personalized Learning Recommendation System (EduPath AI)

# 3Rd-Year Engineering Project • Python + Streamlit + JSON Architecture**  
> An adaptive, explainable educational recommendation platform that personalizes learning roadmaps based on career goals, interests, quiz performance, and prerequisite mastery.

---

## 🌟 Key Highlights & Features

- **🎯 Explainable Recommendation Engine**:
  - Dynamically scores all 12 core subjects using a transparent rule-based algorithm:
    $$\text{Score} = \text{Career Relevance (+5)} + \text{Interest Match (+4)} + \text{Performance (+3)} + \text{Prerequisites (+2)}$$
  - Transparently explains to students *why* each subject was recommended.
- **📝 5-Question Adaptive Quiz Engine**:
  - Exactly 5 curated questions per level.
  - **Basic Level**: Pass with $\ge 80\%$ (4/5 or 5/5) to unlock Intermediate.
  - **Intermediate Level**: Pass with $\ge 85\%$ (strictly 5/5 = 100% on 5 questions) to unlock Advanced.
  - **Advanced Level**: Master real-world problems and capstone project challenges.
- **🌱 Failure & Remediation Engine**:
  - When a student does not meet the pass threshold, the next level remains locked.
  - The system analyzes which question topics were answered incorrectly, displays targeted weak concept lists, and provides direct video and notes resources with an instant retry loop.
- **📚 Rich Learning Hub**:
  - Curated YouTube video masterclasses.
  - Technical cheatsheets and reference notes.
  - Practical hands-on implementation projects (+300 XP).
- **🏆 Gamification & Daily Learning Streak**:
  - XP Points for quiz completion (+50), level milestones (+100, +150, +250), resources (+20), and projects (+300).
  - Protected against duplicate milestone awards for the same subject level.
  - Milestone Badges: *Beginner Learner*, *Intermediate Learner*, *Advanced Learner*, *Quiz Master*, *Knowledge Seeker*, *Project Builder*, *3-Day Streak*, *7-Day Streak*, and *30-Day Streak*.
  - Robust `datetime.date`-driven streak tracker: keeps streak on same day, increments by +1 on consecutive days, resets to 1 if gap $>1$ day.
- **💎 Ultra-Modern Glassmorphic UI**:
  - Custom dark obsidian & glassmorphism theme (`#0b0f19`) with indigo/violet glowing accents.
  - Clean cards, progress meters, interactive radio quizzes, and celebration confetti animations.

---

## 🏛️ Supported Subjects (12 Core CS Fields)

1. **Python**
2. **Java**
3. **C++**
4. **Data Structures & Algorithms**
5. **DBMS**
6. **Operating Systems**
7. **Computer Networks**
8. **Web Development**
9. **Machine Learning**
10. **Artificial Intelligence**
11. **Cloud Computing**
12. **Cybersecurity**

---

## 🏗️ Architecture & Module Organization

```text
career-learning-roadmap/
│
├── app.py                     # Streamlit User Interface & Dashboard
├── dataset.py                 # Learning data loader & validation layer
├── quiz.py                    # 5-Question quiz evaluation & unlock logic
├── recommendation.py          # Multi-factor explainable recommendation scoring
├── progress.py                # Persistent JSON progress store & multi-profile manager
├── resources.py               # Videos, notes, concepts, and remediation retrieval
├── gamification.py            # Points calculation, badges catalog, and streak tracker
│
├── learning_database.json     # 180 curated questions, videos, notes & projects
├── student_progress.json      # Persistent student profiles, scores, streaks & badges
│
├── test_system.py             # Comprehensive test suite covering 100% of requirements
├── requirements.txt           # Dependencies (Streamlit)
└── README.md                  # Project documentation & viva guide
```

---

## 🚀 Quick Start Guide

### 1. Prerequisites
- Python 3.9 or higher installed.

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Launch the Application

You can launch the application using **either** of these commands:

**Option A (Using standard Python):**
```bash
python main.py
```

**Option B (Using Streamlit CLI):**
```bash
streamlit run app.py
```

The application will launch in your default web browser at `http://localhost:8501`.

---

## 🧪 Running Automated Tests

Run the complete test suite verifying input validation, quiz pass/fail rules, recommendation scoring, progress persistence, duplicate award prevention, and streak dates:

```bash
python test_system.py
```

Expected output:
```text
Ran 8 tests in 0.366s

OK
```

---

## 📊 Scoring & Unlock Rules Reference

| Metric | Rule / Weight | Details |
|---|---|---|
| **Career Relevance** | `+5 XP` | Subject directly aligns with chosen career goal |
| **Interest Match** | `+4 XP` | Subject selected in student's personal interests |
| **Performance** | `+3 XP` | Prior quiz scores and active level advancement |
| **Prerequisites** | `+2 XP` | Prerequisite readiness satisfied |
| **Basic Quiz Pass** | $\ge 80\%$ (4/5 or 5/5) | Unlocks Intermediate level |
| **Intermediate Quiz Pass** | $\ge 85\%$ (5/5 = 100%) | Unlocks Advanced level |
| **Complete Quiz Points** | `+50 XP` | Awarded on every completed quiz attempt |
| **Pass Basic Points** | `+100 XP` | Awarded on first pass of Basic level |
| **Pass Intermediate Points** | `+150 XP` | Awarded on first pass of Intermediate level |
| **Pass Advanced Points** | `+250 XP` | Awarded on first pass of Advanced level |
| **Complete Resource Points** | `+20 XP` | Awarded for reading notes or watching lectures |
| **Complete Project Points** | `+300 XP` | Awarded on hands-on project completion |

---

## 🎓 2nd-Year Engineering Viva / Evaluation Q&A

**Q1: Why is a rule-based engine used instead of a heavy deep learning model?**  
*Answer:* In educational recommendation systems, **explainability and transparency** are critical. Students need to know *why* a subject is recommended (e.g., "Prerequisite for Machine Learning" or "Directly aligns with your AI Engineer goal"). Furthermore, cold-start problems affect machine learning models when student interaction history is limited. The rule-based engine provides immediate, deterministic, and verifiable personalization.

**Q2: How does the system handle quiz failures?**  
*Answer:* Rather than displaying a blunt "Fail", the system keeps higher levels locked, analyzes incorrect questions to pinpoint exact weak topics, presents a remediation card with targeted video lectures and reference notes, and allows an unlimited retry loop.

**Q3: How are points protected against duplicate exploitation?**  
*Answer:* The data layer tracks awarded milestone keys (e.g., `Python_pass_basic`). When a student retakes a quiz, they earn participation XP (+50), but the milestone bonus (+100) is only granted once per subject level.

---

## 📄 License
Educational Open-Source License • Developed for Computer Science / AI Engineering students.
