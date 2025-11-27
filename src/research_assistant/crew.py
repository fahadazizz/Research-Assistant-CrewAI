from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
import os
from dotenv import load_dotenv

# Import custom tools
from research_assistant.tools.arxiv_search_tool import ArxivSearchTool
from research_assistant.tools.web_search_tool import WebSearchTool
from research_assistant.tools.custom_tool import MemoryStorageTool

# Load environment variables
load_dotenv()

# Ollama LLM configuration
def get_ollama_llm():
    """Configure and return Ollama LLM instance."""
    model = os.getenv("MODEL", "ollama/kimi-k2-thinking")
    api_base = os.getenv("API_BASE", "http://localhost:11434")
    
    return LLM(
        model=model,
        base_url=api_base,
        temperature=0.7
    )


@CrewBase
class ResearchAssistant():
    """ResearchAssistant crew - Multi-agent AI research system"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # Initialize tools
    arxiv_tool = ArxivSearchTool()
    web_search_tool = WebSearchTool()
    memory_tool = MemoryStorageTool()
    
    @agent
    def planning_agent(self) -> Agent:
        """Agent responsible for creating comprehensive research plans."""
        return Agent(
            config=self.agents_config['planning_agent'], # type: ignore[index]
            tools=[self.memory_tool],
            llm=get_ollama_llm(),
            verbose=True
        )

    @agent
    def web_search_agent(self) -> Agent:
        """Agent responsible for web searches."""
        return Agent(
            config=self.agents_config['web_search_agent'], # type: ignore[index]
            tools=[self.web_search_tool, self.memory_tool],
            llm=get_ollama_llm(),
            verbose=True
        )

    @agent
    def paper_retrieval_agent(self) -> Agent:
        """Agent responsible for academic paper retrieval."""
        return Agent(
            config=self.agents_config['paper_retrieval_agent'], # type: ignore[index]
            tools=[self.arxiv_tool, self.memory_tool],
            llm=get_ollama_llm(),
            verbose=True
        )

    @agent
    def reasoning_agent(self) -> Agent:
        """Agent responsible for deep analysis and reasoning."""
        return Agent(
            config=self.agents_config['reasoning_agent'], # type: ignore[index]
            tools=[self.memory_tool],
            llm=get_ollama_llm(),
            verbose=True
        )

    @agent
    def critique_agent(self) -> Agent:
        """Agent responsible for quality assurance and anti-hallucination."""
        return Agent(
            config=self.agents_config['critique_agent'], # type: ignore[index]
            tools=[self.memory_tool],
            llm=get_ollama_llm(),
            verbose=True
        )

    @agent
    def synthesis_agent(self) -> Agent:
        """Agent responsible for final report synthesis."""
        return Agent(
            config=self.agents_config['synthesis_agent'], # type: ignore[index]
            tools=[self.memory_tool],
            llm=get_ollama_llm(),
            verbose=True
        )

    # Task definitions
    @task
    def planning_task(self) -> Task:
        """Task for creating the research plan."""
        return Task(
            config=self.tasks_config['planning_task'], # type: ignore[index]
        )

    @task
    def web_search_task(self) -> Task:
        """Task for web searching."""
        return Task(
            config=self.tasks_config['web_search_task'], # type: ignore[index]
        )

    @task
    def paper_search_task(self) -> Task:
        """Task for academic paper searching."""
        return Task(
            config=self.tasks_config['paper_search_task'], # type: ignore[index]
        )

    @task
    def reasoning_task(self) -> Task:
        """Task for deep reasoning and analysis."""
        return Task(
            config=self.tasks_config['reasoning_task'], # type: ignore[index]
        )

    @task
    def critique_task(self) -> Task:
        """Task for critiquing and quality assurance."""
        return Task(
            config=self.tasks_config['critique_task'], # type: ignore[index]
        )

    @task
    def synthesis_task(self) -> Task:
        """Task for final synthesis."""
        return Task(
            config=self.tasks_config['synthesis_task'], # type: ignore[index]
            output_file='research_report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the ResearchAssistant crew with all agents and tasks."""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        # Hack: Temporarily unset MODEL env var to prevent CrewAI from using it for embeddings
        # This seems to be a bug/behavior in CrewAI 1.6.0 where MODEL overrides embedder config
        original_model = os.environ.get("MODEL")
        if original_model:
            del os.environ["MODEL"]

        try:
            return Crew(
                agents=self.agents,  # Automatically created by the @agent decorator
                tasks=self.tasks,    # Automatically created by the @task decorator
                process=Process.sequential,  # Sequential process for logical workflow
                verbose=True,
                # racing=True
                memory=True,  # Enable memory for the crew
                # Memory configuration for anti-hallucination
                # CrewAI will automatically use short-term, long-term, and entity memory
                embedder={
                    "provider": "openai",
                    "config": {
                        "model": os.getenv("EMBEDDING_MODEL", "bge-m3:latest"),
                        "api_base": os.getenv("API_BASE", "http://localhost:11434") + "/v1",
                        "api_key": "NA",
                    }
                },
            )
        finally:
            if original_model:
                os.environ["MODEL"] = original_model
