📌 Project Title

MCP Hello Tool Server (FastMCP)

📖 Overview

This project demonstrates a basic MCP (Model Context Protocol) server using FastMCP.
The server exposes a simple tool called hello that returns a personalized greeting.

This project helped me understand:

How MCP servers work

How tools are registered

How MCP clients invoke tools

Why MCP is different from REST APIs

🧠 What is MCP?

MCP (Model Context Protocol) is a tool-based protocol that allows AI models to:

Discover available tools

Understand input/output schemas

Invoke tools dynamically

Receive streamed responses (SSE)

Unlike REST APIs, MCP focuses on capabilities, not endpoints.

🛠 Tools & Libraries Used

Python

FastMCP

Uvicorn

Trio (async runtime)

SSE (Server-Sent Events)
