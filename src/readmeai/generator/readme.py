import os
from jinja2 import Environment, FileSystemLoader
from .badges import BadgeGenerator
from .ai_enhancer import AIEnhancer
from ..models import ProjectMetadata

class ReadmeGenerator:
    def __init__(self, metadata: ProjectMetadata, template: str = 'standard', use_ai: bool = False):
        self.metadata = metadata
        self.template_name = template
        self.use_ai = use_ai

        # Setup Jinja2 environment
        template_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))), 'templates')
        # Fallback for installed package
        if not os.path.exists(template_dir):
            template_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'templates')

        self.env = Environment(loader=FileSystemLoader(template_dir))
        self.badge_gen = BadgeGenerator()
        self.ai = AIEnhancer()

    def generate(self) -> str:
        if self.use_ai and not self.metadata.description:
            self.metadata.description = self.ai.generate_description(self.metadata.name, self.metadata.languages)

        template = self.env.get_template(f"{self.template_name}.md.j2")

        badges = {
            'license': self.badge_gen.get_license_badge(self.metadata.license),
            'languages': [self.badge_gen.get_language_badge(lang) for lang in self.metadata.languages.keys()],
        }

        return template.render(
            project=self.metadata,
            badges=badges
        )
