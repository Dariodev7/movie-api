from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(
    title="Movie API",
    description="A complete Movie API for portfolio",
    version="1.0.0"
)

class Movie(BaseModel):
    id: Optional[int] = None
    title: str
    year: int
    genre: Optional[str] = None
    rating: Optional[float] = None
    director: Optional[str] = None
    duration: Optional[int] = None
    description: Optional[str] = None

# Database simulation
movies_db = [
    {
        "id": 1, 
        "title": "Inception", 
        "year": 2010, 
        "genre": "Sci-Fi", 
        "rating": 8.8, 
        "director": "Christopher Nolan",
        "duration": 148,
        "description": "A thief who steals corporate secrets through dream-sharing technology."
    },
    {
        "id": 2, 
        "title": "The Shawshank Redemption", 
        "year": 1994, 
        "genre": "Drama", 
        "rating": 9.3, 
        "director": "Frank Darabont",
        "duration": 142,
        "description": "Two imprisoned men bond over a number of years."
    },
    {
        "id": 3, 
        "title": "The Dark Knight", 
        "year": 2008, 
        "genre": "Action", 
        "rating": 9.0, 
        "director": "Christopher Nolan",
        "duration": 152,
        "description": "Batman faces the Joker in Gotham City."
    }
]

@app.get("/")
def read_root():
    return {
        "message": "🎬 Movie API - Complete Backend Ready!",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "get_movies": "GET /movies",
            "create_movie": "POST /movies",
            "get_movie": "GET /movies/{id}"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "Movie API"}

@app.get("/movies", response_model=List[Movie])
def get_movies():
    return movies_db

@app.post("/movies", response_model=Movie)
def create_movie(movie: Movie):
    new_id = max([m["id"] for m in movies_db]) + 1 if movies_db else 1
    movie_dict = movie.dict()
    movie_dict["id"] = new_id
    movies_db.append(movie_dict)
    return movie_dict

@app.get("/movies/{movie_id}", response_model=Movie)
def get_movie(movie_id: int):
    for movie in movies_db:
        if movie["id"] == movie_id:
            return movie
    return {"error": "Movie not found"}

@app.put("/movies/{movie_id}", response_model=Movie)
def update_movie(movie_id: int, movie: Movie):
    for idx, existing_movie in enumerate(movies_db):
        if existing_movie["id"] == movie_id:
            movie_dict = movie.dict()
            movie_dict["id"] = movie_id
            movies_db[idx] = movie_dict
            return movie_dict
    return {"error": "Movie not found"}

@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int):
    for idx, movie in enumerate(movies_db):
        if movie["id"] == movie_id:
            deleted_movie = movies_db.pop(idx)
            return {"message": "Movie deleted", "movie": deleted_movie}
    return {"error": "Movie not found"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
