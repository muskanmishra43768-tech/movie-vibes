import pandas as pd
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from config import Config


class MovieRecommender:

    def __init__(self):
        self.data_dir = Path(Config.DATA_DIR)

        self.movies = pd.DataFrame()
        self.similarity_matrix = None
        self.vectorizer = None

        self.load_data()

    # Load Movie Dataset
    def load_data(self):

        possible_files = [
            "processed_movies.csv",
            "movies.csv",
            "Movies.csv",
            "movie.csv"
        ]

        for filename in possible_files:

            file_path = self.data_dir / filename

            if file_path.exists():

                self.movies = pd.read_csv(file_path)

                self.movies.columns = (
                    self.movies.columns
                    .str.strip()
                    .str.lower()
                )

                break

        if self.movies.empty:
            print("Movie dataset not found.")
            return

        self.prepare_data()

    # Prepare Movie Data
    def prepare_data(self):

        if "title" not in self.movies.columns:
            print("Dataset must contain a title column.")
            self.movies = pd.DataFrame()
            return

        self.movies["title"] = (
            self.movies["title"]
            .fillna("")
            .astype(str)
            .str.strip()
        )

        self.movies = self.movies[
            self.movies["title"] != ""
        ].copy()

        text_columns = [
            "genres",
            "overview",
            "description",
            "tags",
            "keywords"
        ]

        available_columns = [
            col for col in text_columns
            if col in self.movies.columns
        ]

        if available_columns:

            self.movies["combined_features"] = (
                self.movies[available_columns]
                .fillna("")
                .astype(str)
                .agg(" ".join, axis=1)
            )

        else:

            self.movies["combined_features"] = (
                self.movies["title"]
            )

        self.movies.reset_index(drop=True, inplace=True)

        self.build_similarity_model()

    # Build Recommendation Model
    def build_similarity_model(self):

        if self.movies.empty:
            return

        self.vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        features = self.movies[
            "combined_features"
        ].fillna("")

        try:

            feature_matrix = self.vectorizer.fit_transform(
                features
            )

            self.similarity_matrix = cosine_similarity(
                feature_matrix,
                feature_matrix
            )

            print("Movie recommendation model ready!")

        except ValueError:

            self.similarity_matrix = None
            print("Not enough movie information to build model.")

    # Search Movies
    def search_movies(self, query):

        if self.movies.empty or not query:
            return []

        results = self.movies[
            self.movies["title"].str.contains(
                query,
                case=False,
                na=False,
                regex=False
            )
        ]

        return results.head(20).to_dict("records")

    # Get Top Movies
    def get_top_movies(self, limit=20):

        if self.movies.empty:
            return []

        movies = self.movies.copy()

        if "average_rating" in movies.columns:

            movies["average_rating"] = pd.to_numeric(
                movies["average_rating"],
                errors="coerce"
            ).fillna(0)

            movies = movies.sort_values(
                "average_rating",
                ascending=False
            )

        elif "rating" in movies.columns:

            movies["rating"] = pd.to_numeric(
                movies["rating"],
                errors="coerce"
            ).fillna(0)

            movies = movies.sort_values(
                "rating",
                ascending=False
            )

        return movies.head(limit).to_dict("records")

    # Recommend Similar Movies
    def recommend_similar_movies(
        self,
        movie_title,
        limit=10
    ):

        if (
            self.movies.empty
            or self.similarity_matrix is None
        ):
            return []

        matching_movies = self.movies[
            self.movies["title"].str.lower()
            == movie_title.lower()
        ]

        if matching_movies.empty:
            return []

        movie_index = matching_movies.index[0]

        similarity_scores = list(
            enumerate(
                self.similarity_matrix[movie_index]
            )
        )

        similarity_scores = sorted(
            similarity_scores,
            key=lambda x: x[1],
            reverse=True
        )

        recommendations = []

        for index, score in similarity_scores:

            if index == movie_index:
                continue

            movie = self.movies.iloc[index].to_dict()

            movie["similarity_score"] = round(
                float(score) * 100,
                2
            )

            recommendations.append(movie)

            if len(recommendations) >= limit:
                break

        return recommendations

    # Personalized Recommendations
    def get_personalized_recommendations(
        self,
        genre=None,
        limit=10
    ):

        if self.movies.empty:
            return []

        movies = self.movies.copy()

        if genre and "genres" in movies.columns:

            movies = movies[
                movies["genres"].str.contains(
                    genre,
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        if "average_rating" in movies.columns:

            movies["average_rating"] = pd.to_numeric(
                movies["average_rating"],
                errors="coerce"
            ).fillna(0)

            movies = movies.sort_values(
                "average_rating",
                ascending=False
            )

        return movies.head(limit).to_dict("records")


# Create Recommendation Engine
movie_recommender = MovieRecommender()


# Helper Functions
def search_movies(query):
    return movie_recommender.search_movies(query)


def get_top_movies(limit=20):
    return movie_recommender.get_top_movies(limit)


def recommend_similar_movies(movie_title, limit=10):
    return movie_recommender.recommend_similar_movies(
        movie_title,
        limit
    )


def get_personalized_recommendations(
    genre=None,
    limit=10
):
    return movie_recommender.get_personalized_recommendations(
        genre,
        limit
    )