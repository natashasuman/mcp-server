# mcp-server

Budget Notes is a local MCP server for a student who keeps club budgets and meeting notes in one folder. The demo goal is to ask an AI app to find notes about the budget and summarize them.

See the [build guide](BUILD_GUIDE.md) for how the components fit together and what to verify at each step.

## Step 1 · Call `add` over MCP

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The MCP client starts `server.py` as a subprocess. The two processes communicate over standard input and output (`stdio`). `@mcp.tool()` registers the function with FastMCP, which uses the type hints to describe its inputs and the docstring to describe what it does. The client can then discover `add`, call it with integers such as `2` and `3`, and receive `5`.

To try it in an MCP client, configure a local stdio server with the absolute path to `.venv\Scripts\python.exe` as the command and the absolute path to `server.py` as its sole argument. The first milestone covers the MCP connection and arithmetic tool. The workspace folder and file tools begin in step 2.
