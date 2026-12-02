
import os
import gradio as gr

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate


# ==========================================
# 1. LOAD GOOGLE API KEY
# ==========================================

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

model = None


# ==========================================
# 2. INITIALIZE GEMINI MODEL
# ==========================================

def get_model():

    global model

    if model is None:

        model = init_chat_model(
            "gemini-3.5-flash-lite",
            model_provider="google_genai",
            timeout=120,
            max_retries=3,
            max_output_tokens=700
        )

    return model


# ==========================================
# 3. EXTRACT TEXT FROM GEMINI RESPONSE
# ==========================================

def extract_text(response):

    content = response.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):

        text_parts = []

        for block in content:

            if isinstance(block, dict):

                if block.get("type") == "text":
                    text_parts.append(block.get("text", ""))

            elif isinstance(block, str):
                text_parts.append(block)

        return "\n".join(text_parts)

    return str(content)


# ==========================================
# 4. GENERATE JOB EXPLANATION
# ==========================================

def generate_explanation(input_text):

    if not input_text or not input_text.strip():

        return "⚠️ Please enter a job title."

    if not GOOGLE_API_KEY:

        return "⚠️ Google API key not found. Check your .env file."

    try:

        prompt_template = PromptTemplate.from_template(
            """
            You are a professional technology career advisor.

            Explain the following technology job role:
            {input_text}

            Use simple English suitable for beginners.

            Follow this structure:

            ## 1. Job Overview

            Explain what this job means.

            ## 2. Daily Responsibilities

            Explain daily activities using bullet points.

            ## 3. Required Technical Skills

            Explain the important technical skills.

            ## 4. Programming Languages and Tools

            Mention programming languages and tools used.

            ## 5. Real-Life Example

            Give a practical real-world example.

            ## 6. Career Opportunities

            Explain career growth and related job roles.

            Important instructions:

            - Use simple English.
            - Use clear headings.
            - Use bullet points.
            - Highlight important technical terms using bold text.
            - Give practical examples.
            - Avoid unnecessary technical jargon.
            """
        )

        prompt = prompt_template.format(
            input_text=input_text.strip()
        )

        chat_model = get_model()

        response = chat_model.invoke(prompt)

        return extract_text(response)

    except Exception as e:

        return f"⚠️ Error generating explanation:\n\n{str(e)}"


# ==========================================
# 5. CUSTOM CSS
# ==========================================

custom_css = """

/* Main Background */

.gradio-container {
    background: #0b0b12 !important;
    color: #f4f4f5 !important;
}

#main-container {
    max-width: 1050px;
    margin: auto;
}


/* Header */

#hero {
    text-align: center;
    padding: 35px 15px 25px;
}

#hero h1 {
    font-size: 42px;
    font-weight: 800;

    background: linear-gradient(
        90deg,
        #a78bfa,
        #ec4899
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

#hero p {
    color: #c4c4d4 !important;
    font-size: 16px;
}


/* Input Panel */

#search-panel {
    background: #171721 !important;
    border: 1px solid #343445;
    border-radius: 18px;
    padding: 24px;
}

#search-panel label {
    color: #d8b4fe !important;
}

#search-panel textarea,
#search-panel input {
    background: #222231 !important;
    color: #ffffff !important;
    border: 1px solid #45405e !important;
}


/* Generate Button */

#generate-btn {
    background: linear-gradient(
        90deg,
        #7c3aed,
        #a855f7
    ) !important;

    color: #ffffff !important;
    border: none !important;
    border-radius: 10px;
    font-weight: bold;
    min-height: 48px;
}


/* Result Panel */

#result-panel {
    background: #15151f !important;
    border: 1px solid #45405e;
    border-radius: 18px;
    padding: 24px;
}


/* Welcome Message */

#welcome-message {
    text-align: center;
    padding: 25px 15px;
    color: #a1a1aa !important;
}

#welcome-message h3 {
    color: #c4b5fd !important;
    font-size: 23px;
}

#welcome-message p {
    color: #d4d4dc !important;
    line-height: 1.8;
}


/* AI Explanation Text */

#job-output,
#job-output * {
    color: #e4e4ed !important;
}

#job-output h1,
#job-output h2 {
    color: #c4b5fd !important;
    font-weight: 700 !important;
    margin-top: 24px;
}

#job-output h3,
#job-output h4 {
    color: #e9a8ff !important;
    font-weight: 600 !important;
}

#job-output p,
#job-output li {
    color: #e4e4ed !important;
    line-height: 1.8 !important;
    font-size: 15px;
}

#job-output strong {
    color: #ffffff !important;
    font-weight: 700;
}

#job-output em {
    color: #d8b4fe !important;
}

#job-output a {
    color: #a78bfa !important;
}

#job-output hr {
    border-color: #45405e !important;
}

#job-output pre {
    background: #222231 !important;
    border: 1px solid #45405e !important;
    border-radius: 10px;
}

#job-output code {
    background: #29263b !important;
    color: #d8b4fe !important;
}


/* Footer */

#footer {
    text-align: center;
    color: #a1a1aa;
    padding: 25px;
    font-size: 13px;
}

"""


