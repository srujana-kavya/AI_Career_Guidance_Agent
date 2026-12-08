"""Career knowledge base for the AI Career Guidance Agent."""

CAREERS = {
    "Data Analyst": {
        "description": "Analyze data, prepare reports, and find useful patterns to support decisions.",
        "skills": {"python", "sql", "excel", "statistics", "data visualization", "power bi"},
        "interests": {"data", "problem solving", "business", "visualization", "research"},
        "beginner_projects": ["Sales data analysis", "Student performance dashboard", "Hospital data analysis"],
        "roadmap": [
            "Learn Excel and basic statistics.",
            "Practice SQL queries: SELECT, WHERE, GROUP BY, and JOIN.",
            "Learn Python basics and pandas.",
            "Build dashboards using Power BI or Tableau.",
            "Complete two analysis projects and publish them on GitHub.",
        ],
    },
    "Data Scientist": {
        "description": "Use statistics, programming, and machine learning to understand data and make predictions.",
        "skills": {"python", "statistics", "sql", "machine learning", "pandas", "data visualization"},
        "interests": {"data", "research", "problem solving", "mathematics", "artificial intelligence"},
        "beginner_projects": ["House price prediction", "Student performance prediction", "Exploratory data analysis"],
        "roadmap": [
            "Strengthen Python, NumPy, and pandas.",
            "Study probability, statistics, and basic linear algebra.",
            "Learn data cleaning and exploratory data analysis.",
            "Study machine learning with scikit-learn.",
            "Build and document end-to-end prediction projects.",
        ],
    },
    "AI/ML Engineer": {
        "description": "Build, test, and deploy software systems that use artificial intelligence and machine learning.",
        "skills": {"python", "machine learning", "deep learning", "sql", "git", "apis"},
        "interests": {"artificial intelligence", "problem solving", "technology", "research", "automation"},
        "beginner_projects": ["Spam message classifier", "Image classification app", "Recommendation system"],
        "roadmap": [
            "Learn Python programming and Git/GitHub.",
            "Study essential mathematics and statistics for ML.",
            "Learn NumPy, pandas, and scikit-learn.",
            "Explore neural networks and deep learning basics.",
            "Build, test, and deploy an AI project with a clear README.",
        ],
    },
    "Web Developer": {
        "description": "Create and maintain websites and web applications.",
        "skills": {"html", "css", "javascript", "react", "python", "apis", "git"},
        "interests": {"technology", "design", "problem solving", "building applications"},
        "beginner_projects": ["Personal portfolio website", "To-do list application", "Student information website"],
        "roadmap": [
            "Learn HTML and CSS fundamentals.",
            "Practice JavaScript and responsive design.",
            "Learn Git and GitHub.",
            "Build interactive applications with React.",
            "Deploy projects and create a portfolio.",
        ],
    },
    "Business Analyst": {
        "description": "Understand business needs, study processes, and communicate data-supported recommendations.",
        "skills": {"excel", "sql", "communication", "statistics", "power bi", "documentation"},
        "interests": {"business", "problem solving", "communication", "data", "research"},
        "beginner_projects": ["Sales KPI report", "Customer feedback analysis", "Business process case study"],
        "roadmap": [
            "Improve communication and documentation skills.",
            "Learn Excel and basic business statistics.",
            "Practice SQL for data retrieval.",
            "Create reports and dashboards using Power BI.",
            "Complete a business case study with clear recommendations.",
        ],
    },
    "Cybersecurity Analyst": {
        "description": "Help protect computer systems, networks, and information from security threats.",
        "skills": {"networking", "linux", "python", "security basics", "problem solving", "documentation"},
        "interests": {"technology", "problem solving", "security", "investigation", "networking"},
        "beginner_projects": ["Password strength checker", "Basic network monitoring lab", "Security awareness guide"],
        "roadmap": [
            "Learn computer networks and operating system basics.",
            "Practice Linux commands.",
            "Understand common security concepts and safe lab practices.",
            "Learn basic Python scripting.",
            "Document beginner security labs and findings.",
        ],
    },
}


def get_careers():
    """Return the career knowledge base."""
    return CAREERS
