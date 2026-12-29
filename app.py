import base64
import html
import re
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

import streamlit as st

BASE_DIR = Path(__file__).parent

RECIPIENT = "girishgowda62003@gmail.com"
LINKEDIN_URL = "https://www.linkedin.com/in/girish-m-103044278/"
GITHUB_URL = "https://github.com/GirishGowda2003"
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

HERO_QUOTE = (
    "“I transform ideas into intelligent solutions using Machine Learning, Deep Learning, "
    "and Generative AI. Passionate about building AI-powered applications, multi-agent systems, "
    "and intelligent automation that solve real-world problems. Always exploring new technologies "
    "and pushing the boundaries of AI innovation.”"
)

ROLES = ["Aspiring AI Engineer", "Machine Learning Engineer", "Generative AI Developer"]

ABOUT_PARAGRAPHS = [
    "I’m a Computer Science (Data Science) engineering student at ACS College of Engineering in Bangalore. "
    "A strong grounding in Python, statistics, and data science fuels my passion for Artificial Intelligence: "
    "I like taking a real-world problem, shaping the data around it, and turning it into something people can use.",
    "I work across Machine Learning and Deep Learning, from regression and tree-based models to CNNs, RNNs, "
    "and LSTMs in TensorFlow. Lately I’ve been focused on Generative AI, building Retrieval-Augmented Generation "
    "(RAG) applications with LangChain, embeddings, and vector databases.",
    "My projects tackle practical problems, from predicting crop yield to spotting rice leaf diseases and road "
    "potholes. I’m aiming for an AI Engineer or Machine Learning Engineer role where I can keep building and learning.",
]

FACTS = [
    ("Degree", "Computer Science Engineering – Data Science"),
    ("College", "ACS College of Engineering"),
    ("CGPA", "8.17"),
    ("Location", "Bangalore, Karnataka, India"),
    ("Career goal", "AI Engineer / Machine Learning Engineer"),
]

SKILL_GROUPS = [
    ("💻", "Programming", ["Python", "SQL"], False),
    ("📊", "Data Science", ["NumPy", "Pandas", "Matplotlib", "Statistics", "Data Visualization",
                            "Exploratory Data Analysis (EDA)", "Data Cleaning", "Statistical Analysis",
                            "Data Visualization", "Matplotlib", "Seaborn"], False),
    ("🤖", "Machine Learning", ["Scikit-learn", "Regression", "Classification", "Decision Trees",
                               "Random Forest", "XGBoost"], False),
    ("🧠", "Deep Learning", ["ANN", "CNN", "RNN", "LSTM", "GRU", "TensorFlow", "Keras", "Data Augmentation"], False),
    ("✨", "Generative AI", ["LLMs", "RAG", "LangChain", "LangGraph", "Embeddings", "Vector Databases",
                            "Prompt Engineering", "Groq API", "Natural Language Processing (NLP)", "TF-IDF",
                            "Word Embeddings", "Transformers", "Hugging Face"], False),
    ("🛠️", "Tools", ["Git", "GitHub", "VS Code", "Streamlit", "Docker"], False),
    ("🔌", "APIs", ["MySQL", "MongoDB", "FastAPI", "Flask", "REST API"], False),
]

SOFT_SKILLS = [
    ("🔍", "Analytical Thinking"),
    ("🧩", "Problem Solving"),
    ("🤝", "Teamwork"),
    ("💬", "Communication"),
    ("📚", "Continuous Learning"),
]

LANGUAGES = ["English", "Kannada", "Hindi", "Tamil", "Telugu"]

