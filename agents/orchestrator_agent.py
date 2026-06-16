
from agents.base_agent import BaseAgent

class OrchestratorAgent(BaseAgent):
    def execute(self, user_request, context=None):
        print(f"Orchestrator: Received request - {user_request}")
        # In a real scenario, this would involve calling other agents sequentially or in parallel
        # For now, we'll just pass the request along to the planner.
        return {"next_agent": "planner", "request": user_request}
