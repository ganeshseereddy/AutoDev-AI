
from agents.base_agent import BaseAgent

class FileDiscoveryAgent(BaseAgent):
    def execute(self, architecture, context=None):
        print(f"File Discovery: Identifying files based on architecture - {architecture}")
        files_to_create = []
        for folder in architecture["folders"]:
            files_to_create.append(f"{folder}/") # Representing a folder
        for file_path, description in architecture["files"].items():
            files_to_create.append(file_path)
        return {"next_agent": "code_generation", "files_to_create": files_to_create, "architecture": architecture}
