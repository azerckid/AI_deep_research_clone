import os
import re
import datetime
import logging
from pathlib import Path
from firecrawl import FirecrawlApp, ScrapeOptions

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def web_search_tool(query: str):
    """Search the web for current information using Firecrawl API
    
    Args:
        query: Search query string
        
    Returns:
        List of search results or error message
        
    Raises:
        ValueError: If query is invalid
    """
    # Input validation
    if not query or not isinstance(query, str):
        return "Error: Invalid query parameter"
    
    if len(query) > 500:
        return "Error: Query too long (max 500 characters)"
    
    # Get API key securely
    api_key = os.getenv("FIRECRAWL_API_KEY")
    if not api_key:
        logger.error("FIRECRAWL_API_KEY not found in environment variables")
        return "Error: API key not configured"
    
    try:
        app = FirecrawlApp(api_key=api_key)
        
        response = app.search(
            query=query,
            limit=2,
            scrape_options=ScrapeOptions(
                formats=["markdown"],
            ),
        )

        if not response.success:
            logger.warning(f"Search failed for query: {query[:50]}...")
            return "Error: Search request failed"

        cleaned_chunks = []

        for result in response.data:
            try:
                title = str(result.get("title", ""))[:200]  # Limit length
                url = str(result.get("url", ""))[:500]
                markdown = str(result.get("markdown", ""))[:10000]  # Prevent memory issues

                # Safer regex with timeout protection (use simple patterns)
                cleaned = markdown.replace("\\", "").replace("\n", " ").strip()
                # Remove links more safely
                cleaned = re.sub(r"\[([^\]]{0,100})\]\([^\)]{0,200}\)", r"\1", cleaned)
                cleaned = re.sub(r"https?://[^\s]{0,100}", "", cleaned)
                
                # Additional sanitization
                cleaned = cleaned[:5000]  # Limit output length

                cleaned_result = {
                    "title": title,
                    "url": url,
                    "markdown": cleaned,
                }

                cleaned_chunks.append(cleaned_result)
            except Exception as e:
                logger.error(f"Error processing search result: {str(e)}")
                continue

        return cleaned_chunks
    
    except Exception as e:
        logger.error(f"Unexpected error in web_search_tool: {str(e)}")
        return "Error: An unexpected error occurred during search"

def save_report_to_md(content: str, filename: str = "report.md") -> str:
    """Save report content to markdown file with security checks.
    
    Args:
        content: Report content to save
        filename: Output filename (default: report.md)
        
    Returns:
        Path to saved file or error message
    """
    # Input validation
    if not content or not isinstance(content, str):
        return "Error: Invalid content"
    
    if len(content) > 1_000_000:  # 1MB limit
        return "Error: Content too large"
    
    # Validate filename to prevent path traversal
    try:
        safe_filename = Path(filename).name  # Remove any path components
        if not safe_filename.endswith('.md'):
            safe_filename += '.md'
        
        # Ensure we're writing to current directory only
        output_path = Path.cwd() / safe_filename
        
        # Check if file exists and create backup
        if output_path.exists():
            backup_path = output_path.with_suffix('.md.bak')
            output_path.rename(backup_path)
            logger.info(f"Created backup: {backup_path}")
        
        # Write file with proper encoding
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        
        logger.info(f"Report saved to: {output_path}")
        return str(output_path)
    
    except PermissionError:
        return "Error: Permission denied to write file"
    except Exception as e:
        logger.error(f"Error saving report: {str(e)}")
        return "Error: Failed to save report"