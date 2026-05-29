from flask import Flask, render_template, request, redirect
from db import init_db
from expense import add_expense, get_expenses
from happy import add_happy_moment, get_happy_moments
from ideas import get_weekly_idea

app = Flask(__name__, template_folder="../frontend/templates", static_folder="../frontend/static")
init_db()

@app.route("/")
def index():
    expenses = get_expenses()
    happy_moments = get_happy_moments()
    idea = get_weekly_idea()
    return render_template("index.html", expenses=expenses, happy_moments=happy_moments, idea=idea)

@app.route("/add_expense", methods=["POST"])
def add_expense_route():
    add_expense(request.form["date"], request.form["description"], float(request.form["amount"]), request.form["category"])
    return redirect("/")

@app.route("/add_happy", methods=["POST"])
def add_happy_route():
    add_happy_moment(request.form["date"], request.form["moment"])
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)