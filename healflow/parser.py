from selenium.webdriver.common.by import By
from .models import ElementInfo


def get_element_info(driver, by, value):
    """
    Extract all useful information about an element.
    """

    element = driver.find_element(by, value)

    return ElementInfo(
        tag=element.tag_name,
        text=element.text,
        element_id=element.get_attribute("id"),
        class_name=element.get_attribute("class"),
        name=element.get_attribute("name"),
        placeholder=element.get_attribute("placeholder"),
        element_type=element.get_attribute("type"),
    )