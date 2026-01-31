from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException
from time import sleep

FB_EMAIL = YOUR FACEBOOK LOGIN EMAIL
FB_PASSWORD = YOUR FACEBOOK PASSWORD
Tinder_url = "https://tinder.com/"

driver = webdriver.Chrome()
driver.get(tinder_url)
main_page = driver.window_handles[0]
# wait.until(ec.presence_of_element_located((By.XPATH, "//*[@id='q-1240013737']/div/div[2]/div/div[2]/div[1]/div[1]/button"))).click()
wait = WebDriverWait(driver, 10)
try:
    login_button = wait.until(ec.element_to_be_clickable((By.XPATH, "//a[contains(., 'Log in') or contains(., 'Log In')]")))
    login_button.click()
    more_options_button = wait.until(ec.presence_of_element_located((By.XPATH, "//*[@id='q-1018673301']/div/div/div/div[2]/div/div/div[2]/div[2]/span/button")))
    more_options_button.click()
    sleep(2)
    facebook_login = wait.until(ec.element_to_be_clickable((By.XPATH, "//*[@id='q-1018673301']/div/div/div/div[2]/div/div/div[2]/div[2]/span/div[3]/button")))
    facebook_login.click()
    sleep(2)
    fb_login = driver.window_handles[1]
    driver.switch_to.window(fb_login)
    print(driver.title)
    email_input = wait.until(ec.presence_of_element_located((By.XPATH, "//*[@id='email']")))
    email_input.clear()
    email_input.send_keys(gmail)
    password_input = wait.until(ec.presence_of_element_located((By.XPATH, "//*[@id='pass']")))
    password_input.send_keys(password)
    submit_button = driver.find_element(By.XPATH, "//*[@id='loginbutton']")
    submit_button.click()
except TimeoutException:
    print("No login button found – probably already logged in, continuing.")
for n in range(100):
    sleep(2)
    print("called")
    try:
        like_button = wait.until(ec.element_to_be_clickable((By.XPATH, "//*[@id='main-content']/div[1]/div/div/div/div[1]/div/div/div[4]/div/div[4]/button")))
        like_button.click()
    except ElementClickInterceptedException:
        try:
            match_popup = driver.find_element(By.CSS_SELECTOR, ".itsAMatch a")
            match_popup.click()
            print("Closed match popup")
        except NoSuchElementException:
            print("Click intercepted but no match popup found, continuing")
            continue
    except TimeoutException:
        print("Timed out waiting for like button. Probably out of cards or a new popup.")
        try:
            popup_close = driver.find_element(By.CSS_SELECTOR, "button[aria-label='Back to Tinder'], button[aria-label='Close']")
            popup_close.click()
            print("Closed popup after timeout")
        except NoSuchElementException:
            print("No popup to close, stopping.")
            break
driver.quit()
