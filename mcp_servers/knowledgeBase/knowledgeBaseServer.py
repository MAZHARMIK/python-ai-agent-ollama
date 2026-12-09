from fastmcp import FastMCP
from rag import search
import logging

logger = logging.getLogger(__name__)

mcp = FastMCP("Knowledge Base Server")


@mcp.tool()
def search_knowledge_base(query: str):
    """Searches the Zorvex Technologies company knowledge base: leave, medical, HR, hiring, tech, incident reports and travel expense policies. Use it for any question about company policies or documents. Returns the most relevant passages with their source."""
    results = search(query, top_k=2)

    logger.info(f"Knowledge base search: {query}")
    for r in results:
        logger.info(f"{r['score']:.2f} - {r['source']} #{r['chunk_id']}")

    blocks = []
    for r in results:
        sourceFileName = r['source']
        chunkId        = r['chunk_id']
        chunkText      = r['text']

        header = f"[{sourceFileName} #{chunkId}]"
        block  = f"{header}\n{chunkText}"
        blocks.append(block)

    return "\n\n".join(blocks)

mcp.run(show_banner=False)
