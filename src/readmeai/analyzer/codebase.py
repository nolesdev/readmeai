import os
from .detector import Detector
from .extractor import Extractor
from .git_info import GitInfo
from ..models import ProjectMetadata

class CodebaseAnalyzer:
    def __init__(self, path: str):
        self.path = os.path.abspath(path)
        self.detector = Detector(self.path)
        self.extractor = Extractor(self.path)
        self.git_info = GitInfo(self.path)

    def analyze(self) -> ProjectMetadata:
        metadata = ProjectMetadata()

        # Determine project name from directory if not found in config
        metadata.name = os.path.basename(self.path)

        # Git info
        metadata.repo_url = self.git_info.get_remote_url()
        metadata.author = self.git_info.get_author()

        # Languages and frameworks
        metadata.languages = self.detector.detect_languages()
        metadata.frameworks = self.detector.detect_frameworks()

        # Dependencies and details from package files
        pkg_data = self.extractor.extract_all()
        if pkg_data:
            metadata.name = pkg_data.get('name', metadata.name)
            metadata.description = pkg_data.get('description', metadata.description)
            metadata.dependencies = pkg_data.get('dependencies', [])
            metadata.scripts = pkg_data.get('scripts', {})
            metadata.license = pkg_data.get('license', metadata.license)

        return metadata
