import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from retriever import retrieve

def generate_response(symptoms, diseases):
    if not diseases:
        return "I could not find any matching conditions. Please describe your symptoms in more detail."

    response = f"Based on your symptoms: '{symptoms}'\n\n"
    response += "Here are the possible conditions that may align with what you're experiencing:\n\n"
    response += "─" * 50 + "\n\n"

    for i, d in enumerate(diseases, 1):
        # Confidence label based on score
        if d['score'] >= 0.4:
            confidence = "High match"
        elif d['score'] >= 0.2:
            confidence = "Moderate match"
        else:
            confidence = "Low match"

        response += f"{i}. {d['disease_name'].upper()}\n"
        response += f"   Confidence     : {confidence} (score: {d['score']})\n"
        response += f"   Severity       : {d['severity'].capitalize()}\n"
        response += f"   Matched symptoms: {d['symptoms']}\n"
        response += f"   Specialist     : {d['specialist']}\n"
        response += f"   When to act    : {d['when_to_see_doctor']}\n"
        response += "\n"

    response += "─" * 50 + "\n"
    response += "IMPORTANT: This is for informational purposes only.\n"
    response += "Please consult a qualified doctor for proper diagnosis and treatment."

    return response


def predict(user_input):
    # Step 1: Retrieve matching diseases
    diseases = retrieve(user_input, k=3)

    # Step 2: Generate formatted response
    response = generate_response(user_input, diseases)

    return response


if __name__ == "__main__":
    print("=" * 50)
    print("Disease Prediction System - Pipeline Test")
    print("=" * 50)

    test_inputs = [
        "I have fever, headache and body aches",
        "I have cough, night sweats and weight loss",
        "I have nausea, vomiting and abdominal pain"
    ]

    for query in test_inputs:
        print(f"\nUSER: {query}")
        print("\nBOT:")
        print(predict(query))
        print("\n" + "=" * 50)