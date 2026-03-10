import pickle
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class QASystem:
    def __init__(self, model_path):
        with open(model_path, 'rb') as f:
            data = pickle.load(f)
        self.model = data['model']
        self.embeddings = data['embeddings']
        self.questions = data['questions']
        self.answers = data['answers']
    
    def get_answer(self, query):
        # Clean query (similar to preprocess)
        import re
        query_clean = re.sub(r'[^\w\s]', '', query.lower()).strip()
        
        # Encode query
        query_embedding = self.model.encode([query_clean])
        
        # Compute similarities
        similarities = cosine_similarity(query_embedding, self.embeddings)[0]
        
        # Find best match
        best_idx = np.argmax(similarities)
        
        return self.answers[best_idx]

if __name__ == "__main__":
    qa = QASystem('models/qa_model.pkl')
    answer = qa.get_answer("What can I see in Samarkand?")
    print(answer)