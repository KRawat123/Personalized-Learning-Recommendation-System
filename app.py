"""app.py - Personalized Learning Recommendation System UI (EduPath AI).

Architecture & Flow:
  1. Not Logged In / Fresh Start  →  Sleek Mobile App-Style Registration & Login Gateway
  2. Registered & Authenticated   →  Adaptive Learning Dashboard (Roadmap, Quiz Engine, Learning Hub, Analytics, Badges, Settings)
"""

from __future__ import annotations
import datetime
import html
from typing import Any, Dict, List, Optional
import streamlit as st

# Auto-launch with Streamlit CLI if executed directly via `python app.py` or VS Code Run button
if not st.runtime.exists():
    import sys
    from streamlit.web import cli as stcli
    sys.argv = ["streamlit", "run", __file__]
    sys.exit(stcli.main())

import dataset
import gamification
import progress
import progress as prog_module
import quiz
import recommendation


# ─────────────────────────────────────────────────────────────────
# PAGE CONFIG  (must be the very first Streamlit call)
# ─────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="EduPath AI | Personalized Learning Platform",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────
# GLOBAL STYLING & DESIGN SYSTEM
# ─────────────────────────────────────────────────────────────────
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Outfit:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --bg-primary: #0a0e17;
    --bg-card: rgba(18, 24, 38, 0.75);
    --bg-card-hover: rgba(30, 41, 64, 0.85);
    --border-card: rgba(255, 255, 255, 0.08);
    --border-accent: rgba(99, 102, 241, 0.35);
    --primary: #6366f1;
    --primary-gradient: linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #d946ef 100%);
    --accent-cyan: #06b6d4;
    --accent-emerald: #10b981;
    --accent-amber: #f59e0b;
    --text-primary: #f8fafc;
    --text-muted: #94a3b8;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: var(--text-primary);
}

code, pre {
    font-family: 'JetBrains Mono', monospace !important;
}

/* Background */
.stApp {
    background: radial-gradient(circle at 15% 15%, rgba(99, 102, 241, 0.12) 0%, transparent 45%),
                radial-gradient(circle at 85% 85%, rgba(6, 182, 212, 0.10) 0%, transparent 45%),
                #0b0f19;
}

/* ── Mobile App Style Auth Screen ────────────────────────────── */
.mobile-app-wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 30px 15px 60px;
}

.mobile-frame {
    width: 100%;
    max-width: 500px;
    background: rgba(15, 23, 42, 0.88);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 28px;
    padding: 36px 32px;
    backdrop-filter: blur(24px);
    box-shadow: 0 25px 60px -15px rgba(0, 0, 0, 0.7),
                0 0 40px -10px rgba(99, 102, 241, 0.25),
                inset 0 1px 0 rgba(255, 255, 255, 0.15);
    position: relative;
    overflow: hidden;
}

.mobile-notch {
    width: 120px;
    height: 6px;
    background: rgba(255, 255, 255, 0.2);
    border-radius: 10px;
    margin: 0 auto 24px;
}

.mobile-logo-ring {
    width: 76px;
    height: 76px;
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.25) 0%, rgba(217, 70, 239, 0.25) 100%);
    border: 2px solid rgba(99, 102, 241, 0.5);
    border-radius: 24px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2.5rem;
    margin: 0 auto 16px;
    box-shadow: 0 8px 24px -6px rgba(99, 102, 241, 0.5);
}

