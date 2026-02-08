from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from pymongo import MongoClient
from ai.recommendation import get_recommendation
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import os
from bson.objectid import ObjectId

app = Flask(__name__)
app.secret_key = "super_secret_key"  # Change this in production

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

# Connect to MongoDB
try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
    client.server_info() # Trigger connection to verify
    db = client["ai_learn"]
    users_collection = db["users"]
    print("Connected to MongoDB")
except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
    db = None
    users_collection = None

# User Class
class User(UserMixin):
    def __init__(self, user_data):
        self.id = str(user_data["_id"])
        self.username = user_data["username"]
        self.email = user_data.get("email", "")
        self.scores = user_data.get("scores", {})

    @staticmethod
    def get(user_id):
        if users_collection is None:
            return None
        user_data = users_collection.find_one({"_id": ObjectId(user_id)})
        return User(user_data) if user_data else None

    @staticmethod
    def get_by_username(username):
        if users_collection is None:
            return None
        user_data = users_collection.find_one({"username": username})
        return User(user_data) if user_data else None

@login_manager.user_loader
def load_user(user_id):
    return User.get(user_id)

@app.route("/")
def index():
    return render_template("landing.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        try:
            username = request.form.get("username")
            password = request.form.get("password")
            email = request.form.get("email")

            if users_collection is None:
                flash("Database connection error. Please try again later.", "error")
                return redirect(url_for("register"))

            if User.get_by_username(username):
                flash("Username already exists", "error")
                return redirect(url_for("register"))

            hashed_password = generate_password_hash(password)
            new_user = {
                "username": username,
                "email": email,
                "password": hashed_password,
                "scores": {
                    "Python": 0,
                    "SQL": 0,
                    "DSA": 0
                } # Initialize with 0 scores
            }
            result = users_collection.insert_one(new_user)
            
            # Auto-login after registration
            new_user["_id"] = result.inserted_id
            user = User(new_user)
            login_user(user)
            
            flash("Registration successful! Welcome.", "success")
            return redirect(url_for("dashboard"))
            
        except Exception as e:
            flash(f"An error occurred: {str(e)}", "error")
            return redirect(url_for("register"))
    
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        try:
            username = request.form.get("username")
            password = request.form.get("password")
            
            if users_collection is None:
                flash("Database connection error.", "error")
                return redirect(url_for("login"))

            user_data = users_collection.find_one({"username": username})
            
            if user_data and check_password_hash(user_data["password"], password):
                user = User(user_data)
                login_user(user)
                return redirect(url_for("dashboard"))
            
            flash("Invalid username or password", "error")
            return redirect(url_for("login"))
        except Exception as e:
            print(f"ERROR in login: {e}")
            flash(f"An error occurred: {str(e)}", "error")
            return redirect(url_for("login"))
        
    return render_template("login.html")

@app.route("/dashboard")
@login_required
def dashboard():
    # Use current_user instead of mock
    user_data = users_collection.find_one({"_id": ObjectId(current_user.id)})
    
    # Adapt User object to what get_recommendation expects (dict with 'scores')
    student_dict = {
        "name": user_data["username"],
        "scores": user_data.get("scores", {})
    }
    
    weak_topic, recommendation = get_recommendation(student_dict)
    
    return render_template(
        "dashboard.html",
        name=user_data["username"],
        weak_topic=weak_topic,
        recommendation=recommendation,
        scores=user_data.get("scores", {})
    )

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("index"))

from ai.generator import generate_quiz
from ai.tutor import get_ai_response

# ... (Previous imports and setup)

# Mock Content Data (Keep existing)
CONTENT_DATA = {
    "Course/Python Beginner": {"video_id": "_uQrJ0TkZlc", "desc": "Learn Python basics in this comprehensive course."}, 
    "Video/Data Structures": {"video_id": "RBSGKlAvoiM", "desc": "Introduction to Data Structures and Algorithms."}, 
    "Course/SQL Mastery": {"video_id": "HXV3zeQKqGY", "desc": "Master SQL with this full tutorial."} 
}

@app.route("/content/<type>/<path:title>")
@login_required
def content(type, title):
    key = f"{type}/{title}"
    content_info = CONTENT_DATA.get(key, {})
    video_id = content_info.get("video_id", "")
    description = content_info.get("desc", f"Content for {title}")
    
    return render_template("content.html", type=type, title=title, video_id=video_id, description=description)

@app.route("/chat", methods=["POST"])
@login_required
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    context = data.get("context", "general")
    
    # AI Tutor Logic
    response = get_ai_response(user_message, context)
    return {"response": response}

@app.route("/recommendations")
@login_required
def recommendations():
    return render_template("recommendations.html")

@app.route("/profile")
@login_required
def profile():
    user_data = users_collection.find_one({"_id": ObjectId(current_user.id)})
    return render_template("profile.html", user=user_data)

@app.route("/performance")
@login_required
def performance():
    user_data = users_collection.find_one({"_id": ObjectId(current_user.id)})
    history = user_data.get("quiz_history", [])
    return render_template("performance.html", scores=user_data.get("scores", {}), quiz_history=history)

@app.route("/quiz")
@login_required
def quiz():
    subject = request.args.get("subject", "Python")
    # Use AI Generator
    questions = generate_quiz(subject)
    return render_template("quiz.html", subject=subject, questions=questions)

@app.route("/submit_quiz", methods=["POST"])
@login_required
def submit_quiz():
    data = request.get_json()
    score = data.get("score")
    topic = data.get("topic", "Python")
    
    users_collection.update_one(
        {"_id": ObjectId(current_user.id)},
        {
            "$set": {f"scores.{topic}": score}, 
            "$push": {"quiz_history": {"topic": topic, "score": score, "date":  url_for('dashboard')}} 
        }
    )
    return "Quiz Submitted!"

    return "Quiz Submitted!"

if __name__ == "__main__":
    app.run(debug=True)
