from setuptools import setup, find_packages

setup(
    name="readmeai",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "click",
        "jinja2",
        "flask",
        "requests",
        "openai",
        "pyyaml"
    ],
    entry_points={
        "console_scripts": [
            "readmeai=readmeai.cli:main",
        ],
    },
)
