# Data Redundancy Removal System

Simple Flask app to detect and remove duplicate student records.

Quick start

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. (Optional) Copy `.env.example` to `.env` and update `SECRET_KEY`.

3. Run the app:

```bash
python app.py
```

4. Open http://localhost:5000

Notes

- The app reads `SECRET_KEY` and `DATABASE` from environment variables. If not set, it uses safe defaults.
- `students.db` is created automatically on first run. Do not commit it to source control.
- Use `pytest` to run the basic tests included in `tests/`.
