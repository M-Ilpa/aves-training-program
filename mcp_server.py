from mcp.server.fastmcp import FastMCP
from tools.sql_reflection import run_sql_reflection
from tools.check_website_health import check_website_health
from tools.get_current_time_in_timezone import get_current_time_in_timezone
from tools.ask_qwen import ask_qwen

mcp = FastMCP("my-tools")


@mcp.tool()
def ping_server(note: str = "ok") -> str:
    return f"MCP server alive: {note}"


@mcp.tool()
def sql_reflection(question: str) -> str:
    """Answer a question about products.db, refining the query once."""
    return run_sql_reflection(question)


@mcp.tool()
def website_health(url: str) -> str:
    """Report TLS certificate and security headers for a URL."""
    return check_website_health(url)


@mcp.tool()
def current_time(timezone: str) -> str:
    """Return the current time in a timezone like Europe/Paris."""
    return get_current_time_in_timezone(timezone)


@mcp.tool()
def qwen(prompt: str) -> str:
    """Ask the local Ollama Qwen model."""
    return ask_qwen(prompt)


if __name__ == "__main__":
    mcp.run(transport="stdio")
