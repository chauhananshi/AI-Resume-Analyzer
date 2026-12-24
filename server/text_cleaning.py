import re
def clean_text(text):
    text = re.sub(r"[!,?]", "", text)
    text = re.sub(r"[•▪●]", " ", text)

    cleaned_text = " ".join(text.split())
    cleaned_text = cleaned_text.lower()
    return cleaned_text


def tokenize_text(text):
    tokens = text.split()
    return tokens

print(tokenize_text("machine learning is interesting"))