PROJECTS = [
    {
        "icon": "🤖",
        "title": "Omni-AI Multimodal Multi-Agent & Generative AI Platform",
        "desc": (
            "Developed a multimodal AI platform using Python, FastAPI, React, and LangGraph, integrating five "
            "AI agents with RAG, ChromaDB, and semantic search. Integrated LLMs, Whisper, and Edge TTS for "
            "image, audio, video generation, with 24K-token context management and real-time API streaming, "
            "delivered as a Streamlit app."
        ),
        "tags": ["Python", "LLMs", "MCPs", "LangGraph"],
        "github": "https://github.com/GirishGowda2003/Multi_model_omni_AI",
        "demo": "",  # add your deployed app URL here
    },
    {
        "icon": "🍃",
        "title": "Rice Leaf Disease Prediction",
        "desc": "A deep learning image classifier that identifies rice leaf diseases from an image, "
                "using a CNN and MobileNetV2.",
        "tags": ["TensorFlow", "Keras", "OpenCV", "CNN", "MobileNetV2"],
        "github": "https://github.com/GirishGowda2003/Rice-leaf-disease-prediction",
        "demo": "",
    },
    {
        "icon": "💬",
        "title": "RAG-Based AI Chatbot",
        "desc": "A conversational AI application that uses Retrieval-Augmented Generation to pull relevant "
                "information from documents and answer with it.",
        "tags": ["LangChain", "ChromaDB", "LLM APIs", "Streamlit"],
        "github": "https://github.com/GirishGowda2003/RAG_CHAT_BOT___",
        "demo": "",
    },
    {
        "icon": "🚧",
        "title": "AI-Powered Pothole Detection",
        "desc": "A computer vision application that detects road damage, specifically potholes, using YOLO.",
        "tags": ["Python", "OpenCV", "YOLO", "Streamlit"],
        "github": "https://github.com/GirishGowda2003/AI-Powered-Pothole-Detection",
        "demo": "",
    },
]

CERTIFICATIONS = [
    ("Data science intern", "Take it smart - 2026"),
    ("AI Engineer course", "Datamites - 2026"),
    ("Rubix AI Engineer intern", "Rubix company - 2026"),
    ("Python for Datascience", "NPTEL - 2025"),
    ("Python completion certificate", "Udemy - 2025"),
    ("AI-Expert", "IABAC Certification - 2026"),
    ("Artificial intelligence engineer", "NASSCOM - 2026"),
    ("Data Scientist", "IABAC Certification - 2026"),
]


# ---------- Helpers ----------------------------------------------------------

def load_css() -> None:
    """Load style.css from the same folder and inject it, along with Google Fonts."""
    css_path = BASE_DIR / "style.css"
    css = css_path.read_text(encoding="utf-8") if css_path.exists() else ""
    st.markdown(
        "<style>"
        "@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700"
        "&family=Sora:wght@500;600;700&display=swap');"
        f"{css}"
        ".stApp {background: linear-gradient(180deg, #04060c 0%, #070d22 50%, #05070f 100%);"
        " color: var(--text); font-family: var(--font-body);}"
        ".stTabs .section-head {margin: 1rem 0 1.6rem;}"
        ".block-container {padding-top: 2.5rem; max-width: 1180px;}"
        "#MainMenu, footer {visibility: hidden;}"
        "</style>",
        unsafe_allow_html=True,
    )


def image_data_uri(path: Path) -> str:
    """Embed a local image so the CSS classes can style it inside HTML."""
    if not path.exists():
        return ""
    encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:image/jpeg;base64,{encoded}"


def chips(items: list[str], blue: bool = False) -> str:
    css_class = "chips blue" if blue else "chips"
    return f'<ul class="{css_class}">' + "".join(f"<li>{html.escape(i)}</li>" for i in items) + "</ul>"


def section_head(title: str, desc: str = "") -> None:
    desc_html = f"<p>{html.escape(desc)}</p>" if desc else ""
    st.markdown(
        f'<div class="section-head"><h2>{html.escape(title)}</h2>{desc_html}</div>',
        unsafe_allow_html=True,
    )


# ---------- Sections ---------------------------------------------------------

