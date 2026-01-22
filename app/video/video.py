from moviepy.editor import *

def create_video(audio_path, out):
    audio = AudioFileClip(audio_path)
    clip = ColorClip((1080,1920), color=(0,0,0), duration=audio.duration)
    clip = clip.set_audio(audio)
    clip.write_videofile(out, fps=30)
