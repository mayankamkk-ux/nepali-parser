# Nepali Parser Model

dataset_text = """राम NP ले PP किताब NP पढ्छ VB
सीता NP ले खाना NP खान्छ VB
म NP घर NP जान्छु VB
तिमी NP किताब NP पढ्छौ VB
उ NP खाना NP खान्छ VB
"""

def load_dataset():
    dataset = []
    for line in dataset_text.split("\n"):
        tokens = line.strip().split()
        if len(tokens) % 2 != 0:
            continue
        sentence = []
        for i in range(0, len(tokens), 2):
            sentence.append((tokens[i], tokens[i+1]))
        dataset.append(sentence)
    return dataset

def train_pos(dataset):
    model = {}
    for sent in dataset:
        for word, tag in sent:
            model[word] = tag
    return model

dataset = load_dataset()
LEXICON = train_pos(dataset)

def tokenize(text):
    return text.split()

def heuristic_tag(word):
    if word.endswith("छ"):
        return "VB"
    return "NP"

def pos_tag(tokens):
    return [(w, LEXICON.get(w, heuristic_tag(w))) for w in tokens]

def parse(sentence):
    tokens = tokenize(sentence)
    tagged = pos_tag(tokens)
    return " ".join([f"{w}/{t}" for w, t in tagged])

if __name__ == "__main__":
    sentences = ["राम किताब पढ्छ", "सीता खाना खान्छ"]
    for s in sentences:
        print("Input:", s)
        print("Output:", parse(s))
