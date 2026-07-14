from selenium.webdriver.common.by import By

from .memory import load_element
from .similarity import similarity_score


def heal_click(driver, original_by, original_value):

    print("\n🩹 HealFlow started...")

    buttons = driver.find_elements(By.TAG_NAME, "button")

    best_button = None
    best_score = -1

    memory = load_element()

    if memory is None:
        print("❌ No saved element found.")
        return False

    target_text = memory["text"]

    for button in buttons:

        score = similarity_score(target_text, button.text)

        print(f"Button: {button.text} | Score: {score}")

        if score > best_score:
            best_score = score
            best_button = button

    if best_button and best_score > 70:
        print(f"✅ Best match found ({best_score})")
        best_button.click()
        return True

    print("❌ No suitable replacement found.")
    return False