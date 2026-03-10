# Tourism NLP Question Answering

A Python-based tourism question answering system using Natural Language Processing.

## Overview

This project builds a simple QA system for tourism questions using sentence embeddings and cosine similarity.

## Features

- Preprocesses tourism dataset
- Generates embeddings using Sentence Transformers
- Retrieves best answers using cosine similarity
- Command-line chatbot interface

## Installation

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Train the model: `python src/train_model.py`
4. Run the chatbot: `python app.py`

## Usage

Run `python app.py` and start asking tourism questions.

Example:
```
Ask a question: What places can I visit in Samarkand?
Answer: You can visit Registan Square, Shah-i-Zinda and Bibi-Khanym Mosque.
```

## Project Structure

- `data/`: Dataset files
- `models/`: Trained model and embeddings
- `src/`: Source code
  - `preprocess.py`: Text cleaning
  - `train_model.py`: Embedding generation
  - `qa_system.py`: QA logic
- `app.py`: Main application
- `requirements.txt`: Dependencies
# Tourism NLP Question Answering System

This project presents an AI-based tourism question answering system developed using Natural Language Processing (NLP). The system is designed to assist tourists by providing information about popular tourist attractions based on natural language questions.

## Project Description

Tourism information systems are becoming increasingly important in the era of digital transformation. Traditional tourism information services often require manual search or human interaction. This project introduces an automated question answering system that can respond to tourist queries using semantic similarity.

The system utilizes transformer-based sentence embeddings to represent questions in a vector space and applies cosine similarity to retrieve the most relevant answer from a tourism dataset.

## System Architecture

User Question
↓
Text Preprocessing
↓
Sentence Embedding (Sentence Transformers)
↓
Similarity Search (Cosine Similarity)
↓
Best Tourism Answer

## Technologies Used

* Python
* Sentence Transformers (BERT-based embeddings)
* Scikit-learn
* Pandas
* NumPy

## Dataset

The dataset contains tourism-related questions and answers about historical and cultural destinations.

Example:

| Question                                 | Answer                                            |
| ---------------------------------------- | ------------------------------------------------- |
| What places can I visit in Samarkand?    | Registan Square, Shah-i-Zinda, Bibi-Khanym Mosque |
| What tourist attractions are in Bukhara? | Ark Fortress, Poi-Kalyan complex, Lyabi-Hauz      |

## How to Run

Install dependencies:

pip install -r requirements.txt

Train the model:

python src/train_model.py

Run the chatbot:

python app.py

## Example Interaction

User: What can I see in Samarkand?
System: You can visit Registan Square, Shah-i-Zinda and Bibi-Khanym Mosque.

## Future Improvements

* Multilingual tourism question answering
* Integration with web applications
* Large-scale tourism datasets
* Transformer fine-tuning for domain-specific knowledge

## Author

Abdilatif Meyliyev
