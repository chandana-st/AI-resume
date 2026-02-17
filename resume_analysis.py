import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nlp = spacy.load("en_core_web_sm")

ROLE_SKILLS = {
    "Data Scientist": ["Python", "Pandas", "NumPy", "Machine Learning", "SQL", "Statistics", "Data Visualization"],
    "DevOps Engineer": ["Docker", "Kubernetes", "AWS", "CI/CD", "Linux", "Jenkins"],
    "Full Stack Developer": ["HTML", "CSS", "JavaScript", "React", "Node.js", "SQL"],
    "Digital Marketing": ["SEO", "Content Writing", "Google Ads", "Analytics", "Social Media"],
}

def extract_skills(text):
    doc = nlp(text)
    tokens = [token.text for token in doc]
    return tokens

def analyze_role_fit(resume_text, selected_role):
    role_skills = ROLE_SKILLS[selected_role]

    matched = []
    for skill in role_skills:
        if skill.lower() in resume_text.lower():
            matched.append(skill)

    missing = list(set(role_skills) - set(matched))

    score = round((len(matched) / len(role_skills)) * 100, 2)

    return matched, missing, score
