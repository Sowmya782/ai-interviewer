PROJECT REQUIREMENTS DOCUMENT (PRD)

IntelliView AI – AI-Powered Resume-Based Avatar Interviewer

1. PROJECT OVERVIEW

Build a complete, functional AI-powered interview platform named IntelliView AI.

The application should simulate a real-world job interview using an AI interviewer. The interviewer must analyze the candidate's uploaded resume, understand the job role, generate personalized interview questions, conduct an interview through text or video mode, evaluate the candidate's answers, and generate a detailed performance scorecard.

The application must be developed using Python and Streamlit.

The application must have a professional, modern, responsive interface and must work locally in a browser. It must also be ready for deployment on Streamlit Community Cloud.

IMPORTANT:
Do not build just a frontend prototype. Implement the actual backend, API integrations, resume processing, interview logic, chatbot, evaluation system, and scorecard.

2. TECHNOLOGY STACK

Use ONLY the following primary technologies:

A. Python

Python is the main programming language.

Responsibilities:

- Application backend.
- Resume processing.
- Interview management.
- Question management.
- Answer collection.
- Score calculation.
- API integration.
- Session management.
- Report generation.

B. Groq API – LLM Intelligence

Groq is the primary intelligence engine of the application.

Use the official Groq Python SDK.

Package:
groq

Responsibilities:

- Analyze uploaded resumes.
- Extract technical skills.
- Identify educational qualifications.
- Identify work experience.
- Understand the applied job role.
- Identify missing skills.
- Generate personalized interview questions.
- Generate follow-up questions.
- Conduct conversational interviews.
- Evaluate candidate answers.
- Generate final performance reports.

Use an available Groq chat-completion model.

Read the model name from an environment variable:
GROQ_MODEL

Do not hardcode an assumed model availability. Use a configurable model name.

C. Chatbot

Build a conversational interview chatbot using Python and Groq.

The chatbot must:

- Ask one question at a time.
- Wait for the candidate's response.
- Understand the response.
- Ask relevant follow-up questions when appropriate.
- Maintain conversation history.
- Avoid repeating previously asked questions.
- Evaluate responses based on the question asked.
- Move to the next question.
- Maintain a professional interviewer personality.

D. Beyond Presence API – AI Avatar

Integrate Beyond Presence for the video interview experience.

Responsibilities:

- Display an AI interviewer avatar.
- Support a real-time conversational video experience.
- Present the AI interviewer's questions through the avatar.
- Support the documented Beyond Presence video/agent integration.

IMPORTANT IMPLEMENTATION REQUIREMENT:

Do not invent API endpoints or pretend that a video avatar is working.

Use the official Beyond Presence documentation and supported SDK/API.

For Speech-to-Video integration, implement the required voice pipeline:
Speech recognition (STT) → Groq LLM → Text-to-Speech (TTS) → Beyond Presence avatar.

Alternatively, support the documented Managed Agents integration.

Keep Beyond Presence integration inside a separate module so it can be configured independently.

If API credentials or required services are unavailable, show a clear configuration message and provide a working text interview as a fallback. Never display a fake live video interview.

E. Streamlit

Use Streamlit as the application framework.

Package:
streamlit

Responsibilities:

- Display the user interface.
- Handle navigation between application stages.
- Accept candidate details.
- Accept resume uploads.
- Display interview questions.
- Display chatbot interactions.
- Display avatar/video integration.
- Display scorecards and reports.

The application must be designed for Streamlit deployment.

3. USER WORKFLOW

The application must follow this exact workflow.

STAGE 1: WELCOME PAGE

Display:

Application name: IntelliView AI

Tagline:
"Your Personal AI Interview Partner"

Description:
"Practice smarter. Prepare better. Get interview-ready with AI."

Include:

- Start Interview button.
- Brief explanation of the platform.
- Text Interview and Video Interview features.
- Professional landing page.

STAGE 2: CANDIDATE INFORMATION

Ask the candidate to enter:

1. Full Name.
2. Job Role Applying For.

Examples:

- Python Developer.
- Data Analyst.
- Java Developer.
- Machine Learning Engineer.
- Web Developer.
- Software Engineer.

Allow users to enter any custom job role.

Include a Continue button.

Validate that both fields are filled.

