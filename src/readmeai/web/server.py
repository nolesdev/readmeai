from flask import Flask, render_template, request, jsonify
from ..analyzer.codebase import CodebaseAnalyzer
from ..generator.readme import ReadmeGenerator
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate():
    data = request.json
    path = data.get('path', '.')
    template = data.get('template', 'standard')
    use_ai = data.get('use_ai', False)

    if not os.path.exists(path):
        return jsonify({"error": "Path does not exist"}), 400

    try:
        analyzer = CodebaseAnalyzer(path)
        metadata = analyzer.analyze()

        generator = ReadmeGenerator(metadata, template=template, use_ai=use_ai)
        readme_content = generator.generate()

        return jsonify({"readme": readme_content})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def run_server(port=5000):
    app.run(debug=True, port=port)
