import os, time
from datetime import datetime
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

load_dotenv()

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://appbrewery.github.io/gym/")

wait = WebDriverWait(driver, 10)

def retry(func, retries=7, description=None):
    for attempt in range(retries):
        try:
            return func()
        except Exception:
            print(f"{description} failed. Attempt {attempt + 1}/{retries}")

            if attempt == retries - 1:
                raise

def login():

    join_today_button = driver.find_element(By.CLASS_NAME, 'Home_heroButton__3eeI3')
    join_today_button.click()

    email = wait.until(
        EC.visibility_of_element_located((By.NAME, "email"))
    )
    email.send_keys(os.getenv("EMAIL"))

    password = wait.until(
        EC.visibility_of_element_located((By.NAME, "password"))
    )
    password.send_keys(os.getenv("PASSWORD"))

    submit_button = wait.until(
        EC.element_to_be_clickable((By.ID, "submit-button"))
    )
    submit_button.click()


def book_class():
    class_cards = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "div[id^='class-card-']")
        )
    )
    waitlist_counter = 0
    booking_counter = 0
    booked_waitlist_counter = 0
    processed_counter = 0

    class_results = []
    expected_bookings = []

    for card in class_cards:
        # Get the day title from the parent day group
        day_group = card.find_element(By.XPATH, "./ancestor::div[contains(@id, 'day-group-')]")
        day_title = day_group.find_element(By.TAG_NAME, "h2").text

        # Check if this is a Tuesday
        if "Tue" in day_title or "Thu" in day_title:
            # Check if this is a 6pm class
            time_text = card.find_element(By.CSS_SELECTOR, "p[id^='class-time-']").text
            if "6:00 PM" in time_text:
                # Get the class name
                processed_counter += 1
                class_name = card.find_element(By.CSS_SELECTOR, "h3[id^='class-name-']").text
                expected_bookings.append(class_name)

                # Find and click the book button
                button = card.find_element(By.CSS_SELECTOR, "button[id^='book-button-']")

                button_text  = button.text
                # print(button_text)
                # print(f"Button text: '{button.text}'")

                if button_text == "Booked":
                    print(f'Already Booked: {class_name} on {day_title}')
                    booked_waitlist_counter += 1
                    class_results.append(f"[Already Booked] {class_name} on {day_title}")

                elif button_text == "Waitlist Class":
                    print(f'Already on waitlist: {class_name} on {day_title}')
                    booked_waitlist_counter += 1
                    class_results.append(f"[Already Waitlisted] {class_name} on {day_title}")

                elif button_text == "Join Waitlist Class":
                    button.click()
                    print(f'Joined waitlist on {day_title} on {class_name}')
                    waitlist_counter += 1
                    class_results.append(f"[New Waitlist] {class_name} on {day_title}")

                elif button_text == "Book Class":
                    button.click()
                    print(f'Booked on {day_title} on {class_name}')
                    booking_counter += 1
                    class_results.append(f"[New Booking] {class_name} on {day_title}")


    print('--BOOKING SUMMARY--')
    print(f'Classes booked: {booking_counter}')
    print(f'Waitlists joined: {waitlist_counter}')
    print(f'Already booked/waitlisted: {booked_waitlist_counter}')
    print(f'Total Tuesday 6pm classes processed: {processed_counter}')


    print('--- DETAILED CLASS LIST ---')
    for item in class_results:
        print(item)

    return expected_bookings, processed_counter


def get_my_booking(expected_bookings, processed_counter):
    my_bookings = driver.find_element(By.ID, 'my-bookings-link')
    my_bookings.click()

    booking_cards = driver.find_elements(By.CLASS_NAME, 'MyBookings_bookingCard__VRdrR')

    total_bookings = len(booking_cards)
    print(f'Total Bookings: {total_bookings}')

    verified_bookings = []

    print("\n--- VERIFYING ON MY BOOKINGS PAGE ---")

    for bookings in booking_cards:
        class_type = bookings.get_attribute('data-class-type')
        verified_bookings.append(class_type)
        # status = bookings.get_attribute('data-booking-status')

        print(f"✓ Verified: {class_type.title()} Class")

    if processed_counter == total_bookings:
        print("✅ SUCCESS: All bookings verified!")
    else:
        print(f"❌ MISMATCH: Missing {processed_counter - total_bookings} bookings")

    # if status == "confirmed":
    #     print(f"✓ Verified: {class_type.title()} Class")

        # elif expected_bookings == verified_bookings:
        #     print(f"✓ Verified: {class_type.title()} Class (Waitlist)")

    print("\n--- VERIFICATION RESULT ---")
    print(f"Expected: {processed_counter} bookings")
    print(f"Found: {total_bookings} bookings")

retry(login, description="Login")

expected_bookings, processed_counter = retry(
    book_class,
    description="Booking"
)

get_my_booking(expected_bookings, processed_counter)

time.sleep(40)
driver.quit()