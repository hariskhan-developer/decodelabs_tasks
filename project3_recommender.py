# Task 3: Simple Movie Recommendation Engine
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 1. Movies ka dataset (Genres aur Keywords ke sath)
movies_data = {
    'Movie_ID': [1, 2, 3, 4, 5, 6],
    'Title': ['The Dark Knight', 'Inception', 'Interstellar', 'The Avengers', 'Iron Man', 'Shutter Island'],
    'Genre_Keywords': ['action thriller superhero dc batman', 'sci-fi thriller dreams leonardo', 'sci-fi space adventure physics', 'action superhero marvel avengers', 'action superhero marvel ironman', 'thriller mystery psychological mind']
}

df_movies = pd.DataFrame(movies_data)
print("--- Available Movies ---")
print(df_movies[['Title', 'Genre_Keywords']])

# 2. Text data ko numbers (Vectors) mein convert karna
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(df_movies['Genre_Keywords'])

# 3. Movies ke beech mein Cosine Similarity nikalna
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

# 4. Recommendation Function
def get_recommendations(movie_title, cosine_sim=cosine_sim):
    # Movie ka index nikalna
    try:
        idx = df_movies[df_movies['Title'] == movie_title].index[0]
    except IndexError:
        return f"Movie '{movie_title}' list mein nahi hai!"
        
    # Us movie ki baaki sab movies ke sath similarity scores lena
    sim_scores = list(enumerate(cosine_sim[idx]))
    
    # Scores ke mutabik movies ko sort karna (highest score pehle)
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    
    # Top 2 milti-julti movies nikalna (Pehli wali toh khud wahi movie hogi, isliye index 1 aur 2)
    movie_indices = [i[0] for i in sim_scores[1:3]]
    
    return df_movies['Title'].iloc[movie_indices].tolist()

# 5. Test karna: 'The Avengers' ke liye recommendations check karein
input_movie = 'The Avengers'
recommended = get_recommendations(input_movie)

print(f"\nKyunki aapne '{input_movie}' dekhi, hum aapko yeh suggest karte hain:")
for i, movie in enumerate(recommended, 1):
    print(f"{i}. {movie}")
