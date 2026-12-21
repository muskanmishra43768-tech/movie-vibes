# 🎬 Movie Vibes
### Discover. Explore. Enjoy.

Movie Vibes is a web-based Movie Recommendation System developed using Python and Flask.

It helps users discover movies, explore popular titles, and find similar movies through a content-based recommendation approach.

---

## 1. Project Overview

Movie Vibes is designed to provide users with a simple and interactive movie discovery experience.

The system analyses movie information such as genres, descriptions and keywords to identify similarities between movies and recommend relevant titles.

---

## 2. Project Objectives

- To develop a user-friendly movie recommendation website.
- To provide movie search functionality.
- To recommend similar movies.
- To display popular and top-rated movies.
- To provide personalized movie suggestions.
- To evaluate recommendation performance.

---

## 3. Main Features

### User Authentication
- User Registration
- Secure Login
- Logout
- User Profile

### Movie Discovery
- Explore Movies
- Search Movies
- Top Movies
- Similar Movie Recommendations
- Personalized Recommendations

### Model Evaluation
- Precision
- Recall
- Root Mean Square Error (RMSE)
- Mean Absolute Error (MAE)

---

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Flask | Web Framework |
| HTML | Web Page Structure |
| CSS | Website Styling |
| JavaScript | Interactive Features |
| SQLite | Database |
| Pandas | Dataset Processing |
| NumPy | Numerical Operations |
| Scikit-learn | Recommendation Algorithm |

---

## 5. Recommendation Technique

Movie Vibes uses Content-Based Filtering.

The system analyses movie features and converts textual information into numerical vectors using TF-IDF.

Cosine Similarity is then used to calculate similarity between movies.

Movies with higher similarity scores are considered more relevant recommendations.

---

## 6. Project Structure

```text
Movie Vibes/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   ├── auth/
│   └── dashboard/
│
├── data/
├── instance/
│
├── app.py
├── config.py
├── models.py
├── recommender.py
├── preprocess.py
├── evaluate.py
├── requirements.txt
└── README.md