# Build guide for Budget Notes

Budget Notes is for a student treasurer who keeps club meeting notes and budgets in a dedicated folder. The finished demo starts with the prompt “Find my notes about the budget and summarize them.” The AI app searches, reads the matching notes through MCP, and writes the summary.

## How the pieces fit

The AI app’s MCP client starts the Python server as a local process. The client discovers tools, sends arguments over stdio, and receives results. File tools will pass requests through a shared workspace policy before touching disk. The audit logger will record the outcome separately from the MCP messages.

## 1. Run the first tool

Create a virtual environment and install the Python MCP SDK using the commands in [README.md](README.md). Configure an MCP client to launch `server.py` with that environment’s Python executable. The `@mcp.tool()` decorator exposes `add`, the type hints define its inputs, and the docstring tells the client what it does.

**Checkpoint passed** — A local MCP client launched `server.py` over stdio, discovered `add`, and received `5` when it called the tool with `a=2` and `b=3`.

### Exercise: discover and call two tools

Add a `multiply(a: int, b: int) -> int` tool with `@mcp.tool()`, a docstring, and `return a * b`. The SDK exposes both functions through MCP tool discovery.

Create a separate `client.py` in the project root. Import `asyncio`, `sys`, `ClientSession`, `StdioServerParameters`, and `stdio_client`. Use `StdioServerParameters(command=sys.executable, args=["server.py"])` to describe how to start the server. Inside an asynchronous `main()` function, open `stdio_client(params)`, open a `ClientSession` using the returned streams, call `session.initialize()`, then call `session.list_tools()` and print each tool's name and input schema. Call `session.call_tool("add", {"a": 2, "b": 3})` and `session.call_tool("multiply", {"a": 4, "b": 5})` and print each result's content. Launch `main()` using `asyncio.run(main())`.

Run from the project root with `.\.venv\Scripts\python.exe client.py`. Expect both tool names and results of `5` and `20`. Try calling an unknown tool and observe the error response. The client exercise demonstrates the MCP connection used by the upcoming file tools.

## 2. Set the workspace boundary

Choose the folder at server startup. Give file tools a shared policy that accepts workspace-relative paths, keeps filesystem access within the configured root, and handles Windows path aliases and links. Define which sensitive paths are blocked and which text formats are supported. Apply a byte limit before returning text or accepting writes. Begin auditing file calls here so both accepted and rejected requests leave a record.

**Checkpoint** — With temporary fixtures, verify that an ordinary note is eligible and that an outside path, a link outside the folder, a blocked file, and an oversized file are rejected.

## 3. List, read, and search

Use the shared policy for every tool. List eligible relative paths, read supported text with a version token for later edits, and search eligible files for matching lines. Bound search results so one call returns a manageable amount of text.

**Checkpoint** — Add a sample `meeting-notes.md` with a budget discussion. Verify that list finds it, search returns the matching line, and read returns its text and a version. Verify that blocked files stay out of list and search results.

## 4. Add opt-in writes and recovery

Keep writes disabled by default. When enabled, allow create only at a new path. Require the version returned by read for update and delete. Enforce the version at mutation time, including when another editor changes the file. Move deleted files into a reserved recovery area and document how to restore them without overwriting an existing file.

**Checkpoint** — Verify that writes are denied by default, create cannot overwrite, a stale update leaves the newer text intact, and a deleted note can be recovered.

## 5. Verify the audit trail and run the demo

Check that successful, failed, and rejected calls produce audit entries, including invalid calls rejected before a tool body runs. Keep file contents and search terms out of the audit log. Use sample notes to run the budget prompt from a local MCP-capable AI app and compare its summary against the notes.

**Checkpoint** — The app finds and summarizes the sample notes. Automated tests confirm workspace containment, sensitive-file blocking, size limits, stale-write rejection, and recovery.
