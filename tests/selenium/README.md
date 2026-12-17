# Selenium WebDriver Testing — Idea Lab Hub

## Prerequisites
- Google Chrome installed
- Python 3.10+ installed (on Windows, if `python` is not in PATH, use `C:\Users\Prathamesh\AppData\Local\Programs\Python\Python312\python.exe`)
- Node.js & npm dependencies installed (`npm install`)

## Setup & Execution
1. Start the Idea Lab Hub dev server in Terminal 1:
   ```powershell
   npm run dev
   ```
2. Create and activate the Python virtual environment in Terminal 2:
   ```powershell
   cd tests\selenium
   C:\Users\Prathamesh\AppData\Local\Programs\Python\Python312\python.exe -m venv .venv
   .venv\Scripts\activate
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```
3. Run the Selenium test suite:
   ```powershell
   python test_idea_lab_hub.py
   ```
   To also run `SEL-03` (authenticated Student **My Ideas** check), set your test student credentials first:
   ```powershell
   $env:TEST_STUDENT_EMAIL="your-student-email@example.com"
   $env:TEST_STUDENT_PASSWORD="your-password"
   python test_idea_lab_hub.py
   ```
4. Screenshots are automatically saved to `tests/selenium/screenshots/`.
