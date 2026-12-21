import pandas as pd
from pathlib import Path

from config import Config


# =========================================
# MOVIE VIBES - DATA PREPROCESSING
# =========================================

DATA_DIR = Path(Config.DATA_DIR)


def find_csv_file(possible_names):
    """
    Find a CSV file using possible filenames.
    """

    for filename in possible_names:

        file_path = DATA_DIR / filename

        if file_path.exists():
            return file_path

    return None


def load_movies():
    """
    Load movie information from the dataset.
    """

    movie_file = find_csv_file([
        "movies.csv",
        "Movies.csv",
        "movie.csv"
    ])

    if movie_file is None:

        raise FileNotFoundError(
            "Movies CSV file not found inside the data folder."
        )

    movies = pd.read_csv(movie_file)

    movies.columns = movies.columns.str.strip().str.lower()

    if "title" not in movies.columns:

        raise ValueError(
            "Movie dataset must contain a title column."
        )

    if "movie_id" not in movies.columns and "movieid" in movies.columns:
        movies.rename(columns={"movieid": "movie_id"}, inplace=True)

    movies["title"] = movies["title"].fillna("").astype(str).str.strip()

    movies = movies[movies["title"] != ""]

    if "genres" not in movies.columns:
        movies["genres"] = ""

    movies["genres"] = movies["genres"].fillna("").astype(str)

    movies.drop_duplicates(
        subset=["title"],
        inplace=True
    )

    movies.reset_index(drop=True, inplace=True)

    return movies


def load_ratings():
    """
    Load movie ratings if the ratings file exists.
    """

    ratings_file = find_csv_file([
        "ratings.csv",
        "Ratings.csv",
        "rating.csv"
    ])

    if ratings_file is None:
        return None

    ratings = pd.read_csv(ratings_file)

    ratings.columns = ratings.columns.str.strip().str.lower()

    if "movie_id" not in ratings.columns and "movieid" in ratings.columns:
        ratings.rename(columns={"movieid": "movie_id"}, inplace=True)

    required_columns = ["movie_id", "rating"]

    for column in required_columns:

        if column not in ratings.columns:

            raise ValueError(
                f"Ratings dataset must contain {column} column."
            )

    ratings["rating"] = pd.to_numeric(
        ratings["rating"],
        errors="coerce"
    )

    ratings.dropna(
        subset=["movie_id", "rating"],
        inplace=True
    )

    return ratings


def clean_movie_data():
    """
    Clean and prepare movie dataset.
    """

    movies = load_movies()

    ratings = load_ratings()

    if ratings is not None:

        rating_summary = ratings.groupby("movie_id").agg(
            average_rating=("rating", "mean"),
            rating_count=("rating", "count")
        ).reset_index()

        if "movie_id" in movies.columns:

            movies = movies.merge(
                rating_summary,
                on="movie_id",
                how="left"
            )

    if "average_rating" not in movies.columns:
        movies["average_rating"] = 0.0

    if "rating_count" not in movies.columns:
        movies["rating_count"] = 0

    movies["average_rating"] = movies["average_rating"].fillna(0)

    movies["rating_count"] = movies["rating_count"].fillna(0)

    return movies


def prepare_movie_features(movies):
    """
    Prepare text features for recommendation algorithms.
    """

    movies = movies.copy()

    movies["genres"] = movies["genres"].fillna("").astype(str)

    movies["title"] = movies["title"].fillna("").astype(str)

    # Convert genres into searchable text
    movies["genres"] = movies["genres"].str.replace(
        "|",
        " ",
        regex=False
    )

    # Create combined movie features
    movies["combined_features"] = (
        movies["title"] + " " +
        movies["genres"]
    )

    return movies


def save_processed_data(movies):
    """
    Save processed movie dataset.
    """

    output_file = DATA_DIR / "processed_movies.csv"

    movies.to_csv(
        output_file,
        index=False
    )

    print("Processed dataset saved successfully!")

    print("File location:", output_file)

    print("Total movies:", len(movies))


def main():

    print("===================================")

    print("      MOVIE VIBES PREPROCESSING")

    print("===================================")

    movies = clean_movie_data()

    movies = prepare_movie_features(movies)

    save_processed_data(movies)

    print("Data preprocessing completed!")


if __name__ == "__main__":

    main()