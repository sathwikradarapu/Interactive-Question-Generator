import os
from dotenv import load_dotenv
load_dotenv()
GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")

from google import genai
from google.genai import types
client=genai.Client(api_key=GEMINI_API_KEY)

question_types = {
    "MCQs": "Generate multiple-choice questions from the given content. Output only the questions and options in plain text, with no introduction, answers, or markdown.",
    "Short Answer": "Generate short-answer questions from the given content. Output only the questions in plain text, with no introduction, answers, or markdown.",
    "Interview": "Generate interview-style questions from the given content. Output only the questions in plain text, with no introduction, answers, or markdown."
}
def question_generator(content,question_type):
    system_prompt=question_types[question_type]
    response=client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=content,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3,
            max_output_tokens=2000,
        ),
    )
    return response.text

import gradio as gr
demo=gr.Interface(
    fn=question_generator,
    inputs=[
        gr.Textbox(lines=6, placeholder="Paste study material or content here...",label="Input Content"),
        gr.Radio(choices=list(question_types.keys()),value="MCQs",label="Question Type"),
    ],
    outputs=gr.Textbox(lines=12,label="Generated Questions"),
    title="Question Generator",
    description="Generate MCQs, short-answer, or interview-style questions from given content using Gemini.",
)
demo.launch(server_name="0.0.0.0", root_path="/gradio",share=True)