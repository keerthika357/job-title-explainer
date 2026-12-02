# Job Title Explainer – AI Career Assistant

## About the Project

Job Title Explainer is an AI-powered career assistant that helps beginners understand different technology job roles using simple English.

Users can enter a technology job title and receive an explanation generated using Google Gemini AI.

## Features

- Explains technology job roles in simple English.
- Provides an overview of each job.
- Explains daily responsibilities.
- Lists required technical skills.
- Identifies programming languages and tools.
- Provides real-life examples.
- Explains career growth opportunities.
- Includes an interactive dark-themed user interface.

## Technologies Used

- Python
- Gradio
- LangChain
- Google Gemini API
- Python-dotenv

## Project Structure

```text
AI app/
├── app.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd AI-app
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Google Gemini API key:

```text
GOOGLE_API_KEY=your_google_api_key
```

5. Run the application:

```bash
python app.py
```

6. Open the local Gradio URL displayed in the terminal.

## How It Works

1. Enter a technology job title.
2. Click Generate Explanation.
3. The application sends the job title to Google Gemini through LangChain.
4. Gemini generates a beginner-friendly explanation.
5. Gradio displays the result in the application.

## Future Improvements

- Add interview questions for each job role.
- Provide personalized learning roadmaps.
- Add skill recommendations.
- Include downloadable job explanations.

## Author

Keerthika S