Store the candidate information in Streamlit session state.

STAGE 3: RESUME UPLOAD

Allow the candidate to upload their resume.

Supported formats:

- PDF.
- DOCX.
- TXT.

Requirements:

- Validate file extensions.
- Limit upload size to a configurable maximum of 5 MB.
- Extract text from PDF using PyMuPDF.
- Extract text from DOCX using python-docx.
- Read TXT files directly.
- Handle empty or unreadable files.
- Display the uploaded filename.
- Provide a resume preview.
- Provide a button to analyze the resume.

Do not send an empty resume to Groq.

STAGE 4: AI RESUME ANALYSIS

After the candidate uploads the resume, send the extracted resume text and job role to Groq.

Groq must analyze:

1. Candidate profile.
2. Technical skills.
3. Programming languages.
4. Frameworks and tools.
5. Educational qualifications.
6. Work experience.
7. Projects.
8. Certifications.
9. Strengths.
10. Potential skill gaps related to the applied role.

Return the analysis in a structured JSON format.

Example:

{
"candidate_summary": "Python developer with project experience",
"technical_skills": ["Python", "SQL", "Pandas"],
"programming_languages": ["Python", "Java"],
"frameworks": ["Streamlit"],
"education": "Bachelor's degree",
"experience": "Fresher",
"projects": ["Customer Churn Analysis"],
"strengths": ["Problem solving", "Data analysis"],
"skill_gaps": ["Advanced SQL", "Cloud deployment"],
"job_role": "Data Analyst"
}

The output must be parsed and displayed in a professional resume analysis page.

Do not assume that every candidate has work experience. Support freshers.

STAGE 5: INTERVIEW CONFIGURATION

After successful resume analysis, display:

"Your personalized interview is ready!"

Show:

- Candidate name.
- Applied role.
- Number of questions.
- Interview difficulty.
- Interview mode.

Allow the candidate to choose:

Interview difficulty:

- Beginner.
- Intermediate.
- Advanced.

Number of questions:

- 5 questions.
- 10 questions.
- 15 questions.

Interview mode:

1. Text Interview.
2. Video Interview.

The default number of questions should be 10.

Generate questions according to:

- Uploaded resume.
- Candidate's technical skills.
- Candidate's projects.
- Candidate's experience.
- Applied job role.
- Selected difficulty.

STAGE 6: AI INTERVIEW QUESTION GENERATION

Use Groq to generate a personalized interview question set.

The questions should contain a mixture of:

1. Resume-based questions.
2. Technical questions.
3. Project-based questions.
4. Job-role-specific questions.
5. Problem-solving questions.
6. Behavioral questions.

Question generation rules:

- Every question must be relevant to the candidate's resume or role.
- Do not generate random unrelated questions.
- Avoid duplicate questions.
- Ask one question at a time.
- Questions should become progressively more challenging.
- Generate relevant follow-up questions based on the candidate's responses.
- Do not reveal the expected answer before the candidate responds.

Store all questions and interview progress in session state.

STAGE 7A: TEXT INTERVIEW

When the candidate selects Text Interview, open the chatbot interface.

Design:

Header:
"AI Interviewer"

Display:

- Candidate name.
- Job role.
- Question number.
- Interview progress.
- Chat history.

The AI interviewer must introduce itself.

Example:

"Hello! Welcome to IntelliView AI. I will be conducting your interview today. Let's begin with a brief introduction. Can you tell me about yourself?"

Interview behavior:

1. Display the first question.
2. Accept the candidate's answer using a text input or chat input.
3. Send the answer and relevant conversation context to Groq.
4. Analyze the answer.
5. Generate a follow-up question if necessary.
6. Otherwise move to the next scheduled question.
7. Continue until all questions are completed.
8. Display an interview completion message.

Important:

- Preserve chat history.
- Do not lose answers when Streamlit reruns.
- Do not repeat questions.
- Do not skip questions accidentally.
- Disable further answer submission after completion.
- Add a progress indicator.

Use Streamlit session state to maintain interview continuity.

STAGE 7B: VIDEO INTERVIEW

When the candidate selects Video Interview, open a video interview interface.

Display:

- AI interviewer avatar.
- Interview question.
- Candidate interview status.
- Question number.
- Interview progress.
- End Interview button.

