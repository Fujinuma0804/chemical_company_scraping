import time
import requests
from bs4 import BeautifulSoup
# from core.by import By as by
from selenium.webdriver.common.by import By


class ScraperIqvia:

    def __init__(self, driver, casno_list, callback):
        self.driver = driver
        self.casno_list = casno_list
        self.callback = callback


    def startScraper(self):
        email = "mari.murata@agc.com"
        password = "procurE23@"
        response = requests.get(self.driver.current_url)
        BeautifulSoup(response.content, 'html.parser')
        textbox = self.driver.find_element(By.ID, "txtUserID")
        textbox.send_keys(email)
        time.sleep(1)
        try:
            continue_button = self.driver.find_element(By.ID, "btnValidate")
            continue_button.click()

            # try:
            #     print("ok")
            # except Exception as e:
            #     print(e)

            # time.sleep(1)
            # textpsw = self.driver.find_element(By.ID, "txtPassword")
            # if textpsw:
            #     textpsw.send_keys(password)
            #     loginbtn = self.driver.find_element(By.ID, "btnLogin")
            
            #     # loginbtn.click()
            # else:
            #     print("Error finding password field by ID")

        except Exception as e:
            print(f"Error finding or clicking the button: {e}")

        for i in range(len(self.casno_list)):
            self.callback(f"{i + 1} of {len(self.casno_list)}")

    # def buttonClick(self, event):
    #     print("clicked")
