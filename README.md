# Interview Question Generator

A web tool that prepares structured interviews for IT positions. It takes a job posting and its roles, generates
questions with expected answers through the OpenAI API, and exports a Word booklet for every candidate with a matching
answer key for the jury. First built for contract IT hiring in a public institution.

Developed by Ahmet Erdem Yeniay.

> **This is a showcase.** The full source code is private. I can walk you through it on a call or arrange
> access on request. The files in [`samples/`](samples) are short excerpts and do not run on their own.

![Generated questions](docs/screenshots/3_questions.png)

## What it does

1. **Job posting:** title and general requirements.
2. **Roles:** requirements, number of positions and a salary multiplier (2x, 3x, 4x) that stands for the seniority.
3. **Exam settings:** candidates per position and questions of each type per candidate. The totals are calculated and can
   be changed for each role.
4. **Questions:** generated for each role. A single question can be revised with an instruction such as "more practical".
5. **Download:** a ZIP file with the booklets for the candidates and the jury.

## Architecture

```mermaid
flowchart LR
  B[Browser<br/>React] --> A[FastAPI]
  A --> D[(SQLite)]
  A -->|batches of questions| O[OpenAI API]
  A -->|Word files in a ZIP| B
```

## Decisions worth a look

- **Difficulty follows seniority.** Each multiplier has its own mix of knowledge, application, troubleshooting, design
  and strategy questions. The code decides how many of each are written; the model does not.
  See [`samples/generate-in-batches.py`](samples/generate-in-batches.py).
- **Less repetition.** Questions are requested in small batches, and each request lists the ones already written.
- **All or nothing.** If the model fails, the existing questions of a role stay untouched.
- **Every question is used once.** Questions are dealt out to the candidates in turn, so all booklets have the same
  structure. See [`samples/assign-questions.py`](samples/assign-questions.py).
- **No coding tasks.** The interviews are oral, so the questions ask for explanation, analysis and experience.
- **People decide.** The tool prepares questions. It does not assess candidates, and the jury should review the questions
  before using them.

## Screenshots

The posting and the questions in the screenshots are invented sample text.

| | |
|---|---|
| ![Roles](docs/screenshots/1_roles.png) | ![Exam settings](docs/screenshots/2_exam.png) |

## Stack

Python, FastAPI, SQLAlchemy, SQLite, OpenAI API, python-docx, React, Vite.

## Rights

All rights reserved. No licence is granted to copy, reuse or redistribute the code, texts or images in this
repository.
