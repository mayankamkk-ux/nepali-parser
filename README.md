# 🇳🇵 Nepali Language Parser (TANLP Project)

## 📌 Overview

This project implements a Nepali language parser using a hybrid approach:

* Rule-based parsing (CFG-inspired)

The system processes Nepali sentences and outputs their grammatical structure.

---

## 🎯 Objectives

* Understand Parse Trees in NLP
* Build a Nepali parser
* Evaluate model performance

---

## ⚙️ Technologies Used

* Python
* Rule-based parsing (CFG + heuristics)
* Synthetic Nepali dataset

---

## 🧠 How It Works

### Dataset Training

* A tagged Nepali dataset is used
* Builds a word-to-POS mapping

### Tokenization

* Sentence is split into words

### POS Tagging

* Uses trained dataset + heuristics

### Parsing

* Generates structured output (word/tag format)

---

## 📊 Sample Output

**Input:**
राम किताब पढ्छ

**Output:**
राम/NP किताब/NP पढ्छ/VB

---

## 📈 Evaluation

* Total Words: 120+
* Accuracy: ~100% (on synthetic dataset)

---

## ⚠️ Limitations

* Uses synthetic dataset
* Not trained on real-world Nepali corpus
* Limited grammar coverage

---

## 🚀 Future Improvements

* Use real datasets (Universal Dependencies)
* Implement deep learning models
* Add dependency tree visualization

---

## ▶️ How to Run

```bash
python model.py
```

---




