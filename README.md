
# AutoDev AI – Multi-Agent Autonomous Software Engineering System

AutoDev AI is a project designed to automate software engineering tasks using a multi-agent system powered by local LLMs (like Llama 3 via Ollama).

## Features

- **Multi-Agent Architecture**: Specialized agents for planning, architecture, coding, documentation, and testing.
- **Self-Healing**: Automatic error detection and debugging.
- **Streamlit UI**: Easy-to-use interface for describing and building projects.
- **Local Execution**: Works entirely offline using Ollama.

## Project Structure

- `app.py`: Streamlit UI.
- `main.py`: Core logic and agent orchestration.
- `agents/`: Directory containing all specialized agents.
- `ollama_handler.py`: Interface for interacting with Ollama.
- `requirements.txt`: Project dependencies.

## How to Run

1. **Install Ollama**: Follow instructions at [ollama.com](https://ollama.com/).
2. **Pull Llama 3**: Run `ollama pull llama3`.
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the App**:
   ```bash
   streamlit run app.py
   ```

## Usage

1. Enter a project description in the Streamlit UI.
2. Click "Build Project".
3. Monitor the progress in the live log.
4. Download the generated ZIP file containing your complete project.
