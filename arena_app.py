import os
import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv  

# Load environment variables from the .env file for API keys.
load_dotenv()

# Create a Groq-compatible OpenAI client using the API key from the environment.
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


def ask(client, model, prompt):
    # Send the prompt to the selected model with a system instruction and user content.
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a funny joker."},
            {"role": "user", "content": prompt}
        ]
    )
    # Extract the text content from the model's response.
    return response.choices[0].message.content


def battle(prompt):
    # Run the same prompt through both models and return their responses.
    a = ask(client, "llama-3.3-70b-versatile", prompt)
    b = ask(client, "llama-3.1-8b-instant", prompt)
    return a, b


def vote(label):
    # Return a confirmation message for the selected model.
    return f"Thanks! You voted: **{label}**"


with gr.Blocks(title="LLM Arena") as demo:
    gr.Markdown("# LLM Arena - one prompt, two models")
    prompt = gr.Textbox(label="Prompt", placeholder="Enter your prompt here...")
    go = gr.Button("Battle", variant="primary")

    with gr.Row():
        with gr.Column():
            model_a_output = gr.Textbox(label="Model A Output", interactive=False)
            vote_a = gr.Button("Vote for Model A")
        with gr.Column():
            model_b_output = gr.Textbox(label="Model B Output", interactive=False)
            vote_b = gr.Button("Vote for Model B")

    verdict = gr.Markdown("### Vote for your favorite model output!")

    # Connect the battle button to the function that fills both output boxes.
    go.click(battle, inputs=prompt, outputs=[model_a_output, model_b_output])
    # Connect each voting button to a simple confirmation message.
    vote_a.click(lambda: vote("Model A"), outputs=verdict)
    vote_b.click(lambda: vote("Model B"), outputs=verdict)


demo.launch(share=True)