# AI Code Review & Bug Detection Platform

A full-stack AI-powered application that analyzes Python code for potential issues, provides quality scores, and suggests improvements.
Built to analyze Python code using AST and generate quality scores with AI-based suggestions.
## Features
- Static code analysis using Python AST
- Code quality scoring system
- Categorization (Good / Average / Poor)
- AI-based suggestions (fallback supported)
- Interactive web interface

## Tech Stack
- Python (FastAPI)
- JavaScript
- HTML, CSS
- AST (Abstract Syntax Tree)

## How to Run
```bash
pip install -r requirements.txt
python3 -m uvicorn main:app --reload
