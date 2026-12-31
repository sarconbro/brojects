# brojects

My exercises from my training at MSIT (Master School Institute of Technology).
Everything here is learning material: course exercises, code written along
in live sessions, and small experiments. Graded projects live in their own
repositories (see below).

## Structure

```
t01/                  Term 1
t02/                  Term 2
t03/                  Term 3
  live_sessions/      one folder per live session
  t03w1_topic.py      course exercises: term 3, week 1, topic
  t03w2_topic/        lesson folder: notebook and data files
```

- **`tXXwY_topic.py`** – exercises from the course platform, sorted by term
  and week.
- **`tXXwY_topic/`** – a lesson with its Jupyter notebook (`.ipynb`) and the
  data files the exercises read and write.
- **`YYMMDD_instructor_topic/`** – code from a live session on that date.
- Each exercise file starts with a docstring (topic, term, week or date) and
  is split into `#%%` cells, one per exercise, with the full task text as a
  comment. In PyCharm or VS Code every cell can be run on its own.

## Setup

Requires [uv](https://docs.astral.sh/uv/), which also installs the right Python version.

```bash
uv sync
uv run <file>.py
```

## Topics

| Term | Topics |
| --- | --- |
| t01 | HTML & CSS, conditionals, functions, strings, debugging |
| t02 | lists, loops, functions in depth, libraries, mutability, dictionaries, tuples, sets, image manipulation |
| t03 | coding standards (PEP 8), exceptions, nested structures, external libraries, reading and writing files, file system (`os`), logging, JSON, debugging, unit tests with `assert` |

## Projects

| Repository | Description |
| --- | --- |
| [movie-database](https://github.com/sarconbro/movie-database) | movie database with search, statistics and histogram |
| [romeo-and-juliet](https://github.com/sarconbro/romeo-and-juliet) | text analysis of Romeo and Juliet |
| [goldbach-refactoring](https://github.com/sarconbro/goldbach-refactoring) | refactoring a Goldbach conjecture program |
| [codio-exercises](https://github.com/sarconbro/codio-exercises) | smaller Codio exercises |
| [titanic](https://github.com/sarconbro/titanic) | command line interface for exploring ship data |
| [todo-app](https://github.com/sarconbro/todo-app) | Flask to-do app, restructured from a flat project |
