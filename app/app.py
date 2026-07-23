from flask import Flask, render_template, request

from app.recommendation.movie_recommender import (
    recommend_by_movie,
    recommend_by_hero,
    recommend_by_genre,
    recommend_by_mood
)

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/home")
def home():
    return render_template("home.html")


@app.route("/recommend", methods=["POST"])
def recommend():

    recommend_type = request.form["recommend_type"]
    search = request.form["search"]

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