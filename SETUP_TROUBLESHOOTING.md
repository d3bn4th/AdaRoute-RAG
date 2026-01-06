# Setup Troubleshooting Guide

## Issue: `pip: command not found` or `uvicorn: command not found`

### Solution 1: Use Python 3 module syntax (Recommended)

The Makefile has been updated to use `python3 -m pip` and `python3 -m uvicorn`. Try:

```bash
# Install dependencies
make install

# Run the server
make run
```

### Solution 2: Create and use a virtual environment (Best Practice)

```bash
# Create virtual environment
make venv

# Activate it
source venv/bin/activate

# Install dependencies
make install

# Run the server
make run
```

### Solution 3: Manual installation

If the Makefile still doesn't work, install manually:

```bash
# Install dependencies
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt

# Create logs directory
mkdir -p logs

# Run the server
PYTHONPATH=. python3 -m uvicorn adaroute_rag.src.api.main:app --reload --host 0.0.0.0 --port 8000
```

## Issue: Python version compatibility

The project requires Python 3.10+, but you have Python 3.9.6.

### Option 1: Install Python 3.10+ (Recommended)

On macOS with Homebrew:
```bash
brew install python@3.10
# Then use python3.10 instead of python3
```

Or use pyenv:
```bash
pyenv install 3.10.12
pyenv local 3.10.12
```

### Option 2: Try with Python 3.9 (May work with minor adjustments)

Some features might work, but you may encounter issues. Try:
```bash
python3 -m pip install -r requirements.txt
```

If you get errors about type hints (like `dict[str, Any]`), you may need to:
1. Update to Python 3.10+, or
2. Modify type hints to use `Dict[str, Any]` from `typing` module

## Verify Installation

After installing, verify everything works:

```bash
python3 scripts/verify_setup.py
```

## Quick Test

Once installed, test the API:

```bash
# In one terminal, start the server
make run

# In another terminal, test it
curl http://localhost:8000/health
```

## Common Issues

### Issue: ModuleNotFoundError: No module named 'adaroute_rag'

**Solution:** Make sure you're running from the project root and PYTHONPATH is set:
```bash
PYTHONPATH=. python3 -m uvicorn adaroute_rag.src.api.main:app --reload
```

### Issue: FileNotFoundError: data/sample_corpus.json

**Solution:** Make sure you're in the project root directory:
```bash
cd /Users/sanju/Code/Ada-RAG
make run
```

### Issue: Permission denied

**Solution:** If installing to system Python, use `--user` flag:
```bash
python3 -m pip install --user -r requirements.txt
```

Or better yet, use a virtual environment:
```bash
make venv
source venv/bin/activate
make install
```

