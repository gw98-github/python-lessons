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

| Cecha            | AuthN                    | AuthZ                                 |
| ---------------- | ------------------------ | ------------------------------------- |
| Pełna nazwa      | Authentication           | Authorization                         |
| Polski termin    | Uwierzytelnianie         | Autoryzacja                           |
| Główne pytanie   | Kim jesteś?              | Co możesz zrobić?                     |
| Cel              | Potwierdzenie tożsamości | Sprawdzenie uprawnień                 |
| Kiedy następuje? | Zazwyczaj przed AuthZ    | Po AuthN                              |
| Dane wejściowe   | Hasło, token, MFA        | Role, uprawnienia, zasoby, kontekst   |
| Przykład         | Weryfikacja JWT          | Sprawdzenie, czy można usunąć notatkę |
| Typowy błąd HTTP | 401 Unauthorized         | 403 Forbidden                         |

| Cecha              | RBAC                                  | ABAC                                           |
| ------------------ | ------------------------------------- | ---------------------------------------------- |
| Pełna nazwa        | Role-Based Access Control             | Attribute-Based Access Control                 |
| Podstawa decyzji   | Role użytkownika                      | Atrybuty i reguły                              |
| Konfiguracja       | Role i przypisane do nich uprawnienia | Atrybuty i polityki dostępu                    |
| Złożoność          | Zazwyczaj niższa                      | Zazwyczaj wyższa                               |
| Elastyczność       | Ograniczona przez zdefiniowane role   | Bardzo duża                                    |
| Skalowalność reguł | Może prowadzić do dużej liczby ról    | Dobrze obsługuje złożone warunki               |
| Kontekst           | Zazwyczaj nie jest głównym kryterium  | Może uwzględniać kontekst                      |
| Przykład           | Admin może usuwać użytkowników        | Manager może edytować dokumenty swojego działu |



## **1. Typy podstawowe**

| Typ     | Przykład               | Opis                      |
| ------- | ---------------------- | ------------------------- |
| `int`   | `age: int = 28`        | Liczby całkowite          |
| `float` | `price: float = 19.99` | Liczby zmiennoprzecinkowe |
| `str`   | `name: str = "Adam"`   | Tekst                     |
| `bool`  | `active: bool = True`  | Wartość logiczna          |
| `bytes` | `data: bytes = b"abc"` | Dane binarne              |
| `None`  | `result: None = None`  | Brak wartości             |
| `Any`   | `value: Any = 123`     | Dowolny typ               |

## **2. Kolekcje**

Python 3.9+ pozwala używać typów bezpośrednio, bez `typing.List` czy `typing.Dict`.

| Typ             | Przykład          | Opis                        |
| --------------- | ----------------- | --------------------------- |
| `list[T]`       | `list[int]`       | Lista elementów typu T      |
| `dict[K, V]`    | `dict[str, int]`  | Słownik: klucz K, wartość V |
| `tuple[T, ...]` | `tuple[int, ...]` | Krotka dowolnej długości    |
| `tuple[T1, T2]` | `tuple[str, int]` | Krotka o określonych typach |
| `set[T]`        | `set[str]`        | Zbiór unikalnych elementów  |
| `frozenset[T]`  | `frozenset[int]`  | Niemodyfikowalny zbiór      |



**3. Typy specjalne i kombinacje**

| Typ            | Przykład                   | Opis                                 |
| -------------- | -------------------------- | ------------------------------------ |
| `Optional[T]`  | `Optional[int]`            | T lub None                           |
| `T \| None`    | `int \| None`              | Nowy zapis Optional                  |
| `Union[A, B]`  | `Union[int, str]`          | Jeden z podanych typów               |
| `A \| B`       | `int \| str`               | Nowy zapis Union                     |
| `Literal[...]` | `Literal["admin", "user"]` | Jedna z konkretnych wartości         |
| `Any`          | `Any`                      | Dowolny typ, bez kontroli statycznej |
| `Never`        | `Never`                    | Typ, którego nie da się osiągnąć     |
| `NoReturn`     | `NoReturn`                 | Funkcja nie zwraca sterowania        |

## **4. Typowanie funkcji**

| Konstrukcja                   | Przykład                  | Znaczenie                   |
| ----------------------------- | ------------------------- | --------------------------- |
| Argument                      | `name: str`               | Argument typu str           |
| Return                        | `-> int`                  | Funkcja zwraca int          |
| Brak return                   | `-> None`                 | Funkcja nie zwraca wartości |
| Argument opcjonalny           | `age: int \| None = None` | Argument może być None      |
| Argument z wartością domyślną | `active: bool = True`     | Domyślna wartość True       |
| Dowolne argumenty pozycyjne   | `*args: int`              | Argumenty pozycyjne         |
| Dowolne argumenty nazwane     | `**kwargs: str`           | Argumenty nazwane           |