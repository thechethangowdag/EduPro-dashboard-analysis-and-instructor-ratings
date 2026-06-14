# EduPro Analytics Dashboard

Instructor Performance & Course Quality Evaluation — Streamlit Dashboard

---

## Setup (Windows)

### Step 1 — Check your Python version
Open **Command Prompt** or **PowerShell** and run:
```
python --version
```
You need Python 3.10, 3.11, or 3.12. Python 3.13+ is not yet supported by Streamlit.

**If you have Python 3.13 or 3.14**, download Python 3.12 from:
https://www.python.org/downloads/release/python-3128/
Choose: "Windows installer (64-bit)"
During install → check **"Add Python to PATH"**

---

### Step 2 — Create a virtual environment
In the project folder, run:
```
python -m venv venv
venv\Scripts\activate
```
Your terminal prompt should now show `(venv)`.

---

### Step 3 — Install dependencies
```
pip install -r requirements.txt
```

---

### Step 4 — Run the dashboard
```
streamlit run app.py
```
Opens automatically at http://localhost:8501

---

## Project Structure

```
edupro_dashboard/
├── app.py                        ← Main app + sidebar navigation
├── data_loader.py                ← Data loading & merging (cached)
├── requirements.txt              ← Dependencies
├── EduPro_Online_Platform.xlsx   ← Dataset
└── pages/
    ├── overview.py               ← Platform KPIs & distributions
    ├── instructor_performance.py ← Leaderboard & tier analysis
    ├── experience_analysis.py    ← Experience vs rating correlation
    ├── course_quality.py         ← Course ratings by category/level
    ├── instructor_impact.py      ← Instructor effect on course success
    └── expertise_insights.py     ← Domain-level radar & bubble charts
```

## Dashboard Pages

| Page | What it shows |
|------|--------------|
| Overview | KPIs, distributions, gender split, paid vs free |
| Instructor Performance | Leaderboard, rating tiers, enrollment scatter |
| Experience Analysis | OLS trendlines, experience bands, box plots |
| Course Quality | Heatmap, category/level breakdown, course table |
| Instructor Impact | Teacher↔course correlation, enrollment by tier |
| Expertise Insights | Radar chart, bubble chart, multi-metric table |

## Sidebar Filters
- Expertise domain
- Course level (Beginner / Intermediate / Advanced)
- Teacher rating range slider
