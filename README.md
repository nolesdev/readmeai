<div align="center">
  <h1>📝 readmeai</h1>
  <p>AI-Powered README Generator that analyzes your codebase and automatically generates beautiful documentation.</p>

  ![License](https://img.shields.io/badge/License-MIT-blue.svg)
  ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
  ![HTML](https://img.shields.io/badge/HTML-E34F26?style=flat&logo=html5&logoColor=white)
</div>

## 📖 Table of Contents
- [About](#about)
- [Features](#features)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Web GUI](#web-gui)
- [Contributing](#contributing)
- [License](#license)

## 🚀 About

Writing good READMEs takes hours. Most developers either write terrible README files or skip them entirely. **readmeai** solves this by analyzing your codebase (file structure, code content, package files, git history) and generating a comprehensive, beautiful README.md automatically.

It works completely offline using templates and static analysis, with an option to use OpenAI/Ollama APIs for enhanced descriptions.

## ✨ Features

- 🔍 **Auto-Analysis**: Detects languages, frameworks, dependencies, and scripts automatically.
- 🎨 **Multiple Templates**: Choose from minimal, standard, or full academic templates.
- 🌐 **Web GUI**: Beautiful dark-mode interface to customize and preview your README in real-time.
- 🤖 **AI Enhancement**: Optional integration with OpenAI/Ollama for smarter summaries.
- 🛡 **Badges**: Automatically generates shields.io badges for your tech stack.

## 🏁 Getting Started

### Prerequisites
- Python 3.8+

### Installation

1. Clone the repository
   ```bash
   git clone https://github.com/nolesdev/readmeai.git
   cd readmeai
   ```
2. Install the package
   ```bash
   pip install -e .
   ```

## 🛠 Usage

### CLI Mode

Generate a README for the current directory:
```bash
readmeai generate .
```

Use a specific template (minimal, standard, full):
```bash
readmeai generate . --template full
```

Enable AI enhancement (requires OPENAI_API_KEY environment variable):
```bash
readmeai generate . --ai
```

### 🖥 Web GUI

Launch the interactive web interface:
```bash
readmeai web --port 5000
```
Then open `http://localhost:5000` in your browser.

## 🤝 Contributing

Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
