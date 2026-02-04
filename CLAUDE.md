# Agent Project

Python console application template using the OpenAI SDK.

## Project Structure

- `agent/` - Main Python package
  - `console.py` - Console output logic and entry point
  - `__main__.py` - Module execution entry point (`python -m agent`)
  - `__init__.py` - Package exports
- `main.py` - Simple script entry point

## Setup

```bash
# Create virtual environment (if needed)
uv venv
source .venv/bin/activate

# Install dependencies
uv sync
```

## Running

```bash
# Via script
python main.py

# Via module
python -m agent
```

## Dependencies

- Python >=3.14
- openai >=2.16.0

## Development

- Package manager: uv
- Entry point: `run_console_app()` in `agent/console.py`
