from crewai.tools import BaseTool
from typing import Type, Dict, List, Any
from pydantic import BaseModel, Field, ConfigDict
import json
import os
from pathlib import Path


class MemoryStorageInput(BaseModel):
    """Input schema for MemoryStorageTool."""
    action: str = Field(..., description="Action to perform: 'store' or 'retrieve'")
    key: str = Field(..., description="Key for storing/retrieving information")
    value: str = Field(default="", description="Value to store (only for 'store' action)")


class MemoryStorageTool(BaseTool):
    name: str = "Research Memory Storage"
    description: str = (
        "Store and retrieve important research insights, key findings, and entity relationships. "
        "Use 'store' action to save information with a key, and 'retrieve' action to get previously stored information. "
        "This helps maintain context across the research workflow and prevents hallucinations by referencing stored facts."
    )
    args_schema: Type[BaseModel] = MemoryStorageInput
    
    # Allow arbitrary types for compatibility
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    def _get_memory_file(self) -> Path:
        """Get the memory file path."""
        # Navigate up from tools directory to project root
        tools_dir = Path(__file__).parent
        project_root = tools_dir.parent.parent.parent
        memory_dir = project_root / "knowledge" / "memory"
        memory_dir.mkdir(parents=True, exist_ok=True)
        return memory_dir / "research_memory.json"

    def _load_memory(self) -> Dict[str, Any]:
        """Load memory from file."""
        memory_file = self._get_memory_file()
        try:
            if memory_file.exists():
                with open(memory_file, 'r') as f:
                    return json.load(f)
            else:
                return {}
        except Exception:
            return {}

    def _save_memory(self, memory: Dict[str, Any]) -> None:
        """Save memory to file."""
        memory_file = self._get_memory_file()
        with open(memory_file, 'w') as f:
            json.dump(memory, f, indent=2)

    def _run(self, action: str, key: str, value: str = "") -> str:
        """
        Store or retrieve information from memory.
        
        Args:
            action: 'store' or 'retrieve'
            key: Key for the information
            value: Value to store (only for 'store' action)
            
        Returns:
            Success message or retrieved value
        """
        try:
            memory = self._load_memory()
            
            if action.lower() == "store":
                if not value:
                    return "Error: 'value' is required for 'store' action."
                
                memory[key] = value
                self._save_memory(memory)
                return f"Successfully stored information under key: '{key}'"
            
            elif action.lower() == "retrieve":
                if key in memory:
                    return f"Retrieved information for key '{key}':\n{memory[key]}"
                else:
                    available_keys = list(memory.keys())
                    return f"No information found for key: '{key}'. Available keys: {available_keys}"
            
            else:
                return f"Invalid action: '{action}'. Use 'store' or 'retrieve'."
                
        except Exception as e:
            return f"Error in memory operation: {str(e)}"
