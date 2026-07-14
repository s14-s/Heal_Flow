from rapidfuzz import fuzz

def similarity_score(old_text, new_text):
    """
    Returns similarity between two strings (0-100)
    """

    if not old_text:
        old_text = ""

    if not new_text:
        new_text = ""

    return fuzz.ratio(old_text.lower(), new_text.lower())