# Tarot Classifier App
A full‑stack application that predicts tarot cards based on keywords or text.  
Frontend built with **Vue 3 + Vite**, backend built with **Flask**, model trained with **scikit‑learn**, and history stored in **SQLite**.

---

## Features
- Train a text classification model on 78 tarot cards using `train_data.csv`.
- Predict tarot cards from user input via Flask API.
- Save predictions with confidence and timestamp in SQLite.
- Vue frontend with:
  - **Predict page**: form input, prediction result.
  - **History page**: auto‑loads prediction history, shows table of past results.
  - Navigation links between pages.

---

## Project Structure
tarot-classifier/ 
├─ backend/ │ 
     ├─ app.py # Flask API │ 
     ├─ train_model.py # Training script │ 
     ├─ train_data.csv # Dataset (cards,keywords) │ 
     ├─ model.pkl # Saved model │ 
     ├─ requirements.txt # Python dependencies 
     │ └─ sqlite_db.db # SQLite database 
     
├─ frontend/ │ 
    ├─ package.json # Node dependencies │ 
    ├─ vite.config.js # Vite config │ 
    ├─ index.html 
        │ └─ src/ │ 
            ├─ main.js │ 
            ├─ App.vue │ 
            ├─ router.js 
        │ └─ components/ │ 
            ├─ NavBar.vue │ 
            ├─ Home.vue 
            │ └─ History.vue 

└─ README.md


---

## Backend Setup

### Prerequisites
- Python 3.10+
- pip

### Steps
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python train_model.py       # trains model.pkl
python app.py               # starts Flask server at http://127.0.0.1:5000

### Frontend Setup
cd frontend
npm install
npm run dev

### Usage flow
Open frontend in browser.
Navigate to Predict page.
Enter keywords or text.
Submit to see predicted card, confidence, and timestamp.
Navigate to History page.
History auto‑loads from backend.
If no records exist, shows “No history data yet.”

### Notes
train_data.csv must have format: CardName, keywords with spaces only.
Retrain model with train_model.py whenever dataset changes.
Delete sqlite_db.db to clear history.
Adjust frontend/.env to point to backend API if deployed elsewhere:
VITE_API_BASE=http://127.0.0.1:5000/api
