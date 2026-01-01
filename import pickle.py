# save_pickle.py
import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load and trim the dataset
music = pd.read_csv('spotify_millsongdata.csv').dropna().head(2000)

# Combine features
music['combined'] = music['song'] + ' ' + music['artist']

# Vectorize
vectorizer = TfidfVectorizer(stop_words='english')
matrix = vectorizer.fit_transform(music['combined'])

# Compute cosine similarity
similarity = cosine_similarity(matrix)

# Save data and similarity
pickle.dump(music, open('df.pkl', 'wb'))
pickle.dump(similarity, open('similarity.pkl', 'wb'))

print("✅ df.pkl and similarity.pkl saved successfully!")
