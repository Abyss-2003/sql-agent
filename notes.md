# SQL Agent: Project Notes

## Project in one line
Ask a question about a database in English. An AI writes SQLite SQL, my code runs it, and the answer comes back.

## Setup
- Database: Chinook (SQLite), 11 real tables
- Language: Python, virtual environment in .venv
- AI provider: Google Gemini API, free tier
- Model used for all scores below: ___ (write the exact name from ai_client.py)
- Tests: pytest (test_db.py)
- Version control: Git and GitHub, work on branch week2-ai-sql

## Files
- db_tools.py: run_sql(), get_schema(), clean_sql()
- ai_client.py: ask_ai() with automatic retries for temporary errors (429, 500, 503) and dropped connections
- sql_agent.py: build_prompt() and ask() (prompt, AI, clean, run)
- questions.json: 20 test questions with gold SQL (id, difficulty, question, sql)
- check_questions.py: confirms every gold query runs
- score_questions.py: scores the AI against the gold answers by comparing rows
- fence_test.py: compares two prompt wordings for code fences
- test_db.py: automatic tests
- practice.sql: my 16 SQL practice queries

## Key facts learned
- run_sql returns a list of tuples on success, an empty list when no rows match, and a string starting with "ERROR" on failure.
- fetchall() always returns a list. fetchone() returns one tuple or None.
- The AI cannot see the database, so the schema text goes into every prompt.
- Compare result rows, not SQL text, because two different queries can both be right.
- A JOIN with a missing or wrong ON line runs without an error but gives wrong numbers.

## Experiment 1: code fences in AI replies
Question: does a stricter format rule stop the AI wrapping SQL in markdown fences?
- Old rule ("Return only the SQL, with no explanation."): 5/5 replies had a fence
- New rule (no markdown, no code fences, no backticks, no text before or after): 0/5 replies had a fence
- Sample: first 5 questions, one run. Model: ___
- Run 2: old ___/5, new ___/5    Run 3: old ___/5, new ___/5
- Decision: use the new rule in the prompt, and keep clean_sql() as a safety net, because prompts are requests and not guarantees.

## Experiment 2: baseline accuracy (full schema,