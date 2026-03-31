# Tourism NLP Question Answering System

## Overview

This repository presents a Natural Language Processing (NLP) based tourism question answering system designed to retrieve tourism-related information using semantic search techniques.
The system leverages transformer-based embeddings and similarity retrieval to answer tourist queries related to major destinations in Uzbekistan.

The project was developed as part of a research study on **semantic retrieval for tourism information systems**.

---

## Key Features

* Tourism Question Answering System
* Semantic retrieval using Sentence-BERT embeddings
* Baseline comparison with TF-IDF and FastText models
* Top-k retrieval evaluation
* Tourism dataset covering major destinations in Uzbekistan

---

## Project Structure

```
tourism-nlp-question-answering
│
├── data
│   └── tourism_dataset.csv
│
├── src
│   ├── preprocess.py
│   ├── train_model.py
│   ├── qa_system.py
│   ├── evaluate.py
│   ├── evaluate_experiments.py
│   └── models
│       ├── tfidf_model.py
│       ├── fasttext_model.py
│       └── sbert_model.py
│
├── results
│   └── experiment_results.csv
│
├── requirements.txt
└── README.md
```

---

## System Architecture

```
User Question
      ↓
Text Preprocessing
      ↓
Embedding Model
(TF-IDF / FastText / Sentence-BERT)
      ↓
Vector Representation
      ↓
Cosine Similarity Retrieval
      ↓
Top-k Answer Candidates
      ↓
Best Tourism Answer
```

---

## Dataset Description

The tourism dataset consists of **1000 question–answer pairs** related to tourism destinations in Uzbekistan.

### Cities Included

* Samarkand
* Bukhara
* Khiva
* Tashkent
* Shahrisabz
* Nukus
* Termez

### Categories

* Historical
* Cultural
* Religious
* Architecture
* Museum
* Activities

Each record contains:

| Field    | Description                    |
| -------- | ------------------------------ |
| question | tourism-related query          |
| answer   | tourism information            |
| location | city associated with the query |
| category | tourism category               |

---

## Experiment Setup

Three retrieval models were evaluated:

| Model         | Description                          |
| ------------- | ------------------------------------ |
| TF-IDF        | lexical retrieval baseline           |
| FastText      | word embedding retrieval             |
| Sentence-BERT | transformer-based semantic retrieval |

### Evaluation Metrics

* Top-1 Accuracy
* Top-3 Accuracy
* Top-5 Accuracy

---

## Experiment Results

| Model         | Top-1 | Top-3 | Top-5 |
| ------------- | ----- | ----- | ----- |
| TF-IDF        | 0.97  | 0.99  | 1.00  |
| FastText      | 0.875 | 0.93  | 0.96  |
| Sentence-BERT | 1.00  | 1.00  | 1.00  |

The results demonstrate that transformer-based embeddings significantly outperform traditional lexical retrieval approaches in tourism question answering tasks.

---

## Installation

Clone the repository:

```
git clone https://github.com/Abdilatif1909/tourism-nlp-question-answering.git
cd tourism-nlp-question-answering
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Training

```
python src/train_model.py
```

---

## Evaluation

```
python src/evaluate.py
```

For full experiment comparison:

```
python src/evaluate_experiments.py
```

---

## Example Usage

```
python app.py
```

Example query:

```
What can I see in Samarkand?
```

Output:

```
Registan Square, Shah-i-Zinda and Bibi-Khanym Mosque are major historical attractions in Samarkand.
```

---

## Research Contribution

This project provides:

* A tourism question answering dataset for Uzbekistan
* A semantic retrieval system for tourism information
* Comparative evaluation of TF-IDF, FastText and Sentence-BERT models
* An open-source tourism NLP research framework

---

## Citation

If you use this repository in your research, please cite:

```
Meyliyev, A. (2026).
Tourism NLP Question Answering System using Semantic Retrieval.
GitHub Repository.
https://github.com/Abdilatif1909/tourism-nlp-question-answering
```

---

## Author

**Abdilatif Meyliyev**

University of Information Technologies and Management
Uzbekistan

---

## License

This project is released for research and academic purposes.
