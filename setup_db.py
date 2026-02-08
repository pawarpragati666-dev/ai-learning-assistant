from pymongo import MongoClient

try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
    # Trigger connection to verify
    client.server_info()
    print("MongoDB connection successful.")
    
    db = client["ai_learn"]
    students = db["students"]
    
    # Check if student exists
    if not students.find_one({"name": "Rahul"}):
        print("Seeding database with student 'Rahul'...")
        students.insert_one({
            "name": "Rahul",
            "scores": {
                "Python": 80,
                "SQL": 40,
                "DSA": 60
            }
        })
        print("Seeding complete.")
    else:
        print("Student 'Rahul' already exists.")
        
except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
    print("Please ensure MongoDB is running on localhost:27017")
