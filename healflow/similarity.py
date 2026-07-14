from rapidfuzz import fuzz

def compute_element_score(saved_element, page_element):
    """
    Calculates a weighted confidence score (0-100) between a cached 
    element state and a live page element candidate.
    """
    # Weight settings configuration matrix
    WEIGHTS = {
        "tag": 0.20,
        "text": 0.35,
        "id": 0.20,
        "class": 0.15,
        "type": 0.10
    }
    
    score = 0.0
    
    # 1. Tag Matching (Exact match filter)
    if saved_element.get("tag") == page_element.get("tag"):
        score += WEIGHTS["tag"] * 100
        
    # 2. Text Similarity (Fuzzy matching)
    text_sim = fuzz.ratio(str(saved_element.get("text")).lower(), str(page_element.get("text")).lower())
    score += WEIGHTS["text"] * text_sim
    
    # 3. ID Attribute Similarity
    id_sim = fuzz.ratio(str(saved_element.get("id")).lower(), str(page_element.get("id")).lower())
    score += WEIGHTS["id"] * id_sim
    
    # 4. Class Name Attribute Similarity
    class_sim = fuzz.ratio(str(saved_element.get("class")).lower(), str(page_element.get("class")).lower())
    score += WEIGHTS["class"] * class_sim
    
    # 5. Type Attribute Matching
    if saved_element.get("type") == page_element.get("type"):
        score += WEIGHTS["type"] * 100
        
    return round(score, 2)