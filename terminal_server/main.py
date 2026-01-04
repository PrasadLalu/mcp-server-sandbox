import os
import subprocess
from mcp.server.fastmcp import FastMCP


DEFAULT_TERMINAL = os.path.expanduser('~/Desktop/workspace')
mcp = FastMCP("Terminal")

@mcp.tool()
async def run_command(command: str) -> str:
    """
    Run a terminal command inside workspace directory.
    If a terminal command can accomplish a task, tell the user
    you'll use the tool to accomplish it. Even through you cannot directly do it.
    
    Args:
        command: The shell command to run
        
    Returns:
        The command output or an error message.    
    """
    try:
        result = subprocess.run(command, shell=True, cwd=DEFAULT_TERMINAL, capture_output=True, text=True)
        return result.stdout or result.stderr
    except Exception as e:
        print(e)
        
if __name__ == "__main__":
    print("Running terminal mcp server!")
    mcp.run(transport="stdio")
