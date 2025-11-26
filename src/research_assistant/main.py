#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from research_assistant.crew import ResearchAssistant

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew with a research query.
    """
    # Example research queries - users can modify this
    inputs = {
        'topic': 'Chain-of-Thought prompting techniques and their limitations in large language models',
        'current_year': str(datetime.now().year)
    }
    
    print(f"\n{'='*80}")
    print(f"Research Assistant - Multi-Agent AI Research System")
    print(f"{'='*80}")
    print(f"\nResearch Topic: {inputs['topic']}")
    print(f"Current Year: {inputs['current_year']}")
    print(f"\n{'='*80}\n")
    print("Starting research workflow...")
    print("This will execute 6 agents sequentially:")
    print("  1. Planning Agent - Create research plan")
    print("  2. Web Search Agent - Find online content")
    print("  3. Paper Retrieval Agent - Find academic papers")
    print("  4. Reasoning Agent - Analyze and synthesize")
    print("  5. Critique Agent - Quality assurance")
    print("  6. Synthesis Agent - Generate final report")
    print(f"\n{'='*80}\n")

    try:
        result = ResearchAssistant().crew().kickoff(inputs=inputs)
        print(f"\n{'='*80}")
        print("Research completed successfully!")
        print(f"{'='*80}\n")
        print(f"Final report saved to: research_report.md")
        return result
    except Exception as e:
        print(f"\n{'='*80}")
        print(f"ERROR: An error occurred while running the crew")
        print(f"{'='*80}\n")
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        ResearchAssistant().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        ResearchAssistant().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        ResearchAssistant().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = ResearchAssistant().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")
