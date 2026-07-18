import subprocess
import os

class GitInfo:
    def __init__(self, path: str):
        self.path = path

    def _run_git(self, args):
        try:
            result = subprocess.run(
                ['git'] + args,
                cwd=self.path,
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except:
            return ""

    def get_remote_url(self) -> str:
        url = self._run_git(['config', '--get', 'remote.origin.url'])
        if url.endswith('.git'):
            url = url[:-4]
        if url.startswith('git@github.com:'):
            url = url.replace('git@github.com:', 'https://github.com/')
        return url

    def get_author(self) -> str:
        return self._run_git(['config', 'user.name'])
