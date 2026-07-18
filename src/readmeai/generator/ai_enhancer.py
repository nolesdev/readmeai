from ..config import Config

class AIEnhancer:
    def __init__(self):
        self.api_key = Config.OPENAI_API_KEY

    def generate_description(self, name: str, languages: dict) -> str:
        # Stub for AI generation
        if not self.api_key:
            return f"{name} is an amazing project built with {', '.join(languages.keys())}."

        import openai
        openai.api_key = self.api_key
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a technical writer."},
                    {"role": "user", "content": f"Write a 2 sentence description for a project named {name} built with {list(languages.keys())}."}
                ]
            )
            return response.choices[0].message.content.strip()
        except:
            return f"{name} is an amazing project built with {', '.join(languages.keys())}."
