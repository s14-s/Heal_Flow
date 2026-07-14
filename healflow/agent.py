from .memory import save_element
from .parser import get_element_info
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

from .healer import heal_click


class HealFlow:

    def __init__(self, driver):
        self.driver = driver

    def click(self, by, value):

        try:
            element = self.driver.find_element(by, value)
            element_info = get_element_info(self.driver, by, value)
            print(element_info)
            save_element(element_info)
            print("💾 Element saved")
            element.click()
            print("✅ Click successful")

        except NoSuchElementException:

            print("⚠️ Element not found. Starting self-healing...")

            healed = heal_click(
                driver=self.driver,
                original_by=by,
                original_value=value
            )

            if not healed:
                raise Exception("HealFlow could not recover.")