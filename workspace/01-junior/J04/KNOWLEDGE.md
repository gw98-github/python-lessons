# Create venv
``` python -m venv .venv ```

# Install deps
``` pip install -r requirements.txt ```

# Activate venv
``` source .venv/Scripts/activate ```

# Deactivate venv
``` deactivate ```

# Update requirements.txt
``` pip freeze > requirements.txt ```

# Example install
``` pip install "fastapi[standard]" ```

# Run api
``` python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000 ```

# Metody

```
users = {
    "abc": {"id": 2, "name": "Greg"},
    "xyz": {"id": 5, "name": "John"}
}
```

| Metoda |	Co zwraca? |	Typowy przypadek użycia | Przykład |
| --- | --- | --- | --- |
| users.keys() |	Klucze |	Chcę znać wszystkie ID | ["abc", "xyz"] |
| users.values() |	Wartości |	Chcę przejrzeć wszystkich użytkowników | [{"id": 2, "name": "Greg"}, {"id": 5, "name": "John"}] |
| users.items() |	Pary (key, value) |	Potrzebuję klucza i użytkownika | [("abc", {"id": 2, "name": "Greg"}), ("xyz", {"id": 5, "name": "John"})] |


 # when 404 vs 400 vs 422
 404 - not found
 400 - bad request
 422 - unprocessable content