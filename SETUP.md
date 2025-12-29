# Research Memory MCP Server - Setup Instructions

This document provides step-by-step instructions for setting up and configuring the custom Research Memory MCP server for use with Manus.

---

## Overview

The Research Memory MCP server provides persistent, searchable memory for your PhD research. It uses:

- **Sentence Transformers** for semantic search (all-MiniLM-L6-v2 model)
- **FAISS** for efficient vector similarity search
- **TinyDB** for lightweight, file-based storage

---

## Step 1: Upload Files to Manus Environment

Upload the following files to `/home/ubuntu/research_memory_mcp/` on the Manus execution environment:

```
research_memory_mcp/
├── server.py           # Main MCP server
├── memory_store.py     # Memory storage class
├── pyproject.toml      # Project configuration
├── requirements.txt    # Dependencies
└── data/               # Data directory (auto-created)
```

---

## Step 2: Install Dependencies

In the Manus environment, run:

```bash
cd /home/ubuntu/research_memory_mcp
pip install -r requirements.txt
```

Or using uv:

```bash
cd /home/ubuntu/research_memory_mcp
uv pip install -r requirements.txt
```

---

## Step 3: Configure the MCP Connector in Manus

Go to **Manus.im** → **Connectors** → **Custom MCP** → **+ Add custom MCP** (or edit existing `research-memory`)

Enter the following configuration:

| Field | Value |
|:---|:---|
| **Server Name** | `research-memory` |
| **Transport Type** | `STDIO` |
| **Command** | `python3` |
| **Arguments** | `/home/ubuntu/research_memory_mcp/server.py` |
| **Environment Variables** | (none required) |

### Alternative Configuration (using uv):

| Field | Value |
|:---|:---|
| **Command** | `uv` |
| **Arguments** | `run`, `--directory`, `/home/ubuntu/research_memory_mcp`, `python`, `server.py` |

---

## Step 4: Test the Server

Click **"Try it out"** in the MCP configuration panel, or test in a Manus task:

> "Use research-memory to add a memory: My PhD research focuses on quantum gate control using deep reinforcement learning with safety constraints."

Then verify retrieval:

> "Search my research memory for quantum control"

---

## Available Tools

| Tool | Description | Parameters |
|:---|:---|:---|
| `add_memory` | Store a new memory | `content` (required), `source`, `tags` |
| `search_memory` | Semantic search | `query` (required), `top_k` (default: 5) |
| `get_all_memories` | List all memories | None |
| `delete_memory` | Remove a memory | `memory_id` (required) |

---

## Data Persistence

All data is stored in `/home/ubuntu/research_memory_mcp/data/`:

- `db.json` - TinyDB database with memory content and metadata
- `index.faiss` - FAISS vector index for semantic search

**Important:** Back up this directory to preserve your research memories across sessions.

---

## Troubleshooting

### Server times out

1. Ensure all dependencies are installed
2. Check that the file paths are correct
3. Verify Python 3.10+ is available

### Search returns no results

1. Ensure memories have been added first
2. The first search may be slow as the model loads

### Memory not persisting

1. Check write permissions on the `data/` directory
2. Ensure the server is not being killed before saving

---

## Example Usage

**Adding a paper summary:**
```
Use research-memory to add a memory with content: "CSAC (Conservative Soft Actor-Critic) improves sample efficiency by using conservative Q-learning to prevent overestimation of Q-values for out-of-distribution actions." and source: "arXiv:2505.03356" and tags: "drl,csac,sample_efficiency"
```

**Searching for relevant memories:**
```
Search my research memory for "sample efficiency in reinforcement learning"
```

**Listing all memories:**
```
Use research-memory to get all memories
```
