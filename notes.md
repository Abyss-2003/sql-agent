# SQL Agent: Project Notes

## Project in one line
Ask a question about a database in English. An AI writes SQLite SQL, my code runs it, retries if it fails, and the answer comes back.

## Setup
- Database: Chinook (SQLite), 11 real tables
- Language: Python, virtual environment in .venv
- AI provider: Google Gemini API, free tier
- Model used for all scores below: gemini-3.5-flash-lite
- Tests: pytest (test_db.py), 7 tests, all passing
- Version control: Git and GitHub, work on branch week2-ai-sql

## Files
- db_tools.py: run_sql() (read-only), get_schema(), clean_sql(), is_error()
- ai_client.py: ask_ai() with automatic retries for temporary errors (429, 500, 503) and dropped connections
- sql_agent.py: build_prompt(), build_retry_prompt(), ask() with the retry loop (settings: use_schema, max_attempts). Retry prompts always include the schema.
- questions.json: 20 test questions with gold SQL (3 easy, 9 medium, 8 hard)
- check_questions.py: confirms every gold query runs
- score_questions.py: scores the AI against the gold answers by comparing rows (settings at the top: USE_SCHEMA, MAX_ATTEMPTS)
- fence_test.py: compares two prompt wordings for code fences
- test_db.py: automatic tests
- practice.sql: my 16 SQL practice queries

## Key facts learned
- run_sql returns a list of tuples on success, an empty list when no rows match, and a string starting with "ERROR" on failure.
- fetchall() always returns a list. fetchone() returns one tuple or None.
- The AI cannot see the database, so the schema text goes into every prompt.
- Compare result rows, not SQL text, because two different queries can both be right.
- A JOIN with a missing or wrong ON line runs without an error but gives wrong numbers.
- An empty result is not an error. A failed query returns an ERROR string. The retry loop only retries errors.
- Two different retries exist: ask_ai retries the same request when the service is busy, and the retry loop sends a new request containing the SQL error.
- A retry can fix names the model can guess (Customer to customers) but not names it cannot infer from the error (InvoiceLine vs invoice_items). Adding the real schema to the retry prompt fixed those.

## Experiment 1: code fences in AI replies
Question: does a stricter format rule stop the AI wrapping SQL in markdown fences?
- Old rule ("Return only the SQL, with no explanation."): 5/5 replies had a fence
- New rule (no markdown, no code fences, no backticks, no text before or after): 0/5 replies had a fence
- Sample: first 5 questions, one run.
- Decision: use the new rule in the prompt, and keep clean_sql() as a safety net, because prompts are requests and not guarantees.

## Experiment 2: baseline accuracy (full schema, strong format rule, no retry loop)
- First run on 10 questions: 9/10
- Failure: Q7 ("Who are the 3 customers who spent the most in total?"). The AI returned the right three customers, but the gold SQL also returned the amount. This was a question wording problem, not an AI mistake.
- Fix: reworded Q7 to ask for the amount too, before recording the official baseline.
- After the fix: 10/10 on 10 questions
- Added 10 harder questions (Q11 to Q20): genres, dates, HAVING, DISTINCT, four-table joins, employees
- Score on all 20 questions: 20/20 (one run)
- Conclusion: with the full schema on Chinook, the test is saturated at 100%. Chinook is a very well-known database, so this is the easy case.

## Experiment 3: what does the retry loop add? (schema removed from the first prompt)
Setup: same 20 questions, same model (gemini-3.5-flash-lite). The schema is removed from the prompt, so the AI must guess table names. The retry loop sends the failed SQL and the error back, up to 3 attempts.

| Run | Schema | Max attempts | Score | Easy | Medium | Hard | AI calls used |
|---|---|---|---|---|---|---|---|
| C | every attempt | 1 | 20/20 = 100% | 3/3 | 9/9 | 8/8 | not recorded |
| A | never | 1 | 13/20 = 65% | 3/3 | 7/9 | 3/8 | 20 |
| B | never | 3 | 18/20 = 90% | 3/3 | 8/9 | 7/8 | 30 |
| D | retries only | 3 | 20/20 = 100% | 3/3 | 9/9 | 8/8 | 26 |

- Prediction for Run B: not recorded before running. Next time, write it down first.
- Run A failures: 7 questions failed (2 medium, 5 hard), mostly "no such table" errors. The AI guessed names like Customer, Invoice, InvoiceLine, Track, Genre and playlist, but the real tables are plural lowercase (customers, invoices, invoice_items, tracks, genres, playlists).
- Run A pattern: failures grow with difficulty because harder questions need more tables, so there are more names to guess.
- Run B result: the retry loop rescued 5 of the 7 failed questions (65% to 90%, +25 points) for 10 extra AI calls (30 instead of 20, +50%). Almost all the gain was on hard questions (3/8 to 7/8).
- Surprise: I expected retries to help only a little, because the error "no such table: Customer" does not name the right table. In practice, the error was often enough for the model to find the right name.

### Run B failures (both used all 3 attempts)
- Q19 (Classical playlist tracks): final SQL still used the table `playlist` (real: playlists) and the column `playlist_id` (real: PlaylistId).
- Q20 (Jazz customers): the AI had fixed Customers, Invoices, Tracks and Genres, but kept `InvoiceLine` (real: invoice_items).
- Type: wrong table or column names (SQL error), not wrong answers without an error.
- Reading (inferred from the final SQL only): retries fix names the model can guess, but the error message does not contain the list of valid names.

### Run D: schema included only in the retry prompt
- Hypothesis: giving the real schema on retries only should fix the stubborn names, and save tokens compared with sending the schema every time.
- Result: 20/20 = 100%, with 26 AI calls (20 first attempts plus 6 retries). Q19 and Q20 both passed on attempt 2.
- Schema appeared in about 6 prompts instead of 20. Input tokens were not measured, so the saving is likely but unproven.
- Trade-off: fewer schema tokens but more calls and more waiting for the questions that needed a retry.
- Caveats: one run on 20 questions. Chinook has only 11 tables, so the saving is small here. It matters more for large databases (a reason for Phase 2 tools such as list_tables and describe_table).
- Decision for the final agent: include the schema on every attempt and allow up to 3 attempts. It is the simplest setup, and it is already accurate on the first attempt.

## Failure types seen
- Strict scorer mismatch: the AI is right but returns different columns than the gold SQL (Q7, fixed by rewording).
- Wrong table or column name (SQL error): the main failure type when the schema is missing. The retry loop fixed most of these, and schema-on-retry fixed the rest.
- Wrong answer without an error: none identified yet. The trap questions should test this.

## Environment problems and fixes
- Gemini 503 (model overloaded): wait, or retry. ai_client.py retries automatically.
- ClientError during long runs: likely free-tier rate limits. ai_client.py waits and retries automatically.
- WinError 10053 (connection dropped): network issue on my laptop. The retry handles most drops.
- Project moved out of OneDrive to avoid sync and file-lock problems.
- Old venv deleted and rebuilt after the move, because a venv remembers its original path.
- pytest collection error: I ran the tests before adding is_error to db_tools.py, so the import failed.

## Next steps
- Repeat Run D and Run A once or twice, and record every score (to see run-to-run variation)
- Explanation step: the AI describes the result rows in one plain sentence
- Safety guard: SELECT only, row limit (read-only mode is already in run_sql)
- Add about 10 trap questions (vague wording, negation, value-format traps, unanswerable questions)
- Evaluation script that saves results to a file as it goes
- Streamlit page, README, demo video
- Optional later: GitHub Actions CI, LangChain rebuild and comparison, second messier database