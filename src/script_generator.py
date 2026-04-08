import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class ScriptGenerator:
    def __init__(self):
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.base_url = "https://openrouter.ai/api/v1"
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
        )

    def generate_script(self, topic, sources=""):
        prompt = f"""
        You are a world-class YouTube scriptwriter for a high-quality educational/news channel.
        Your goal is to create an engaging, well-researched script about: {topic}
        
        Sources/Context:
        {sources}

        Structure the output as a valid JSON object with the following schema:
        {{
            "title": "A catchy YouTube video title",
            "description": "SEO optimized description",
            "tags": ["tag1", "tag2", "tag3"],
            "thumbnail_hook": "A 3-5 word high-impact text for the thumbnail (e.g. 'THE END IS NEAR')",
            "scenes": [
                {{
                    "voiceover": "The text to be spoken in this scene.",
                    "visual_prompt": "A detailed description of what should be shown on screen (for stock video search or image generation).",
                    "keywords": ["key", "words", "for", "searching"]
                }}
            ]
        }}

        Guidelines:
        - Keep the voiceover conversational and engaging.
        - Ensure each scene is roughly 5-10 seconds long.
        - The total video length should be around 2-3 minutes (roughly 15-25 scenes).
        - Visual prompts should be descriptive enough for someone to find matching B-roll.
        """

        response = self.client.chat.completions.create(
            model="alibabacloud/qwen-plus",
            messages=[
                {{"role": "system", "content": "You are a professional YouTube scriptwriter."}},
                {{"role": "user", "content": prompt}}
            ],
            response_format={{"type": "json_object"}}
        )

        script_json = response.choices[0].message.content
        return json.loads(script_json)

if __name__ == "__main__":
    # Test script generator
    gen = ScriptGenerator()
    test_topic = "The Future of AI in 2026"
    print(f"Generating script for: {{test_topic}}...")
    try:
        script = gen.generate_script(test_topic)
        print(json.dumps(script, indent=2))
    except Exception as e:
        print(f"Error: {{e}}")
