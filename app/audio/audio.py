import edge_tts, asyncio

async def _gen(text, path):
    tts = edge_tts.Communicate(text, "en-US-GuyNeural")
    await tts.save(path)

def generate_audio(text, path):
    asyncio.run(_gen(text, path))
