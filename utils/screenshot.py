import os
from datetime import datetime

def take_screenshot(driver, test_name):
    if not os.path.exists("reports/screenshots"):
        os.makedirs("reports/screenshots")

    file_name = f"{test_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    path = os.path.join("reports/screenshots", file_name)
    driver.save_screenshot(path)
    return path
