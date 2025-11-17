from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ----------------------------------------
# 1. Fetch comments of tweet (Dummy)
# ----------------------------------------
@app.get("/comments")
def get_comments():
    comments = [
        {"id": 1, "text": "Nice work!", "commenter": "Alex Johnson"},
        {"id": 2, "text": "This project is awesome bro", "commenter": "Sarah Miller"},
        {"id": 3, "text": "Good", "commenter": "Mike Chen"},
        {"id": 4, "text": "Great explanation! Keep it up", "commenter": "Emily Rodriguez"},
        {"id": 5, "text": "Loved it!", "commenter": "David Kim"},
        {"id": 6, "text": "Amazing tutorial, very helpful indeed", "commenter": "Jessica Taylor"},
        {"id": 7, "text": "Well done", "commenter": "Chris Anderson"},
        {"id": 8, "text": "Superb!", "commenter": "Rachel Green"},
        {"id": 9, "text": "This helped me a lot, thanks!", "commenter": "Tom Williams"},
        {"id": 10, "text": "Good explanation, I understood everything clearly", "commenter": "Nina Patel"},
    ]
    return jsonify({"comments": comments})

# ----------------------------------------
# 2. Hide all red flag comments (Dummy API)
# ----------------------------------------
@app.post("/hide-red-flags")
def hide_red_flags():
    return jsonify({"message": "All red flag comments hidden!"}), 200

if __name__ == "__main__":
    app.run(debug=True)