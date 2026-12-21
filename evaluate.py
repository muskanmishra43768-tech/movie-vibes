import pandas as pd
import numpy as np

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error

from config import Config


class ModelEvaluator:

    def __init__(self):
        self.data_dir = Path(Config.DATA_DIR)
        self.results = {}

    # Load Ratings Dataset
    def load_ratings(self):

        possible_files = [
            "ratings.csv",
            "Ratings.csv",
            "rating.csv"
        ]

        for filename in possible_files:

            file_path = self.data_dir / filename

            if file_path.exists():

                ratings = pd.read_csv(file_path)

                ratings.columns = (
                    ratings.columns
                    .str.strip()
                    .str.lower()
                )

                rename_columns = {
                    "userid": "user_id",
                    "movieid": "movie_id"
                }

                ratings.rename(
                    columns=rename_columns,
                    inplace=True
                )

                required_columns = [
                    "user_id",
                    "movie_id",
                    "rating"
                ]

                if all(
                    col in ratings.columns
                    for col in required_columns
                ):
                    return ratings

        return None

    # Evaluate Rating Prediction
    def evaluate_rating_prediction(self):

        ratings = self.load_ratings()

        if ratings is None:
            return {
                "status": "Dataset not available",
                "rmse": None,
                "mae": None
            }

        ratings["rating"] = pd.to_numeric(
            ratings["rating"],
            errors="coerce"
        )

        ratings.dropna(
            subset=["user_id", "movie_id", "rating"],
            inplace=True
        )

        if len(ratings) < 3:
            return {
                "status": "Insufficient rating data",
                "rmse": None,
                "mae": None
            }

        train, test = train_test_split(
            ratings,
            test_size=0.2,
            random_state=42
        )

        # Calculate average rating of each user
        user_means = train.groupby(
            "user_id"
        )["rating"].mean()

        global_mean = train["rating"].mean()

        # Predict test ratings
        predictions = test["user_id"].map(
            user_means
        ).fillna(global_mean)

        actual = test["rating"]

        rmse = np.sqrt(
            mean_squared_error(
                actual,
                predictions
            )
        )

        mae = mean_absolute_error(
            actual,
            predictions
        )

        return {
            "status": "Success",
            "rmse": round(float(rmse), 4),
            "mae": round(float(mae), 4)
        }

    # Evaluate Recommendation Quality
    def evaluate_precision_recall(self, threshold=4.0):

        ratings = self.load_ratings()

        if ratings is None:
            return {
                "status": "Dataset not available",
                "precision": None,
                "recall": None
            }

        ratings["rating"] = pd.to_numeric(
            ratings["rating"],
            errors="coerce"
        )

        ratings.dropna(
            subset=["user_id", "movie_id", "rating"],
            inplace=True
        )

        if ratings.empty:
            return {
                "status": "No valid ratings",
                "precision": None,
                "recall": None
            }

        # Positive ratings are relevant movies
        relevant = ratings[
            ratings["rating"] >= threshold
        ]

        total_relevant = len(relevant)

        if total_relevant == 0:
            return {
                "status": "No relevant ratings found",
                "precision": 0.0,
                "recall": 0.0
            }

        # Use average rating as a simple ranking baseline
        movie_scores = ratings.groupby(
            "movie_id"
        )["rating"].mean()

        recommended = set(
            movie_scores[
                movie_scores >= threshold
            ].index
        )

        actual_relevant = set(
            relevant["movie_id"]
        )

        true_positive = len(
            recommended.intersection(actual_relevant)
        )

        precision = (
            true_positive / len(recommended)
            if recommended else 0
        )

        recall = (
            true_positive / len(actual_relevant)
            if actual_relevant else 0
        )

        return {
            "status": "Success",
            "precision": round(float(precision), 4),
            "recall": round(float(recall), 4)
        }

    # Complete Evaluation Report
    def run_evaluation(self):

        rating_metrics = (
            self.evaluate_rating_prediction()
        )

        recommendation_metrics = (
            self.evaluate_precision_recall()
        )

        self.results = {
            "rmse": rating_metrics["rmse"],
            "mae": rating_metrics["mae"],
            "precision": recommendation_metrics["precision"],
            "recall": recommendation_metrics["recall"],
            "rating_status": rating_metrics["status"],
            "recommendation_status": recommendation_metrics["status"]
        }

        return self.results


# Create Evaluator
evaluator = ModelEvaluator()


# Helper Function
def get_evaluation_results():

    return evaluator.run_evaluation()


if __name__ == "__main__":

    print("================================")
    print("       MOVIE VIBES EVALUATION")
    print("================================")

    results = get_evaluation_results()

    for metric, value in results.items():
        print(f"{metric.upper()}: {value}")