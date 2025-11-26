# Research Assistant - Multi-Agent AI Research System

A sophisticated AI research assistant built with CrewAI that orchestrates 6 specialized agents to perform comprehensive research on AI, Agentic AI, Machine Learning, and Generative AI topics.

## 🎯 Features

- **6 Specialized Agents** working in orchestrated workflow
- **Anti-Hallucination Architecture** with citation requirements and critique validation
- **Persistent Memory** using CrewAI's long-term and entity memory
- **Academic Research** via arXiv integration
- **Web Research** via DuckDuckGo search
- **Ollama Integration** for local LLM deployment
- **Comprehensive Output** with proper citations and structured reports

## 🏗️ Architecture

The system uses a sequential 6-agent workflow:

```mermaid
graph TD
    A[Planning Agent] --> B[Web Search Agent]
    A --> C[Paper Retrieval Agent]
    B --> D[Reasoning Agent]
    C --> D
    D --> E[Critique Agent]
    E --> F[Synthesis Agent]
    F --> G[Final Report]
```

### Agent Roles

1. **Planning Agent**: Creates structured research plans with objectives, search strategies, and evaluation criteria
2. **Web Search Agent**: Finds current online content, blog posts, news, and industry perspectives
3. **Paper Retrieval Agent**: Searches arXiv for academic papers in AI/ML domains
4. **Reasoning Agent**: Performs deep analysis, synthesizes insights, compares sources, detects flaws
5. **Critique Agent**: Validates reasoning for accuracy, citations, and hallucinations
6. **Synthesis Agent**: Produces final comprehensive report with validated insights

## 📋 Prerequisites