.mobile-title {
    font-family: 'Outfit', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    text-align: center;
    background: linear-gradient(135deg, #ffffff 0%, #c7d2fe 50%, #e879f9 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 6px;
}

.mobile-subtitle {
    color: #94a3b8;
    font-size: 0.92rem;
    text-align: center;
    margin-bottom: 24px;
    line-height: 1.5;
}

.auth-badge-pill {
    display: inline-block;
    background: rgba(99, 102, 241, 0.12);
    border: 1px solid rgba(99, 102, 241, 0.3);
    color: #a5b4fc;
    font-size: 0.76rem;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 12px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin: 0 auto 16px;
}

/* ── Hero Banner ─────────────────────────────────────────────── */
.hero-card {
    background: linear-gradient(135deg, rgba(30, 41, 59, 0.85) 0%, rgba(15, 23, 42, 0.95) 100%);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 22px;
    padding: 26px 30px;
    margin-bottom: 24px;
    box-shadow: 0 12px 36px -12px rgba(0, 0, 0, 0.6), inset 0 1px 0 rgba(255, 255, 255, 0.1);
    backdrop-filter: blur(16px);
}
.hero-title {
    font-family: 'Outfit', sans-serif;
    font-size: 2.1rem;
    font-weight: 800;
    background: linear-gradient(135deg, #ffffff 0%, #c7d2fe 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 4px;
}
.hero-subtitle {
    color: #94a3b8;
    font-size: 1rem;
}

/* ── Stat Pills ──────────────────────────────────────────────── */
.stat-pill {
    background: rgba(30, 41, 59, 0.65);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 14px 18px;
    text-align: center;
    backdrop-filter: blur(8px);
    transition: transform 0.2s ease, border-color 0.2s ease;
}
.stat-pill:hover { transform: translateY(-2px); border-color: rgba(99,102,241,0.4); }
.stat-val { font-family:'Outfit',sans-serif; font-size:1.55rem; font-weight:700; color:#fff; }
.stat-label { font-size:0.75rem; text-transform:uppercase; letter-spacing:0.06em; color:#94a3b8; margin-top:2px; }

/* ── Subject Cards ───────────────────────────────────────────── */
.subject-card {
    background: rgba(18, 24, 38, 0.75);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 18px;
    padding: 22px 26px;
    margin-bottom: 18px;
    backdrop-filter: blur(12px);
    transition: all 0.25s ease;
    position: relative;
    overflow: hidden;
}
.subject-card::before {
    content:''; position:absolute; top:0; left:0; width:4px; height:100%;
    background: var(--primary-gradient);
}
.subject-card:hover { 
    transform:translateY(-2px); 
    border-color:rgba(99,102,241,0.4); 
    box-shadow:0 12px 28px -10px rgba(99,102,241,0.25); 
}
.card-header-row { display:flex; justify-content:space-between; align-items:center; margin-bottom:12px; flex-wrap:wrap; gap:8px; }
.subject-title { font-family:'Outfit',sans-serif; font-size:1.3rem; font-weight:700; color:#fff; }
.score-badge {
    background:rgba(99,102,241,0.18); border:1px solid rgba(99,102,241,0.45);
    color:#a5b4fc; font-weight:700; font-size:0.85rem; padding:4px 12px;
    border-radius:20px; display:inline-flex; align-items:center; gap:4px;
}
.level-tag { display:inline-block; font-size:0.75rem; font-weight:700; padding:3px 10px; border-radius:6px; text-transform:uppercase; letter-spacing:0.04em; margin-right:6px; }
.level-beginner    { background:rgba(16,185,129,0.15); color:#34d399; border:1px solid rgba(16,185,129,0.3); }
.level-intermediate{ background:rgba(6,182,212,0.15);  color:#22d3ee; border:1px solid rgba(6,182,212,0.3); }
.level-advanced    { background:rgba(139,92,246,0.15); color:#c084fc; border:1px solid rgba(139,92,246,0.3); }
.reason-chip {
    display:inline-block; background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.08);
    color:#cbd5e1; font-size:0.8rem; padding:4px 10px; border-radius:8px; margin-top:6px; margin-right:6px;
}
.topic-preview-chip {
    display:inline-block; background:rgba(99,102,241,0.08); border:1px solid rgba(99,102,241,0.2);
    color:#c7d2fe; font-size:0.78rem; padding:3px 8px; border-radius:6px; margin-top:4px; margin-right:4px;
}

/* ── Badge Cards ─────────────────────────────────────────────── */
.badge-card { background:rgba(18,24,38,0.6); border:1px solid rgba(255,255,255,0.06); border-radius:16px; padding:18px; text-align:center; margin-bottom:14px; transition:all 0.2s ease; }
.badge-card.unlocked { border-color:rgba(245,158,11,0.4); background:radial-gradient(circle at 50% 0%,rgba(245,158,11,0.12) 0%,rgba(18,24,38,0.85) 80%); box-shadow:0 6px 20px -5px rgba(245,158,11,0.3); }
.badge-card.locked   { opacity:0.45; filter:grayscale(1); }
.badge-icon { font-size:2.4rem; margin-bottom:6px; }
.badge-name { font-weight:700; font-size:0.95rem; color:#f1f5f9; }
.badge-desc { font-size:0.78rem; color:#94a3b8; margin-top:4px; }

/* ── Remediation Box ─────────────────────────────────────────── */
.remediation-box {
    background:linear-gradient(135deg,rgba(239,68,68,0.12) 0%,rgba(245,158,11,0.12) 100%);
    border:1px solid rgba(239,68,68,0.35); border-radius:16px; padding:22px; margin:18px 0;
}
.remediation-title { font-size:1.2rem; font-weight:700; color:#fca5a5; margin-bottom:8px; }

/* ── Quiz Question Box ───────────────────────────────────────── */
.quiz-qbox { 
    background:rgba(30,41,59,0.55); 
    border:1px solid rgba(255,255,255,0.09); 
    border-radius:14px; 
    padding:18px 22px; 
    margin-bottom:14px; 
    font-size:1.02rem;
}

/* ── Code Box ────────────────────────────────────────────────── */
.snippet-box {
    background: #0f172a;
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 12px;
    padding: 16px;
    margin-top: 10px;
}

/* ── Buttons ─────────────────────────────────────────────────── */
.stButton>button { 
    border-radius:10px; 
    font-weight:600; 
    transition:all 0.2s ease; 
    border:1px solid rgba(255,255,255,0.12); 
}
.stButton>button:hover { 
    border-color:#6366f1; 
    box-shadow:0 4px 14px -3px rgba(99,102,241,0.5); 
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────
# SESSION STATE INITIALIZATION
# ─────────────────────────────────────────────────────────────────
def init_session() -> None:
    """Initialize session state keys with robust defaults."""
    all_names = progress.get_all_student_names()
    
    if "is_logged_in" not in st.session_state:
        st.session_state.is_logged_in = False

    if "active_student_name" not in st.session_state:
        st.session_state.active_student_name = ""

    for key, default in [
        ("quiz_subject", "Python"),
        ("quiz_level", "Beginner"),
        ("quiz_started", False),
        ("quiz_version", 1),
        ("quiz_questions", []),
        ("quiz_last_result", None),
        ("resource_subject", "Python"),
        ("resource_level", "Beginner"),
        ("show_create_modal", False),
        ("auth_mode", "register"),
    ]:
        if key not in st.session_state:
            st.session_state[key] = default


init_session()


# ─────────────────────────────────────────────────────────────────
# SCREEN 1 — MOBILE APP REGISTRATION & AUTH GATEWAY
# (First and only screen visible before login/registration)
# ─────────────────────────────────────────────────────────────────
def render_mobile_registration_screen() -> None:
    """Render mobile app-style registration screen."""
    # Ensure sidebar is completely hidden on the auth gateway
    st.markdown(
        "<style>[data-testid='stSidebar']{display:none!important}</style>",
        unsafe_allow_html=True,
    )

    all_students = progress.get_all_student_names()
    has_existing = len(all_students) > 0

    _, center_col, _ = st.columns([1, 1.8, 1])

    with center_col:
        st.markdown(
            """
            <div class="mobile-frame">
                <div class="mobile-notch"></div>
                <div style="text-align:center;">
                    <div class="auth-badge-pill">EduPath Mobile Edition</div>
                </div>
                <div class="mobile-logo-ring">🎓</div>
                <div class="mobile-title">EduPath AI</div>
                <div class="mobile-subtitle">
                    Adaptive Career Learning Roadmap &amp; Knowledge Engine
                </div>
            """,
            unsafe_allow_html=True,
        )

        if has_existing:
            auth_tabs = st.tabs(["✨ Create New Profile", "🔑 Existing Student Sign In"])
        else:
            auth_tabs = [st.container()]

        # ── TAB A: REGISTER NEW PROFILE ──
        with auth_tabs[0]:
            st.markdown("#### 👤 Student Registration")
            st.caption("Tell us your goal to build your personalized roadmap.")

            with st.form("mobile_register_form", clear_on_submit=False):
                reg_name = st.text_input(
                    "Your Full Name *",
                    placeholder="e.g. Kratika Rawat",
                    help="Your profile name.",
                )

                career_options = [
                    "AI Engineer",
                    "Software Developer",
                    "Data Scientist",
                    "Web Developer",
                    "Cybersecurity Engineer",
                    "Cloud Engineer",
                    "Backend Developer",
                ]
                reg_goal = st.selectbox(
                    "🎯 Target Career Goal *",
                    career_options,
                    index=0,
                    help="We personalize all 12 subjects according to this goal.",
                )

                all_subjects = dataset.get_subjects()
                reg_interests = st.multiselect(
                    "💡 Personal Interests (Optional)",
                    all_subjects,
                    default=["Python"] if "Python" in all_subjects else [],
                    help="Select subjects you enjoy to boost their recommendation ranking.",
                )

                st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
                submit_reg = st.form_submit_button(
                    "🚀 Complete Registration & Open Dashboard →",
                    use_container_width=True,
                    type="primary",
                )

            if submit_reg:
                if not reg_name.strip():
                    st.error("⚠️ Please enter your name to register.")
                else:
                    progress.create_student(reg_name.strip(), reg_goal, reg_interests)
                    st.session_state.active_student_name = reg_name.strip()
                    st.session_state.is_logged_in = True
                    st.session_state.quiz_last_result = None
                    st.balloons()
                    st.rerun()

        # ── TAB B: EXISTING LOGIN ──
        if has_existing and len(auth_tabs) > 1:
            with auth_tabs[1]:
                st.markdown("#### 🔑 Select Registered Profile")
                st.caption("Welcome back! Select your profile to enter.")

                with st.form("mobile_login_form"):
                    selected_existing = st.selectbox("Registered Students", all_students)
                    submit_login = st.form_submit_button(
                        "🚪 Enter Dashboard →",
                        use_container_width=True,
                        type="primary",
                    )

                if submit_login and selected_existing:
                    progress.set_active_student(selected_existing)
                    st.session_state.active_student_name = selected_existing
                    st.session_state.is_logged_in = True
                    st.session_state.quiz_last_result = None
                    st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────
# SCREEN 2 — ADAPTIVE LEARNING DASHBOARD
# (Accessible only after registration / sign-in)
# ─────────────────────────────────────────────────────────────────
def _fallback_get_videos(subject, level):
  return []
def render_dashboard() -> None:
    """Render the full personalized dashboard for the registered student."""
    # Ensure active student is loaded safely
    current_student = progress.get_student_progress(st.session_state.active_student_name)
    if not current_student.get("name"):
        # If student data is missing, revert to registration screen
        st.session_state.is_logged_in = False
        st.session_state.active_student_name = ""
        st.rerun()
        return

    # ── SIDEBAR ───────────────────────────────────────────────────
    with st.sidebar:
        st.markdown("### 🎓 EduPath AI")
        st.caption("Adaptive Learning Recommendation Platform")
        st.markdown("---")

        all_students = progress.get_all_student_names() or [current_student["name"]]
        curr_idx = (
            all_students.index(current_student["name"])
            if current_student["name"] in all_students
            else 0
        )
        selected_name = st.selectbox("👤 Active Profile", all_students, index=curr_idx)

        if selected_name != current_student["name"]:
            progress.set_active_student(selected_name)
            st.session_state.active_student_name = selected_name
            st.session_state.quiz_last_result = None
            st.session_state.quiz_started = False
            st.rerun()

        st.markdown("---")
        st.markdown("#### 🎯 Career Path")
        st.info(f"**Goal:** {current_student.get('career_goal', 'Not set')}")
        user_interests = current_student.get("interests", [])
        if user_interests:
            st.caption(f"**Interests:** {', '.join(user_interests)}")

        st.markdown("---")
        st.markdown("#### ⚡ Quick Actions")

        if st.button("🚪 Sign Out / Switch User", use_container_width=True):
            st.session_state.is_logged_in = False
            st.session_state.active_student_name = ""
            st.session_state.quiz_last_result = None
            st.rerun()

        if st.button("🔥 Sync Daily Streak", use_container_width=True):
            new_streak, today_str = gamification.update_streak(
                current_student.get("last_learning_date"),
                current_student.get("streak", 0),
            )
            data = progress.load_progress()
            data["students"][current_student["name"]]["streak"] = new_streak
            data["students"][current_student["name"]]["last_learning_date"] = today_str
            progress.save_progress(data)
            st.toast(f"🔥 Streak updated: {new_streak} days!", icon="🔥")
            st.rerun()

        st.markdown("---")
        st.caption("2nd-Year Engineering Project • Python + Streamlit + JSON")

    # ── HERO BANNER ───────────────────────────────────────────────
    name_esc   = html.escape(str(current_student.get("name", "Student")))
    career_esc = html.escape(str(current_student.get("career_goal", "AI Engineer")))
    streak_val = current_student.get("streak", 1)
    points_val = current_student.get("points", 0)
    badges_cnt = len(current_student.get("badges", []))
    subjects_in_prog = sum(
        1 for s in current_student.get("progress", {}).values() if s.get("basic_score", 0) > 0
    )

    st.markdown(
        f"""
        <div class="hero-card">
            <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:16px;">
                <div>
                    <div class="hero-title">👋 Welcome back, {name_esc}!</div>
                    <div class="hero-subtitle">
                        Target Career Path: <strong style="color:#c7d2fe;">{career_esc}</strong>
                        &nbsp;•&nbsp; Adaptive Learning Dashboard
                    </div>
                </div>
                <div style="display:flex;gap:12px;flex-wrap:wrap;">
                    <div class="stat-pill" style="min-width:105px;">
                        <div class="stat-val" style="color:#f59e0b;">🔥 {streak_val}</div>
                        <div class="stat-label">Day Streak</div>
                    </div>
                    <div class="stat-pill" style="min-width:105px;">
                        <div class="stat-val" style="color:#6366f1;">⭐ {points_val}</div>
                        <div class="stat-label">XP Points</div>
                    </div>
                    <div class="stat-pill" style="min-width:105px;">
                        <div class="stat-val" style="color:#10b981;">🏆 {badges_cnt}</div>
                        <div class="stat-label">Badges Earned</div>
                    </div>
                    <div class="stat-pill" style="min-width:105px;">
                        <div class="stat-val" style="color:#06b6d4;">📚 {subjects_in_prog}/12</div>
                        <div class="stat-label">Subjects Active</div>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── MAIN TABS ─────────────────────────────────────────────────
    tab_road, tab_quiz, tab_res, tab_prog, tab_badge, tab_profile = st.tabs([
        "🧭 Personalized Roadmap",
        "📝 5-Question Quiz Engine",
        "📚 Learning Hub & Resources",
        "📊 Progress Analytics",
        "🏆 Badges & Achievements",
        "⚙️ Profile Settings",
    ])

    # ══════════════════════════════════════════════════════════════
    # TAB 1 — PERSONALIZED ROADMAP
    # ══════════════════════════════════════════════════════════════
    with tab_road:
        st.subheader("🎯 Tailored Recommendations for Your Path")
        st.markdown(
            "Our explainable recommendation engine ranks learning subjects in real time based on your "
            "**Career Goal**, **Personal Interests**, **Quiz Performance**, and **Subject Prerequisites**."
        )

        recs = recommendation.recommend_subjects(current_student)

        col_f1, col_f2 = st.columns([3, 1.2])
        with col_f1:
            search_q = st.text_input(
                "🔍 Search subjects...",
                placeholder="Type to search (e.g. Python, AI, Cloud, DBMS)...",
                key="roadmap_search_input",
            ).strip().lower()
        with col_f2:
            view_lvl = st.selectbox(
                "Curriculum Level View",
                ["All Recommendations", "Beginner Syllabus", "Intermediate Syllabus", "Advanced Syllabus"],
                index=0,
                key="roadmap_level_view_sel",
            )

        # Map filter to target curriculum tier
        tier_mapping = {
            "All Recommendations": None,
            "Beginner Syllabus": "Beginner",
            "Intermediate Syllabus": "Intermediate",
            "Advanced Syllabus": "Advanced",
        }
        target_tier = tier_mapping[view_lvl]

        filtered = [
            r for r in recs
            if not search_q or search_q in r["subject"].lower()
        ]

        if not filtered:
            st.info("No subjects match your search keyword.")
        else:
            for idx, rec in enumerate(filtered):
                sub_name = rec["subject"]
                score    = rec["total_score"]
                cur_lvl  = rec["current_level"]
                reasons  = rec["reasons"]
                lvl_cls  = f"level-{cur_lvl.lower()}"

                # Check level unlock status for this subject
                s_prog = current_student.get("progress", {}).get(sub_name, {})
                b_score = s_prog.get("basic_score", 0)
                i_score = s_prog.get("intermediate_score", 0)

                active_tier_for_card = target_tier if target_tier else cur_lvl
                try:
                  concepts_preview = resources.get_concepts(sub_name, active_tier_for_card)
                except NameError:
                    concepts_preview = []

                # Determine status tag for this tier
                if active_tier_for_card == "Beginner":
                    status_badge = "🔓 Unlocked"
                    status_color = "#34d399"
                elif active_tier_for_card == "Intermediate":
                    if b_score >= 80:
                        status_badge = "🔓 Unlocked (Passed Basic)"
                        status_color = "#34d399"
                    else:
                        status_badge = "🔒 Locked (Requires ≥80% on Basic Quiz)"
                        status_color = "#f59e0b"
                else:  # Advanced
                    if i_score >= 85:
                        status_badge = "🔓 Unlocked (Passed Intermediate)"
                        status_color = "#34d399"
                    else:
                        status_badge = "🔒 Locked (Requires ≥85% on Intermediate Quiz)"
                        status_color = "#f59e0b"

                reason_html = "".join(
                    [f'<span class="reason-chip">✓ {html.escape(r)}</span>' for r in reasons]
                )
                topic_chips_html = "".join(
                    [f'<span class="topic-preview-chip">📌 {html.escape(c)}</span>' for c in concepts_preview[:4]]
                )

                st.markdown(
                    f"""
                    <div class="subject-card">
                        <div class="card-header-row">
                            <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
                                <span class="subject-title">#{idx+1} {sub_name}</span>
                                <span class="level-tag {lvl_cls}">Active: {cur_lvl}</span>
                                <span style="font-size:0.8rem; font-weight:700; color:{status_color};">
                                    • {active_tier_for_card} Tier: {status_badge}
                                </span>
                            </div>
                            <div class="score-badge">★ {score} Match Score</div>
                        </div>
                        <div style="margin-top:6px;">{reason_html}</div>
                        <div style="margin-top:10px; font-size:0.83rem; color:#94a3b8;">
                            <strong>{active_tier_for_card} Key Topics:</strong> {topic_chips_html}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    # ══════════════════════════════════════════════════════════════
    # TAB 2 — 5-QUESTION QUIZ ENGINE
    # ══════════════════════════════════════════════════════════════
    with tab_quiz:
        st.subheader("📝 5-Question Adaptive Knowledge Assessment")
        st.caption(
            "Basic Level: Pass with ≥ 80% (4/5) to unlock Intermediate. "
            "Intermediate Level: Pass with ≥ 85% (5/5 = 100%) to unlock Advanced."
        )

        col_q1, col_q2, col_q3, col_q4 = st.columns([2.5, 1.5, 1.2, 1.2])
        with col_q1:
            subjects_list = dataset.get_subjects()
            curr_si = (
                subjects_list.index(st.session_state.quiz_subject)
                if st.session_state.quiz_subject in subjects_list else 0
            )
            sel_subj = st.selectbox("Choose Subject", subjects_list, index=curr_si, key="quiz_subj_select_widget")

        with col_q2:
            lvl_choices = ["Beginner", "Intermediate", "Advanced"]
            curr_li = (
                lvl_choices.index(st.session_state.quiz_level)
                if st.session_state.quiz_level in lvl_choices else 0
            )
            sel_lvl = st.selectbox("Choose Level", lvl_choices, index=curr_li, key="quiz_lvl_select_widget")

        # Sync session state if user changed selectboxes
        if sel_subj != st.session_state.quiz_subject or sel_lvl != st.session_state.quiz_level:
            st.session_state.quiz_subject = sel_subj
            st.session_state.quiz_level = sel_lvl
            st.session_state.quiz_questions = quiz.get_questions(sel_subj, sel_lvl)
            st.session_state.quiz_last_result = None
            st.session_state.quiz_started = True

        with col_q3:
            st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
            if st.button("🚀 Start Quiz", use_container_width=True, type="primary"):
                st.session_state.quiz_subject = sel_subj
                st.session_state.quiz_level = sel_lvl
                st.session_state.quiz_questions = quiz.get_questions(sel_subj, sel_lvl)
                st.session_state.quiz_last_result = None
                st.session_state.quiz_started = True
                st.session_state.quiz_version += 1
                st.rerun()

        with col_q4:
            st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
            if st.button("🔄 Reload Quiz", use_container_width=True):
                st.session_state.quiz_subject = sel_subj
                st.session_state.quiz_level = sel_lvl
                st.session_state.quiz_questions = quiz.get_questions(sel_subj, sel_lvl)
                st.session_state.quiz_last_result = None
                st.session_state.quiz_started = True
                st.session_state.quiz_version += 1
                st.toast(f"Quiz reloaded for {sel_subj} ({sel_lvl})!", icon="🔄")
                st.rerun()

        # Check lock status
        subj_prog = current_student.get("progress", {}).get(sel_subj, {})
        is_locked   = False
        lock_reason = ""
        if sel_lvl == "Intermediate" and subj_prog.get("basic_score", 0) < 80:
            is_locked   = True
            lock_reason = f"🔒 Intermediate level is locked! You need to score ≥ 80% (at least 4/5) on the Beginner quiz for {sel_subj} first."
        elif sel_lvl == "Advanced" and subj_prog.get("intermediate_score", 0) < 85:
            is_locked   = True
            lock_reason = f"🔒 Advanced level is locked! You need to score ≥ 85% (5/5 = 100%) on the Intermediate quiz for {sel_subj} first."

        if is_locked:
            st.warning(lock_reason)
            col_lk1, col_lk2 = st.columns([2, 1])
            with col_lk1:
                st.info("👉 Switch to the prerequisite quiz below or review the Learning Hub resources.")
            with col_lk2:
                if sel_lvl == "Intermediate":
                    if st.button(f"📝 Take Beginner Quiz for {sel_subj}", use_container_width=True):
                        st.session_state.quiz_level = "Beginner"
                        st.session_state.quiz_questions = quiz.get_questions(sel_subj, "Beginner")
                        st.session_state.quiz_last_result = None
                        st.session_state.quiz_started = True
                        st.rerun()
                elif sel_lvl == "Advanced":
                    if st.button(f"📝 Take Intermediate Quiz for {sel_subj}", use_container_width=True):
                        st.session_state.quiz_level = "Intermediate"
                        st.session_state.quiz_questions = quiz.get_questions(sel_subj, "Intermediate")
                        st.session_state.quiz_last_result = None
                        st.session_state.quiz_started = True
                        st.rerun()
        else:
            # Questions loader
            if not st.session_state.quiz_questions:
                st.session_state.quiz_questions = quiz.get_questions(sel_subj, sel_lvl)

            questions = st.session_state.quiz_questions

            if not questions:
                st.error(f"⚠️ No questions found for {sel_subj} ({sel_lvl}).")
            else:
                st.markdown(
                    f"#### 🎯 Current Assessment: **{sel_subj}** — Level: `{sel_lvl}` ({len(questions)} Questions)"
                )

                q_version = st.session_state.get("quiz_version", 1)
                form_key = f"quiz_form_{sel_subj}_{sel_lvl}_{q_version}"

                with st.form(key=form_key):
                    user_answers: dict = {}
                    for idx, q in enumerate(questions):
                        st.markdown(
                            f"""
                            <div class="quiz-qbox">
                                <strong style="color:#a5b4fc;">Question {idx+1}:</strong>
                                {html.escape(q.get('question', ''))}
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
                        opts = q.get("options", [])
                        choice = st.radio(
                            f"Answer for Q{idx+1}",
                            opts,
                            key=f"q_{sel_subj}_{sel_lvl}_{idx}_{q_version}",
                            index=None,
                            label_visibility="collapsed",
                        )
                        user_answers[idx] = choice

                    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
                    submit_btn = st.form_submit_button(
                        "✅ Submit Quiz & Evaluate", use_container_width=True, type="primary"
                    )

                if submit_btn:
                    safe_answers = {k: (v or "") for k, v in user_answers.items()}
                    eval_res     = quiz.evaluate_quiz(questions, safe_answers, sel_lvl)
                    result_disp  = quiz.get_quiz_result(sel_subj, sel_lvl, eval_res)
                    st.session_state.quiz_last_result = (eval_res, result_disp)

                    progress.record_quiz_result(
                        student_name       = current_student["name"],
                        subject            = sel_subj,
                        level              = sel_lvl,
                        score              = eval_res["score_percentage"],
                        passed             = eval_res["passed"],
                        unlocked_next_level= eval_res["unlocked_next_level"],
                        weak_topics        = eval_res["weak_topics"],
                    )
                    if eval_res["passed"]:
                        st.balloons()
                    st.rerun()

        # ── Display Results Breakdown ──
        if st.session_state.quiz_last_result:
            eval_res, res_display = st.session_state.quiz_last_result
            score   = eval_res["score_percentage"]
            passed  = eval_res["passed"]

            st.markdown("---")
            st.markdown("### 📊 Quiz Evaluation & Feedback")

            if passed:
                st.success(res_display["status_message"])
                st.info("⭐ XP Points Awarded: Quiz Completion (+50 XP) + Milestone Pass Bonus!")
            else:
                weak_items = "".join(
                    [f'<li style="color:#fca5a5;"><strong>{html.escape(t)}</strong></li>'
                     for t in eval_res.get("weak_topics", [])]
                )
                st.markdown(
                    f"""
                    <div class="remediation-box">
                        <div class="remediation-title">🌱 Keep Learning! Your Score: {score}%</div>
                        <p style="color:#cbd5e1;margin-bottom:8px;">
                            The next level is still locked. Review these weak areas before retrying:
                        </p>
                        <ul>{weak_items}</ul>
                        <p style="color:#94a3b8;font-size:0.9rem;margin-top:10px;">
                            👉 Check out the <strong>Learning Hub &amp; Resources</strong> tab for curated tutorials and notes!
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            with st.expander("🔍 Question-by-Question Detailed Breakdown", expanded=True):
                for q_res in eval_res["question_results"]:
                    icon = "✅" if q_res["is_correct"] else "❌"
                    st.markdown(f"**{icon} Q{q_res['index']}: {q_res['question']}**")
                    st.markdown(f"- **Your Answer:** `{q_res['selected_answer'] or 'Not Answered'}`")
                    st.markdown(f"- **Correct Answer:** `{q_res['correct_answer']}`")
                    if q_res.get("explanation"):
                        st.markdown(f"- **Explanation:** {q_res['explanation']}")
                    st.markdown("---")

    # ══════════════════════════════════════════════════════════════
    # TAB 3 — LEARNING HUB & EXPANDED RESOURCES
    # ══════════════════════════════════════════════════════════════
    with tab_res:
        st.subheader("📚 Adaptive Educational Resources & Masterclasses")
        st.caption("Curated video masterclasses, technical reference notes, practical code snippets, and capstone projects.")

        all_subjs = dataset.get_subjects()
        col_r1, col_r2 = st.columns([2.5, 1.5])
        with col_r1:
            res_idx = (
                all_subjs.index(st.session_state.resource_subject)
                if st.session_state.resource_subject in all_subjs else 0
            )
            res_subj = st.selectbox("Select Subject", all_subjs, index=res_idx, key="res_subj_select_widget")
        with col_r2:
            lvl_opts = ["Beginner", "Intermediate", "Advanced"]
            res_lvl_idx = (
                lvl_opts.index(st.session_state.resource_level)
                if st.session_state.resource_level in lvl_opts else 0
            )
            res_lvl = st.selectbox("Select Level", lvl_opts, index=res_lvl_idx, key="res_lvl_select_widget")

        st.session_state.resource_subject = res_subj
        st.session_state.resource_level   = res_lvl
         if "resources" in globals():
          try:
              concepts = resources.get_concepts(res_subj, res_lvl)
          except NameError:
              concepts = []
          videos = resources.get_videos(res_subj, res_lvl) if hasattr(resources, "get_videos") else []
          notes = resources.get_notes(res_subj, res_lvl) if hasattr(resources, "get_notes") else []
          project_desc = resources.get_project(res_subj, res_lvl) if hasattr(resources, "get_project") else ""
         else:
            concepts = []
            videos = []
            notes = []
            project_desc = ""

        sub_t1, sub_t2, sub_t3, sub_t4, sub_t5 = st.tabs([
            "🔑 Key Concepts",
            "📺 Video Masterclasses",
            "📘 Notes & Official Docs",
            "💡 Code Walkthroughs",
            "💻 Hands-On Project",
        ])

        with sub_t1:
            st.markdown(f"#### 🔑 Core Syllabus & Conceptual Milestones — {res_subj} ({res_lvl})")
            if concepts:
                ncols = min(len(concepts), 3)
                c_cols = st.columns(ncols)
                for i, c in enumerate(concepts):
                    with c_cols[i % ncols]:
                        st.markdown(
                            f"""<div class="stat-pill" style="text-align:left;margin-bottom:12px;">
                                <span style="color:#6366f1;font-size:1.1rem;">•</span>
                                <strong>{html.escape(c)}</strong>
                            </div>""",
                            unsafe_allow_html=True,
                        )
            else:
                st.info("No concept list available for this level.")

        with sub_t2:
            st.markdown(f"#### 📺 Video Lectures & Deep Dives — {res_subj} ({res_lvl})")
            if not videos:
                st.info("No video resources available for this selection.")
            for v in videos:
                title  = v.get("title", "Video Tutorial")
                url    = v.get("url", "")
                dur    = v.get("duration", "Self-paced")
                st.markdown(f"##### 🎥 {title}")
                st.caption(f"Estimated Duration: {dur} • Platform: YouTube")
                if url:
                    try:
                        st.video(url)
                    except Exception:
                        st.markdown(f"🔗 [Watch on YouTube]({url})")
                else:
                    st.warning("Video URL unavailable.")

                res_id = f"{res_subj}_{res_lvl}_{title}"
                completed = res_id in current_student.get("completed_resources", [])
                if not completed:
                    if st.button(f"Mark Video Completed (+20 XP)", key=f"vid_{res_id}"):
                        progress.record_resource_completed(
                            current_student["name"], res_subj, res_lvl, title
                        )
                        st.toast("Marked completed! +20 XP earned!", icon="⭐")
                        st.rerun()
                else:
                    st.success("✓ Completed (+20 XP earned)")
                st.markdown("---")

        with sub_t3:
            st.markdown(f"#### 📘 Technical Notes, Cheatsheets & Docs — {res_subj} ({res_lvl})")
            if not notes:
                st.info("No notes resources available for this selection.")
            for n in notes:
                title   = n.get("title", "Technical Notes")
                url     = n.get("url", "")
                summary = n.get("summary", "Key concepts, syntax, and architectural best practices.")
                st.markdown(f"##### 📄 {title}")
                st.write(summary)
                if url:
                    st.markdown(f"🔗 [Open Official Reference Documentation]({url})")
                else:
                    st.caption("Reference link unavailable.")

                res_id = f"{res_subj}_{res_lvl}_{title}"
                completed = res_id in current_student.get("completed_resources", [])
                if not completed:
                    if st.button(f"Mark Notes Read (+20 XP)", key=f"note_{res_id}"):
                        progress.record_resource_completed(
                            current_student["name"], res_subj, res_lvl, title
                        )
                        st.toast("Marked completed! +20 XP earned!", icon="⭐")
                        st.rerun()
                else:
                    st.success("✓ Completed (+20 XP earned)")
                st.markdown("---")

        with sub_t4:
            st.markdown(f"#### 💡 Code Snippets & Practical Implementations — {res_subj} ({res_lvl})")
            st.caption("Review essential syntax, patterns, and algorithmic snippets.")
            
            # Contextual code snippets based on subject
            if res_subj == "Python":
                st.code(
                    "# Python Core Example\ndef process_data(items: list[int]) -> dict:\n    return {\n        'total': sum(items),\n        'evens': [x for x in items if x % 2 == 0],\n        'average': sum(items) / len(items) if items else 0\n    }\n\nprint(process_data([10, 15, 20, 25, 30]))",
                    language="python",
                )
            elif res_subj == "Data Structures & Algorithms":
                st.code(
                    "# Two-Pointer Optimal Search\ndef two_sum_sorted(arr: list[int], target: int) -> tuple[int, int]:\n    left, right = 0, len(arr) - 1\n    while left < right:\n        curr = arr[left] + arr[right]\n        if curr == target:\n            return left, right\n        elif curr < target:\n            left += 1\n        else:\n            right -= 1\n    return -1, -1",
                    language="python",
                )
            elif res_subj == "DBMS":
                st.code(
                    "-- SQL Indexing and Transaction Example\nBEGIN TRANSACTION;\nCREATE INDEX idx_student_goal ON students(career_goal);\nSELECT s.name, s.career_goal, COUNT(q.id) AS total_quizzes\nFROM students s\nLEFT JOIN quiz_attempts q ON s.id = q.student_id\nGROUP BY s.name, s.career_goal\nHAVING COUNT(q.id) >= 5;\nCOMMIT;",
                    language="sql",
                )
            elif res_subj == "Web Development":
                st.code(
                    "// Modern Fetch API with Async/Await\nasync function fetchRoadmap(studentId) {\n  try {\n    const response = await fetch(`/api/students/${studentId}/roadmap`);\n    if (!response.ok) throw new Error('Network error');\n    const data = await response.json();\n    console.log('Personalized Roadmap:', data);\n  } catch (error) {\n    console.error('Failed to load roadmap:', error);\n  }\n}",
                    language="javascript",
                )
            else:
                st.code(
                    f"// Practical Code Template for {res_subj} ({res_lvl})\n// Master core concepts, modular architecture, and unit testing.\nfunction runPipeline() {{\n    console.log('Executing {res_subj} pipeline...');\n}}\nrunPipeline();",
                    language="javascript",
                )

        with sub_t5:
            st.markdown(f"#### 💻 Practical Capstone Project — {res_subj} ({res_lvl})")
            st.markdown(
                f"""
                <div class="subject-card">
                    <div class="subject-title">🛠️ {res_subj} ({res_lvl}) Project Challenge</div>
                    <p style="color:#cbd5e1;font-size:1.05rem;margin-top:10px;">{html.escape(project_desc)}</p>
                    <div style="margin-top:14px;">
                        <span class="reason-chip">Reward: +300 XP</span>
                        <span class="reason-chip">Milestone: Project Builder Badge</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            proj_key = f"{res_subj}_{res_lvl}_project"
            is_proj_done = proj_key in current_student.get("completed_projects", [])
            if not is_proj_done:
                if st.button(
                    "🚀 Mark Project Completed (+300 XP)",
                    key=f"proj_{res_subj}_{res_lvl}",
                    type="primary",
                ):
                    progress.record_project_completed(current_student["name"], res_subj, res_lvl)
                    st.balloons()
                    st.toast("🎉 Project Completed! +300 XP awarded!", icon="🏆")
                    st.rerun()
            else:
                st.success("🎉 Project completed! (+300 XP earned)")

    # ══════════════════════════════════════════════════════════════
    # TAB 4 — PROGRESS ANALYTICS
    # ══════════════════════════════════════════════════════════════
    with tab_prog:
        st.subheader("📊 Learning Progress & Subject Mastery Matrix")
        st.caption("Real-time progress derived from verified quiz completions, resources read, and projects.")

        all_subjs  = dataset.get_subjects()
        prog_dict  = current_student.get("progress", {})

        col_m1, col_m2 = st.columns(2)
        for i, s in enumerate(all_subjs):
            col = col_m1 if i % 2 == 0 else col_m2
            with col:
                s_data = prog_dict.get(s, {})
                lvl    = s_data.get("level", "Beginner")
                b_sc   = s_data.get("basic_score", 0)
                i_sc   = s_data.get("intermediate_score", 0)
                a_sc   = s_data.get("advanced_score", 0)

                if lvl == "Advanced" and a_sc >= 80:
                    pct = 1.0
                elif lvl == "Advanced":
                    pct = 0.8
                elif lvl == "Intermediate" and i_sc >= 85:
                    pct = 0.75
                elif lvl == "Intermediate":
                    pct = 0.5
                elif b_sc >= 80:
                    pct = 0.35
                elif b_sc > 0:
                    pct = 0.15
                else:
                    pct = 0.0

                st.markdown(f"**{s}** — `{lvl}`")
                st.progress(pct)
                st.caption(f"Basic: {b_sc}%  |  Intermediate: {i_sc}%  |  Advanced: {a_sc}%")
                st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("#### 📜 Quiz Attempt History")
        history = current_student.get("attempt_history", [])
        if history:
            import pandas as pd
            df = pd.DataFrame(history)
            st.dataframe(
                df,
                column_config={
                    "subject":       "Subject",
                    "level":         "Level",
                    "score":         st.column_config.NumberColumn("Score %", format="%.0f%%"),
                    "passed":        "Passed",
                    "unlocked":      "Unlocked Next Level",
                    "points_earned": "XP Earned",
                    "date":          "Attempt Date",
                },
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.info("No quiz attempts recorded yet. Head to the Quiz Engine tab to start!")

    # ══════════════════════════════════════════════════════════════
    # TAB 5 — BADGES & ACHIEVEMENTS
    # ══════════════════════════════════════════════════════════════
    with tab_badge:
        st.subheader("🏆 Achievements & Milestone Badges")
        st.caption("Unlock milestone badges by passing quizzes, completing capstones, and maintaining daily streaks.")

        catalog    = gamification.BADGE_CATALOG
        earned_set = set(current_student.get("badges", []))

        b_cols = st.columns(3)
        for idx, (b_name, b_meta) in enumerate(catalog.items()):
            with b_cols[idx % 3]:
                unlocked   = b_name in earned_set
                card_class = "unlocked" if unlocked else "locked"
                status_tag = "⭐ UNLOCKED" if unlocked else "🔒 LOCKED"
                st.markdown(
                    f"""
                    <div class="badge-card {card_class}">
                        <div class="badge-icon">{b_meta['icon']}</div>
                        <div class="badge-name">{b_name}</div>
                        <div class="badge-desc">{b_meta['description']}</div>
                        <div style="margin-top:8px;font-size:0.75rem;font-weight:700;
                             color:{'#34d399' if unlocked else '#64748b'};">
                            {status_tag}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    # ══════════════════════════════════════════════════════════════
    # TAB 6 — PROFILE SETTINGS
    # ══════════════════════════════════════════════════════════════
    with tab_profile:
        st.subheader("⚙️ Student Profile Settings")
        st.caption("Update your career goal and personal interests to recalibrate your recommendations.")

        career_options = [
            "AI Engineer", "Software Developer", "Data Scientist", "Web Developer",
            "Cybersecurity Engineer", "Cloud Engineer", "Backend Developer",
        ]
        curr_goal = current_student.get("career_goal", "AI Engineer")
        goal_idx  = career_options.index(curr_goal) if curr_goal in career_options else 0

        with st.form("edit_profile_form"):
            new_name = st.text_input("Student Name", value=current_student.get("name", ""))
            new_goal = st.selectbox("Career Goal", career_options, index=goal_idx)
            curr_int = current_student.get("interests", [])
            new_ints = st.multiselect(
                "Personal Interests",
                dataset.get_subjects(),
                default=[i for i in curr_int if i in dataset.get_subjects()],
            )
            save_btn = st.form_submit_button("💾 Save Profile Changes", use_container_width=True)

        if save_btn:
            if not new_name.strip():
                st.error("Name cannot be empty!")
            else:
                progress.update_student_profile(
                    name=new_name.strip(),
                    career_goal=new_goal,
                    interests=new_ints,
                )
                st.session_state.active_student_name = new_name.strip()
                st.success("✅ Profile saved! Your roadmap has been recalibrated.")
                st.rerun()

        st.markdown("---")
        st.markdown("#### ⚠️ Danger Zone")
        col_d1, col_d2 = st.columns(2)

        with col_d1:
            if st.button("🗑️ Reset My Progress", use_container_width=True):
                progress.reset_student_progress(current_student["name"])
                st.session_state.quiz_last_result = None
                st.toast("Progress reset.", icon="⚠️")
                st.rerun()

        with col_d2:
            all_names  = progress.get_all_student_names()
            if st.button("❌ Delete This Profile", use_container_width=True):
                data = progress.load_progress()
                remaining = [n for n in data["students"] if n != current_student["name"]]
                data["students"].pop(current_student["name"], None)
                data["active_student"] = remaining[0] if remaining else None
                progress.save_progress(data)
                st.session_state.is_logged_in = False
                st.session_state.active_student_name = ""
                st.toast("Profile deleted.", icon="🗑️")
                st.rerun()


# ─────────────────────────────────────────────────────────────────
# APPLICATION ROUTER
# ─────────────────────────────────────────────────────────────────
all_existing_profiles = progress.get_all_student_names()

# If no active authenticated session or active student is empty, show Registration Gateway
if not st.session_state.get("is_logged_in") or not st.session_state.get("active_student_name"):
    render_mobile_registration_screen()
else:
    render_dashboard()
