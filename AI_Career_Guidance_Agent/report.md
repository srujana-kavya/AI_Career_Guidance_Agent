# AI CAREER GUIDANCE AGENT
## PROJECT REPORT

**Student Name:** Shanka Srujana  
**Course:** B.Tech – Computer Science and Engineering (Data Science)  
**Institution:** S-VYASA Deemed to be University  
**Academic Year:** 2026–2027

---

# 1. ABSTRACT

The AI Career Guidance Agent is a Python-based application developed to help students identify suitable career opportunities based on their educational qualifications, technical skills, interests, experience level, and career goals.

Many students face difficulties in choosing the right career and understanding the skills required for different job roles. This project addresses this problem by providing personalized career recommendations through a knowledge-based, rule-driven intelligent agent.

The application uses Python and Streamlit to collect student information and display career recommendations. It calculates career matching scores, identifies missing skills, and provides learning roadmaps and beginner project suggestions.

The main objective is to make career planning easier, more accessible, and more organized for students.

# 2. INTRODUCTION

Choosing the right career is an important decision in every student's life. Students often have different technical skills and interests but may not know which career path is suitable for them.

Traditional career guidance methods may require manual research and counselling.

The AI Career Guidance Agent provides an interactive platform where students can enter their personal and educational details and receive suitable career suggestions.

The system compares student information with predefined career requirements and displays recommendations with matching scores.

This project demonstrates the application of Artificial Intelligence concepts, knowledge representation, and rule-based reasoning in career guidance.

# 3. PROBLEM STATEMENT

Students often face difficulties in selecting suitable career paths based on their skills, interests, and educational qualifications.

They may also lack information about:
- Career opportunities in the technology industry.
- Technical skills required for different job roles.
- Skills they need to improve.
- Learning resources and preparation roadmaps.
- Beginner projects related to their career interests.

Therefore, an intelligent career guidance system is required to analyze student profiles and provide structured career recommendations.

# 4. OBJECTIVES

The main objectives of this project are:

1. To develop an interactive AI-based career guidance application.
2. To collect student educational and technical information.
3. To recommend suitable career options.
4. To calculate career matching scores.
5. To identify missing technical skills.
6. To generate personalized learning roadmaps.
7. To suggest beginner-level projects.
8. To provide a simple and user-friendly interface.

# 5. TECHNOLOGIES USED

The following technologies are used in the project:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Development of the web interface |
| Knowledge Base | Stores predefined career information |
| Rule-Based Logic | Evaluates student profiles and recommends careers |
| Git | Version control |
| GitHub | Source code hosting and project management |

**Hardware Requirements:**
- Laptop or desktop computer.
- Minimum 4 GB RAM recommended.
- Internet connection.

**Software Requirements:**
- Windows operating system.
- Python 3.x.
- Visual Studio Code.
- Git and GitHub.
- Required Python packages.

# 6. SYSTEM DESIGN

The AI Career Guidance Agent follows an input-processing-output architecture.

## 6.1 Input Module

The application collects student information, including:
- Student name.
- Educational qualification.
- Technical skills.
- Interests.
- Experience level.
- Career goals.

## 6.2 Processing Module

The system processes the entered information and compares it with predefined career requirements.

## 6.3 Career Recommendation Module

The recommendation engine evaluates the student's skills, interests, and career goals to identify suitable career options.

## 6.4 Output Module

The application displays:
- Recommended career roles.
- Career matching scores.
- Missing skills.
- Learning roadmaps.
- Beginner project suggestions.

## 6.5 System Architecture Diagram

```text
       STUDENT
          |
          v
    USER INPUT FORM
       (Streamlit)
          |
          v
    PROFILE PROCESSING
          |
          v
    CAREER KNOWLEDGE BASE
          |
          v
    RULE-BASED MATCHING
          |
          v
    CAREER SCORE CALCULATION
          |
          v
    CAREER RANKING
          |
          v
    SKILL GAP ANALYSIS
          |
          v
    LEARNING ROADMAP
          |
          v
    RECOMMENDATION RESULTS
```

# 7. INTELLIGENT AGENT APPROACH

This project uses a knowledge-based, rule-driven intelligent agent.

The agent collects student information and compares it with predefined career requirements stored in its knowledge base.

The system follows four major steps:

**1. Perception**

The agent collects information about the student's education, skills, interests, and career goals.

**2. Processing**

The system processes the information and compares it with the available career requirements.

**3. Decision Making**

The recommendation engine calculates matching scores and ranks suitable career options.

**4. Action**

