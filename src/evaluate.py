import sys
import os
sys.path.append(os.path.dirname(__file__))

import pandas as pd
from sklearn.model_selection import train_test_split
from qa_system import QASystem

data = pd.read_csv("data/tourism_dataset.csv")

# Split into train and test with same random_state
train_df, test_df = train_test_split(data, test_size=0.2, random_state=42)

qa = QASystem("models/qa_model.pkl")

answer_to_location = {row["answer"]: row["location"] for _, row in data.iterrows()}

correct = 0
total = len(test_df)

for _, row in test_df.iterrows():
    question = row["question"]
    true_location = row["location"]

    predicted_answer = qa.get_answer(question)

    predicted_location = answer_to_location.get(predicted_answer, "")

    if predicted_location == true_location:
        correct += 1

accuracy = correct / total

print("Total test questions:", total)
print("Correct answers:", correct)
print("Top-1 Accuracy:", round(accuracy, 3))