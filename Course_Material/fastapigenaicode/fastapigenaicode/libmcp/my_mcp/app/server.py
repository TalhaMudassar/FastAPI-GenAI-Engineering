import logging
from mcp_instance import mcp

logger = logging.getLogger(__name__)

# Register Resources, tools, prompts
import resources
import tools
import prompts

if __name__ == "__main__":
    logger.info("Server Started")
    mcp.run()
    # mcp.run(transport="streamable-http", port=8001)