import streamlit as st
import csv
import io
from datetime import datetime

# ------------------------------------------------------------
# CareerPath AI - Class XII Capstone Project
# Python + Streamlit only. No external API key is required.
# The matching engine is transparent, rule-based automation.
# ------------------------------------------------------------

st.set_page_config(
    page_title="CareerPath AI | Career Guidance",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Career options selected for this project.
CAREERS = {
    "Biology": [
        "Doctor", "Nurse", "Pharmacist", "Biotechnologist", "Microbiologist",
        "Geneticist", "Zoologist", "Botanist", "Nutritionist",
        "Genetic Counsellor", "Biomedical Scientist", "Marine Biologist",
        "Wildlife Biologist", "Ecologist", "Immunologist", "Virologist",
        "Embryologist", "Clinical Research Associate",
        "Bioinformatics Scientist", "Physician"
    ],
    "Chemistry": [
        "Chemist", "Chemical Engineer", "Forensic Scientist", "Toxicologist",
        "Food Scientist", "Chemistry Teacher", "Organic Chemist",
        "Inorganic Chemist", "Analytical Chemist", "Pharmaceutical Chemist",
        "Environmental Chemist", "Polymer Scientist",
        "Chemical Researcher", "Industrial Chemist"
    ],
    "Physics": [
        "Physicist", "Astronomer", "Research Scientist", "Medical Physicist",
        "Physics Teacher", "Nuclear Physicist", "Sports Physicist",
        "Optical Engineer", "Electronics Engineer", "Meteorologist",
        "Renewable Energy Engineer"
    ],
    "Physical Education": [
        "Sports Coach", "Fitness Trainer", "Sports Teacher", "Sports Manager",
        "Sports Physiologist", "Physical Education Professor",
        "Athletic Trainer", "Sports Psychologist", "Sports Nutritionist",
        "Yoga Instructor", "Strength and Conditioning Coach",
        "Sports Journalist", "Sports Event Manager", "Referee",
        "Sports Analyst"
    ],
    "AI": [
        "AI Engineer", "Data Scientist", "Machine Learning Engineer",
        "Robotics Engineer", "AI Researcher", "AI Software Developer",
        "AI Ethics Specialist", "Computer Vision Engineer", "NLP Engineer",
        "AI Product Manager", "Automation Engineer", "Robotics Researcher",
        "AI Consultant"
    ],
    "Fine Arts": [
        "Artist", "Graphic Designer", "Art Teacher", "Illustrator", "Painter"
    ],
    "English": [
        "English Teacher", "Writer", "Journalist", "Professor of English",
        "English Translator", "Proofreader", "Copywriter", "Editor",
        "Technical Writer", "Content Writer", "Public Relations Specialist"
    ],
    "Hindi": [
        "Hindi Teacher", "Hindi Writer", "Translator", "Hindi Professor",
        "Hindi Journalist", "Hindi Proofreader", "Hindi Script Writer",
        "Hindi Editor", "Hindi Content Creator", "Hindi Author",
        "Hindi News Reporter"
    ]
}

# Indicative broad salary bands for demonstration in this school project.
# These are not guaranteed salaries or official market statistics.
SALARY_BANDS = {
    "health": "₹2.5–8 LPA",
    "science": "₹3–7 LPA",
    "engineering": "₹3.5–10 LPA",
    "sports": "₹2–6 LPA",
    "creative": "₹2–6 LPA",
    "education": "₹2–6 LPA",
    "communication": "₹2.5–7 LPA"
}

CAREER_FAMILY = {
    "Doctor": "health", "Nurse": "health", "Pharmacist": "health",
    "Nutritionist": "health", "Genetic Counsellor": "health",
    "Biomedical Scientist": "health", "Immunologist": "health",
    "Embryologist": "health", "Physician": "health",
    "Medical Physicist": "health", "Sports Psychologist": "health",
    "Sports Nutritionist": "health", "Sports Physiologist": "health",
    "Biotechnologist": "science", "Microbiologist": "science",
    "Geneticist": "science", "Zoologist": "science", "Botanist": "science",
    "Marine Biologist": "science", "Wildlife Biologist": "science",
    "Ecologist": "science", "Virologist": "science",
    "Clinical Research Associate": "science",
    "Bioinformatics Scientist": "engineering",
    "Chemist": "science", "Forensic Scientist": "science",
    "Toxicologist": "science", "Food Scientist": "science",
    "Organic Chemist": "science", "Inorganic Chemist": "science",
    "Analytical Chemist": "science", "Pharmaceutical Chemist": "science",
    "Environmental Chemist": "science", "Polymer Scientist": "science",
    "Chemical Researcher": "science", "Industrial Chemist": "science",
    "Physicist": "science", "Astronomer": "science",
    "Research Scientist": "science", "Nuclear Physicist": "science",
    "Sports Physicist": "science", "Meteorologist": "science",
    "Chemical Engineer": "engineering", "Optical Engineer": "engineering",
    "Electronics Engineer": "engineering",
    "Renewable Energy Engineer": "engineering",
    "AI Engineer": "engineering", "Data Scientist": "engineering",
    "Machine Learning Engineer": "engineering",
    "Robotics Engineer": "engineering", "AI Researcher": "engineering",
    "AI Software Developer": "engineering",
    "Computer Vision Engineer": "engineering", "NLP Engineer": "engineering",
    "AI Product Manager": "engineering", "Automation Engineer": "engineering",
    "Robotics Researcher": "engineering", "AI Consultant": "engineering",
    "Sports Coach": "sports", "Fitness Trainer": "sports",
    "Sports Manager": "sports", "Athletic Trainer": "sports",
    "Yoga Instructor": "sports", "Strength and Conditioning Coach": "sports",
    "Sports Event Manager": "sports", "Referee": "sports",
    "Sports Analyst": "sports",
    "Artist": "creative", "Graphic Designer": "creative",
    "Illustrator": "creative", "Painter": "creative",
    "Art Teacher": "education",
    "Chemistry Teacher": "education", "Physics Teacher": "education",
    "Sports Teacher": "education", "Physical Education Professor": "education",
    "English Teacher": "education", "Professor of English": "education",
    "Hindi Teacher": "education", "Hindi Professor": "education",
    "Writer": "communication", "Journalist": "communication",
    "English Translator": "communication", "Proofreader": "communication",
    "Copywriter": "communication", "Editor": "communication",
    "Technical Writer": "communication", "Content Writer": "communication",
    "Public Relations Specialist": "communication",
    "Translator": "communication", "Hindi Writer": "communication",
    "Hindi Journalist": "communication", "Hindi Proofreader": "communication",
    "Hindi Script Writer": "communication", "Hindi Editor": "communication",
    "Hindi Content Creator": "communication", "Hindi Author": "communication",
    "Hindi News Reporter": "communication", "Sports Journalist": "communication"
}

# Additional subject links help the automated matcher recognise interdisciplinary careers.
EXTRA_SUBJECT_TAGS = {
    "Chemical Engineer": ["Physics"],
    "Food Scientist": ["Biology"],
    "Pharmaceutical Chemist": ["Biology"],
    "Sports Physicist": ["Physical Education"],
    "Sports Physiologist": ["Biology"],
    "Sports Nutritionist": ["Biology", "Chemistry"],
    "Sports Psychologist": ["Biology"],
    "Bioinformatics Scientist": ["AI"],
    "AI Engineer": ["Physics"],
    "Data Scientist": ["Physics"],
    "Machine Learning Engineer": ["Physics"],
    "Robotics Engineer": ["Physics"],
    "Computer Vision Engineer": ["Physics"],
    "Automation Engineer": ["Physics"],
    "Graphic Designer": ["AI"],
    "English Translator": ["Hindi"],
    "Translator": ["English"],
    "Writer": ["Hindi"],
    "Hindi Writer": ["English"]
}

QUALIFICATIONS = {
    "Biology": "Common routes include MBBS, B.Sc., B.Pharm, BPT, B.Sc. Nursing or a relevant life-science degree. Entrance and eligibility rules differ by course.",
    "Chemistry": "Common routes include B.Sc. Chemistry, B.Pharm, B.Tech Chemical Engineering or a specialised science degree.",
    "Physics": "Common routes include B.Sc. Physics, B.Tech in a relevant engineering field, or higher studies such as M.Sc. and Ph.D.",
    "Physical Education": "Common routes include B.P.Ed., B.Sc. Sports Science, sports coaching certifications or related degrees.",
    "AI": "Common routes include B.Tech/BE in Computer Science, AI or related engineering, or B.Sc. Computer Science/Data Science with relevant skills.",
    "Fine Arts": "Common routes include BFA, applied arts, design degrees or a relevant diploma and portfolio.",
    "English": "Common routes include BA English, journalism, mass communication, publishing or a relevant language degree.",
    "Hindi": "Common routes include BA Hindi, journalism, mass communication, translation studies or a relevant language degree."
}

SKILLS = {
    "Biology": "Scientific thinking, observation, communication and laboratory skills",
    "Chemistry": "Laboratory safety, analysis, problem-solving and scientific writing",
    "Physics": "Mathematics, analytical reasoning, experimentation and problem-solving",
    "Physical Education": "Fitness knowledge, communication, teamwork and coaching",
    "AI": "Programming, mathematics, data analysis and ethical technology use",
    "Fine Arts": "Creativity, visual communication, design practice and portfolio building",
    "English": "Writing, editing, communication, research and language proficiency",
    "Hindi": "Hindi language proficiency, writing, editing, translation and communication"
}

def all_career_subjects():
    """Build subject tags for every career from the subject lists."""
    tags = {}
    for subject, career_names in CAREERS.items():
        for career in career_names:
            tags.setdefault(career, set()).add(subject)
    for career, extra_tags in EXTRA_SUBJECT_TAGS.items():
        tags.setdefault(career, set()).update(extra_tags)
    return tags

CAREER_TAGS = all_career_subjects()

def salary_for(career):
    family = CAREER_FAMILY.get(career, "science")
    return SALARY_BANDS.get(family, "Not added yet")

def recommend_careers(selected_subjects):
    """Transparent rule-based matching; returns unique careers with match scores."""
    recommendations = []
    seen = set()

    for subject in selected_subjects:
        for career in CAREERS.get(subject, []):
            if career in seen:
                continue
            seen.add(career)
            matched_tags = CAREER_TAGS.get(career, {subject}).intersection(selected_subjects)
            # Score rewards careers connected to more of the student's chosen subjects.
            score = min(100, 65 + max(0, len(matched_tags) - 1) * 15)
            recommendations.append({
                "career": career,
                "score": score,
                "matched_subjects": sorted(matched_tags),
                "main_subject": subject,
                "salary": salary_for(career)
            })

    recommendations.sort(key=lambda item: (-item["score"], item["career"]))
    return recommendations

def make_csv(rows):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Career", "Subject relevance score", "Related selected subjects", "Indicative annual salary (India)"])
    for item in rows:
        writer.writerow([
            item["career"],
            f'{item["score"]}%',
            ", ".join(item["matched_subjects"]),
            item["salary"]
        ])
    return output.getvalue().encode("utf-8-sig")

# --------------------------- Styling ---------------------------

st.markdown("""
<style>
    .stApp { background: #f6f8fc; }
    .block-container { padding-top: 1.5rem; padding-bottom: 3rem; max-width: 1180px; }
    .hero {
        padding: 1.6rem 1.8rem; border-radius: 20px;
        background: linear-gradient(120deg, #172554, #2563eb);
        color: white; margin-bottom: 1.2rem;
    }
    .hero h1 { color: white; margin-bottom: .25rem; }
    .hero p { color: #e0eaff; font-size: 1.05rem; margin-bottom: 0; }
    .small-note { color: #64748b; font-size: .88rem; }
    .career-card {
        background: white; border: 1px solid #e2e8f0;
        padding: 1rem 1.1rem; border-radius: 14px; margin-bottom: .7rem;
    }
    .score {
        display: inline-block; padding: .2rem .55rem; border-radius: 20px;
        background: #dbeafe; color: #1d4ed8; font-weight: 700; font-size: .82rem;
    }
    div[data-testid="stMetric"] {
        background: white; border: 1px solid #e2e8f0;
        padding: 12px 14px; border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------- Sidebar ---------------------------

with st.sidebar:
    st.title("🎓 CareerPath AI")
    st.caption("Class XII Capstone Project")
    st.markdown("---")
    st.subheader("How it works")
    st.write("1. Select the subjects you enjoy.")
    st.write("2. The matching engine checks related career paths.")
    st.write("3. Explore salary estimates and common qualification routes.")
    st.markdown("---")
    st.subheader("Project technology")
    st.write("🐍 Python")
    st.write("🖥️ Streamlit")
    st.write("⚙️ Automated rule-based matching")
    st.markdown("---")
    st.caption("This is an educational guidance prototype, not a substitute for professional counselling.")

# --------------------------- Main page ---------------------------

st.markdown("""
<div class="hero">
    <h1>🎓 CareerPath AI</h1>
    <p>Build your future with better-informed career choices.</p>
</div>
""", unsafe_allow_html=True)

st.write(
    "Explore career possibilities based on your favourite school subjects. "
    "The website automatically matches your selected subjects with related careers."
)

tab1, tab2, tab3 = st.tabs(["✨ Find my careers", "📚 Explore subjects", "ℹ️ About the project"])

with tab1:
    st.subheader("1. Select your subjects")
    selected_subjects = st.multiselect(
        "Which subjects are you interested in?",
        options=list(CAREERS.keys()),
        placeholder="Choose one or more subjects"
    )

    if selected_subjects:
        results = recommend_careers(selected_subjects)

        st.subheader("2. Your automated career recommendations")
        metric1, metric2, metric3 = st.columns(3)
        metric1.metric("Subjects selected", len(selected_subjects))
        metric2.metric("Career options found", len(results))
        metric3.metric("Matching engine", "Active ✅")

        st.info(
            "The relevance score is generated by the project's subject-matching rules. "
            "It is not an admission probability or a guarantee of career suitability."
        )

        search_text = st.text_input("Search within your recommendations", placeholder="Example: doctor, engineer, teacher")
        filtered_results = [
            item for item in results
            if search_text.strip().lower() in item["career"].lower()
        ]

        if not filtered_results:
            st.warning("No career matches that search. Try another keyword.")
        else:
            for item in filtered_results:
                related = ", ".join(item["matched_subjects"])
                st.markdown(f"""
                <div class="career-card">
                    <div><strong>🎯 {item['career']}</strong>
                    <span class="score">{item['score']}% subject relevance</span></div>
                    <div class="small-note">Related selected subjects: {related}</div>
                    <div><strong>Indicative annual salary:</strong> {item['salary']}</div>
                </div>
                """, unsafe_allow_html=True)

            st.download_button(
                "⬇️ Download recommendations as CSV",
                data=make_csv(filtered_results),
                file_name="careerpath_recommendations.csv",
                mime="text/csv",
                use_container_width=True
            )

        with st.expander("View qualification guidance"):
            for subject in selected_subjects:
                st.markdown(f"**{subject}**")
                st.write(QUALIFICATIONS[subject])
                st.caption("Useful skills: " + SKILLS[subject])

        st.caption(
            "Salary figures are broad illustrative estimates in Indian LPA (lakhs per annum), "
            "provided for a school-project demonstration. Actual pay varies by qualification, "
            "experience, employer, city and industry. Verify current figures before making decisions."
        )
    else:
        st.info("Select at least one subject to generate your career recommendations.")
        st.markdown("**Available subjects:** " + " · ".join(CAREERS.keys()))

with tab2:
    st.subheader("Explore career options by subject")
    chosen_subject = st.selectbox("Choose a subject", list(CAREERS.keys()))
    st.write(f"**{len(CAREERS[chosen_subject])} career options** connected with {chosen_subject}:")
    for number, career in enumerate(CAREERS[chosen_subject], start=1):
        st.write(f"{number}. {career}")
    st.markdown("**Common qualification route**")
    st.write(QUALIFICATIONS[chosen_subject])
    st.markdown("**Useful skills**")
    st.write(SKILLS[chosen_subject])

with tab3:
    st.subheader("About CareerPath AI")
    st.write(
        "CareerPath AI is a Class XII capstone project designed to demonstrate how "
        "Python can automate an initial career exploration process for students."
    )
    st.markdown("**Main features**")
    st.markdown("""
    - Multi-subject selection
    - Automated career matching
    - Duplicate-free recommendations
    - Subject relevance scoring
    - Indicative annual salary bands
    - Qualification and skill guidance
    - Search and CSV export
    """)
    st.markdown("**How does the automation work?**")
    st.write(
        "The Python recommendation function compares the selected subjects with each "
        "career’s subject tags, removes duplicate careers, calculates a relevance score "
        "and sorts the results. This is a transparent rule-based AI-style prototype. "
        "It does not call an external generative-AI service and does not require an API key."
    )
    st.markdown("**Limitations and responsible use**")
    st.write(
        "A student's subject interests alone cannot determine eligibility. Different careers "
        "have different degree, entrance-exam, licensing and skill requirements. Salary bands "
        "are illustrative and should be researched and updated from reliable sources."
    )
    st.markdown("**Project details**")
    st.write("Project name: CareerPath AI")
    st.write("Audience: Class 11 and 12 students")
    st.write("Built with: Python and Streamlit")
    st.write("Generated on: " + datetime.now().strftime("%d %B %Y"))

st.markdown("---")
st.caption("CareerPath AI | Class XII Capstone Project | Made with Python + Streamlit")
