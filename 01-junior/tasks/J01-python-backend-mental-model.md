# J01 — Python backend mental model

**Outcome:** You can run a short script and a tiny module import from another file, and you know where "the app entrypoint" vs "library code" lives in Python projects.

**Do:**

- Write a script that reads a JSON file and prints one field.
- Split reusable logic into a second file and import it (no circular imports).
- Use a `if __name__ == "__main__":` guard on the script entry.

**Interview angle:** "How is Python packaging different from Node's `package.json` + single entry?" — prepare an answer after you try.

**Done when:** You explain imports, modules, and `__name__` without googling.