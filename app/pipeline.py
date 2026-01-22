import os
from story.story import generate_story
from audio.audio import generate_audio
from captions.captions import generate_captions
from video.video import create_video

def run_pipeline(idx):
    base = f"/data/output/reel_{idx}"
    os.makedirs(base, exist_ok=True)

    story = generate_story()
    audio = f"{base}/audio.mp3"
    generate_audio(story, audio)

    captions = f"{base}/captions.srt"
    generate_captions(audio, captions)

    video = f"{base}/final.mp4"
    create_video(audio, video)
