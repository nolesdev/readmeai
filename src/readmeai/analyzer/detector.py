import os
from collections import defaultdict

class Detector:
    def __init__(self, path: str):
        self.path = path
        self.ext_map = {
            '.py': 'Python',
            '.js': 'JavaScript',
            '.ts': 'TypeScript',
            '.go': 'Go',
            '.rs': 'Rust',
            '.java': 'Java',
            '.cpp': 'C++',
            '.c': 'C',
            '.html': 'HTML',
            '.css': 'CSS'
        }

    def detect_languages(self) -> dict:
        counts = defaultdict(int)
        total = 0
        for root, dirs, files in os.walk(self.path):
            if '.git' in root or 'node_modules' in root or 'venv' in root:
                continue
            for file in files:
                ext = os.path.splitext(file)[1]
                if ext in self.ext_map:
                    lang = self.ext_map[ext]
                    try:
                        size = os.path.getsize(os.path.join(root, file))
                        counts[lang] += size
                        total += size
                    except:
                        pass

        if total == 0:
            return {}

        return {k: round(v/total*100, 1) for k, v in counts.items()}

    def detect_frameworks(self) -> list:
        frameworks = []
        files = os.listdir(self.path)
        if 'package.json' in files:
            frameworks.append('Node.js')
            # would parse to check for React, Vue, etc.
        if 'requirements.txt' in files or 'pyproject.toml' in files:
            frameworks.append('Python')
        if 'Cargo.toml' in files:
            frameworks.append('Rust')
        if 'go.mod' in files:
            frameworks.append('Go')
        return frameworks
