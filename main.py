import asyncio
import edge_tts
import os

async def main():
    # introducing myself using edge-tts
    text = "My name is Evelyn. I am a text to speech voice created by Microsoft."
    # voice = "en-US-EvelynMultilingualNeural"
    voice = "en-US-KaiNeural"
    output_file = "output.mp3"


    communicate = edge_tts.Communicate(text, voice, rate="+20%")
    await communicate.save(output_file)
    print("Audio generated and saved to", output_file)
    os.system(f"mpg123 {output_file}")


asyncio.run(main())