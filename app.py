import os
import gradio as gr
from gradio_client import Client, handle_file

SPACE_NAME = "neksjgg/wan22-animate-character-replace"
TOKEN = os.environ.get("HF_TOKEN")  # Space की Secrets में डालें

NEG = ("色调艳丽，过曝，静态，细节模糊不清，字幕，风格，作品，画作，画面，静止，整体发灰，最差质量，低质量，"
       "JPEG压缩残留，丑陋的，残缺的，多余的手指，画得不好的手部，画得不好的脸部，畸形的，毁容的，"
       "形态畸形的肢体，手指融合，静止不动的画面，杂乱的背景，三条腿，背景人很多，倒着走")

def make_video(photo, video, prompt):
    if not photo or not video:
        raise gr.Error("फ़ोटो और वीडियो दोनों डालें")
    client = Client(SPACE_NAME, token=TOKEN)
    result = client.predict(
        reference_image=handle_file(photo),
        gen_width=480,
        gen_height=832,
        video={"video": handle_file(video)},
        video_width=480,
        video_height=832,
        frame_load_cap=0,
        positive_prompt=prompt or "the person is dancing",
        negative_prompt=NEG,
        api_name="/generate_video",
    )
    # नतीजा dict होता है: {"video": path, "subtitles": ...}
    if isinstance(result, dict):
        return result.get("video")
    return result

with gr.Blocks(title="मेरा Motion Transfer ऐप") as app:
    gr.Markdown("## मेरा Motion Transfer ऐप")
    with gr.Row():
        photo = gr.Image(type="filepath", label="अपनी फ़ोटो (पूरे शरीर वाली)")
        video = gr.Video(label="हरकतों वाला वीडियो (2-3 सेकंड)")
    prompt = gr.Textbox(label="Prompt", value="the person is dancing")
    btn = gr.Button("वीडियो बनाओ")
    out = gr.Video(label="नतीजा")
    btn.click(make_video, [photo, video, prompt], out)

app.launch()
