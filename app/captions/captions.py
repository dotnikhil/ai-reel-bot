import whisper

def generate_captions(audio, out):
    model = whisper.load_model("base")
    result = model.transcribe(audio)
    with open(out, "w") as f:
        for i, s in enumerate(result["segments"]):
            f.write(f"{i}\n{s['start']} --> {s['end']}\n{s['text']}\n\n")
