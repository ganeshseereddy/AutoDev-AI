
import subprocess
from agents.base_agent import BaseAgent

class TesterAgent(BaseAgent):
    def execute(self, file_path, context=None):
        print(f"Tester Agent: Running tests for {file_path}")
        try:
            # Simple check for Python files
            if file_path.endswith(".py"):
                result = subprocess.run(["python3", "-m", "py_compile", file_path], capture_output=True, text=True)
                if result.returncode == 0:
                    return {"status": "success", "message": "Code compiled successfully."}
                else:
                    return {"status": "error", "error_message": result.stderr}
            else:
                return {"status": "success", "message": "Non-Python file, skipping compilation test."}
        except Exception as e:
            return {"status": "error", "error_message": str(e)}