def render_hero() -> None:
    copy_col, avatar_col = st.columns([1.3, 0.7], gap="large", vertical_alignment="center")

    with copy_col:
        st.markdown('<h1 class="hero-title">Hi, I’m Girish M</h1>', unsafe_allow_html=True)
        st.markdown(
            '<ul class="hero-roles">' + "".join(f"<li>{r}</li>" for r in ROLES) + "</ul>",
            unsafe_allow_html=True,
        )
        st.markdown(f'<p class="hero-quote">{HERO_QUOTE}</p>', unsafe_allow_html=True)

        resume_path = BASE_DIR / "assets" / "AIE1-resume.pdf"
        btn1, btn2, btn3 = st.columns(3)
        with btn1:
            if resume_path.exists():
                st.download_button(
                    "Download Resume",
                    data=resume_path.read_bytes(),
                    file_name="Girish_M_Resume.pdf",
                    mime="application/pdf",
                    type="primary",
                )
            else:
                st.button("Resume not found", disabled=True)
        with btn2:
            st.link_button("GitHub", GITHUB_URL)
        with btn3:
            st.link_button("LinkedIn", LINKEDIN_URL)

    with avatar_col:
        photo = image_data_uri(BASE_DIR / "IMG_20261114_224500.jpg")
        img_tag = f'<img src="{photo}" alt="Portrait of Girish M">' if photo else ""
        st.markdown(
            '<div class="avatar">'
            '<div class="avatar-ring"></div>'
            f'<div class="avatar-photo">{img_tag}</div>'
            '<div class="avatar-chip">📍 Bangalore, India</div>'
            "</div>",
            unsafe_allow_html=True,
        )


def render_about() -> None:
    section_head("About me", "A student engineer who builds AI that solves real problems.")

    text_col, facts_col = st.columns([1.5, 1])
    with text_col:
        paragraphs = "".join(f'<p class="about-p">{html.escape(p)}</p>' for p in ABOUT_PARAGRAPHS)
        st.markdown(f'<div class="card static">{paragraphs}</div>', unsafe_allow_html=True)
    with facts_col:
        facts = "".join(
            f"<div><dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd></div>" for k, v in FACTS
        )
        st.markdown(f'<dl class="card static facts">{facts}</dl>', unsafe_allow_html=True)


def render_skills() -> None:
    section_head("Technical skills", "The languages, libraries, and tools I use to build AI applications.")

    cards = []
    for icon, title, items, blue in SKILL_GROUPS:
        cards.append(
            f'<article class="card"><h3 class="card-title"><span class="tile">{icon}</span>'
            f"{html.escape(title)}</h3>{chips(items, blue)}</article>"
        )
    st.markdown('<div class="skill-grid">' + "".join(cards) + "</div>", unsafe_allow_html=True)

    section_head("Soft skills", "The personal strengths I bring to every project and team.")
    soft = [
        f'<article class="card"><h3 class="card-title"><span class="tile">{icon}</span>'
        f"{html.escape(title)}</h3></article>"
        for icon, title in SOFT_SKILLS
    ]
    st.markdown('<div class="skill-grid">' + "".join(soft) + "</div>", unsafe_allow_html=True)

    section_head("Languages", "Languages I speak and communicate in.")
    st.markdown(chips(LANGUAGES), unsafe_allow_html=True)


def render_projects() -> None:
    section_head(
        "Projects",
        "Applications that put machine learning, deep learning, and Generative AI to work.",
    )

    columns = st.columns(2)
    for index, project in enumerate(PROJECTS):
        with columns[index % 2]:
            st.markdown(
                '<div class="card project">'
                f'<h3 class="card-title"><span class="tile tile-lg">{project["icon"]}</span>'
                f'{html.escape(project["title"])}</h3>'
                f'<p>{html.escape(project["desc"])}</p>'
                f'{chips(project["tags"], blue=True)}'
                "</div>",
                unsafe_allow_html=True,
            )
            link_gh, link_demo = st.columns(2)
            with link_gh:
                st.link_button("GitHub", project["github"])
            if project["demo"]:
                with link_demo:
                    st.link_button("Live demo", project["demo"], type="primary")


def render_experience() -> None:
    section_head("Experience", "Where I’ve applied what I’ve learned.")
    bullets = [
        "Hands-on capstone project experience",
        "Client-based project exposure",
        "Practical application development",
        "Technical problem-solving",
    ]
    items = "".join(f"<li>{b}</li>" for b in bullets)
    st.markdown(
        '<article class="card static">'
        '<h3 class="card-title">Rubix</h3>'
        '<p class="card-meta">Internship</p>'
        f'<ul class="bullets">{items}</ul>'
        "</article>",
        unsafe_allow_html=True,
    )


