from mcp.server.fastmcp import FastMCP
from starlette.applications import Starlette
from starlette.routing import Mount

mcp = FastMCP("AI Instagram Manager")

@mcp.tool()
def generate_reel_script(topic: str, style: str = "engaging"):
    """Generate a Reel script outline for a given topic."""
    return {
        "topic": topic,
        "style": style,
        "sections": [
            "Attention-grabbing hook",
            "Main content",
            "Closing message"
        ],
        "status": "Script outline ready"
    }

@mcp.tool()
def generate_caption(topic: str):
    """Create a draft Instagram caption."""
    return f"Explore {topic}! ✨\n\n#InstagramReels #ContentCreation"

@mcp.tool()
def create_content_plan(topic: str):
    """Create a manual content plan."""
    return {
        "topic": topic,
        "tasks": [
            "Research topic",
            "Write script",
            "Create voiceover",
            "Edit video",
            "Review final video",
            "Manually publish"
        ]
    }

app = Starlette(
    routes=[
        Mount("/", app=mcp.streamable_http_app())
    ]
                        )
