from ml.train_text import predict_text
from utils.image import check_image
from utils.audio import check_audio
from backend.source import verify_source
from backend.trust import trust_score
from backend.explain import explain

def analyze(text=None, image=None, audio=None):
    
    scores=[]
    
    if text:
        scores.append(predict_text(text))
        
    if image:
        scores.append(check_image(image))
        
    if audio:
        scores.append(check_audio(audio))
    
    ai_score = sum(scores)/len(scores) if scores else 0.5
    
    source = verify_source(text if text else "")
    trust = trust_score(ai_score, source)
    reason = explain(ai_score, source)
    
    return {
        "result": "Fake" if ai_score < 0.5 else "Real",
        "ai_score": ai_score,
        "trust_score": trust,
        "source_score": source,
        "reasons": reason
    }
