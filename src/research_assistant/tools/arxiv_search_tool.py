from crewai.tools import BaseTool
from typing import Type, List, Dict, Any
from pydantic import BaseModel, Field
import arxiv
import logging

logger = logging.getLogger(__name__)


class ArxivSearchInput(BaseModel):
    """Input schema for ArxivSearchTool."""
    query: str = Field(..., description="Search query for arXiv papers (e.g., 'chain of thought prompting', 'retrieval augmented generation')")
    max_results: int = Field(default=10, description="Maximum number of results to return (default: 10, max: 50)")
    categories: List[str] = Field(
        default=["cs.AI", "cs.LG", "cs.CL", "stat.ML"],
        description="arXiv categories to filter by (default: cs.AI, cs.LG, cs.CL, stat.ML)"
    )


class ArxivSearchTool(BaseTool):
    name: str = "arXiv Research Paper Search"
    description: str = (
        "Search arXiv for academic research papers in AI, Machine Learning, "
        "Computational Linguistics, and Statistics. Returns paper titles, abstracts, "
        "authors, publication dates, and URLs. Use this tool to find authoritative "
        "academic sources for research on AI, Agentic AI, LLMs, Generative AI, and ML topics."
    )
    args_schema: Type[BaseModel] = ArxivSearchInput

    def _run(self, query: str, max_results: int = 10, categories: List[str] = None) -> str:
        """
        Search arXiv for papers matching the query.
        
        Args:
            query: Search query string
            max_results: Maximum number of results to return
            categories: List of arXiv categories to filter by
            
        Returns:
            Formatted string with paper information
        """
        try:
            # Limit max_results to prevent overwhelming responses
            max_results = min(max_results, 50)
            
            # Default categories if none provided
            if categories is None:
                categories = ["cs.AI", "cs.LG", "cs.CL", "stat.ML"]
            
            # Build category filter
            category_filter = " OR ".join([f"cat:{cat}" for cat in categories])
            
            # Create search query
            search = arxiv.Search(
                query=query,
                max_results=max_results,
                sort_by=arxiv.SortCriterion.Relevance,
                sort_order=arxiv.SortOrder.Descending
            )
            
            # Fetch results
            results = []
            for i, paper in enumerate(search.results(), 1):
                # Extract key information
                paper_info = {
                    "title": paper.title,
                    "authors": ", ".join([author.name for author in paper.authors]),
                    "published": paper.published.strftime("%Y-%m-%d"),
                    "summary": paper.summary.replace("\n", " ")[:500] + "..." if len(paper.summary) > 500 else paper.summary.replace("\n", " "),
                    "url": paper.entry_id,
                    "categories": ", ".join(paper.categories)
                }
                
                # Format result
                result_text = f"""
Paper {i}:
Title: {paper_info['title']}
Authors: {paper_info['authors']}
Published: {paper_info['published']}
Categories: {paper_info['categories']}
Summary: {paper_info['summary']}
URL: {paper_info['url']}
---
"""
                results.append(result_text)
            
            if not results:
                return f"No papers found for query: '{query}'. Try different keywords or broader search terms."
            
            # Combine all results
            output = f"Found {len(results)} arXiv papers for query: '{query}'\n\n"
            output += "\n".join(results)
            
            return output
            
        except Exception as e:
            error_msg = f"Error searching arXiv: {str(e)}"
            logger.error(error_msg)
            return error_msg
