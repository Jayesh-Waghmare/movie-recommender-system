# 🎬 Movie Recommender System

---

This project follows a structured Machine Learning workflow:

* Data preprocessing and cleaning
* Exploratory Data Analysis (EDA)
* Feature engineering (text/vectorization)
* Similarity computation (recommendation logic)
* Deployment-ready application

---

## 📂 Project Structure

```bash
movie-recommender-system/
│── app.py                     # Streamlit app
│── model.pkl                  # Trained similarity/model
│── movies.pkl                 # Processed movie data
│── movie_recommender.ipynb
│── .gitignore
│── README.md
```

---

## 📊 Dataset

Dataset is sourced from Kaggle / TMDB movie dataset:

👉 https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata

## ⚙️ Tech Stack

* **Language:** Python
* **Libraries:** Pandas, NumPy, Scikit-learn
* **NLP:** CountVectorizer / text processing
* **Similarity:** Cosine Similarity
* **Deployment:** Streamlit

---

## 🔍 Features Used

* Movie title
* Genres
* Keywords
* Cast
* Crew (director)
* Overview (description)

---

## 🤖 Model Details

* Approach: Content-Based Filtering
* Techniques:

  * Text vectorization (Bag of Words / CountVectorizer)
  * Cosine similarity for recommendation
* Output:

  * Top N similar movies based on selected movie

---

## 🚀 How It Works

1. Combine important features into a single text
2. Convert text into vectors
3. Compute similarity between movies
4. Recommend closest matches

---
