# Create venv
```python -m venv .venv```

# Install deps
```pip install -r requirements.txt```

# Activate venv
```source .venv/Scripts/activate```

# Deactivate venv
```deactivate```

# Update requirements.txt
```pip freeze > requirements.txt```

# Example install
```pip install "fastapi[standard]"```

# Run api
```python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000```