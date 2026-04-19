import os
import requests
from PIL import Image
from io import BytesIO

class ImageGenerator:
    def generate_image(self, prompt, output_path):
        """Pollinations AI use karke real image generate karta hai"""
        print(f"🎨 Real Image ban rahi hai: {prompt[:50]}...")
        
        try:
            # Prompt ko URL safe banana
            encoded_prompt = prompt.replace(" ", "%20")
            
            # Pollinations AI URL (No Key Required!)
            url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=1024&nologo=true"
            
            response = requests.get(url, timeout=30)
            
            if response.status_code == 200:
                # Image data ko open karke save karna
                img = Image.open(BytesIO(response.content))
                img.save(output_path)
                print(f"✅ Real Image saved at: {output_path}")
                return output_path
            else:
                print(f"⚠️ API returned status: {response.status_code}. Using placeholder.")
                return self._create_placeholder(output_path)
                
        except Exception as e:
            print(f"❌ Error generating real image: {e}")
            return self._create_placeholder(output_path)

    def _create_placeholder(self, output_path):
        """Agar internet na ho toh backup placeholder"""
        from PIL import ImageDraw
        img = Image.new('RGB', (1024, 1024), color = (30, 30, 30))
        d = ImageDraw.Draw(img)
        d.text((400, 512), "Loading Error...", fill=(255, 255, 255))
        img.save(output_path)
        return output_path