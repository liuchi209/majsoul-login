import os
import sys
from time import sleep

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Screenshot directory setup
SCREENSHOT_DIR = "screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

# Parse accounts cleanly: [email1, email2, ..., pass1, pass2, ...]
args = sys.argv[1:]
half = len(args) // 2
if half == 0:
    print("Error: No accounts specified in arguments.")
    sys.exit(1)

emails = args[:half]
passwds = args[half:]
accounts = list(zip(emails, passwds))
print(f"Configured {len(accounts)} account(s)")


def get_chrome_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--mute-audio")
    options.add_argument("--window-size=1280,800")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    driver = webdriver.Chrome(options=options)
    driver.execute_cdp_cmd(
        "Page.addScriptToEvaluateOnNewDocument",
        {"source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"},
    )
    return driver


def run_account_login(index, email, passwd):
    print('----------------------------')
    print(f"Processing Account {index}: {email}")
    driver = None
    try:
        driver = get_chrome_driver()
        driver.get("https://game.maj-soul.net/1/")
        print(f'Account {index} loading game...')

        screen = WebDriverWait(driver, 60).until(
            EC.presence_of_element_located((By.TAG_NAME, "canvas"))
        )

        sleep(60)  # Wait for WebGL canvas and initial elements to load
        driver.save_screenshot(os.path.join(SCREENSHOT_DIR, f"acc_{index}_1_login_page.png"))

        # 1. Input email
        ActionChains(driver)\
            .move_to_element_with_offset(screen, 350, -135)\
            .click()\
            .perform()
        sleep(1)
        ActionChains(driver)\
            .send_keys(email)\
            .perform()
        sleep(1)

        # 2. Input password
        ActionChains(driver)\
            .move_to_element_with_offset(screen, 350, -50)\
            .click()\
            .perform()
        sleep(1)
        ActionChains(driver)\
            .send_keys(passwd)\
            .perform()
        sleep(1)

        driver.save_screenshot(os.path.join(SCREENSHOT_DIR, f"acc_{index}_2_credentials_entered.png"))

        # 3. Login click
        ActionChains(driver)\
            .move_to_element_with_offset(screen, 350, 60)\
            .click()\
            .perform()
        print(f'Account {index} entering game...')

        sleep(60)  # Wait for loading & daily reward claims
        driver.save_screenshot(os.path.join(SCREENSHOT_DIR, f"acc_{index}_3_login_completed.png"))
        print(f'Account {index} login completed')

    except Exception as e:
        print(f"Account {index} encountered error: {e}")
        if driver:
            try:
                driver.save_screenshot(os.path.join(SCREENSHOT_DIR, f"acc_{index}_error.png"))
                print(f"Account {index} error screenshot saved to {SCREENSHOT_DIR}/acc_{index}_error.png")
            except Exception as ss_err:
                print(f"Failed to capture error screenshot: {ss_err}")
        raise e
    finally:
        if driver:
            driver.quit()


for idx, (email, passwd) in enumerate(accounts, start=1):
    try:
        run_account_login(idx, email, passwd)
    except Exception as e:
        print(f"Account {idx} execution failed: {e}")

    if idx < len(accounts):
        print(f"Cooling down for 30 seconds before processing Account {idx + 1}...")
        sleep(30)
