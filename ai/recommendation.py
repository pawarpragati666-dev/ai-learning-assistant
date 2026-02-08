def get_recommendation(student):
    scores = student["scores"]

    weak_topic = min(scores, key=scores.get)

    if scores[weak_topic] < 50:
        recommendation = f"Practice beginner {weak_topic}"
    else:
        recommendation = f"Advance to next level of {weak_topic}"

    return weak_topic, recommendation
