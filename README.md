# Document Q&A Agent (Step 1: terminal version)

Ask questions about the files in the `docs/` folder.

## Setup (once)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key-here"   # get one at console.anthropic.com
```

## Run
```bash
python agent.py
```
Try: "How many days of annual leave do I get?"

## Files
- `docs/`      your documents (samples included; replace with your own non-sensitive files)
- `loader.py`  reads PDF / Word / Excel / text files into small pieces
- `agent.py`   finds relevant pieces and asks Claude to answer, citing the file
