from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import mysql.connector
import datetime
import json
import random
import re
import os
import matplotlib.pyplot as plt

# IMPORTANT: static_folder explicitly set
app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)
CORS(app)

# -------------------- MYSQL CONNECTION --------------------
db = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="system",
    database="sem_project"
)
cursor = db.cursor(dictionary=True)

# -------------------- LOAD QUESTIONS --------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

QUESTIONS_PATH = os.path.join(BASE_DIR, "questions.json")

with open(QUESTIONS_PATH, "r", encoding="utf-8") as f:
    question_bank = json.load(f)


# -------------------- HOME --------------------
@app.route('/')
def home():
    return render_template('index.html')




# -------------------- QUIZ --------------------
@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    result = None

    if request.method == 'POST':
        try:
            username = request.form['username']
            email = request.form['email']
            age = int(request.form['age'])

            # Collect all answers (they are numeric values)
            answers = []
            for key, value in request.form.items():
                if key.startswith("q_"):  # only question fields
                    answers.append(int(value))

            total = sum(answers)

            # Personality classification (example logic)
            # Personality classification (description)
            if total >= 45:
                personality = 'Outgoing and organized with some anxiety.'
                personality_type = 'Extrovert'
            elif total >= 35:
                personality = 'Social with balanced emotions.'
                personality_type = 'Ambivert'
            elif total >= 25:
                personality = 'Logical and analytical planner.'
                personality_type = 'Thinker'
            elif total >= 15:
                personality = 'Emotionally aware and empathetic.'
                personality_type = 'Feeler'
            else:
                personality = 'Introverted and relaxed.'
                personality_type = 'Introvert'


            result = {
                'username': username,
                'email': email,
                'age': age,
                'score': total,
                'personality': personality,
                'personality_type': personality_type
            }

            # ✅ Save result in MySQL
            cursor.execute(
                "INSERT INTO results (username, email, age, score, personality, created_at, personality_type) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                (username, email, age, total, personality, datetime.datetime.now(),personality_type)
            )
            db.commit()

            # After saving → show results.html page
            return render_template('results.html', result=result)

        except Exception as e:
            result = {'error': f'Error: {str(e)}'}

    # GET request → load random questions
    selected_questions = random.sample(question_bank, 20)  # pick 20 random questions
    return render_template('quiz.html', questions=selected_questions)





# -------------------- TEXT ANALYZER (FINAL FIXED) --------------------
@app.route('/text_analyzer', methods=['GET', 'POST'])
def text_analyzer():
    analysis = None
    graph_filename = None

    if request.method == 'POST':
        text = request.form.get('text', '')

        if not text.strip():
            analysis = {'error': 'Please enter some text.'}
            return render_template('text_analyzer.html', analysis=analysis)

        # -------- Preprocessing --------
        text_lower = text.lower()
        words = re.findall(r'\b\w+\b', text_lower)

        # -------- Sentiment --------
        positive_words = {'happy': 2, 'joy': 2, 'love': 3, 'great': 2, 'good': 1}
        negative_words = {'sad': -2, 'angry': -3, 'hate': -3, 'bad': -2, 'anxious': -2}

        sentiment_score = sum(
            positive_words.get(w, 0) + negative_words.get(w, 0)
            for w in words
        )

        if sentiment_score > 1:
            sentiment = 'Positive'
        elif sentiment_score < -1:
            sentiment = 'Negative'
        else:
            sentiment = 'Neutral'

        # -------- Emoji Sentiment --------
        emoji_map = {
            '😊': 'Positive', '😄': 'Positive', '😍': 'Positive',
            '😡': 'Negative', '😢': 'Negative', '😭': 'Negative'
        }

        emoji_counts = {'Positive': 0, 'Negative': 0, 'Neutral': 0}
        for ch in text:
            if ch in emoji_map:
                emoji_counts[emoji_map[ch]] += 1

        # -------- Emotion Detection --------
        emotions = {
            'Happy': ['happy', 'joy', 'excited', 'love'],
            'Sad': ['sad', 'cry', 'depressed'],
            'Anger': ['angry', 'hate'],
            'Fear': ['worried', 'anxious', 'scared']
        }

        emotion_scores = {e: 0 for e in emotions}
        for emotion, keys in emotions.items():
            emotion_scores[emotion] = sum(w in keys for w in words)

        dominant_emotion = max(emotion_scores, key=emotion_scores.get)

        # -------- Confidence vs Stress --------
        confidence_words = ['sure', 'confident', 'definitely', 'clearly', 'strong']
        stress_words = ['worried', 'anxious', 'nervous', 'stress', 'scared']

        confidence_score = sum(w in confidence_words for w in words)
        stress_score = sum(w in stress_words for w in words)

        if confidence_score > stress_score:
            mental_state = 'Confident'
        elif stress_score > confidence_score:
            mental_state = 'Stressed'
        else:
            mental_state = 'Neutral'

        # -------- GRAPH (SAVE TO FLASK STATIC FOLDER) --------
        plt.figure()
        plt.bar(emotion_scores.keys(), emotion_scores.values())
        plt.title('Emotion Distribution')
        plt.xlabel('Emotion')
        plt.ylabel('Frequency')

        graph_filename = f"emotion_graph_{int(datetime.datetime.now().timestamp())}.png"
        graph_path = os.path.join(app.static_folder, graph_filename)

        plt.savefig(graph_path)
        plt.close()

        analysis = {
            'word_count': len(words),
            'sentiment': sentiment,
            'sentiment_score': sentiment_score,
            'emoji_sentiment': emoji_counts,
            'dominant_emotion': dominant_emotion,
            'mental_state': mental_state
        }

    return render_template(
        'text_analyzer.html',
        analysis=analysis,
        graph_filename=graph_filename
    )




# -------------------- SOCIAL MEDIA PROFILER --------------------
@app.route('/social_media')
def social_media():
    return render_template('social_media.html')




# -------------------- MATCHMAKING --------------------
@app.route('/matchmaking', methods=['GET', 'POST'])
def matchmaking():
    matches = []
    personality = None

    if request.method == 'POST':
        personality = request.form.get('personality')

        if personality:
            cursor.execute(
                "SELECT username, email FROM results WHERE personality_type = %s",
                (personality,)
            )
            matches = cursor.fetchall()

    return render_template(
        'matchmaking.html',
        matches=matches,
        personality=personality
    )






# -------------------- DAILY INSIGHTS --------------------
@app.route('/daily_insights')
def daily_insights():
    tips = [
        'Take 5 minutes to meditate today.',
        'Reach out to a friend and share how you feel.',
        'Write down 3 things you are grateful for.',
        'Challenge yourself to learn something new.',
        'Spend time in nature for better mental clarity.',
    ]
    day = datetime.datetime.now().day
    tip = tips[day % len(tips)]
    return render_template('daily_insights.html', tip=tip)


# -------------------- RESULTS PAGE --------------------
@app.route('/results')
def results_page():
    cursor.execute("SELECT * FROM results ORDER BY created_at DESC")
    data = cursor.fetchall()
    return render_template('results.html', results=data)



# -------------------- API (OPTIONAL) --------------------
@app.route('/getResults', methods=['GET'])
def get_results():
    cursor.execute("SELECT * FROM results ORDER BY created_at DESC")
    return jsonify(cursor.fetchall())

# -------------------- MAIN --------------------
if __name__ == '__main__':
    app.run(debug=True)
