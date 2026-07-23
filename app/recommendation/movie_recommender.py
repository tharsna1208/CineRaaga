import pandas as pd

df = pd.read_excel("app/dataset/telugu_movies_dataset_final.xlsx")


def recommend_by_movie(movie):
    movies = df[df["movie_name"].str.contains(movie, case=False, na=False)]
    return movies.head(10)


def recommend_by_hero(hero):
    movies = df[df["hero"].str.contains(hero, case=False, na=False)]
    return movies.head(10)


def recommend_by_genre(genre):
    movies = df[df["genre"].str.contains(genre, case=False, na=False)]
    return movies.head(10)


def recommend_by_mood(mood):
    movies = df[df["mood"].str.contains(mood, case=False, na=False)]
    return movies.head(10)