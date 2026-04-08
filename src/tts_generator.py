import asyncio
import edge_tts
import os

class TTSGenerator:
    def __init__(self, voice="en-US-AndrewNeural"):
        self.voice = voice

    async def generate_audio(self, text, output_path):
        """
        Generates an MP3 file from text using edge-tts.
        """
        communicate = edge_tts.Communicate(text, self.voice)
        await communicate.save(output_path)
        return output_path

    def run_generate_audio(self, text, output_path):
        """
        Synchronous wrapper for generate_audio.
        """
        asyncio.run(self.generate_audio(text, output_path))
        return output_path

if __name__ == "__main__":
    # Test TTS generator
    tts = TTSGenerator()
    test_text = "Hello, this is a test of the automated YouTube video engine voiceover system."
    test_output = "test_audio.mp3"
    print(f"Generating audio for: '{test_text}'...")
    tts.run_generate_audio(test_text, test_output)
    if os.path.exists(test_output):
        print(f"Successfully generated: {test_output}")
    else:
        print("Failed to generate audio.")
