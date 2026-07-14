from selenium.webdriver.common.by import By
from .memory import load_element
from .similarity import compute_element_score

def heal_click(driver, original_by, original_value):
    print("\n🩹 HealFlow intelligent self-healing cycle initialized...")
    
    saved_element = load_element()
    if not saved_element:
        print("❌ Core Engine Abort: No snapshot found in cache memory storage.")
        return False
        
    # Query every interactable interactive component on the current active view layout
    # For MVP we filter down to buttons and inputs
    candidates = driver.find_elements(By.XPATH, "//button | //input")
    
    best_candidate = None
    highest_score = -1.0
    
    for element in candidates:
        try:
            # Map dynamic Selenium element attributes to match our dataset structures
            current_attributes = {
                "tag": element.tag_name,
                "text": element.text or element.get_attribute("value") or "",
                "id": element.get_attribute("id") or "",
                "class": element.get_attribute("class") or "",
                "type": element.get_attribute("type") or ""
            }
            
            confidence = compute_element_score(saved_element, current_attributes)
            print(f"Candidate Identified -> Tag: [{current_attributes['tag']}] | ID: [{current_attributes['id']}] | Confidence Rank Score: {confidence}%")
            
            if confidence > highest_score:
                highest_score = confidence
                best_candidate = element
        except Exception:
            continue
            
    # Define an evaluation boundary threshold (e.g. 70% confidence minimum)
    if best_candidate and highest_score >= 70.0:
        print(f"✅ Recovery Element Identity Match Target Secured! Confident score validation: {highest_score}%")
        best_candidate.click()
        return True
        
    print("❌ Healing loop exception framework failed: Candidate profile falls beneath confidence requirements threshold.")
    return False