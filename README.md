# Mind Metric - Personality Prediction System

A comprehensive web application for personality prediction and analysis using quizzes, text analysis, and matchmaking features.

## 🌟 Features

### 1. **Personality Quiz**

- Take a 20-question personality assessment
- Get classified into personality types: Extrovert, Ambivert, Thinker, Feeler, or Introvert
- Results are stored in the database with timestamps

### 2. **Text Analyzer**

- Analyze text for sentiment (Positive, Negative, Neutral)
- Detect dominant emotions (Happy, Sad, Anger, Fear)
- Evaluate mental state (Confident, Stressed, Neutral)
- Emoji sentiment analysis
- Visual emotion distribution graph

### 3. **Matchmaking**

- Find users with similar personality types
- Connect with like-minded individuals based on quiz results

### 4. **Daily Insights**

- Receive daily mental wellness tips
- Rotating motivational messages and self-improvement suggestions

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, Jinja2 Templates
- **Database:** MySQL
- **Libraries:**
  - Flask-CORS (Cross-Origin Resource Sharing)
  - mysql-connector-python
  - matplotlib (for visualization)

## 📁 Project Structure

```
sem_project_merged/
├── backend/
│   ├── app.py                 # Backend API server
│   ├── requirements.txt       # Python dependencies
│   ├── questions.json         # Question bank
│   └── extract_questions.py   # Question extraction utility
├── frontend/
│   └── sem_web/
│       ├── app.py             # Main Flask application
│       ├── questions.json     # Quiz questions
│       ├── static/
│       │   └── style.css      # Stylesheets
│       └── templates/
│           ├── base.html          # Base template
│           ├── index.html         # Home page
│           ├── quiz.html          # Quiz page
│           ├── results.html       # Results display
│           ├── text_analyzer.html # Text analysis page
│           ├── matchmaking.html   # Matchmaking page
│           └── daily_insights.html# Daily tips page
├── database.sql               # Database schema
└── README.md
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.x
- MySQL Server
- pip (Python package manager)

### 1. Clone the Repository

```bash
git clone <repository-url>
cd sem_project_merged
```

### 2. Set Up the Database

```sql
-- Run in MySQL
CREATE DATABASE mind_metric;

USE sem_project;

CREATE TABLE results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    age INT,
    score INT NOT NULL,
    personality TEXT,
    personality_type VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 3. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Configure Database Connection

Update the database credentials in `frontend/sem_web/app.py`:

```python
db = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="your_username",
    password="your_password",
    database="sem_project"
)
```

### 5. Run the Application

```bash
cd frontend/sem_web
python app.py
```

The application will be available at `http://localhost:5000`

## 📖 Usage

1. **Home Page:** Navigate through the available features
2. **Quiz:** Enter your details and answer 20 personality questions
3. **Text Analyzer:** Paste any text to analyze sentiment and emotions
4. **Matchmaking:** Find users with similar personality types
5. **Daily Insights:** Get daily wellness tips

## 🔌 API Endpoints

| Endpoint          | Method   | Description                 |
| ----------------- | -------- | --------------------------- |
| `/`               | GET      | Home page                   |
| `/quiz`           | GET/POST | Personality quiz            |
| `/text_analyzer`  | GET/POST | Text analysis tool          |
| `/matchmaking`    | GET/POST | Find personality matches    |
| `/daily_insights` | GET      | Daily wellness tips         |
| `/results`        | GET      | View all results            |
| `/getResults`     | GET      | API to fetch results (JSON) |

## 🧠 Personality Types

| Score Range | Personality Type | Description                              |
| ----------- | ---------------- | ---------------------------------------- |
| 45+         | Extrovert        | Outgoing and organized with some anxiety |
| 35-44       | Ambivert         | Social with balanced emotions            |
| 25-34       | Thinker          | Logical and analytical planner           |
| 15-24       | Feeler           | Emotionally aware and empathetic         |
| 0-14        | Introvert        | Introverted and relaxed                  |

## 📝 License

This project is for educational purposes.
