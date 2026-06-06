from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()

# Pydantic Model
class Movie(BaseModel):
    id: int
    title: str
    year: int
    imdb_rating: float
    collections: str


# To see all movies
@app.get("/movies")
def get_allmovies():

    with open("movies.json", "r") as file:
        data = json.load(file)

    return data


# To see a single movie
@app.get("/movies/{movie_id}")
def get_movie(movie_id: int):

    with open("movies.json", "r") as file:
        data = json.load(file)

    for movie in data:
        if movie["id"] == movie_id:
            return movie

    return {"Message": "Movie not found"}


# To add a new movie
@app.post("/movies")
def add_movie(movie: Movie):

    with open("movies.json", "r") as file:
        data = json.load(file)

    data.append(movie.dict())

    with open("movies.json", "w") as file:
        json.dump(data, file, indent=5)

    return {"Message": "New movie added"}


# To update movie details
@app.put("/movies/{movie_id}")
def update_movie(movie_id: int, updated_movie: Movie):

    with open("movies.json", "r") as file:
        data = json.load(file)

    for movie in data:

        if movie["id"] == movie_id:

            movie["title"] = updated_movie.title
            movie["year"] = updated_movie.year
            movie["imdb_rating"] = updated_movie.imdb_rating
            movie["collections"] = updated_movie.collections

            with open("movies.json", "w") as file:
                json.dump(data, file, indent=5)

            return {"Message": "Movie updated"}

    return {"Message": "Movie not found"}


# To delete a movie
@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int):

    with open("movies.json", "r") as file:
        data = json.load(file)

    for movie in data:

        if movie["id"] == movie_id:

            data.remove(movie)

            with open("movies.json", "w") as file:
                json.dump(data, file, indent=5)

            return {"Message": "Movie removed"}

    return {"Message": "Movie not found"}