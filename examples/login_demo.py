import sys
import os

# Add the project root to Python's path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from healflow.agent import HealFlow
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("file:///Users/siddhi_ambatkar/HealFlow/demo_site/index_v2.html")

driver.find_element(By.ID, "email").send_keys("siddhi@test.com")
driver.find_element(By.ID, "password").send_keys("123456")

agent = HealFlow(driver)

agent.click(By.ID, "login-btn")

time.sleep(5)

driver.quit()