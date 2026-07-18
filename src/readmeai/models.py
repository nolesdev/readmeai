from dataclasses import dataclass, field
from typing import List, Dict, Any

@dataclass
class ProjectMetadata:
    name: str = ""
    description: str = ""
    languages: Dict[str, float] = field(default_factory=dict)
    frameworks: List[str] = field(default_factory=list)
    dependencies: List[str] = field(default_factory=list)
    scripts: Dict[str, str] = field(default_factory=dict)
    license: str = "MIT"
    author: str = ""
    repo_url: str = ""
