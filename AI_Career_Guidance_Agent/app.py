"""Streamlit interface for the AI Career Guidance Agent."""

import streamlit as st

from agent import build_student_profile, recommend_careers

st.set_page_config(page_title="AI Career Guidance Agent", page_icon="🎓", layout="wide")

st.title("🎓 AI Career Guidance Agent")
st.write(
    "Answer the questions below to receive career suggestions, a skill-gap analysis, "
    "and a beginner-friendly learning roadmap."
)
st.info(
    "This is a knowledge-based, rule-driven recommendation system. It compares your "
    "answers with a predefined career knowledge base; it is not a trained machine-learning model."
)

skill_options = [
    "Python", "SQL", "Excel", "Statistics", "Data Visualization", "Power BI",
    "Machine Learning", "Deep Learning", "Pandas", "HTML", "CSS", "JavaScript",
    "React", "Git", "APIs", "Networking", "Linux", "Security Basics",
    "Communication", "Documentation",
]
interest_options = [
    "Data", "Problem Solving", "Business", "Visualization", "Research",
    "Mathematics", "Artificial Intelligence", "Technology", "Design",
    "Building Applications", "Communication", "Automation", "Security",
    "Investigation", "Networking",
]

with st.form("career_guidance_form"):
    st.subheader("1. Student details")
    name = st.text_input("Your name (optional)", key="profile_name")
    education = st.selectbox(
        "Current education",
        ["B.Tech / B.E.", "B.Sc.", "BCA", "M.Tech / M.E.", "M.Sc.", "Other"],
        key="profile_education",
    )
    experience = st.selectbox(
        "Your experience level",
        ["Beginner", "Some academic projects", "Internship experience", "Work experience"],
        key="profile_experience",
    )

    st.subheader("2. Skills and interests")
    skills = st.multiselect(
        "Select the skills you currently have",
        skill_options,
        key="profile_skills",
        help="Select only the skills you know or have practised.",
    )
    interests = st.multiselect(
        "Select the topics you are interested in",
        interest_options,
        key="profile_interests",
    )
    career_goal = st.text_input(
        "Career you are interested in (optional)",
        placeholder="Example: Data Scientist or AI/ML Engineer",
        key="profile_career_goal",
    )
    hours_per_week = st.slider(
        "How many hours can you study per week?",
        min_value=1,
        max_value=40,
        value=10,
        key="profile_study_hours",
    )
    submitted = st.form_submit_button("Get my career recommendations")

if submitted:
    profile = build_student_profile(
        name=name,
        education=education,
        skills=skills,
        interests=interests,
        experience=experience,
        hours_per_week=hours_per_week,
        career_goal=career_goal,
    )
    recommendations = recommend_careers(profile, top_n=3)
    st.session_state["career_profile"] = profile
    st.session_state["career_recommendations"] = recommendations

if "career_recommendations" in st.session_state:
    profile = st.session_state["career_profile"]
    recommendations = st.session_state["career_recommendations"]

    st.divider()
    st.header("Your career recommendations")
    if profile["name"]:
        st.write(f"Results for **{profile['name']}**")
    st.caption(
        f"Based on {len(profile['skills'])} selected skills, "
        f"{len(profile['interests'])} selected interests, and your stated goal."
    )

    for index, result in enumerate(recommendations, start=1):
        with st.expander(
            f"{index}. {result['career']} — Match score: {result['score']}%",
            expanded=(index == 1),
        ):
            st.write(result["description"])
            st.progress(int(result["score"]))

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Matched skills**")
                if result["matched_skills"]:
                    st.write(", ".join(result["matched_skills"]))
                else:
                    st.write("No matching skills selected yet.")
                st.markdown("**Matched interests**")
                if result["matched_interests"]:
                    st.write(", ".join(result["matched_interests"]))
                else:
                    st.write("No matching interests selected yet.")
            with col2:
                st.markdown("**Skills to learn**")
                if result["missing_skills"]:
                    st.write(", ".join(result["missing_skills"]))
                else:
                    st.write("You selected all listed skills for this career.")

            st.markdown("**Suggested beginner projects**")
            for project in result["projects"]:
                st.write(f"- {project}")

            st.markdown("**Suggested learning roadmap**")
            for step_number, step in enumerate(result["roadmap"], start=1):
                st.write(f"{step_number}. {step}")

    st.success(
        "Use these results as a starting point. Explore the suggested projects and "
        "check current job requirements before choosing a career."
    )
    if st.button("Start again", key="reset_recommendations"):
        del st.session_state["career_profile"]
        del st.session_state["career_recommendations"]
        st.rerun()

st.divider()
st.caption("AI Career Guidance Agent | Educational project | Python + Streamlit")
