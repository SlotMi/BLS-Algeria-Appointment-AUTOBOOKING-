import logging
from typing import Dict, List, Optional

from playwright.sync_api import Page

from BLS_appointment_bot.utils.date_utils import extract_date_from_string
from BLS_appointment_bot.bls_bot.bls_bot import BLSBot


class BLSBotAlgeria(BLSBot):
    """Concrete implementation of BLSBot for BLS Spain Algeria (Algiers & Oran).

    This class handles interacting with the BLS Spain Algeria appointment booking portal:
    - Centers: Algiers, Oran
    - Categories: Tourist, Business, Family Reunification, Study, etc.
    """

    def __init__(self, source_country_code: str = "DZ"):
        """
        Initializes a BLSBotAlgeria instance for Algeria (Algiers / Oran).

        Args:
            source_country_code (str): Source country code (default 'DZ').
        """
        super().__init__()
        self.source_country_code = source_country_code
        self.destination_country_code = "ES"
        self.appointment_param_keys = [
            "visa_center",  # Algiers or Oran
            "visa_category",  # Tourist, Business, etc.
            "visa_sub_category",
        ]

    def login(self, page: Page, email_id: str, password: str) -> None:
        """
        Performs login steps on the BLS Spain Algeria portal.

        Args:
            page (Page): The Playwright page object.
            email_id (str): The user's email address for BLS login.
            password (str): The user's password for BLS login.
        """
        logging.info("Entering credentials for BLS Spain Algeria portal...")
        # Common selectors for BLS Spain login
        try:
            email_input = page.locator("input[name='Email'], input[type='email'], #email, #UserId")
            password_input = page.locator("input[name='Password'], input[type='password'], #password")

            if email_input.count() > 0:
                email_input.first.fill(email_id)
            if password_input.count() > 0:
                password_input.first.fill(password)

            login_btn = page.locator("button[type='submit'], input[type='submit'], button:has-text('Submit'), button:has-text('Login')")
            if login_btn.count() > 0:
                login_btn.first.click()
                page.wait_for_load_state("networkidle")
        except Exception as e:
            logging.warning(f"BLS Algeria login form interaction encountered: {e}")

    def pre_login_steps(self, page: Page) -> None:
        """
        Performs pre-login steps on the BLS Spain Algeria portal.
        Handles cookie banners, popups, and disclaimers.
        """
        try:
            # Handle cookie or modal close buttons
            close_buttons = page.locator("button.btn-close, .modal .close, button:has-text('Accept'), button:has-text('Close')")
            if close_buttons.count() > 0:
                close_buttons.first.click()
                logging.debug("Dismissed initial popups/cookies on BLS Algeria portal")
        except Exception:
            pass

    def check_for_appontment(
        self, page: Page, appointment_params: Dict[str, str]
    ) -> Optional[List[str]]:
        """
        Checks for available appointment slots across Algiers / Oran centers on BLS Algeria portal.

        Args:
            page (Page): The Playwright page object.
            appointment_params (Dict[str, str]): A dictionary containing appointment search criteria.

        Returns:
            Optional[List[str]]: A list of available appointment dates or None if not found.
        """
        center = appointment_params.get("visa_center", "Algiers")
        category = appointment_params.get("visa_category", "Normal")
        logging.info(f"Scanning BLS Algeria slots for Center: {center}, Category: {category}...")

        available_dates = []
        try:
            # Check calendar or available date slots in BLS portal
            date_elements = page.locator(".open-dates, .available-date, td.day:not(.disabled), .active-date, .slot-available")
            count = date_elements.count()
            if count > 0:
                for i in range(count):
                    text = date_elements.nth(i).text_content()
                    if text:
                        extracted = extract_date_from_string(text.strip())
                        if extracted:
                            available_dates.append(extracted)

            if not available_dates:
                # Also check alert / badge text for slot notifications
                alerts = page.locator(".alert, .badge-success, .slot-msg")
                for i in range(alerts.count()):
                    msg = alerts.nth(i).text_content()
                    if msg and any(kw in msg.lower() for kw in ["slot", "available", "appointment", "date"]):
                        available_dates.append(msg.strip())

        except Exception as e:
            logging.debug(f"Slot extraction note: {e}")

        return available_dates if available_dates else None
