# Multi-Model AI Comparison App

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_api_key
```

## Run

```bash
python main.py
```

The program sends a prompt to multiple AI models and compares their responses, execution time, and estimated cost.
