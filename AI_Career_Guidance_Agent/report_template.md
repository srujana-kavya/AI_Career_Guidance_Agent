# AI Career Guidance Agent — Project Report

## 1. Introduction
The AI Career Guidance Agent is a Python application that helps students explore suitable career paths. It uses the student's selected skills, interests, education, experience level, and career goal to produce career suggestions.

## 2. Problem Statement
Students may find it difficult to connect their current skills and interests with possible career paths. The project provides structured, explainable suggestions and learning steps.

## 3. Objectives
- Collect a student's education, skills, interests, and goals.
- Compare the profile with a career knowledge base.
- Rank career options and explain the matching factors.
- Identify skills the student may need to learn.
- Suggest beginner projects and a learning roadmap.

## 4. Tools and Technologies
Python, Streamlit, and a predefined career knowledge base.

## 5. System Design
The application receives student information through a Streamlit form. The agent normalizes the selected skills and interests, compares them with career requirements, calculates a match score, ranks career options, and displays the results.

## 6. Intelligent Agent Approach
This implementation is a knowledge-based, rule-driven agent. It uses stored career facts and explicit matching rules. It is not a trained machine-learning model. Its basic cycle is:
1. Perceive: collect student profile information.
2. Process: compare skills and interests with career requirements.
3. Decide: calculate scores and rank careers.
4. Act: display recommendations, skill gaps, projects, and roadmap.

## 7. Scoring Method
The score combines skill overlap (up to 60 points), interest overlap (up to 30 points), and a stated career-goal match (up to 10 points). The result is capped at 100. This is a simple project rule, not a validated prediction of career success.

## 8. Implementation
Explain the purpose of `app.py`, `agent.py`, and `career_recommender.py`. Add screenshots of the input form and recommendation results.

## 9. Testing
Record the test inputs, expected behavior, actual output, and screenshots. Test with different skill and interest combinations, including empty selections.

## 10. Results and Discussion
Insert your own application screenshots and describe what the recommendations show. Do not claim that the system guarantees a suitable career.

## 11. Limitations and Future Enhancements
The knowledge base contains a limited set of careers and uses manually defined matching rules. Future versions could include a larger verified career database, user feedback, and carefully evaluated data-driven models.

## 12. Conclusion
Summarize how the application collects a student profile and provides explainable career suggestions and learning steps.

## 13. References
List the learning materials, Python documentation, and Streamlit documentation actually used.
