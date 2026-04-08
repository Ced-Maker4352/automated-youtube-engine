import os
import time
import json
from dotenv import load_dotenv
from src.script_generator import ScriptGenerator
from src.tts_generator import TTSGenerator
from src.asset_sourcer import AssetSourcer
from src.video_assembler import VideoAssembler
from src.thumbnail_generator import ThumbnailGenerator
from src.notifier import Notifier
from src.uploader import YouTubeUploader

def main():
    load_dotenv()
    
    # Initialize components
    script_gen = ScriptGenerator()
    tts_gen = TTSGenerator()
    sourcer = AssetSourcer()
    assembler = VideoAssembler()
    thumbnail_gen = ThumbnailGenerator()
    notifier = Notifier()
    uploader = YouTubeUploader()

    # Create temporary directories
    os.makedirs("temp/audio", exist_ok=True)
    os.makedirs("temp/video", exist_ok=True)

    topic = input("Enter the video topic (or press Enter for 'The Future of AI in 2026'): ") or "The Future of AI in 2026"
    
    print(f"\n--- Phase 1: Generating Script for '{{topic}}' ---")
    script = script_gen.generate_script(topic)
    print(f"Title: {{script['title']}}")
    
    scenes_metadata = []

    print("\n--- Phase 2 & 3: Generating TTS and Sourcing Assets ---")
    for i, scene in enumerate(script['scenes']):
        print(f"Processing Scene {{i+1}}/{{len(script['scenes'])}}...")
        
        # 1. Generate Voiceover
        audio_path = f"temp/audio/scene_{{i}}.mp3"
        tts_gen.run_generate_audio(scene['voiceover'], audio_path)
        
        # 2. Source Video
        video_url = sourcer.search_video(scene['visual_prompt'])
        video_path = f"temp/video/scene_{{i}}.mp4"
        if video_url:
            sourcer.download_video(video_url, video_path)
        else:
            print(f"Warning: No video found for scene {{i}}. Using fallback.")
            # In a real scenario, you'd use a solid color or previous clip.
        
        scenes_metadata.append({
            "audio_path": audio_path,
            "video_path": video_path,
            "text": scene['voiceover']
        })

    print("\n--- Phase 4: Assembling Video ---")
    final_video_path = "output_video.mp4"
    assembler.assemble_video(scenes_metadata, final_video_path)
    print(f"Video saved to {{final_video_path}}")

    print("\n--- Phase 7: Generating Thumbnail ---")
    thumbnail_path = "final_thumbnail.jpg"
    thumbnail_gen.create_thumbnail(
        script.get('thumbnail_hook', "WATCH THIS"), 
        script['title'], 
        thumbnail_path
    )
    print(f"Thumbnail saved to {{thumbnail_path}}")

    print("\n--- Phase 5: Notification & Approval ---")
    notifier.send_message(f"New video ready for approval: {{script['title']}}")
    notifier.send_video(final_video_path, caption=script['title'])
    # Also send thumbnail to Telegram
    # notifier.send_photo(thumbnail_path, caption="Custom Thumbnail") # (Optional method to add to notifier)
    
    print("\nOrchestration finished. Waiting for manual approval before uploading...")
    # In a full automation, we'd have a webhook listener here.
    # For now, we manually trigger the upload.
    confirm = input("Type 'UPLOAD' to publish to YouTube (Private): ")
    if confirm.upper() == "UPLOAD":
        uploader.authenticate()
        response = uploader.upload_video(
            final_video_path,
            script['title'],
            script['description'],
            script['tags']
        )
        if response and 'id' in response:
            uploader.set_thumbnail(response['id'], thumbnail_path)

if __name__ == "__main__":
    main()
