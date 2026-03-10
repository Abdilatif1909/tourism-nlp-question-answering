import pandas as pd
from sklearn.model_selection import train_test_split
from models.tfidf_model import TFIDFModel
from models.fasttext_model import FastTextModel
from models.sbert_model import SBERTModel
import os

def evaluate_model(model, test_questions, test_locations, answer_to_location, k_values=[1,3,5]):
    accuracies = {}
    for k in k_values:
        correct = 0
        for q, true_loc in zip(test_questions, test_locations):
            results = model.retrieve(q, k=k)
            predicted_locs = [answer_to_location.get(ans, "") for _, ans, _ in results]
            if true_loc in predicted_locs:
                correct += 1
        accuracies[f'Top-{k}'] = correct / len(test_questions)
    return accuracies

def main():
    # Load data
    data = pd.read_csv("data/tourism_dataset.csv")
    train_df, test_df = train_test_split(data, test_size=0.2, random_state=42)

    train_questions = train_df['question'].tolist()
    train_answers = train_df['answer'].tolist()
    test_questions = test_df['question'].tolist()
    test_locations = test_df['location'].tolist()

    answer_to_location = {row["answer"]: row["location"] for _, row in data.iterrows()}

    models = {
        'TF-IDF': TFIDFModel(),
        'FastText': FastTextModel(),
        'SBERT': SBERTModel()
    }

    results = {}

    for name, model in models.items():
        print(f"Training {name}...")
        model.train(train_questions, train_answers)
        print(f"Evaluating {name}...")
        accuracies = evaluate_model(model, test_questions, test_locations, answer_to_location)
        results[name] = accuracies

    # Print table
    print("\nModel Comparison Results:")
    print("Model    | Top-1 | Top-3 | Top-5")
    print("---------|-------|-------|-------")
    for model, acc in results.items():
        print(f"{model:<8} | {acc['Top-1']:.3f} | {acc['Top-3']:.3f} | {acc['Top-5']:.3f}")

    # Save to CSV
    df_results = pd.DataFrame(results).T
    df_results.columns = ['Top-1', 'Top-3', 'Top-5']
    os.makedirs('results', exist_ok=True)
    df_results.to_csv('results/experiment_results.csv')
    print("\nResults saved to results/experiment_results.csv")

if __name__ == "__main__":
    main()