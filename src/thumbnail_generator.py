import requests
import urllib.parse
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

class ThumbnailGenerator:
    def __init__(self, size=(1280, 720)):
        self.size = size

    def generate_background(self, prompt, output_path="temp/thumbnail_bg.jpg"):
        """
        Generates a background image using Pollinations.ai (Free API).
        """
        encoded_prompt = urllib.parse.quote(prompt)
        url = f"https://pollinations.ai/p/{{encoded_prompt}}?width={{self.size[0]}}&height={{self.size[1]}}&seed=42&model=flux"
        
        response = requests.get(url)
        if response.status_code == 200:
            with open(output_path, 'wb') as f:
                f.write(response.content)
            return output_path
        return None

    def add_text_overlay(self, image_path, text, output_path="final_thumbnail.jpg"):
        """
        Adds stylized, catchy text over the background image.
        """
        img = Image.open(image_path).convert("RGBA")
        draw = ImageDraw.Draw(img)
        
        # Load a bold font - using a system fallback or common path
        # On macOS, many fonts are in /System/Library/Fonts or /Library/Fonts
        font_paths = [
            "/System/Library/Fonts/Supplemental/Impact.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
            "/Library/Fonts/Arial Bold.ttf"
        ]
        
        font = None
        for path in font_paths:
            if os.path.exists(path):
                font = ImageFont.truetype(path, 120)
                break
        
        if not font:
            font = ImageFont.load_default()

        # Split text into lines if it's too long
        words = text.split()
        lines = []
        current_line = []
        for word in words:
            if len(" ".join(current_line + [word])) < 15:
                current_line.append(word)
            else:
                lines.append(" ".join(current_line))
                current_line = [word]
        lines.append(" ".join(current_line))

        # Calculate total height
        line_heights = [draw.textbbox((0, 0), line, font=font)[3] for line in lines]
        total_height = sum(line_heights) + 20 * (len(lines) - 1)
        
        y = (self.size[1] - total_height) // 2
        
        # Draw text with shadow/outline for contrast
        for line in lines:
            w = draw.textbbox((0, 0), line, font=font)[2]
            x = (self.size[0] - w) // 2
            
            # Draw shadow
            draw.text((x+5, y+5), line, font=font, fill="black")
            # Draw outline
            for adj in range(-2, 3):
                draw.text((x+adj, y), line, font=font, fill="black")
                draw.text((x, y+adj), line, font=font, fill="black")
            
            # Main text
            draw.text((x, y), line, font=font, fill="yellow") # Yellow is high visibility
            y += draw.textbbox((0, 0), line, font=font)[3] + 20

        # Save result
        img.convert("RGB").save(output_path, "JPEG", quality=95)
        return output_path

    def create_thumbnail(self, title_hook, visual_description, output_path="final_thumbnail.jpg"):
        bg_prompt = f"Cinematic, high-contrast, professional YouTube thumbnail background related to {{visual_description}}, extremely detailed, 4k"
        bg_path = self.generate_background(bg_prompt)
        if bg_path:
            return self.add_text_overlay(bg_path, title_hook, output_path)
        return None

if __name__ == "__main__":
    tg = ThumbnailGenerator()
    # Test
    print("Generating test thumbnail...")
    # tg.create_thumbnail("AI IS ALIVE", "robots in a futuristic library")