Use Beyond Presence integration for the actual avatar.

The video interview must follow this sequence:

1. Initialize the Beyond Presence integration.
2. Connect to the configured avatar or agent.
3. Present the interview question through the avatar.
4. Capture the candidate's spoken answer using the supported voice interface.
5. Convert candidate speech to text using an integrated STT service.
6. Send the recognized answer to the Python interview manager.
7. Use Groq to determine the next interview response.
8. Convert the AI response into speech using the configured TTS service.
9. Send generated audio to Beyond Presence when using the Speech-to-Video integration.
10. Continue the interview.

Use only documented API methods and supported integration patterns.

IMPORTANT:
If the Beyond Presence API requires additional services, dependencies, or account configuration, document them in README.md.

Do not claim that a webcam preview is an AI avatar.

If the Beyond Presence integration cannot be initialized:

- Explain the missing configuration.
- Provide a working text interview fallback.
- Do not crash the entire application.

STAGE 8: ANSWER EVALUATION

After every candidate response, use Groq to evaluate the answer.

Evaluate using these criteria:

1. Technical Accuracy.
2. Relevance.
3. Clarity of Explanation.
4. Problem-Solving Ability.
5. Communication Quality.

Each criterion should receive a score between 0 and 10.

Also generate:

- Positive observations.
- Missing concepts.
- Areas for improvement.
- Short constructive feedback.

Evaluation rules:

- Evaluate answers according to the actual question.
- Do not reward answers merely for being long.
- Accept alternative technically correct approaches.
- Do not penalize candidates for not using exact keywords.
- Do not fabricate skills or achievements.
- Keep feedback professional and constructive.

Store each answer and its evaluation.

STAGE 9: FINAL AI SCORECARD

After the interview is completed, generate a comprehensive scorecard.

The scorecard must contain:

A. Candidate Information

- Candidate name.
- Applied role.
- Interview date.
- Interview mode.
- Total questions.

B. Overall Performance

Display:

- Overall score out of 100.
- Performance percentage.
- Interview completion status.

C. Evaluation Categories

Display scores for:

- Technical Knowledge.
- Communication.
- Problem Solving.
- Answer Relevance.
- Conceptual Understanding.

Use a consistent weighted scoring formula.

Calculate the overall score from the average of the question-level evaluations. Normalize the category scores to 100.

Do not use fabricated evaluation results.

D. Individual Question Analysis

For every question, show:

- Question asked.
- Candidate's answer.
- Evaluation score.
- What the candidate did well.
- What was missing.
- Suggested better approach.

E. Strengths

Identify the candidate's strongest areas.

F. Weaknesses

Identify the areas that require improvement.

G. Personalized Improvement Plan

Generate:

- Skills to improve.
- Topics to study.
- Recommended practice questions.
- Suggestions for the next interview.

H. Final Interview Feedback

Generate a professional summary of the candidate's performance.

Use charts, metric cards, progress bars, and clearly organized sections.

Provide:

- Download Scorecard as PDF.
- Restart Interview button.

4. APPLICATION DESIGN REQUIREMENTS

Create a modern professional SaaS-style interface.

Design direction:

- Clean and minimal interface.
- Professional typography.
- Modern card layouts.
- Soft backgrounds.
- Consistent spacing.
- Rounded cards and buttons.
- Clear visual hierarchy.
- Responsive layout.
- Professional interview dashboard.

Suggested colors:

- Dark navy.
- White.
- Light blue.
- Purple accents.

The application must have a consistent design across all pages.

Avoid an ordinary default Streamlit appearance.

Use custom CSS only where necessary.

5. PROJECT FOLDER STRUCTURE

Create the following complete project structure:

intelliview_ai/
│
├── app.py
│
├── config.py
│
├── requirements.txt
│
├── .env.example
│
├── .gitignore
│
├── README.md
│
├── services/
│   ├── init.py
│   ├── groq_service.py
│   ├── resume_service.py
│   ├── question_service.py
│   ├── evaluation_service.py
│   └── beyond_presence_service.py
│
├── components/
│   ├── init.py
│   ├── ui_components.py
│   ├── chatbot.py
│   ├── video_interview.py
│   └── scorecard.py
│
├── utils/
│   ├── init.py
│   ├── session_manager.py
│   ├── pdf_generator.py
│   └── validators.py
│
└── .streamlit/
└── config.toml