The system displays career recommendations, missing skills, and learning guidance.

The project uses predefined rules rather than a trained machine learning model. This makes its recommendation process explainable and easier to understand.

# 8. SCORING METHOD

The system calculates career matching scores based on three major factors.

| Matching Factor | Maximum Score |
|---|---:|
| Skill Matching | 60 |
| Interest Matching | 30 |
| Career Goal Matching | 10 |
| **Total** | **100** |

## 8.1 Skill Matching

The system compares the technical skills entered by the student with the skills required for a particular career.

Maximum contribution: 60 points.

## 8.2 Interest Matching

The system compares student interests with the interests associated with different career roles.

Maximum contribution: 30 points.

## 8.3 Career Goal Matching

The system checks whether the student's selected career goal matches the career being evaluated.

Maximum contribution: 10 points.

## 8.4 Final Score

```text
Career Match Score =
Skill Matching Score
+ Interest Matching Score
+ Career Goal Matching Score
```

The maximum possible score is 100.

The system ranks careers based on their matching scores.

**Note:** The matching score is a project-specific recommendation measure. It does not guarantee employment or career success.

# 9. IMPLEMENTATION

The project is implemented using Python and Streamlit.

The application is divided into different functional components.

## 9.1 app.py

This is the main application file.

Responsibilities:
- Display the application interface.
- Collect student information.
- Accept user inputs.
- Display career recommendations.

## 9.2 agent.py

This file handles the intelligent-agent functionality.

Responsibilities:
- Process student information.
- Apply the defined recommendation rules.
- Support career guidance generation.

## 9.3 career_recommender.py

This file handles career recommendation functionality.

Responsibilities:
- Compare student skills with career requirements.
- Calculate career matching scores.
- Rank suitable career options.
- Support skill gap identification.

## 9.4 Execution

The application can be started using the following command:

```bash
python -m streamlit run app.py
```

After executing the command, Streamlit provides a local URL to access the application through a web browser.

# 10. TESTING

Testing is performed to verify the major functionalities of the application.

| Test Case | Test Description | Expected Result |
|---|---|---|
| TC01 | Open application | Home page displayed |
| TC02 | Enter student details | Details accepted |
| TC03 | Select technical skills | Skills processed |
| TC04 | Select career interests | Interests considered |
| TC05 | Select career goal | Goal matching performed |
| TC06 | Generate recommendations | Career suggestions displayed |
| TC07 | Calculate matching score | Matching score displayed |
| TC08 | View skill gaps | Missing skills identified |
| TC09 | View learning roadmap | Learning guidance displayed |

Testing should be performed with different student profiles to verify that the recommendations change according to the selected information.

# 11. RESULTS AND SCREENSHOTS

The AI Career Guidance Agent provides an interactive platform for exploring suitable career opportunities.

The expected outputs include:

- Student profile information.
- Recommended career options.
- Career matching scores.
- Missing technical skills.
- Personalized learning roadmaps.
- Beginner project suggestions.
# 12. FUTURE ENHANCEMENTS

The project can be improved by adding the following features:

1. Integration with Large Language Models (LLMs).
2. Resume analysis using Artificial Intelligence.
3. Real-time internship and job recommendations.
4. Personalized course recommendations.
5. User login and profile management.
6. Advanced skill assessment.
7. Progress tracking and career preparation dashboards.
8. Expansion of the career knowledge base.
9. Integration with external learning platforms.

These enhancements can make the application more useful and provide additional career preparation support.

# 13. CONCLUSION AND REFERENCES

## 13.1 Conclusion

The AI Career Guidance Agent is designed to help students make informed career decisions through an interactive web application.

The system collects student information, analyzes technical skills and interests, and recommends suitable career paths using a knowledge-based, rule-driven approach.

It calculates matching scores, identifies skill gaps, and provides learning guidance to help students prepare for their selected careers.

The project demonstrates how Artificial Intelligence concepts and Python-based web development can be applied to solve a real-world student problem.

In the future, the application can be improved by integrating advanced AI technologies, expanding the career knowledge base, and providing real-time job and internship information.

## 13.2 References

1. Python Documentation: https://docs.python.org/3/
2. Streamlit Documentation: https://docs.streamlit.io/
3. Git Documentation: https://git-scm.com/doc
4. GitHub Documentation: https://docs.github.com/
5. Project Repository: https://github.com/srujana-kavya/AI_Career_Guidance_Agent

---

**PROJECT TITLE: AI CAREER GUIDANCE AGENT**

**Submitted by: Shanka Srujana**

**End of Report**
