# AI Career Guidance Agent

A beginner-friendly Python project that recommends career paths based on a student's selected skills, interests, experience level, and career goal.

## Features
- Collects student education, skills, interests, experience, study time, and optional career goal.
- Ranks three career options using transparent matching rules.
- Shows a match score, matched skills, missing skills, project ideas, and a learning roadmap.
- Uses a predefined career knowledge base that can be extended.

## Technology
- Python
- Streamlit

## Important project explanation
This version is a **knowledge-based, rule-driven intelligent agent**. It does not train an ML model. The agent receives student information, compares it with career knowledge stored in `career_recommender.py`, calculates transparent matching scores, and returns recommendations. Describe it accurately this way in your report and presentation.

## Run on Windows
1. Install Python 3.10 or later.
2. Extract this ZIP file.
3. Open PowerShell in the extracted project folder.
4. Create a virtual environment:
   ```powershell
   python -m venv venv
   ```
5. Activate it:
   ```powershell
   venv\Scripts\activate
   ```
6. Install dependencies:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
7. Check Python syntax:
   ```powershell
   python -m py_compile app.py agent.py career_recommender.py
   ```
8. Start the app:
   ```powershell
   streamlit run app.py
   ```
9. Open the local URL shown in the terminal, usually `http://localhost:8501`.

## Project files
- `app.py` — Streamlit user interface.
- `agent.py` — student profile creation and career matching logic.
- `career_recommender.py` — career knowledge base.
- `report_template.md` — editable project report outline.
- `tests/` — basic automated tests for the recommendation logic.

## GitHub upload
From the project folder:
```powershell
git init
git add .
git commit -m "Add AI Career Guidance Agent"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/AI_Career_Guidance_Agent.git
git push -u origin main
```
If the repository already has a remote, do not add it again. Check it with `git remote -v` and push with `git push origin main`.
