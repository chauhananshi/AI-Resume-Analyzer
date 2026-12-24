skills = [
    "python",
    "java",
    "javascript",
    "react.js",
    "node.js",
    "express.js",
    "mongodb",
    "mysql",
    "pandas",
    "numpy",
    "machine learning",
    "artificial intelligence",
    "langchain",
    "rag",
   "aws",
   "docker"
]


def extract_skills(text):
    text = text.lower()
    extracted_skills = []
    
    for skill in skills:
        if skill in text:
            extracted_skills.append(skill)

    return extracted_skills




def compare_skills(resume_text, job_description):

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(job_description)

    matched_skills = set(resume_skills).intersection(set(jd_skills))

    missing_skills = set(jd_skills).difference(set(resume_skills))

    if len(jd_skills) > 0:
        matching_score = (len(matched_skills) / len(jd_skills)) * 100
    else:
        matching_score = 0

    return {
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched_skills": list(matched_skills),
        "missing_skills": list(missing_skills),
        "matching_score": round(matching_score, 2)
    }



resume = "I know python, java, react.js and node.js"

jd = "We need python, java, mysql and mongodb"

result = compare_skills(resume, jd)

print(result)