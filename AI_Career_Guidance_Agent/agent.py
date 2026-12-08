"""Core logic for the rule-based AI Career Guidance Agent."""

from career_recommender import get_careers


def normalize_items(items):
    """Convert a list of user-entered items to normalized lowercase values."""
    if not items:
        return set()
    return {str(item).strip().lower() for item in items if str(item).strip()}


def recommend_careers(student_profile, top_n=3):
    """Rank careers using transparent skill, interest, and goal matching rules."""
    careers = get_careers()
    student_skills = normalize_items(student_profile.get("skills", []))
    student_interests = normalize_items(student_profile.get("interests", []))
    goal = str(student_profile.get("career_goal", "")).strip().lower()

    results = []
    for career_name, details in careers.items():
        required_skills = details["skills"]
        relevant_interests = details["interests"]
        skill_matches = student_skills & required_skills
        interest_matches = student_interests & relevant_interests

        skill_score = len(skill_matches) / max(len(required_skills), 1) * 60
        interest_score = len(interest_matches) / max(len(relevant_interests), 1) * 30
        goal_score = 10 if goal and (goal in career_name.lower() or career_name.lower() in goal) else 0
        score = round(min(skill_score + interest_score + goal_score, 100), 1)
        missing_skills = sorted(required_skills - student_skills)

        results.append({
            "career": career_name,
            "description": details["description"],
            "score": score,
            "matched_skills": sorted(skill_matches),
            "matched_interests": sorted(interest_matches),
            "missing_skills": missing_skills,
            "projects": details["beginner_projects"],
            "roadmap": details["roadmap"],
        })

    results.sort(key=lambda item: (-item["score"], item["career"]))
    return results[:max(1, int(top_n))]


def build_student_profile(name, education, skills, interests, experience, hours_per_week, career_goal):
    """Create a consistent student profile dictionary."""
    return {
        "name": str(name).strip(),
        "education": str(education).strip(),
        "skills": list(skills or []),
        "interests": list(interests or []),
        "experience": str(experience).strip(),
        "hours_per_week": int(hours_per_week),
        "career_goal": str(career_goal).strip(),
    }
