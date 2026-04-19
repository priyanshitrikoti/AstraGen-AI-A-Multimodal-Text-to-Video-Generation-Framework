import sys
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import uuid
import uvicorn

# --- 🛠️ FIX FOR MODULE NOT FOUND ERROR ---
# Ye code Python ko batata hai ki 'backend' aur 'core' folders kahan hain
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)
# ------------------------------------------

# Ab imports sahi se kaam karenge
try:
    from core.llm import StoryLLM
    from core.image_gen import ImageGenerator
    from core.video_editor import VideoEditor # Agar file ka naam VideoComposer hai toh wo likhein
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("Make sure you have __init__.py in your folders!")

app = FastAPI(title="🎬 Text-to-Video API")

# CORS setup for HTML/Frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Engines
# Note: Apni API Key .env file mein rakhein
llm = StoryLLM()
img_gen = ImageGenerator()
video_editor = VideoEditor() # Ya VideoComposer() jo bhi aapne class banayi hai
outputs_dir = "outputs"

class GenerateRequest(BaseModel):
    prompt: str
    style: str = "cinematic"
    length: str = "medium"

@app.get("/")
async def root():
    return {"message": "🎬 Text-to-Video API Ready!"}

@app.post("/generate")
async def generate_story(request: GenerateRequest):
    video_id = str(uuid.uuid4())[:8]
    output_dir = os.path.join(outputs_dir, video_id)
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        # 1. Generate story
        print(f"📖 Generating story for: {request.prompt}")
        story = llm.generate_story(request.prompt)
        
        # 2. Generate images (LOOP FIX)
        print("🖼️ Generating images...")
        image_paths = []
        for i, scene in enumerate(story["scenes"]):
            img_filename = f"scene_{i}.png"
            img_path = os.path.join(output_dir, img_filename)
            
            # Singular function call kar rahe hain
            generated_path = img_gen.generate_image(scene["description"], img_path)
            
            if generated_path:
                image_paths.append(generated_path)

        # CHECK: Agar list khali hai toh error na aaye
        if not image_paths:
            raise Exception("No images were generated. Check image_gen.py")
        
        # 3. Create video
        print(f"🎬 Creating video with {len(image_paths)} images...")
        video_filename = video_editor.create_story_video(image_paths, story, output_dir)
        
        return {
            "success": True,
            "video_id": video_id,
            "video_url": f"http://127.0.0.1:8000/videos/{video_id}/{video_filename}",
            "story": story
        }
    except Exception as e:
        print(f"❌ Pipeline Error: {e}")
        return {"success": False, "error": str(e)}

@app.get("/videos/{video_id}/{filename}")
async def get_video(video_id: str, filename: str):
    path = os.path.join(outputs_dir, video_id, filename)
    return FileResponse(path)

if __name__ == "__main__":
    # Ensure outputs folder exists
    os.makedirs("outputs", exist_ok=True)
    uvicorn.run(app, host="0.0.0.0", port=8000)