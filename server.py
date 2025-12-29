"""
Research Memory MCP Server

A custom MCP server for storing and retrieving research notes,
paper summaries, and findings for PhD research.

Run with: uvx mcp run server.py
"""

from mcp.server.fastmcp import FastMCP
from memory_store import MemoryStore
from datetime import datetime

# Create the MCP server
mcp = FastMCP("Research Memory", json_response=True)

# Initialize the memory store
memory_store = MemoryStore()


@mcp.tool()
def add_memory(content: str, source: str = "", tags: str = "") -> dict:
    """
    Add a new memory to the research knowledge base.
    
    Args:
        content: The text content of the memory (e.g., paper summary, finding, note).
        source: Optional source reference (e.g., arXiv:2512.20605, DOI, URL).
        tags: Optional comma-separated tags (e.g., "quantum_control,drl,safety").
    
    Returns:
        A dictionary containing the new memory's ID.
    """
    metadata = {
        "source": source,
        "tags": [t.strip() for t in tags.split(",") if t.strip()],
        "timestamp": datetime.now().isoformat()
    }
    memory_id = memory_store.add_memory(content, metadata)
    return {"memory_id": memory_id, "status": "success"}


@mcp.tool()
def search_memory(query: str, top_k: int = 5) -> dict:
    """
    Search for relevant memories in the knowledge base using semantic similarity.
    
    Args:
        query: The search query (natural language).
        top_k: The number of results to return (default: 5).
    
    Returns:
        A list of the most relevant memories.
    """
    results = memory_store.search_memory(query, top_k)
    return {"results": results, "count": len(results)}


@mcp.tool()
def get_all_memories() -> dict:
    """
    Retrieve all memories currently stored in the knowledge base.
    
    Returns:
        A list of all memories.
    """
    memories = memory_store.get_all_memories()
    return {"memories": memories, "count": len(memories)}


@mcp.tool()
def delete_memory(memory_id: str) -> dict:
    """
    Delete a specific memory from the knowledge base.
    
    Args:
        memory_id: The unique ID of the memory to delete.
    
    Returns:
        A dictionary indicating success or failure.
    """
    success = memory_store.delete_memory(memory_id)
    return {"success": success, "memory_id": memory_id}


# Run the server with stdio transport (for MCP clients)
if __name__ == "__main__":
    mcp.run()
