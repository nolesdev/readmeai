import click
import os
from .analyzer.codebase import CodebaseAnalyzer
from .generator.readme import ReadmeGenerator
from .web.server import run_server

@click.group()
def main():
    """readmeai - AI-Powered README Generator"""
    pass

@main.command()
@click.argument('path', default='.', type=click.Path(exists=True))
@click.option('--template', default='standard', help='Template to use (minimal, standard, full)')
@click.option('--output', default='README.md', help='Output file')
@click.option('--ai/--no-ai', default=False, help='Use AI to enhance descriptions')
def generate(path, template, output, ai):
    """Generate a README for the given directory."""
    click.echo(f"Analyzing codebase at {path}...")
    analyzer = CodebaseAnalyzer(path)
    metadata = analyzer.analyze()

    click.echo("Generating README...")
    generator = ReadmeGenerator(metadata, template=template, use_ai=ai)
    readme_content = generator.generate()

    with open(output, 'w') as f:
        f.write(readme_content)
    click.echo(f"✨ README successfully generated at {output}")

@main.command()
@click.option('--port', default=5000, help='Port to run the web server on')
def web(port):
    """Start the web GUI."""
    click.echo(f"Starting web GUI on port {port}...")
    run_server(port)

if __name__ == '__main__':
    main()
