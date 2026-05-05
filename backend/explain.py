def explain(ai, source):
    reasons=[]
    
    if ai < 0.5:
        reasons.append("Suspicious text pattern")
    
    if source == 0:
        reasons.append("No trusted source found")
    
    if ai > 0.7:
        reasons.append("Content looks consistent")
    
    return reasons
