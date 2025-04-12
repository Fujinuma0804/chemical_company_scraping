from core.config import Config
import re
import time
import keyring
import requests
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait  # Import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from core.config import Config
from core.by import By as by


class ScraperIqvia:

    def __init__(self, driver, casno_list, callback):
        self.driver = driver
        self.casno_list = casno_list
        self.callback = callback
        self.config = Config()

    def startScraper(self):
        try:
            config_username = self.config.get_certification_id(by.CONFIG_IQVIA)
            email = config_username if config_username is not None else "mari.murata@agc.com"
            config_password = keyring.get_password(by.CONFIG_IQVIA, email)
            password = config_password if config_password is not None else "Procure12@"

            all_scraper_data = []
            response = requests.get(self.driver.current_url)
            BeautifulSoup(response.content, "html.parser")
            textbox = self.driver.find_element(By.ID, "txtUserID")
            textbox.send_keys(email)
            time.sleep(1)
            try:
                continue_button = self.driver.find_element(By.ID, "btnValidate")
                continue_button.click()
                time.sleep(1)
                textpsw = self.driver.find_element(By.ID, "txtPassword")
                if textpsw:
                    textpsw.send_keys(password)
                    loginbtn = self.driver.find_element(By.ID, "btnLogin")
                    loginbtn.click()
                    time.sleep(1)
                    sub_url = (
                        f"{by.SERVICE_OTHER_IQVIA}Subscriber/"
                    )
                    self.driver.get(sub_url)
                    try:
                        close_button = WebDriverWait(self.driver, 10).until(
                            EC.element_to_be_clickable(
                                (By.CSS_SELECTOR, ".ui-dialog-titlebar-close")
                            )
                        )
                        close_button.click()
                        time.sleep(1)
                    except Exception:
                        pass

                    select_element = self.driver.find_element(By.ID, "cboSearchType")
                    select = Select(select_element)
                    select.select_by_value("P|CAS")

                    for i in range(len(self.casno_list)):
                        self.callback(f"{i + 1} of {len(self.casno_list)}")
                        cas_no = self.casno_list[i]

                        searchinput = self.driver.find_element(By.ID, "txtSearchTerm")
                        searchinput.send_keys(cas_no)
                        searchbtn = self.driver.find_element(By.ID, "btnSearchSubmit")
                        searchbtn.click()

                        WebDriverWait(self.driver, 10).until(
                            EC.presence_of_element_located((By.CSS_SELECTOR, "#pnlSearchResultsContainer .resultItem"))
                        )

                        all_cas = BeautifulSoup(self.driver.page_source, "html.parser")
                        cas_results = all_cas.select('div#pnlSearchResultsContainer section p.item-meta > a:nth-child(1)')

                        for result in cas_results:
                            href = result["href"]
                            self.driver.get(f"{by.SERVICE_OTHER_IQVIA}{href}")

                            by_element = by.SITE_NAME_IQVIA

                            cas_items = BeautifulSoup(self.driver.page_source, "html.parser")
                            name_main_element = cas_items.select_one('header#pnlProductName h2')
                            name_sub_element = cas_items.select('div#pnlProductSynonyms ul li')
                            name_sub_text = "/".join([li.text.strip() for li in name_sub_element])

                            WebDriverWait(self.driver, 10).until(
                                EC.presence_of_element_located((By.CSS_SELECTOR, "#pnlProfileResultsContainer .item-content"))
                            )
                            section_items = self.driver.find_elements(By.CSS_SELECTOR, "#pnlProfileResultsContainer .item-content")

                            for section_item in section_items:
                                company_element = section_item.find_element(By.CSS_SELECTOR, "header.two-column h2")
                                country_element = section_item.find_element(By.CSS_SELECTOR, "header.two-column h2 span")
                                company_element.click()
                                time.sleep(2)
                                try:
                                    contact_section = WebDriverWait(section_item, 10).until(
                                        EC.visibility_of_element_located((By.CSS_SELECTOR, "div.section-contact"))
                                    )

                                    contact_details = contact_section.find_element(By.CSS_SELECTOR, "div")
                                    phone_element = contact_details.text.replace("Phone: ", "") if contact_details else None

                                    detail_elements = BeautifulSoup(self.driver.page_source, "html.parser")

                                    contact_sections = detail_elements.select("div.section-contact")
                                    for contact_item in contact_sections:
                                        web_element = contact_item.find(text=re.compile(r"Web:")).find_next("a").text if contact_item.find(text=re.compile(r"Web:")) else None
                                        email_element = contact_item.find(text=re.compile(r"Email:")).find_next("a").text if contact_item.find(text=re.compile(r"Email:")) else None
                                    time.sleep(1)
                                    all_scraper_data.append([
                                        by_element,
                                        cas_no,
                                        name_main_element.text.strip(),
                                        name_sub_text,
                                        company_element.text.strip(),
                                        country_element.text.strip(),
                                        phone_element,
                                        email_element,
                                        web_element
                                    ])
                                except Exception:
                                    continue
                            time.sleep(1)
                        time(1)
                    time.sleep(1)

                else:
                    print("Error finding password field by ID")

            except Exception as e:
                print(f"Error finding or clicking the button: {e}")

        finally:
            self.callback("Completed!!!")
            self.driver.close()

        return all_scraper_data
