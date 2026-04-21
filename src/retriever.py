import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import json
import pickle
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def load_store():
    with open("embeddings/diseases.json", "r") as f:
        data = json.load(f)
    with open("embeddings/vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)
    return data, vectorizer

def retrieve(symptoms_query, k=3):
    data, vectorizer = load_store()

    # Convert query to vector
    query_embedding = vectorizer.transform([symptoms_query]).toarray()

    # Get all disease embeddings
    all_embeddings = np.array([d['embedding'] for d in data])

    # Calculate cosine similarity
    similarities = cosine_similarity(query_embedding, all_embeddings)[0]

    # Get top-k indices
    top_indices = similarities.argsort()[::-1][:k]

    results = []
    for i in top_indices:
        results.append({
            "disease_name":       data[i]['disease_name'],
            "severity":           data[i]['severity'],
            "specialist":         data[i]['specialist'],
            "when_to_see_doctor": data[i]['when_to_see_doctor'],
            "symptoms":           data[i]['symptoms'],
            "description":        data[i]['content'],
            "score":              round(float(similarities[i]), 2)
        })

    return results

if __name__ == "__main__":
    test_query = "I have fever, headache and body aches"
    print(f"Query: {test_query}\n")

    results = retrieve(test_query, k=3)

    for i, d in enumerate(results, 1):
        print(f"{i}. {d['disease_name']} (match score: {d['score']})")
        print(f"   Severity:  {d['severity']}")
        print(f"   See:       {d['specialist']}")
        print(f"   When:      {d['when_to_see_doctor']}")
        print()