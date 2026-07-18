import urllib.parse

class BadgeGenerator:
    def __init__(self):
        self.base_url = "https://img.shields.io/badge/"

    def get_license_badge(self, license_name: str) -> str:
        if not license_name:
            return ""
        encoded = urllib.parse.quote(f"License-{license_name}-blue.svg")
        return f"![License]({self.base_url}{encoded})"

    def get_language_badge(self, language: str) -> str:
        colors = {
            'Python': '3776AB',
            'JavaScript': 'F7DF1E',
            'TypeScript': '3178C6',
            'Go': '00ADD8',
            'Rust': '000000'
        }
        color = colors.get(language, 'blue')
        encoded = urllib.parse.quote(f"{language}-{color}?style=flat&logo={language.lower()}&logoColor=white")
        return f"![{language}]({self.base_url}{encoded})"
