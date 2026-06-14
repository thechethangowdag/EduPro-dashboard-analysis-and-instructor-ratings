import streamlit as st

st.set_page_config(
    page_title="EduPro Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

from style import inject_css
inject_css()

from data_loader import load_data
teachers, courses, transactions, users, master = load_data()

# ── Sidebar ──────────────────────────────────────────────────────────────────
st.sidebar.markdown("""
<div style="padding:16px 0 8px; border-bottom:1px solid #1e1e1e; margin-bottom:16px;">
  <div style="font-size:22px; font-weight:700; color:#ffffff; letter-spacing:-0.5px;">🎓 EduPro</div>
  <div style="font-size:11px; color:#555; margin-top:3px; letter-spacing:0.5px; text-transform:uppercase;">Analytics Dashboard</div>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "Navigation",
    ["📊  Overview", "👨‍🏫  Instructor Performance", "📈  Experience Analysis",
     "🎓  Course Quality", "🔗  Instructor Impact", "🧠  Expertise Insights"],
    label_visibility="collapsed",
)

st.sidebar.markdown("<div style='border-top:1px solid #1e1e1e; margin:16px 0 12px;'></div>", unsafe_allow_html=True)
st.sidebar.markdown("<div style='font-size:11px; color:#555; text-transform:uppercase; letter-spacing:0.5px; margin-bottom:8px;'>Filters</div>", unsafe_allow_html=True)

all_expertise = ["All"] + sorted(teachers["Expertise"].unique().tolist())
sel_expertise = st.sidebar.selectbox("Expertise", all_expertise)

all_levels = ["All"] + sorted(courses["CourseLevel"].unique().tolist())
sel_level = st.sidebar.selectbox("Course Level", all_levels)

rating_range = st.sidebar.slider("Teacher Rating", 1.0, 5.0, (1.0, 5.0), 0.1)

t_filtered = teachers.copy()
c_filtered = courses.copy()
if sel_expertise != "All":
    t_filtered = t_filtered[t_filtered["Expertise"] == sel_expertise]
if sel_level != "All":
    c_filtered = c_filtered[c_filtered["CourseLevel"] == sel_level]
t_filtered = t_filtered[t_filtered["TeacherRating"].between(rating_range[0], rating_range[1])]

st.sidebar.markdown(f"<div style='font-size:11px; color:#444; margin-top:16px;'>{len(t_filtered)} instructors · {len(c_filtered)} courses</div>", unsafe_allow_html=True)

# ── Routing ──────────────────────────────────────────────────────────────────
if   "Overview"     in page:
    import pages.overview as p;              p.render(teachers, courses, transactions, users, master)
elif "Instructor Pe" in page:
    import pages.instructor_performance as p; p.render(t_filtered, courses, transactions, master)
elif "Experience"   in page:
    import pages.experience_analysis as p;   p.render(t_filtered, master)
elif "Course"       in page:
    import pages.course_quality as p;        p.render(t_filtered, c_filtered, master)
elif "Impact"       in page:
    import pages.instructor_impact as p;     p.render(t_filtered, c_filtered, master)
elif "Expertise"    in page:
    import pages.expertise_insights as p;    p.render(t_filtered, courses, master)
