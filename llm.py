import openai
import json

class StoryLLM:
    def __init__(self):
        # Yahan apni asli API Key dalo (Jo sk-... se start hoti hai)
        # Agar key nahi hai toh error aayega
        self.api_key = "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"
        
    def generate_story(self, prompt):
        print(f"📖 Story likhi ja rahi hai: {prompt}")
        
        # Hum purana syntax use karenge kyunki aapke terminal mein wahi support kar raha hai
        openai.api_key = self.api_key
        
        system_prompt = """
        Write a 3-scene story for a video. Return ONLY a JSON object:
        {
          "title": "Story Title",
          "scenes": [
            {"description": "visual description", "dialogue": "short text"},
            {"description": "visual description", "dialogue": "short text"},
            {"description": "visual description", "dialogue": "short text"}
          ]
        }
        """

        try:
            # Ye syntax sabse stable hai
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ]
            )

            story_data = json.loads(response.choices[0].message.content)
            print("✅ Story successfully generated!")
            return story_data
            
        except Exception as e:
            print(f"❌ LLM Error: {e}")
            # Agar error aaye toh ek dummy story return karega taaki project ruke na
            return {
                "title": "Space Adventure",
                "scenes": [
                    {"description": "A girl on moon", "dialogue": "I made it!"},
                    {"description": "Looking at Earth", "dialogue": "So beautiful..."},
                    {"description": "Setting up camp", "dialogue": "Home sweet home."}
                ]
            }