from flask import Flask, redirect, render_template, request, session, url_for
import database

app = Flask(__name__)
app.secret_key = "quiz-master-dev-secret-key"  # Change in production

# Ensure the database exists when the app starts
database.init_db()


@app.route("/", methods=["GET"])
def index():
    """Homepage."""
    return render_template("index.html")


@app.route("/categories", methods=["GET"])
def categories():
    """Display all available quiz categories."""
    all_categories = database.get_all_categories()
    return render_template("categories.html", categories=all_categories)


@app.route("/quiz/<int:category_id>", methods=["GET", "POST"])
def quiz(category_id):
    """Display one question at a time for the selected category."""
    category = database.get_category_by_id(category_id)
    if category is None:
        return redirect(url_for("categories"))

    questions = database.get_questions_by_category(category_id)
    total_questions = len(questions)
    if total_questions == 0:
        return redirect(url_for("categories"))

    answers_key = f"answers_{category_id}"

    # Starting a fresh quiz via GET
    if request.method == "GET":
        session[answers_key] = {}
        current_index = 0
    else:
        # Save the answer submitted for the current question
        current_index = int(request.form.get("current_index", 0))
        selected_answer = request.form.get("answer")
        saved_answers = session.get(answers_key, {})

        if selected_answer and current_index < total_questions:
            q_id = str(questions[current_index]["id"])
            saved_answers[q_id] = selected_answer
            session[answers_key] = saved_answers

        # Advance to the next question
        current_index += 1
        if current_index >= total_questions:
            return redirect(url_for("submit_quiz", category_id=category_id), code=307)

    current_question = questions[current_index]
    is_last = current_index == total_questions - 1

    return render_template(
        "quiz.html",
        category=category,
        question=current_question,
        current_index=current_index,
        question_number=current_index + 1,
        total_questions=total_questions,
        is_last=is_last,
    )


@app.route("/quiz/<int:category_id>/submit", methods=["POST"])
def submit_quiz(category_id):
    """Receive answers, calculate the score, store in session, and redirect to results."""
    category = database.get_category_by_id(category_id)
    if category is None:
        return redirect(url_for("categories"))

    questions = database.get_questions_by_category(category_id)
    total_questions = len(questions)
    answers_key = f"answers_{category_id}"
    saved_answers = session.get(answers_key, {})

    # Save the final question's answer if included in this POST
    last_index = request.form.get("current_index")
    last_answer = request.form.get("answer")
    if last_index is not None and last_answer:
        idx = int(last_index)
        if 0 <= idx < total_questions:
            saved_answers[str(questions[idx]["id"])] = last_answer

    # Calculate score
    correct_count = 0
    for q in questions:
        user_answer = saved_answers.get(str(q["id"]))
        if user_answer == q["correct_answer"]:
            correct_count += 1

    incorrect_count = total_questions - correct_count
    percentage = round((correct_count / total_questions) * 100) if total_questions else 0

    # Store results temporarily in Flask session
    session["last_result"] = {
        "category_name": category["name"],
        "total_questions": total_questions,
        "correct_answers": correct_count,
        "incorrect_answers": incorrect_count,
        "percentage": percentage,
    }

    # Clear saved answers for this quiz
    session.pop(answers_key, None)

    return redirect(url_for("result"))


@app.route("/result", methods=["GET"])
def result():
    """Display the quiz results from the Flask session."""
    quiz_result = session.get("last_result")
    if not quiz_result:
        return redirect(url_for("index"))

    return render_template("result.html", result=quiz_result)


if __name__ == "__main__":
    app.run(debug=True)