# ==========================================
# 6. CREATE GRADIO APPLICATION
# ==========================================

with gr.Blocks(

    theme=gr.themes.Soft(
        primary_hue="violet",
        neutral_hue="slate",
        radius_size="lg"
    ),

    css=custom_css,

    title="AI Career Assistant"

) as demo:


    with gr.Column(elem_id="main-container"):


        # HEADER

        gr.HTML(
            """
            <div id="hero">

                <h1>✦ AI Career Assistant</h1>

                <p>
                    Discover technology careers.
                    Understand job roles, skills and opportunities
                    with the power of Artificial Intelligence.
                </p>

            </div>
            """
        )


        # INPUT SECTION

        with gr.Column(elem_id="search-panel"):

            gr.Markdown("### 🔍 Explore a Technology Job")

            job_input = gr.Textbox(

                label="Enter Job Title",

                placeholder="Example: Data Analyst, Java Developer, AI Engineer...",

                lines=1

            )

            generate_btn = gr.Button(

                "✦ Generate Explanation",

                variant="primary",

                elem_id="generate-btn"

            )

            gr.Markdown("### Popular Job Roles")

            gr.Examples(

                examples=[
                    ["Data Analyst"],
                    ["Java Developer"],
                    ["AI Engineer"],
                    ["Frontend Developer"],
                    ["Python Developer"],
                    ["Software Tester"]
                ],

                inputs=job_input

            )


        # OUTPUT SECTION

        with gr.Column(elem_id="result-panel"):

            gr.Markdown("## ✨ Your Job Role Explained")


            # Initial welcome message: HTML

            welcome_message = gr.HTML(

                value="""
                <div id="welcome-message">

                    <h3>Welcome to AI Career Assistant!</h3>

                    <p>
                        Enter a technology job title above
                        to discover its responsibilities,
                        skills and career opportunities.
                    </p>

                </div>
                """

            )


            # AI generated explanation: Markdown

            output = gr.Markdown(

                value="",

                elem_id="job-output"

            )


    # ==========================================
    # 7. BUTTON AND ENTER KEY EVENTS
    # ==========================================

    def show_explanation(job_title):

        result = generate_explanation(job_title)

        return (
            gr.update(visible=False),
            result
        )


    generate_btn.click(

        fn=show_explanation,

        inputs=job_input,

        outputs=[
            welcome_message,
            output
        ]

    )


    job_input.submit(

        fn=show_explanation,

        inputs=job_input,

        outputs=[
            welcome_message,
            output
        ]

    )


    # ==========================================
    # 8. FOOTER
    # ==========================================

    gr.HTML(
        """
        <div id="footer">

            Built with Python | LangChain |
            Google Gemini | Gradio

            <br><br>

            AI Career Assistant © 2026

        </div>
        """
    )


# ==========================================
# 9. LAUNCH APPLICATION
# ==========================================

if __name__ == "__main__":

   port = int(os.environ.get("PORT", 7860))

   demo.launch(
        server_name="0.0.0.0",
        server_port=port,
        theme=gr.themes.Soft(
            primary_hue="violet",
            neutral_hue="slate",
            radius_size="lg"
        ),
        css=custom_css,
        share=False
    )
