
from agents.base_agent import BaseAgent

class ConfigAgent(BaseAgent):
    def execute(self, context=None):
        print("Config Agent: Generating .env file")
        env_content = "OPENAI_API_KEY=your_openai_api_key_here\nOLLAMA_HOST=http://localhost:11434\n"
        return {"file_path": ".env", "content": env_content}
