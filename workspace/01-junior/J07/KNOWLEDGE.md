# Create venv

`python -m venv .venv`

# Install deps

`pip install -r requirements.txt`

# Activate venv

`source .venv/Scripts/activate`

# Deactivate venv

`deactivate`

# Update requirements.txt

`pip freeze > requirements.txt`

# Example install

`pip install "fastapi[standard]"`

# Run api

`python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000`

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
401 - Unauthorized
403 - Forbidden
409 - Conflict

# Ściąga – najważniejsze metody

| Operacja | 	Python |
|  ---  |  ---  |
| Dodaj na końcu | 	list.append(x) |
| Dodaj kilka | 	list.extend(items) |
| Dodaj na pozycji | 	list.insert(i, x) |
| Usuń po wartości | 	list.remove(x) |
| Usuń po indeksie | 	list.pop(i) |
| Usuń wszystko | 	list.clear() |
| Znajdź indeks | 	list.index(x) |
| Sprawdź istnienie | 	x in list |
| Policz wystąpienia | 	list.count(x) |
| Liczba elementów | 	len(list) |

| Cecha |	bcrypt |	Argon2id |	Passlib |
|  ---  |  ---  |  ---  |  ---  |
| Rodzaj |	Algorytm |	Algorytm |	Biblioteka |
| Salt |	Automatyczny |	Automatyczny |	Zależnie od algorytmu |
| Regulacja kosztu |	Tak |	Tak |	Zależnie od algorytmu |
| Koszt pamięci |	Niski |	Konfigurowalny |	Zależnie od algorytmu |
| Nowoczesny wybór |	Tak |	Tak, preferowany |	Zależy od backendu |