import gradio as gr
from vision_module import analyze_image
from voice_module import generate_speech, get_assistant_response

def process_interaction(image):
    if image is None:
        return "<p>Veuillez uploader une image.</p>", "", None

    # 1. Analyse de l'image
    result = analyze_image(image)

    if not result["success"]:
        return f"<p>Erreur : {result.get('error')}</p>", "", None

    is_hotdog = result["is_hotdog"]
    confidence = result["confidence"]

    # 2. Réponse texte
    text_response = get_assistant_response(is_hotdog, confidence)

    # 3. Réponse vocale
    audio_path = "response.mp3"
    audio_result = generate_speech(text_response, audio_path)

    # 4. Résultat visuel
    status = "🌭 HOT DOG" if is_hotdog else "❌ NOT HOT DOG"
    color = "green" if is_hotdog else "red"

    html_result = f"""
    <h1 style="color:{color}; text-align:center;">{status}</h1>
    <p style="text-align:center;">Confiance : {confidence:.2%}</p>
    """

    return html_result, text_response, audio_result


with gr.Blocks() as demo:
    gr.Markdown("# 🌭 Assistant Vocal – Hot Dog vs Not Hot Dog")
    gr.Markdown("Uploadez une image et l'assistant vous répondra par texte et par voix.")

    with gr.Row():
        with gr.Column():
            input_img = gr.Image(type="filepath", label="Uploader une image")
            btn = gr.Button("Analyser l'image", variant="primary")

        with gr.Column():
            output_html = gr.HTML(label="Résultat")
            output_text = gr.Textbox(label="Réponse texte")
            output_audio = gr.Audio(label="Réponse vocale", autoplay=True)

    btn.click(
        fn=process_interaction,
        inputs=input_img,
        outputs=[output_html, output_text, output_audio]
    )

if __name__ == "__main__":
  demo.launch()  # No port specified
