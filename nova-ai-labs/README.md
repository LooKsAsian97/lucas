# NOVA AI Labs Notebook

A local, beginner-friendly notebook for recording AI lab work and viewing the
models already installed in Ollama. It uses only Python's standard library.

## Start

Double-click `open-notebook.pyw` on Windows. The notebook opens at
http://127.0.0.1:8768/. For a terminal session, run `python notebook.py`.
Press Ctrl+C in that terminal to stop it.

## Files

- `notebook.py` serves the notebook and saves dated entries.
- `modules/models.py` reads the installed Ollama model list.
- `index.html` contains the accessible notebook interface.
- `work-log.json` contains local notes and is excluded from Git.

Ollama is optional for note taking. Open Ollama and refresh the model list to
see installed models. The notebook does not download or train models.

## Working practice

Record what was done, what was tested, and the next step. Keep personal notes
local unless you deliberately choose to share them.