Create every required file with actual implementation code.

Do not leave empty modules or TODO placeholders for core functionality.

6. BACKEND MODULE RESPONSIBILITIES

app.py

Main application entry point.

Must:

- Initialize Streamlit.
- Configure page settings.
- Initialize session state.
- Manage application navigation.
- Connect all application modules.
- Display the correct page based on the current stage.
- Handle errors gracefully.

config.py

Must:

- Load API keys.
- Load environment variables.
- Configure Groq model.
- Configure application settings.
- Validate missing credentials.

groq_service.py

Must contain:

- Groq client initialization.
- Resume analysis function.
- Interview question generation function.
- Chatbot response function.
- Follow-up question generation.
- Answer evaluation function.
- Final feedback generation.

Use structured JSON responses where appropriate.

Implement safe JSON parsing and error handling.

resume_service.py

Must contain:

- PDF text extraction.
- DOCX text extraction.
- TXT text extraction.
- File validation.
- Empty resume detection.
- Resume text cleanup.

question_service.py

Must contain:

- Personalized question generation.
- Question categorization.
- Difficulty management.
- Duplicate prevention.
- Follow-up question handling.

evaluation_service.py

Must contain:

- Individual answer evaluation.
- Category scoring.
- Overall score calculation.
- Strength identification.
- Weakness identification.
- Improvement recommendations.

beyond_presence_service.py

Must contain:

- Beyond Presence configuration.
- API authentication.
- Supported avatar/agent initialization.
- Supported video integration.
- Connection error handling.
- Session cleanup.

Never invent undocumented endpoints.

chatbot.py

Must contain:

- Chat interface.
- Message history.
- Candidate answer submission.
- AI interviewer response.
- Interview progress.

video_interview.py

Must contain:

- Avatar display/integration.
- Video interview initialization.
- Connection status.
- Question display.
- Voice interaction interface.
- Error handling.
- Text fallback.

scorecard.py

Must display:

- Overall score.
- Category-wise scores.
- Question-wise feedback.
- Strengths.
- Weaknesses.
- Improvement recommendations.
- PDF download.

pdf_generator.py

Generate a professional PDF scorecard using ReportLab.

Include candidate details, scores, questions, evaluations, and feedback.

7. API CONFIGURATION

Use environment variables.

Required:

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_supported_groq_model

BEYOND_PRESENCE_API_KEY=your_beyond_presence_api_key

BEYOND_PRESENCE_AVATAR_ID=your_avatar_id

BEYOND_PRESENCE_AGENT_ID=your_agent_id

Optional voice integration settings should be configurable separately.

Do not hardcode actual API credentials.

Support local .env configuration using python-dotenv.

For Streamlit Community Cloud, use Streamlit Secrets.

Never expose API keys in the user interface or application logs.

8. DEPENDENCIES

Create requirements.txt with compatible versions of the following packages:

streamlit
groq
python-dotenv
PyMuPDF
python-docx
reportlab
pandas
plotly
requests
pydantic

Add any additional dependencies required by the official Beyond Presence integration.

Pin compatible versions after checking the selected SDK requirements.

Do not install unnecessary packages.

9. STREAMLIT SESSION MANAGEMENT

Use st.session_state to store:

- candidate_name
- job_role
- uploaded_resume
- extracted_resume_text
- resume_analysis
- interview_difficulty
- total_questions
- interview_mode
- generated_questions
- current_question_index
- chat_history
- candidate_answers
- individual_evaluations
- interview_completed
- final_scorecard
- video_session_status

Initialize all session variables safely.

Do not lose interview information during Streamlit reruns.

Ensure that separate browser sessions do not share candidate data.

10. ERROR HANDLING

The application must handle:

- Missing Groq API key.
- Invalid Groq API key.
- Groq rate limits.
- Groq service errors.
- Empty resume.
- Unsupported resume formats.
- Corrupted PDF.
- Invalid DOCX.
- Failed resume extraction.
- Invalid AI-generated JSON.
- Network interruptions.
- Missing Beyond Presence credentials.
- Failed avatar connection.
- Video integration failures.
- Empty candidate answers.
- Unexpected application errors.

