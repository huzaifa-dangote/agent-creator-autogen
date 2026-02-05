# agent-creator-autogen

A multi-agent system built with **Autogen Core** and **Autogen Agentchat** where a **Creator** agent generates new AI agents on demand. Each spawned agent has a distinct personality and produces business ideas—sometimes refining ideas by bouncing them off other agents.

## What it does

1. **Creator** reads the template in `agent.py` and uses an LLM to generate new agent code with unique system prompts (different verticals, personalities, and goals).
2. New agents are written to `agent1.py`, `agent2.py`, … and **registered at runtime** with the gRPC worker.
3. The Creator then asks each new agent for an idea; responses are saved to `idea1.md`, `idea2.md`, …
4. Idea agents can optionally **refine** each other’s ideas (configurable probability) via agent-to-agent messages.

## Prerequisites

- **Python 3.12+**
- **OpenAI API key** (used via `OpenAIChatCompletionClient` for both Creator and agents)

## Setup

1. **Clone and enter the project**
   ```bash
   cd agent-creator-autogen
   ```

2. **Install dependencies** (e.g. with [uv](https://github.com/astral-sh/uv))
   ```bash
   uv sync
   ```
   Or with pip:
   ```bash
   pip install -e .
   ```

3. **Environment**
   Create a `.env` in the project root with your OpenAI API key:
   ```bash
   OPENAI_API_KEY=sk-...
   ```
   The app uses `python-dotenv` to load it.

## Running the project

From the project root:

```bash
 uv run python world.py
 ```

Or with the project’s Python:

```bash
python world.py
```

This will:

- Start the gRPC runtime host on `localhost:50051`
- Register the **Creator** agent
- Ask the Creator to create **5 agents** (`agent1.py` … `agent5.py`)
- For each agent: generate code → register → request an idea → write the idea to `idea1.md` … `idea5.md`
- Shut down the worker and host when done

## Project structure

| File / folder   | Purpose |
|-----------------|--------|
| `world.py`      | Entry point: starts gRPC host, registers Creator, runs the create-and-idea flow for 5 agents |
| `creator.py`    | **Creator** agent: generates new agent code from `agent.py` template, writes files, registers agents, requests ideas |
| `agent.py`      | **Template** agent: base structure and behavior (idea generation, optional bounce to other agents) |
| `agent1.py` … `agent5.py` | Generated agents (created by running `world.py`); each has a different system prompt/personality |
| `messages.py`   | Custom `Message` type and `find_recipient()` for routing idea-refinement messages between agents |
| `idea1.md` … `idea5.md` | Output: one business-idea document per spawned agent |
| `pyproject.toml` | Project metadata and dependencies (Autogen, OpenAI, Gradio, etc.) |

## Configuration

- **Number of agents:** In `world.py`, set `HOW_MANY_AGENTS` (default `5`).
- **Bounce probability:** In each agent class, `CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER` controls how often an agent sends its idea to another agent for refinement (e.g. `0.4` = 40%).
- **Runtime:** gRPC host and worker use `localhost:50051`; change in `world.py` if needed.

## Requirements summary

- **autogen-core**, **autogen-agentchat**, **autogen-ext** (with gRPC and OpenAI) for agents and runtime
- **openai** for `OpenAIChatCompletionClient`
- **python-dotenv** for `.env` loading

See `pyproject.toml` for full dependency list and versions.
