# Tinder Swiping Bot – Selenium Automation

Python Selenium script that opens Tinder Web, reuses a saved Chrome profile to stay logged in, and automatically likes profiles in a loop. It waits for the Like button, clicks it, and handles pop-ups such as the “It’s a match” dialog.

## Main features

- Uses `ChromeOptions` with a custom `user-data-dir` so you log in once manually and stay logged in across runs.
- Optional login step: tries to find and click a “Log in” link; if none is found, assumes you are already logged in and continues.
- Waits for the page to load with `WebDriverWait` and `expected_conditions` instead of relying only on `sleep()`.
- Locates the Like button on Tinder Web using a stable selector (e.g. `aria-label="Like"`), not fragile full-XPath based on nested divs.
- Loops a fixed number of times (e.g. 90), each time:
  - waits until the Like button is clickable
  - clicks it
  - handles `ElementClickInterceptedException` by closing the “It’s a match” popup if it appears.
- Handles `TimeoutException` when no Like button is found (out of cards or blocking popup) so the script does not crash on the second profile.
- Prints simple debug messages (“called”, popup closed, timeout) so it’s clear what the bot is doing.

## What I learned

- How to use persistent Chrome profiles with Selenium so authentication is not repeated on every run.
- How to design a Selenium script around `WebDriverWait` + `expected_conditions` for elements and clickability.
- Why long absolute XPaths are brittle and how to use better locators (CSS selectors, attributes like `aria-label`).
- How to catch Selenium exceptions (`ElementClickInterceptedException`, `TimeoutException`, `NoSuchElementException`) and recover instead of letting the script die.
- How to structure a small automation loop that repeats an action, logs what happens, and stops safely when the UI changes.

## How to run

1. Clone the repo:

   git clone https://github.com/<your-username>/tinder-swiping-bot.git  
   cd tinder-swiping-bot  

2. (Optional) Create and activate a virtual environment:

   python -m venv venv  
   source venv/bin/activate   (Windows: venv\Scripts\activate)  

3. Install dependencies:

   pip install -r requirements.txt  

4. First-time setup:

   - Make sure Google Chrome is installed.  
   - In `main.py`, check `tinder_url` is set to `https://tinder.com/app/recs`.  
   - Run `python main.py` once so Chrome opens with the specified `user-data-dir`.  
   - Log in to Tinder manually in that Chrome window (Google, Facebook, phone, etc.).  
   - Close Chrome when done; the login session is stored in the profile.

5. Swiping:

   - Run `python main.py` again.  
   - The script opens Tinder already logged in and starts the swipe loop.  
   - It will click Like until it hits the configured number of iterations or encounters a blocking state (e.g. no more cards / popup that cannot be closed automatically).