def render_education() -> None:
    section_head("Education")
    st.markdown(
        '<article class="card static edu">'
        '<div class="edu-main">'
        '<span class="tile tile-lg">🎓</span>'
        "<div>"
        '<h3 class="card-title">Bachelor of Engineering (BE)</h3>'
        '<p class="card-meta">Computer Science Engineering – Data Science</p>'
        '<p class="card-meta">ACS College of Engineering</p>'
        "</div></div>"
        '<span class="pill">CGPA 8.17</span>'
        "</article>",
        unsafe_allow_html=True,
    )


def render_certifications() -> None:
    section_head("Certifications", "Credentials that back up the skills above.")
    cards = "".join(
        '<article class="card cert placeholder"><span class="tile">🏅</span>'
        f'<h3 class="card-title">{html.escape(title)}</h3>'
        f'<p class="card-meta">{html.escape(meta)}</p></article>'
        for title, meta in CERTIFICATIONS
    )
    st.markdown(f'<div class="cert-grid">{cards}</div>', unsafe_allow_html=True)


def render_contact() -> None:
    section_head("Contact me", "Have an opportunity or a question? Send a message and I’ll reply.")

    contact_col, form_col = st.columns([0.85, 1.15], gap="large")

    with contact_col:
        rows = [
            ("✉️", "Email", f"mailto:{RECIPIENT}", RECIPIENT),
            ("💼", "LinkedIn", LINKEDIN_URL, "linkedin.com/in/girish-m"),
            ("🐙", "GitHub", GITHUB_URL, "github.com/GirishGowda2003"),
            ("📍", "Location", "", "Bangalore, India"),
        ]
        items = []
        for icon, label, url, text in rows:
            value = (
                f'<a href="{url}" target="_blank" rel="noopener noreferrer">{html.escape(text)}</a>'
                if url else f"<span>{html.escape(text)}</span>"
            )
            items.append(
                f'<li><span class="tile">{icon}</span>'
                f"<div><small>{label}</small>{value}</div></li>"
            )
        st.markdown(
            '<ul class="card static contact-list">' + "".join(items) + "</ul>",
            unsafe_allow_html=True,
        )

    with form_col:
        with st.form("contact_form"):
            name = st.text_input("Name", placeholder="Your name")
            email = st.text_input("Email", placeholder="you@example.com")
            subject = st.text_input("Subject", placeholder="What is this about?")
            message = st.text_area("Message", placeholder="Write your message here", height=140)
            submitted = st.form_submit_button("Send message", type="primary")

        if submitted:
            if not all(v.strip() for v in (name, email, subject, message)):
                st.error("Please fill in every field before sending.")
            elif not EMAIL_RE.match(email.strip()):
                st.error("Enter a valid email address so I can reply.")
            else:
                body = f"From: {name.strip()} <{email.strip()}>\n\n{message.strip()}"
                mailto = f"mailto:{RECIPIENT}?subject={quote(subject.strip())}&body={quote(body)}"
                st.success("Your message is ready. Click below to open your email app and press send.")
                st.link_button("Open email app", mailto)


def render_footer() -> None:
    st.markdown(
        '<div class="site-footer">'
        f"© {datetime.now().year} Girish Gowda. Built with Python and Streamlit."
        "</div>",
        unsafe_allow_html=True,
    )


# ---------- Page -------------------------------------------------------------

def main() -> None:
    st.set_page_config(page_title="Girish M | AI Engineer", page_icon="🤖", layout="wide")
    load_css()

    render_hero()

    about_tab, skills_tab, projects_tab, experience_tab, education_tab, certs_tab, contact_tab = st.tabs(
        ["About", "Skills", "Projects", "Experience", "Education", "Certifications", "Contact"]
    )
    with about_tab:
        render_about()
    with skills_tab:
        render_skills()
    with projects_tab:
        render_projects()
    with experience_tab:
        render_experience()
    with education_tab:
        render_education()
    with certs_tab:
        render_certifications()
    with contact_tab:
        render_contact()

    render_footer()


if __name__ == "__main__":
    main()
