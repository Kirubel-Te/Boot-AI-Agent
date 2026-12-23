# Boot AI Agent

Boot AI Agent is a command-line coding agent powered by OpenRouter. It uses an LLM to select tools, inspect a project, run or modify files, and continue working until it produces a final response.

The included sample is a calculator application in `calculator/`. The agent operates on that project directory while using a restricted set of file tools.

## Features

- **LLM-powered tool selection** - Sends user requests and available tool definitions to models through the OpenAI-compatible OpenRouter API.
- **Iterative agent loop** - Continues processing tool calls for up to 20 iterations until the model provides a final answer or exits with an iteration-limit error.
- **Conversation history** - Preserves assistant tool requests and tool results in the messages sent to subsequent model calls.
- **Project file inspection** - Lists directories and reads text files with configurable file-size limits.
- **Python execution** - Runs Python files and captures standard output and standard error.
- **File writing** - Creates or overwrites files and parent directories.
- **Path safety** - Restricts reads, writes, and executions to the calculator project directory.
- **Verbose mode** - Prints the selected function, function arguments, tool output, usage totals, and token counts.
- **Calculator example** - Includes an infix expression evaluator with operator precedence and JSON-formatted output.

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenRouter API key

## Setup

Install project dependencies:

```bash
uv sync
```

Create a `.env` file in the project root:

```text
OPENROUTER_API_KEY=your_openrouter_api_key
```

Do not commit `.env`; it is excluded by `.gitignore`.

## Usage

Run the agent with a prompt:

```bash
uv run main.py "What files are in the pkg directory?"
```

Run in verbose mode:

```bash
uv run main.py "Fix the bug in the calculator" --verbose
```

The agent can call the following tools:

- `get_files_info` - Lists files and directories.
- `get_file_content` - Reads a file, limited to 10,000 characters.
- `write_file` - Creates or overwrites a file.
- `run_python_file` - Executes a Python file and returns its output.

Example calculator commands:

```bash
uv run calculator/main.py "3 + 7 * 2"
```

## Project Structure

```text
main.py                 Agent entry point and model/tool loop
call_function.py        Tool registry and tool dispatch
prompts.py              System instructions for tool selection
functions/              Tool implementations and schemas
calculator/             Example calculator project
calculator/main.py      Calculator command-line entry point
calculator/pkg/         Calculator implementation and output formatter
test_*.py               Tool behavior tests
```

## Security Behavior

Tool paths are resolved relative to `./calculator`. `get_files_info`, `get_file_content`, `write_file`, and `run_python_file` reject paths outside that directory.

File writing is limited to paths under the calculator project, and Python execution only allows regular files ending in `.py`.