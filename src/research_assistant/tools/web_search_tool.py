from crewai.tools import BaseTool
from typing import Type, Optional
from pydantic import BaseModel, Field
import logging

try:
    from duckduckgo_search import DDGS
    DDGS_AVAILABLE = True
except ImportError:
    DDGS_AVAILABLE = False
    logging.warning("duckduckgo-search not installed. Web search will be limited.")

logger = logging.getLogger(__name__)


class WebSearchInput(BaseModel):
    """Input schema for WebSearchTool."""
    query: str = Field(..., description="Search query for web search (e.g., 'latest AI developments 2025')")
    max_results: int = Field(default=10, description="Maximum number of results to return (default: 10, max: 20)")
    region: str = Field(default="wt-wt", description="Region for search results (default: wt-wt for worldwide)")


class WebSearchTool(BaseTool):
    name: str = "Web Search"
    description: str = (
        "Search the web for current information, news, blog posts, and other online content. "
        "Use this tool to find recent developments, industry perspectives, and broader context "
        "beyond academic papers. Returns titles, snippets, and URLs of relevant web pages."
    )
    args_schema: Type[BaseModel] = WebSearchInput

    def _run(self, query: str, max_results: int = 10, region: str = "wt-wt") -> str:
        """
        Search the web using DuckDuckGo.
        
        Args:
            query: Search query string
            max_results: Maximum number of results to return
            region: Region code for search results
            
        Returns:
            Formatted string with search results
        """
        if not DDGS_AVAILABLE:
            return "Web search is not available. Please install duckduckgo-search package: pip install duckduckgo-search"
        
        try:
            # Limit max_results to prevent overwhelming responses
            max_results = min(max_results, 20)
            
            # Perform search
            with DDGS() as ddgs:
                results = list(ddgs.text(
                    keywords=query,
                    region=region,
                    safesearch='moderate',
                    max_results=max_results
                ))
            
            if not results:
                return f"No web results found for query: '{query}'. Try different keywords or broader search terms."
            
            # Format results
            output = f"Found {len(results)} web results for query: '{query}'\n\n"
            
            for i, result in enumerate(results, 1):
                result_text = f"""
Result {i}:
Title: {result.get('title', 'N/A')}
URL: {result.get('href', 'N/A')}
Snippet: {result.get('body', 'N/A')}
---
"""
                output += result_text
            
            return output
            
        except Exception as e:
            error_msg = f"Error performing web search: {str(e)}"
            logger.error(error_msg)
            return error_msg
