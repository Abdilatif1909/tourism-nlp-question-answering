import pickle
from sentence_transformers import SentenceTransformer
from preprocess import preprocess_dataset
from sklearn.model_selection import train_test_split

def train_model(dataset_path, model_path):
    # Load and preprocess dataset
    df = preprocess_dataset(dataset_path)
    
    # Split into train and test
    train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
    
    # Load sentence transformer model
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    # Generate embeddings for train questions
    questions = train_df['question_clean'].tolist()
    embeddings = model.encode(questions)
    
    # Store model, embeddings, questions, and answers for train
    data = {
        'model': model,
        'embeddings': embeddings,
        'questions': questions,
        'answers': train_df['answer'].tolist()
    }
    
    with open(model_path, 'wb') as f:
        pickle.dump(data, f)
    
    print("Model trained on train set and saved.")

if __name__ == "__main__":
    train_model('data/tourism_dataset.csv', 'models/qa_model.pkl')