import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import json
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from data_loader import load_diseases

def build_vector_store():
    print("Loading disease data...")
    df = load_diseases()

    print("Building TF-IDF embeddings...")
    vectorizer = TfidfVectorizer(max_features=512)
    documents = df['content'].tolist()
    tfidf_matrix = vectorizer.fit_transform(documents).toarray().tolist()

    # Save vectorizer
    with open("embeddings/vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)
    print("Vectorizer saved.")

    # Save everything as a simple JSON file
    data = []
    for i, (_, row) in enumerate(df.iterrows()):
        data.append({
            "id": str(i),
            "disease_name":       str(row['disease_name']),
            "severity":           str(row['severity']),
            "specialist":         str(row['specialist']),
            "when_to_see_doctor": str(row['when_to_see_doctor']),
            "symptoms":           str(row['symptoms']),
            "content":            str(row['content']),
            "embedding":          tfidf_matrix[i]
        })

    with open("embeddings/diseases.json", "w") as f:
        json.dump(data, f)

    print(f"Done! {len(data)} diseases stored in embeddings/diseases.json")
    return data

if __name__ == "__main__":
    build_vector_store()