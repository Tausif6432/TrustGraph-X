from transformers import pipeline

# load pretrained fake-news style classifier (fallback general model)
classifier = pipeline("text-classification")

def predict_text(text):
    result = classifier(text)[0]
    score = result['score']
    label = result['label']
    
    return score if label == "POSITIVE" else 1-score
