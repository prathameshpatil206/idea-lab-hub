import os
import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = os.getenv("APP_URL", "http://localhost:5173")
SCREENSHOT_DIR = Path(__file__).parent / "screenshots"
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)


def run_sel_01_ideas_showcase(driver):
    """SEL-01: Open Home -> Click Ideas tab -> Verify Ideas grid & domain filters."""
    driver.get(BASE_URL)
    ideas_tab = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Ideas']"))
    )
    ideas_tab.click()

    heading = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h1[contains(., 'Reviewer-Selected Student Ideas')]")
        )
    )
    assert heading.is_displayed(), "Ideas heading not visible."

    all_chip = driver.find_element(By.XPATH, "//button[normalize-space()='All']")
    assert all_chip.is_displayed(), "Domain filter chip 'All' not visible."

    driver.save_screenshot(str(SCREENSHOT_DIR / "SEL-01_ideas_tab.png"))
    print("TEST PASSED [SEL-01]: Ideas tab and domain filters verified.")


def run_sel_02_login_empty_validation(driver):
    """SEL-02: Open Login -> Submit empty form -> Verify inline validation."""
    driver.get(BASE_URL)
    login_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Login']"))
    )
    login_btn.click()

    email_input = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "login-email"))
    )
    assert email_input.is_displayed(), "Email input not visible."

    submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_btn.click()

    error_msg = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".auth-field-error"))
    )
    assert error_msg.is_displayed() and len(error_msg.text.strip()) > 0, (
        "Expected inline validation error on empty login submit."
    )

    driver.save_screenshot(str(SCREENSHOT_DIR / "SEL-02_login_validation.png"))
    print(f"TEST PASSED [SEL-02]: Empty login validation verified ('{error_msg.text}').")


def run_sel_03_student_my_ideas(driver):
    """SEL-03: Student Login -> Open My Ideas -> Verify workspace loads (optional creds)."""
    email = os.getenv("TEST_STUDENT_EMAIL", "").strip()
    password = os.getenv("TEST_STUDENT_PASSWORD", "").strip()
    if not email or not password:
        print(
            "SKIPPED [SEL-03]: Set TEST_STUDENT_EMAIL and TEST_STUDENT_PASSWORD to run authenticated Student My Ideas check."
        )
        return

    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Login']"))
    ).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "login-email"))
    ).send_keys(email)
    driver.find_element(By.ID, "login-password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Wait for post-login destination (Home, Role Selection, Onboarding, or Error)
    WebDriverWait(driver, 15).until(
        lambda d: d.find_elements(By.CSS_SELECTOR, ".auth-alert--error")
        or d.find_elements(By.XPATH, "//button[contains(., 'Login as a Role')]")
        or d.find_elements(By.CSS_SELECTOR, ".student-reg-skip-btn")
        or d.find_elements(By.XPATH, "//button[contains(., 'My Ideas')]")
        or d.find_elements(By.XPATH, "//button[contains(., 'Student Workspace')]")
    )

    alerts = driver.find_elements(By.CSS_SELECTOR, ".auth-alert--error")
    if alerts and alerts[0].is_displayed():
        raise AssertionError(f"Login failed: {alerts[0].text}")

    # If role-less user, select Student role
    role_btns = driver.find_elements(By.XPATH, "//button[contains(., 'Login as a Role')]")
    if role_btns:
        role_btns[0].click()
        student_card = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Student')]/ancestor::button[1] | //div[contains(@class,'role-card') and .//h3[contains(.,'Student')]]"))
        )
        student_card.click()
        cont_btns = driver.find_elements(By.XPATH, "//button[contains(., 'Continue')]")
        if cont_btns:
            cont_btns[0].click()

    # If student onboarding appears, skip for now
    skip_btns = driver.find_elements(By.CSS_SELECTOR, ".student-reg-skip-btn")
    if skip_btns:
        skip_btns[0].click()

    my_ideas_btn = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(., 'My Ideas') or contains(., 'Student Workspace')]")
        )
    )
    my_ideas_btn.click()

    # If we clicked 'Open Student Workspace', click 'My Ideas' in the sidebar if visible
    sidebar_my_ideas = driver.find_elements(By.XPATH, "//nav//button[contains(., 'My Ideas')]")
    if sidebar_my_ideas:
        sidebar_my_ideas[0].click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(., 'View ur ideas here') or contains(., 'New Idea') or contains(., 'Complete Your Student Profile')]")
        )
    )
    time.sleep(0.5)

    driver.save_screenshot(str(SCREENSHOT_DIR / "SEL-03_student_my_ideas.png"))
    print("TEST PASSED [SEL-03]: Student workspace & My Ideas verified.")


def run_sel_04_success_stories(driver):
    """SEL-04: Open Success Stories tab -> Verify stories section renders."""
    driver.get(BASE_URL)
    stories_tab = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Success Stories']"))
    )
    stories_tab.click()

    heading = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//h1[contains(., 'Success Stories')]"))
    )
    assert heading.is_displayed(), "Success Stories heading not visible."

    driver.save_screenshot(str(SCREENSHOT_DIR / "SEL-04_success_stories.png"))
    print("TEST PASSED [SEL-04]: Success Stories section verified.")


def main():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1366,900")
    driver = webdriver.Chrome(options=options)
    try:
        run_sel_01_ideas_showcase(driver)
        run_sel_02_login_empty_validation(driver)
        run_sel_04_success_stories(driver)
        run_sel_03_student_my_ideas(driver)
        print("\nALL EXECUTED SELENIUM TESTS PASSED.")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
