# CareerPilot AI

**CareerPilot AI** is an AI-powered career management application that
helps job seekers organize applications, understand how their resumes
match job descriptions, prepare for interviews, and track career
readiness.

**Live application:**
https://careerpilotai-6t2hxfnt74qjmvepiqe4d3.streamlit.app/

## Features

### 1. Job Tracker

-   Add and manage job applications.
-   Record company, job title, location, job URL, application date,
    status, and notes.
-   View saved applications and update their status.

### 2. AI Resume Analyzer

-   Upload a resume in **PDF or DOCX** format.
-   Extract resume text and analyze it using Gemini.
-   Review the candidate role, experience summary, resume score, skills,
    strengths, missing skills, and improvement suggestions.

### 3. AI Job Matcher

-   Compare the analyzed resume with a job description.
-   View a match score, matching skills, missing skills, experience
    match, strengths, recommendations, and overall verdict.
-   Use the identified skill gaps to guide preparation.

### 4. AI Interview Assistant

-   Generate interview questions based on the resume and job
    description.
-   Prepare with technical, HR, and resume-based questions.
-   Practise by entering an answer and receiving AI feedback, a score,
    strengths, improvement areas, and a sample answer.

### 5. Career Analytics

-   Review job application statistics and charts.
-   View available resume, job-match, and mock-interview scores.
-   Use the dashboard to monitor preparation progress.

## How to use the live application

1.  Open the [CareerPilot AI live
    application](https://careerpilotai-6t2hxfnt74qjmvepiqe4d3.streamlit.app/).
2.  Use the navigation menu to open the module you need.
3.  Start in **Job Tracker** to add the jobs you are applying for.
4.  Open **Resume Analyzer** and upload a PDF or DOCX resume.
5.  Open **Job Matcher** and paste the job description you want to
    target.
6.  Open **Interview Assistant** to generate questions and practise your
    answers.
7.  Visit **Analytics** to review your application statistics and
    available readiness scores.

### Tips for better results

-   Use a text-based PDF or DOCX resume. Scanned/image-only PDFs may not
    contain extractable text; OCR is not currently included.
-   Paste the complete and relevant job description for a more useful
    match analysis.
-   Keep your resume and job description relevant to the role you are
    targeting.
-   Treat AI-generated scores and suggestions as guidance, not as a
    hiring decision or guarantee.

## Supported resume formats and limitations

-   Supported upload formats: **PDF** and **DOCX**.
-   Unsupported formats such as JPG, PNG, and TXT are not accepted by
    the resume upload workflow.
-   Password-protected PDFs cannot be processed.
-   The current resume parser has a 10 MB file-size limit.
-   Scanned PDFs and image-only documents may not work because OCR is
    not included.

## Technology stack

-   **Python** -- application logic
-   **Streamlit** -- user interface and web application
-   **Google Gemini API** -- resume analysis, job matching, and
    interview assistance
-   **SQLite** -- job application data in the current version
-   **PyMuPDF** -- PDF text extraction
-   **python-docx** -- DOCX text extraction
-   **Pandas / Plotly** -- analytics and charts

## Run locally

### 1. Clone the repository

``` bash
git clone https://github.com/YOUR_GITHUB_USERNAME/CareerPilotAI.git
cd CareerPilotAI
```

Replace `YOUR_GITHUB_USERNAME` with the GitHub account that owns the
repository.

### 2. Create and activate a virtual environment

**Windows PowerShell:**

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

``` env
GEMINI_API_KEY=your_gemini_api_key
```

Do not commit `.env` or share your API key. The deployed application
should receive its key through Streamlit Community Cloud **App settings
→ Secrets**, for example:

``` toml
GEMINI_API_KEY = "your_gemini_api_key"
```

### 5. Start the application

``` bash
streamlit run app.py
```

The local application will normally open at `http://localhost:8501`.

## Privacy and data notes

-   Do not upload confidential, sensitive, or personally identifiable
    resumes unless you are comfortable with the application's data
    handling and the configured AI provider.
-   The current version uses SQLite. A SQLite database stored on a
    hosted app's local filesystem should not be treated as durable
    shared team storage; hosted files may not persist across restarts or
    redeployments.
-   Streamlit sessions are separate. Some AI analysis results are held
    in session state and may not be available in a later session.
-   The public app URL allows people to access the app if its sharing
    settings are public. Do not assume that a public app is private or
    that users' records are isolated in a shared database.
-   Before using this application with real team or candidate data, add
    appropriate authentication, authorization, durable shared database
    storage, and a privacy review.

## Current project status

CareerPilot AI's five core modules have been implemented and the
reported functional test suite completed successfully. The application
should continue to be tested after code changes and deployment updates.

## Feedback and contributions

If you try CareerPilot AI, feedback is welcome. Please report: - The
module you used. - The steps you followed. - What you expected to
happen. - What actually happened. - Any error message (remove API keys
and personal information before sharing).

------------------------------------------------------------------------

**Built with Python, Streamlit, and Google Gemini.**
