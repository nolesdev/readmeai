import os
import json

class Extractor:
    def __init__(self, path: str):
        self.path = path

    def extract_all(self) -> dict:
        data = {}
        pkg_json = os.path.join(self.path, 'package.json')
        if os.path.exists(pkg_json):
            try:
                with open(pkg_json, 'r') as f:
                    content = json.load(f)
                    data['name'] = content.get('name', '')
                    data['description'] = content.get('description', '')
                    deps = list(content.get('dependencies', {}).keys())
                    data['dependencies'] = deps
                    data['scripts'] = content.get('scripts', {})
                    data['license'] = content.get('license', 'MIT')
            except:
                pass

        # Could add Python setup.py, requirements.txt extraction here
        req_txt = os.path.join(self.path, 'requirements.txt')
        if os.path.exists(req_txt):
            try:
                with open(req_txt, 'r') as f:
                    deps = [line.strip() for line in f if line.strip() and not line.startswith('#')]
                    data['dependencies'] = data.get('dependencies', []) + deps
            except:
                pass

        return data
