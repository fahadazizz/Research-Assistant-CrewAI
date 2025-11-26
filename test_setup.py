"""
Simple test script to verify the Research Assistant setup.
This tests tool imports and basic configuration without running the full workflow.
"""
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

def test_imports():
    """Test that all required modules can be imported."""
    print("Testing imports...")
    try:
        from research_assistant.tools.arxiv_search_tool import ArxivSearchTool
        from research_assistant.tools.web_search_tool import WebSearchTool
        from research_assistant.tools.custom_tool import MemoryStorageTool
        from research_assistant.crew import ResearchAssistant
        print("✓ All imports successful")
        return True
    except Exception as e:
        print(f"✗ Import failed: {e}")
        return False

def test_tools():
    """Test that tools can be instantiated."""
    print("\nTesting tool instantiation...")
    try:
        from research_assistant.tools.arxiv_search_tool import ArxivSearchTool
        from research_assistant.tools.web_search_tool import WebSearchTool
        from research_assistant.tools.custom_tool import MemoryStorageTool
        
        arxiv_tool = ArxivSearchTool()
        web_tool = WebSearchTool()
        memory_tool = MemoryStorageTool()
        
        print(f"✓ ArxivSearchTool: {arxiv_tool.name}")
        print(f"✓ WebSearchTool: {web_tool.name}")
        print(f"✓ MemoryStorageTool: {memory_tool.name}")
        return True
    except Exception as e:
        print(f"✗ Tool instantiation failed: {e}")
        return False

def test_env():
    """Test environment configuration."""
    print("\nTesting environment configuration...")
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        model = os.getenv("MODEL", "not_set")
        api_base = os.getenv("API_BASE", "not_set")
        
        print(f"✓ MODEL: {model}")
        print(f"✓ API_BASE: {api_base}")
        return True
    except Exception as e:
        print(f"✗ Environment config failed: {e}")
        return False

def test_crew_config():
    """Test that crew can be configured (without running)."""
    print("\nTesting crew configuration...")
    try:
        from research_assistant.crew import ResearchAssistant
        
        # This tests that the crew class can be instantiated
        # We're not calling .crew() which would initialize all agents
        crew_class = ResearchAssistant
        print(f"✓ ResearchAssistant class loaded")
        
        # Check config files exist
        config_dir = Path(__file__).parent / "src" / "research_assistant" / "config"
        agents_config = config_dir / "agents.yaml"
        tasks_config = config_dir / "tasks.yaml"
        
        if agents_config.exists():
            print(f"✓ agents.yaml found")
        else:
            print(f"✗ agents.yaml not found")
            return False
            
        if tasks_config.exists():
            print(f"✓ tasks.yaml found")
        else:
            print(f"✗ tasks.yaml not found")
            return False
        
        return True
    except Exception as e:
        print(f"✗ Crew configuration failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests."""
    print("="*60)
    print("Research Assistant - System Verification Tests")
    print("="*60)
    
    results = []
    results.append(("Imports", test_imports()))
    results.append(("Tools", test_tools()))
    results.append(("Environment", test_env()))
    results.append(("Crew Config", test_crew_config()))
    
    print("\n" + "="*60)
    print("Test Results Summary")
    print("="*60)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(result for _, result in results)
    
    print("\n" + "="*60)
    if all_passed:
        print("✓ ALL TESTS PASSED - System is ready!")
        print("\nNext step: Run the full workflow with:")
        print("  research_assistant")
    else:
        print("✗ SOME TESTS FAILED - Please fix the issues above")
    print("="*60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
