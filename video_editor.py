from moviepy import ImageSequenceClip, concatenate_videoclips, CompositeVideoClip
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import os

class VideoEditor:
    def create_story_video(self, image_paths, story, output_dir):
        """Final video banata hai with Text overlays using PIL (No ImageMagick needed)"""
        print("🎬 Starting Video Rendering...")
        clips = []
        
        for i, img_path in enumerate(image_paths):
            scene = story["scenes"][i]
            
            # 1. Load Image
            img = Image.open(img_path).convert("RGB")
            # Resize for consistency (optional)
            img = img.resize((1024, 1024))
            
            # 2. Add Text Overlay using PIL (Kyunki MoviePy TextClip nakhre karta hai)
            draw = ImageDraw.Draw(img)
            text = scene.get("dialogue", "")
            
            if text:
                # Text ke piche ek halka black box (taaki text dikhe)
                draw.rectangle([0, 900, 1024, 1024], fill=(0, 0, 0, 150))
                # Text draw karein (Default font use hoga)
                draw.text((512, 950), text, fill="white", anchor="mm")
            
            # 3. Convert back to numpy for MoviePy
            img_array = np.array(img)
            
            # 4. Create 4-second clip for each scene
            clip = ImageSequenceClip([img_array], durations=[4])
            clips.append(clip)
        
        # Sabhi scenes ko joddna
        final_video = concatenate_videoclips(clips, method="compose")
        
        # Video Save karna
        output_path = os.path.join(output_dir, "story.mp4")
        
        print(f"📦 Writing video file to: {output_path}")
        
        final_video.write_videofile(
            output_path,
            fps=24,
            codec='libx264',
            audio=False, # Filhal audio false rakha hai takki fast render ho
            logger=None
        )
        
        return "story.mp4"