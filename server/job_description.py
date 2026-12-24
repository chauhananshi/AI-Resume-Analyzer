from text_cleaning import clean_text, tokenize_text

def process_job_description(description):

    cleaned_description = clean_text(description)

    tokens = tokenize_text(cleaned_description)

    return {
        "cleaned_description": cleaned_description,
        "tokens": tokens
    }



test_description = "We Need Python Developer, With Machine Learning!"

result = process_job_description(test_description)

print(result)