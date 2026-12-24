

def generate_suggestions(skill_result):

    missing_skills = skill_result["missing_skills"]
    jd_skills = skill_result["jd_skills"]

    suggestions = []

    if not jd_skills:
        suggestions.append(
            "No supported technical skills were detected in the job description. Please enter a job description containing relevant technical skills."
        )

    elif missing_skills:
        for skill in missing_skills:
            suggestions.append(
                f"Consider learning {skill} because it is required in the job description."
            )

    else:
        suggestions.append(
            "Your resume covers all the skills listed in this job description."
        )

    return suggestions

