# Student Performance Prediction System

A beginner-friendly Machine Learning project that estimates a student's expected final score from study hours, attendance, previous score, completed assignments, and sleep hours.

## Important note
The included CSV is a **synthetic educational dataset** generated for this project. It is not collected from real students and must not be used for real academic decisions.

## Project files
- `app.py` — Streamlit web application
- `train_model.py` — trains and saves the Random Forest model
- `data/student_performance.csv` — sample dataset (500 rows)
- `requirements.txt` — Python dependencies
- `Project_Report.pdf` — project overview and screenshots
- `screenshots/` — sample project screens

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Train the model:
   ```bash
   python train_model.py
   ```
5. Start the app:
   ```bash
   streamlit run app.py
   ```
6. Open the local URL shown in the terminal (usually `http://localhost:8501`).

The app also attempts to train the model automatically if the model file is missing.

## GitHub upload
Create a new public repository named `student-performance-prediction-system`, then upload all project files and folders. Do not upload passwords, API keys, or private data.