Show user-friendly messages.

Do not expose API keys, internal stack traces, or sensitive resume information.

11. SECURITY AND PRIVACY

- Keep API keys in environment variables or Streamlit Secrets.
- Never commit .env files.
- Add .env to .gitignore.
- Validate uploaded files.
- Limit file sizes.
- Avoid permanently storing resumes unless explicitly required.
- Do not expose one candidate's information to another candidate.
- Clearly inform users that AI-generated interview scores are practice assessments, not guaranteed hiring decisions.
- Provide a way to restart and clear the current interview session.

12. STREAMLIT DEPLOYMENT

The final application must run using:

streamlit run app.py

It must work locally in Google Chrome or another modern browser.

It must also be deployable through Streamlit Community Cloud.

Provide:

- Complete requirements.txt.
- README.md.
- Streamlit configuration.
- Deployment instructions.
- API secret configuration instructions.

Do not use Flask, Django, React, Next.js, or a separate frontend framework.

Streamlit must be the primary application interface.

13. FUNCTIONAL ACCEPTANCE TESTS

Before declaring the project complete, verify the following:

TEST 1:
The application opens successfully.

TEST 2:
The candidate can enter their name and job role.

TEST 3:
The candidate can upload a PDF resume.

TEST 4:
The application extracts resume text correctly.

TEST 5:
Groq analyzes the resume.

TEST 6:
The application generates role-specific and resume-specific questions.

TEST 7:
The candidate can select text or video interview mode.

TEST 8:
The text chatbot conducts a complete multi-question interview.

TEST 9:
Candidate answers are saved correctly.

TEST 10:
Groq evaluates candidate responses.

TEST 11:
The application generates an accurate final scorecard.

TEST 12:
The PDF scorecard downloads successfully.

TEST 13:
The video mode initializes the actual Beyond Presence integration when correctly configured.

TEST 14:
The application provides a working fallback if the video service is unavailable.

TEST 15:
The application can be deployed to Streamlit Community Cloud.

Do not mark any test as passed unless it has actually been verified.

14. DEVELOPMENT INSTRUCTIONS – VERY IMPORTANT

Follow these instructions strictly:

1. First create the complete folder structure.
2. Then implement all Python modules.
3. Implement the actual Groq API integration.
4. Implement PDF, DOCX, and TXT resume extraction.
5. Implement resume analysis.
6. Implement personalized question generation.
7. Implement the complete text chatbot.
8. Implement answer evaluation.
9. Implement the scorecard.
10. Implement PDF report generation.
11. Integrate Beyond Presence using its official documentation.
12. Implement graceful fallback behavior.
13. Implement Streamlit navigation and session management.
14. Add deployment configuration.
15. Run the application and fix all import errors, syntax errors, missing dependencies, and runtime errors.

IMPORTANT:

- Do not provide only sample code.
- Do not create a static demonstration website.
- Do not use hardcoded sample interview questions as the actual AI question-generation system.
- Do not use hardcoded scores.
- Do not simulate successful API responses.
- Do not leave the video interview button nonfunctional.
- Do not create unnecessary files.
- Do not omit any required Python module.
- Ensure every import matches the actual folder structure.
- Ensure the main app.py connects all implemented modules.
- Do not claim that deployment or API integration has succeeded without testing it.

If a third-party service requires credentials or additional setup, clearly explain the exact setup steps.

15. FINAL EXPECTED RESULT

The final application must be a complete AI-powered interview preparation platform.

The candidate journey must be:

WELCOME PAGE
→ ENTER NAME
→ ENTER JOB ROLE
→ UPLOAD RESUME
→ AI RESUME ANALYSIS
→ PERSONALIZED INTERVIEW QUESTIONS
→ SELECT TEXT OR VIDEO INTERVIEW
→ COMPLETE AI INTERVIEW
→ AI ANSWER EVALUATION
→ FINAL SCORECARD
→ DOWNLOAD PDF REPORT

The final project must have a professional user interface, functioning backend, actual Groq intelligence, a working conversational chatbot, and a properly configured Beyond Presence avatar integration.

FINAL PRIORITY: FUNCTIONALITY FIRST, DESIGN SECOND.

Build a working end-to-end application, not just a visually attractive prototype.