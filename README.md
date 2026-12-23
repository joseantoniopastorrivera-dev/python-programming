<p align="center">
  <img src="docs/assets/header.svg" alt="Python Programming: Programming, 1st year of DAM, Python" width="100%">
</p>

<p align="center"><b>Practicals, exercises and projects in Python for the Programming module.</b></p>

```text
+-------------+     +-------------+     +-------------+
|    UT01     | --> |    UT02     | --> |    UT03     |
| data types  |     | if, loops   |     | collections |
+-------------+     +-------------+     +-------------+
                                               |
                                               v
+-------------+     +-------------+     +-------------+
|    UT06     | <-- |    UT05     | <-- |    UT04     |
|   SQLite    |     |    files    |     |     OOP     |
+-------------+     +-------------+     +-------------+
```

1st year of DAM (Multiplatform Application Development). The repository follows the official work units (UT); each folder is independent and uses only the Python standard library.

---

## Getting started

```powershell
gh repo clone joseantoniopastorrivera-dev/python-programming
cd python-programming/ut02-estructuras-condicionales/02-bucles-ampliacion
python fibonacci.py
```

Run each script from its own folder: the projects import their packages and open their data files relative to it.

---

## Units

| Folder | Topics | Key idea |
| --- | --- | --- |
| `ut01-introduccion-a-python-y-tipos-de-datos/` | Strings and keyboard input, operators and arithmetic, exam exercises and extension exercises (BMI, currency change, compound interest, receipts) | Convert `input()` text to the right type before computing |
| `ut02-estructuras-condicionales/` | Conditionals (`if`, `elif`, `else`, `match`) and loops: leap years, Zeller's weekday, quadratic equations, guessing game, primes, Fibonacci | Validate every input before deciding |
| `ut03-colecciones-y-estructuras-de-datos/` | Theory and guides, list, tuple, set and dictionary exercises, the second-term exam and its mock, and projects such as *Fake News Detector*, *Social Media Analytics* and a film recommender | Pick the collection that fits the data |
| `ut04-programacion-orientada-a-objetos-y-modulos/` | Classes, inheritance and polymorphism, and packaged projects: `proyecto-biblioteca` (3 versions), `proyecto-tienda` (5), `proyecto-figuras` (2) and `proyecto-dj` | Numbered folders are iterations of the same exercise |
| `ut05-operaciones-de-entrada-y-salida/` | Text, CSV and JSON files: configuration files, contact books, reports, JSON-to-CSV conversion and sorting | Open files with `with` and a known encoding |
| `ut06-bases-de-datos-y-sqlite/` | SQLite with `sqlite3`: tables, `executemany`, parameterised queries, aggregate queries, loans and bank transfers in a transaction | Never build SQL by joining strings |
| `examen-ra04-ra05-ra06/` | Practical exam for learning outcomes 4, 5 and 6: the brief, the gym data files and both exercises (`ejercicio1.py`, `ejercicio2.py`) | Read the data files, process them, write a summary |

<details>
<summary><b>Extension exercises</b></summary>

Every unit has an extension folder with short, self-checking scripts:

| Folder | Scripts |
| --- | --- |
| `ut01-introduccion-a-python-y-tipos-de-datos/04-ejercicios-ampliacion/` | 23 |
| `ut02-estructuras-condicionales/01-condicionales-ampliacion/` | 18 |
| `ut02-estructuras-condicionales/02-bucles-ampliacion/` | 22 |
| `ut03-colecciones-y-estructuras-de-datos/03-ejercicios-ampliacion/` | 28 |
| `ut04-programacion-orientada-a-objetos-y-modulos/ejercicios-ampliacion/` | 7 |
| `ut05-operaciones-de-entrada-y-salida/ejercicios-ampliacion/` | 4 |
| `ut06-bases-de-datos-y-sqlite/ejercicios-ampliacion/` | 3 |

Scripts without `input()` end with asserts and print `Todas las comprobaciones correctas`. Interactive scripts read canned answers from `.github/ci/stdin/<script>.txt` in CI.

</details>

---

## Continuous integration

| Workflow | What it checks |
| --- | --- |
| `Exercises` | Runs all 105 extension scripts with Python 3.13: the asserts must pass and the interactive scripts must exit with code 0 |
| `Markdown lint` | Lints every Markdown file with `markdownlint-cli2` |

Run the same exercise check locally from the repository root:

```powershell
python .github/scripts/run_exercises.py
```

---

## Stack

| Area | Tools |
| --- | --- |
| Language | Python 3 (standard library only) |
| Data | SQLite, CSV, JSON |
| IDEs | Visual Studio Code, PyCharm |
| Version control | Git, GitHub, GitHub Actions |

---

## Maintainer

| | Name | GitHub | Role |
| --- | --- | --- | --- |
| <img src="https://github.com/joseantoniopastorrivera-dev.png?size=120" width="60" height="60" alt="José Antonio Pastor Rivera"> | **José Antonio Pastor Rivera** | [@joseantoniopastorrivera-dev](https://github.com/joseantoniopastorrivera-dev) | Creator |