- Python 3.10-3.13
- [Ollama](https://ollama.ai) running locally or accessible via API
- `kimi-k2-thinking` model installed in Ollama (or modify `.env` for different model)

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd /Volumes/DataDrive/my_AGENTS_AND_MCP/research_assistant
uv sync
```

Or using pip:
```bash
pip install -e .
```

### 2. Configure Ollama

Install and start Ollama:
```bash
# Install Ollama from https://ollama.ai
# Pull the model
ollama pull kimi-k2-thinking
```

Check the model is available:
```bash
ollama list
```

### 3. Configure Environment

The `.env` file is already configured:
```bash
MODEL=ollama/kimi-k2-thinking
API_BASE=http://localhost:11434
```

If your Ollama is on a different endpoint, update `API_BASE`.

### 4. Run Research Assistant

```bash
research_assistant
```

Or:
```bash
python -m research_assistant.main
```

### 5. Customize Your Query

Edit `src/research_assistant/main.py` and modify the `topic`:

```python
inputs = {
    'topic': 'Your research question here',
    'current_year': str(datetime.now().year)
}
```

**Example Topics:**
- "Chain-of-Thought prompting techniques and their limitations in large language models"
- "Recent advances in Retrieval Augmented Generation (RAG) and their practical challenges"
- "Agentic AI architectures: comparing ReAct, Plan-and-Solve, and AutoGPT approaches"
- "Ethical considerations in deploying large language models in production systems"

## 📁 Project Structure

```
research_assistant/
├── src/research_assistant/
│   ├── config/
│   │   ├── agents.yaml          # 6 agent definitions
│   │   └── tasks.yaml           # 6 task definitions
│   ├── tools/
│   │   ├── arxiv_search_tool.py    # Academic paper search
│   │   ├── web_search_tool.py      # Web content search
│   │   └── custom_tool.py          # Memory storage tool
│   ├── crew.py                  # Main crew orchestration
│   └── main.py                  # Entry point
├── knowledge/
│   └── memory/                  # Persistent memory storage
├── prompts_guide.md             # Context engineering best practices
├── .env                         # Environment configuration
└── pyproject.toml              # Dependencies
```

## 🔧 Advanced Configuration

### Using Different Ollama Models

Edit `.env`:
```bash
MODEL=ollama/llama3.1
# or
MODEL=ollama/mistral
# or
MODEL=ollama/qwen2.5
```

### Customizing Agent Behavior

Edit `src/research_assistant/config/agents.yaml` to modify:
- Agent roles and goals
- Backstories (influences agent behavior)
- Verbosity settings

### Customizing Workflow

Edit `src/research_assistant/config/tasks.yaml` to modify:
- Task descriptions and requirements
- Expected output formats
- Context dependencies between tasks

### Memory Configuration

The system uses CrewAI's built-in memory:
- **Short-term memory**: Conversation context (automatic)
- **Long-term memory**: Persistent knowledge across sessions (enabled)
- **Entity memory**: Tracking concepts and relationships (enabled)

Memory is stored in `knowledge/memory/research_memory.json`.

## 📊 Output

The system generates `research_report.md` with:

1. **Overview**: Executive summary of findings
2. **Key Findings**: Main insights organized by theme
3. **Detailed Analysis**: In-depth exploration with evidence
4. **Limitations and Challenges**: Known issues and gaps
5. **Implications**: What the findings mean
6. **References**: All sources cited with proper formatting

## 🛡️ Anti-Hallucination Measures

The system implements multiple layers of validation:

1. **Citation Requirements**: Every claim must cite sources
2. **Source Grounding**: Reasoning agent references specific sources
3. **Critique Validation**: Dedicated agent checks for unsupported claims
4. **Uncertainty Marking**: Distinguish facts from speculation
5. **Memory Storage**: Explicit tracking of verified insights

See `prompts_guide.md` for detailed context engineering practices.

## 🎓 Best Practices

### Writing Effective Queries

✅ **Good**: "Chain-of-Thought prompting techniques and their limitations in large language models"
- Specific technique
- Asks for critical analysis (limitations)

❌ **Poor**: "AI"
- Too broad
- No clear focus

### Tips for Better Results

1. **Be Specific**: Mention specific techniques, models, or aspects
2. **Request Critical Analysis**: Use words like "limitations", "challenges", "trade-offs"
3. **Define Scope**: Specify time frames or domains
4. **Ask for Comparisons**: "Compare X and Y" yields richer insights

## 🧪 Testing

### Basic Workflow Test

```bash
research_assistant
```

Expected: All 6 agents execute sequentially, producing `research_report.md`.

### Check Ollama Connection

```bash
curl http://localhost:11434/api/tags
```

Should return list of available models including `kimi-k2-thinking`.

## 📚 Additional Resources

- [CrewAI Documentation](https://docs.crewai.com/)
- [Ollama Documentation](https://ollama.ai/docs)
- [prompts_guide.md](./prompts_guide.md) - Context engineering best practices
- [arXiv API](https://arxiv.org/help/api/) - Academic paper search

## 🔍 Troubleshooting

### "Ollama connection failed"
- Verify Ollama is running: `ollama list`
- Check `API_BASE` in `.env` matches Ollama endpoint
- Test connection: `curl http://localhost:11434/api/tags`

### "No papers found" or "No web results"
- Ensure internet connection is active
- Try broader search terms
- Check if arXiv is accessible: https://arxiv.org

### "Memory file errors"
- Check `knowledge/memory/` directory exists and is writable
- Delete `research_memory.json` to reset memory

### Agent produces generic/poor output
- Verify correct Ollama model is loaded
- Check model has sufficient context window
- Review agent prompts in `config/agents.yaml` and `config/tasks.yaml`

## 🤝 Contributing

To extend the system:

1. **Add New Tools**: Create new tools in `src/research_assistant/tools/`
2. **Add New Agents**: Define in `config/agents.yaml` and wire in `crew.py`
3. **Modify Workflow**: Update `config/tasks.yaml` to change task sequence
4. **Add Knowledge Sources**: Place documents in `knowledge/` directory

## 📝 License

This project uses CrewAI which is licensed under MIT. See CrewAI documentation for details.

## 🙏 Acknowledgments

- Built with [CrewAI](https://crewai.com/)
- Powered by [Ollama](https://ollama.ai)
- Academic search via [arXiv](https://arxiv.org)
- Web search via [DuckDuckGo](https://duckduckgo.com)
