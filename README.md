# Python Learning Journey

This repository is a collection of Python practice scripts, small programs, exercises, and experiments. It documents a low-level-to-intermediate learning journey, with examples covering Python syntax, control flow, object-oriented programming, concurrency, file operations, standard modules, and third-party libraries.

The scripts are primarily standalone exercises rather than one unified application. They can be explored individually as learning references.

## Learning Topics

### Python Basics

- Variables and specifiers: `variable.py`, `specifier.py`, `fstring.py`
- Conditions: `if-else.py`, `elif.py`, `match case .py`, `nested.py`
- Loops: `forloop.py`, `while loop.py`, `break.contineu.py`
- Strings: `string_utils.py`, `coding decoding.py`
- Built-in collections: `lists.py`, `tuple.py`, `dictionary.py`, `set_exercise.py`
- Enumerations and the walrus operator: `enumerate.py`, `walrus.py`

### Functions and Functional Programming

- Functions and arguments: `functions.py`, `argument.py`
- Lambdas: `lamda.py`
- `map`, `filter`, and generators: `map.py`, `filter.py`, `generators.py`
- Decorators and caching: `decorator.py`, `funtion caching.py`
- Recursion: `recursion.py`
- Error handling: `Error.py`, `finally.py`

### Object-Oriented Programming

- Classes and class methods: `class.py`, `class method.py`
- Static methods: `static.py`
- Inheritance and multiple inheritance concepts: `inheritance.py`
- Method overriding and duck typing: `method overriding.py`
- Overloading behavior: `overloading.py`
- Super and getter/setter examples: `Super key.py`, `getter,setter.py`
- Docstrings and dunder methods: `docstring.py`, `dunder.py`

### Modules and the Standard Library

- Imports and modules: `import.py`
- Command-line arguments: `argparse module.py`, `argument.py`
- File handling: `Shutil.py`, `os.py`, `os list.py`
- Regular expressions: `regular expression.py`
- Timing: `time_module.py`
- Async I/O: `asyncIO.py`
- Multithreading and multiprocessing: `multithreading.py`, `Multiprocessing.py`

### Exercises and Small Projects

- Calculator: `calculator.py`
- Quiz-based "Kaun Banega Crorepati" game: `KBC.py`
- Number and loop exercises: `exercise.py`, `exercise .py`, `ex 8.py`, `ex-9.py`, `exercise.11.py`
- Basic programs and experiments: `balak.py`, `game.py`, `Greeting time.py`
- Text and utility examples: `main.py`, `main_copy.py`
- API, HTTP, and news examples: `request module.py`, `news api.py`

## Repository Structure

```text
Python/
|-- *.py                  Standalone practice scripts and exercises
|-- clutteredFolder/      Practice files and numbered images
|-- file.txt
|-- myfile.txt
|-- myfile2.txt          Text files used by file-handling examples
|-- files                 Empty placeholder file
|-- package-lock.json     Existing package metadata
|-- .gitignore            Git ignore rules
|-- .totorial             Tutorial-related local file
`-- README.md             Project documentation
```

The files in `clutteredFolder/` contain numbered images used for file and folder organization examples. The virtual environment directory and generated Python cache files are excluded through `.gitignore`.

## Requirements

- Python 3.10 or newer is recommended.
- Most scripts use only the Python standard library.
- Some examples may require optional third-party packages, such as `requests` or `plyer`, depending on the selected script.

Create an isolated environment on Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

Install optional packages when a script reports a missing module:

```powershell
python -m pip install requests plyer
```

## Usage

Run a script directly from the repository root:

```powershell
python calculator.py
python KBC.py
python "regular expression.py"
```

Use quotes around filenames that contain spaces.

```powershell
python "exercise .py"
python "news api.py"
python "class method.py"
```

Some scripts are demonstrations that are partly commented out or are intended to be edited and rerun while learning.
