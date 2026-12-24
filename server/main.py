# from fastapi import FastAPI ,UploadFile ,File, Form
# from pypdf import PdfReader 
# from io import BytesIO
# from text_cleaning import clean_text , tokenize_text
# from skills_extraction import extract_skills, compare_skills
# from job_description import process_job_description
# from tfidf_similarity import calculate_similarity


# app = FastAPI()

# @app.get("/")
# def home():
#     return {"message" : "AI Resume Analizer Backend is Running!"}

# @app.post("/upload-resume")
# async def upload_resume(file: UploadFile = File(...)):

#     file_content = await file.read()

#     pdf_file = BytesIO(file_content)

#     reader = PdfReader(pdf_file)
#     extracted_text = ""
#     for page in reader.pages:
#              extracted_text += page.extract_text() or  ""
#     cleaned_text = clean_text(extracted_text)
#     tokens = tokenize_text(cleaned_text)
#     extracted_skills = extract_skills(cleaned_text)
#     return {
#     "filename": file.filename,
#     "total_pages": len(reader.pages),
#     "extracted_text": extracted_text,
#     "cleaned_text": cleaned_text,
#     "tokens": tokens,
#     "extracted_skills": extracted_skills
# }


# @app.post("/analyze-job-description")
# async def analyze_job_description(description: str):

#     result = process_job_description(description)

#     return result


# @app.post("/compare-resume-job")
# async def compare_resume_job(resume_text: str , job_description: str):
#      similarity = calculate_similarity(resume_text, job_description)

#      return{
#           "maching_percentage": similarity
#      }



# @app.post("/analyze-resume")
# async def analyze_resume(
#     file: UploadFile = File(...),
#     job_description: str = Form(...)
# ):

#     file_content = await file.read()

#     pdf_file = BytesIO(file_content)

#     reader = PdfReader(pdf_file)

#     resume_text = ""

#     for page in reader.pages:
#         resume_text += page.extract_text() or ""

#     cleaned_resume = clean_text(resume_text)

#     cleaned_jd = clean_text(job_description)
#     skill_result = compare_skills(cleaned_resume, cleaned_jd)

#     similarity = calculate_similarity(
#         cleaned_resume,
#         cleaned_jd
#     )

#     return {
#     "filename": file.filename,
#     "cosine_similarity": similarity,
#     "skill_analysis": skill_result
# }











from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader
from io import BytesIO

from text_cleaning import clean_text
from skills_extraction import compare_skills
from tfidf_similarity import calculate_similarity
from suggestions import generate_suggestions


app = FastAPI()


# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://ai-resume-analyzer-orpin-iota.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Home Route
@app.get("/")
def home():
    return {
        "message": "AI Resume Analyzer Backend is Running!"
    }


# Analyze Resume API
@app.post("/analyze-resume")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    # 1. Validate PDF File
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file."
        )

    # 2. Read Uploaded PDF
    file_content = await file.read()
    pdf_file = BytesIO(file_content)

    try:
        reader = PdfReader(pdf_file)

        # 3. Extract Resume Text
        resume_text = ""

        for page in reader.pages:
            resume_text += page.extract_text() or ""

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted PDF file."
        )

    # 4. Clean Resume and Job Description
    cleaned_resume = clean_text(resume_text)
    cleaned_jd = clean_text(job_description)

    # 5. Compare Skills
    skill_result = compare_skills(
        cleaned_resume,
        cleaned_jd
    )

    suggestions = generate_suggestions(skill_result)

    # 6. Calculate Cosine Similarity
    similarity = calculate_similarity(
        cleaned_resume,
        cleaned_jd
    )

    # 7. Return Final Result
    return {
        "filename": file.filename,
        "cosine_similarity": similarity,
        "skill_analysis": skill_result,
        "suggestions": suggestions
    }
