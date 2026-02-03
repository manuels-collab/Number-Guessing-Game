from flask import Blueprint, render_template, request, session, redirect, url_for
from .logic import generate_number, check_guess

bp = Blueprint("home", __name__)

@bp.route("/", methods=["GET", "POST"])
def main_page():

    # Step 1: User sets range
    if request.method == "POST" and "set_range" in request.form:
        min_val = int(request.form["min"])
        max_val = int(request.form["max"])

        session["min"] = min_val
        session["max"] = max_val
        session["random_number"] = generate_number(min_val, max_val)
        session["counter"] = 0

        return redirect(url_for("home.main_page"))

    result = None

    # Step 2: User guesses
    if request.method == "POST" and "guess" in request.form:
        user_guess = int(request.form["guess"])

        result = check_guess(
            user_guess,
            session["random_number"],
            session["counter"]
        )

        session["counter"] = result["counter"]

        if result["status"] == "correct":
            session.clear()

    return render_template("index.html", result=result)
