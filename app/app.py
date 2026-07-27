from flask import Flask, render_template, request, session

from app.recommendation.movie_recommender import (
    recommend_by_movie,
    recommend_by_hero,
    recommend_by_genre,
    recommend_by_mood
)

app = Flask(__name__)

app.secret_key = "cineraaga_secret_key"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/home")
def home():
    return render_template("home.html")


@app.route("/recommend", methods=["POST"])
def recommend():

    session["recommend_type"] = request.form["recommend_type"]
    session["search"] = request.form["search"]

    return render_template("loading.html")


@app.route("/results")
def results():

    recommend_type = session.get("recommend_type")
    search = session.get("search")

    if recommend_type == "movie":
        movies = recommend_by_movie(search)

    elif recommend_type == "hero":
        movies = recommend_by_hero(search)

    elif recommend_type == "genre":
        movies = recommend_by_genre(search)

    else:
        movies = recommend_by_mood(search)

    return render_template(
        "results.html",
        movies=movies.to_dict(orient="records"),
        recommend_type=recommend_type,
        search=search
    )


if __name__ == "__main__":
    app.run(debug=True)