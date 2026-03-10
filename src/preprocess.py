import pandas as pd
import re

def clean_text(text):
    # Lowercase
    text = text.lower()
    # Remove punctuation
    text = re.sub(r'[^\w\s]', '', text)
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def preprocess_dataset(file_path):
    df = pd.read_csv(file_path)
    df['question_clean'] = df['question'].apply(clean_text)
    df['answer_clean'] = df['answer'].apply(clean_text)
    return df

if __name__ == "__main__":
    df = preprocess_dataset('../data/tourism_dataset.csv')
    print(df.head())