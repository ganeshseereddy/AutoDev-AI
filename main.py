import os
import shutil
from agents.orchestrator_agent import OrchestratorAgent
from agents.planner_agent import PlannerAgent
from agents.architect_agent import ArchitectAgent
from agents.file_discovery_agent import FileDiscoveryAgent
from agents.python_agent import PythonAgent
from agents.documentation_agent import DocumentationAgent
from agents.requirements_agent import RequirementsAgent
from agents.config_agent import ConfigAgent
from agents.tester_agent import TesterAgent
from agents.debugger_agent import DebuggerAgent
from ollama_handler import OllamaHandler

class AutoDevAI:
    def __init__(self):
        self.ollama = OllamaHandler()
        self.orchestrator = OrchestratorAgent(self.ollama)
        self.planner = PlannerAgent(self.ollama)
        self.architect = ArchitectAgent(self.ollama)
        self.file_discovery = FileDiscoveryAgent(self.ollama)
        self.python_agent = PythonAgent(self.ollama)
        self.documentation_agent = DocumentationAgent(self.ollama)
        self.requirements_agent = RequirementsAgent(self.ollama)
        self.config_agent = ConfigAgent(self.ollama)
        self.tester_agent = TesterAgent(self.ollama)
        self.debugger_agent = DebuggerAgent(self.ollama)
        self.project_files = {}
        self.base_dir = os.getcwd()

    def create_project_structure(self, architecture):
        project_name = architecture["project_name"].replace(" ", "_")
        project_path = os.path.join(self.base_dir, project_name)
        
        if os.path.exists(project_path):
            shutil.rmtree(project_path)
        os.makedirs(project_path)
        
        for folder in architecture["folders"]:
            folder_path = os.path.join(project_path, folder)
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)
        
        print(f"Created project directory: {project_path}")
        return project_path

    def run(self, user_request):
        print("\n--- AutoDev AI Project Generation Started ---")

        # Phase 1: Orchestration and Planning
        orchestrator_output = self.orchestrator.execute(user_request)
        planner_output = self.planner.execute(orchestrator_output["request"])
        
        # Phase 2: Architecture and File Discovery
        architect_output = self.architect.execute(planner_output["plan"])
        project_path = self.create_project_structure(architect_output["architecture"])
        file_discovery_output = self.file_discovery.execute(architect_output["architecture"])

        # Phase 3: File Generation
        for file_path_rel in file_discovery_output["files_to_create"]:
            if file_path_rel.endswith("/"):
                continue

            file_content = ""
            if file_path_rel.endswith(".py"):
                agent_output = self.python_agent.execute(file_path_rel, architect_output["architecture"]["files"].get(file_path_rel, ""))
                file_content = agent_output["content"]
            elif file_path_rel == "README.md":
                agent_output = self.documentation_agent.execute(architect_output["architecture"]["project_name"])
                file_content = agent_output["content"]
            elif file_path_rel == "requirements.txt":
                agent_output = self.requirements_agent.execute()
                file_content = agent_output["content"]
            elif file_path_rel == ".env":
                agent_output = self.config_agent.execute()
                file_content = agent_output["content"]
            else:
                file_content = f"# Generated file: {file_path_rel}\n"

            full_file_path = os.path.join(project_path, file_path_rel)
            os.makedirs(os.path.dirname(full_file_path), exist_ok=True)
            
            with open(full_file_path, "w") as f:
                f.write(file_content)
            
            print(f"Generated file: {file_path_rel}")

            # Phase 4: Testing and Debugging
            if file_path_rel.endswith(".py"):
                test_result = self.tester_agent.execute(full_file_path)
                if test_result["status"] == "error":
                    print(f"Test failed for {file_path_rel}: {test_result['error_message']}")
                    debugger_output = self.debugger_agent.execute(full_file_path, test_result["error_message"])
                    with open(full_file_path, "w") as f:
                        f.write(debugger_output["fixed_content"])
                    print(f"Debugger fixed {file_path_rel}")

        print("\n--- AutoDev AI Project Generation Finished ---")
        return project_path

if __name__ == "__main__":
    autodev = AutoDevAI()
    autodev.run("Build a Python Calculator Application")