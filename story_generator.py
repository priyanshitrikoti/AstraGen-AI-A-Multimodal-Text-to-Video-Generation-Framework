import openai
import os
import torch
from diffusers import StableDiffusionPipeline
from PIL import Image
import numpy as np
# Purana line: from moviepy.editor import ImageSequenceClip...
# Naya line (Latest MoviePy ke liye):
from moviepy import ImageSequenceClip, concatenate_videoclips, TextClip, CompositeVideoClip
import json
import time

class StoryGenerator:
    def __init__(self):
        openai.api_key = os.getenv("OPENAI_API_KEY")
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        
        print(f"🤖 Device: {self.device}")
        self.pipe = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
            safety_checker=None
        ).to(self.device)
    
    def generate_story(self, prompt):
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{
                "role": "system", 
                "content": """Return ONLY valid JSON:
{
  "title": "Story Title",
  "summary": "2 sentence summary.",
  "scenes": [
    {"description": "Scene 1 detailed description", "dialogue": "Character dialogue"},
    {"description": "Scene 2 detailed description", "dialogue": "Character dialogue"},
    {"description": "Scene 3 detailed description", "dialogue": "Character dialogue"}
  ]
}"""
            }, {
                "role": "user", 
                "content": prompt
            }],
            temperature=0.7
        )
        return json.loads(response.choices[0].message.content)
    
    def generate_images(self, story, output_dir):
        os.makedirs(f"{output_dir}/images", exist_ok=True)
        images = []
        
        for i, scene in enumerate(story["scenes"]):
            img_prompt = f"cinematic movie scene: {scene['description']}, dramatic lighting, highly detailed, 4k, professional"
            
            image = self.pipe(
                img_prompt, 
                num_inference_steps=25, 
                guidance_scale=7.5
            ).images[0]
            
            img_path = f"{output_dir}/images/scene_{i+1:02d}.png"
            image.save(img_path)
            images.append(f"images/scene_{i+1:02d}.png")
            time.sleep(1)
        
        return images
    
    def create_video(self, images, story, output_dir):
        clips = []
        
        for i, img_path in enumerate(images):
            scene = story["scenes"][i]
            
            img = Image.open(f"{output_dir}/{img_path}")
            img_array = np.array(img)
            
            clip = ImageSequenceClip([img_array], durations=[4])
            
            if scene.get("dialogue"):
                txt_clip = (TextClip(scene["dialogue"], 
                                   fontsize=45, color='white', 
                                   stroke_color='black', stroke_width=2)
                           .set_position(('center', 'bottom'))
                           .set_duration(4))
                clip = CompositeVideoClip([clip, txt_clip])
            
            clips.append(clip)
        
        final_video = concatenate_videoclips(clips)
        
        title_clip = (TextClip(story["title"], 
                              fontsize=70, color='white', 
                              stroke_color='black', stroke_width=3)
                     .set_duration(3)
                     .set_position('center'))
        
        final_video = CompositeVideoClip([final_video, title_clip.set_start(0)])
        
        video_path = f"{output_dir}/story.mp4"
        final_video.write_videofile(video_path, fps=24, codec='libx264')
        
        return "story.mp4"
    
    def run_pipeline(self, prompt, output_dir):
        story = self.generate_story(prompt)
        images = self.generate_images(story, output_dir)
        video = self.create_video(images, story, output_dir)
        
        return {
            "story": story,
            "images": images,
            "video": video
        }