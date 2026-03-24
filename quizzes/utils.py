def generate_questions(topic, difficulty, count):
    questions = []

    for i in range(count):
        questions.append({
            "question_text": f"What is {topic} question {i+1}?",
            "option_a": "Option A",
            "option_b": "Option B",
            "option_c": "Option C",
            "option_d": "Option D",
            "correct_answer": "A"
        })

    return questions