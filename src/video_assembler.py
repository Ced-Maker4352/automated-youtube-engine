import os
from moviepy.editor import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip, concatenate_videoclips
from moviepy.video.fx.all import resize

class VideoAssembler:
    def __init__(self, resolution=(1920, 1080)):
        self.resolution = resolution

    def assemble_video(self, scenes_data, output_path):
        """
        scenes_data: List of dicts containing { 'audio_path', 'video_path', 'text' }
        """
        clips = []
        
        for scene in scenes_data:
            audio = AudioFileClip(scene['audio_path'])
            video = VideoFileClip(scene['video_path'])
            
            # Sync video length to audio length
            # If video is shorter, loop it or slow it down? For now, we'll assume it's long enough or just cut audio.
            # Best: Loop video if it's too short.
            if video.duration < audio.duration:
                # Simple loop
                video = video.loop(duration=audio.duration)
            else:
                video = video.subclip(0, audio.duration)
            
            # Set audio to video
            video = video.set_audio(audio)
            
            # Resize and crop to fill resolution
            video = self._format_video(video)
            
            # Add text overlay (captions)
            txt_clip = TextClip(
                scene['text'], 
                fontsize=70, 
                color='white', 
                font='Arial-Bold', 
                stroke_color='black', 
                stroke_width=2,
                method='caption',
                size=(self.resolution[0]*0.8, None)
            )
            txt_clip = txt_clip.set_position(('center', self.resolution[1]*0.8)).set_duration(audio.duration)
            
            final_scene = CompositeVideoClip([video, txt_clip])
            clips.append(final_scene)
        
        # Concatenate all scenes
        final_video = concatenate_videoclips(clips, method="compose")
        final_video.write_videofile(output_path, fps=30, codec='libx264', audio_codec='aac')
        
        return output_path

    def _format_video(self, clip):
        """
        Resizes and crops the clip to fill the target resolution.
        """
        # Get target and current aspect ratios
        target_ratio = self.resolution[0] / self.resolution[1]
        clip_ratio = clip.w / clip.h
        
        if clip_ratio > target_ratio:
            # Video is wider than target, resize by height then crop width
            clip = resize(clip, height=self.resolution[1])
            x_center = clip.w / 2
            clip = clip.crop(x1=x_center - self.resolution[0]/2, y1=0, x2=x_center + self.resolution[0]/2, y2=self.resolution[1])
        else:
            # Video is taller or same, resize by width then crop height
            clip = resize(clip, width=self.resolution[0])
            y_center = clip.h / 2
            clip = clip.crop(x1=0, y1=y_center - self.resolution[1]/2, x2=self.resolution[0], y2=y_center + self.resolution[1]/2)
            
        return clip

if __name__ == "__main__":
    # Note: TextClip requires ImageMagick installed on the system.
    # We might need to handle cases where it isn't.
    print("VideoAssembler logic implemented.")
