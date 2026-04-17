import gradio as gr
from tts_utils import text_to_speech

def generate_speech(text):
    if not text.strip():
        return None

    output_path = "examples/output.wav"
    audio_file = text_to_speech(text, output_path)
    return audio_file

with gr.Blocks(title="Telugu Text-to-Speech Demo") as demo:
    gr.Markdown(
        """
        #  Telugu Text-to-Speech (TTS)
        A small **AI-powered Telugu TTS proof-of-concept** built using Python and Coqui TTS.

        Enter Telugu text below and listen to the generated speech.
        """
    )

    text_input = gr.Textbox(
        label="Enter Telugu Text",
        placeholder="ఉదాహరణ: నమస్కారం, ఇది తెలుగు టిటిఎస్ ప్రాజెక్ట్.",
        lines=3
    )

    audio_output = gr.Audio(label="Generated Speech", type="filepath")

    generate_btn = gr.Button("🔊 Generate Speech")

    generate_btn.click(
        fn=generate_speech,
        inputs=text_input,
        outputs=audio_output
    )

demo.launch()
