import time
import requests
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup


class ScraperCheme:

    def __init__(self, driver, casno_list, callback):
        self.driver = driver
        self.casno_list = casno_list
        self.callback = callback

    def startScraper(self):
        element = self.driver.find_element(By.ID, 'key')
        element.send_keys("24-17-4")
        element.submit()
        time.sleep(1)
        current_url = self.driver.current_url
        print(current_url)
        response = requests.get(current_url)
        soup = BeautifulSoup(response.text, 'html.parser')
        sj_list = soup.select("div.sj-list h4 > a:nth-of-type(1)")

        # for sj in sj_list:
            
            # self.driver.get(f"{sj['href']}")
            # time.sleep(1)

        # name_main_element = soup.find('tbody > tr:nth-of-type(2) > td:nth-of-type(2)').get_text()
        # name_sub_element = soup.find('tbody > tr:nth-of-type(1) > td:nth-of-type(2)').get_text()
        # company_element = soup.find('table td:nth-of-type(2) > a:nth-of-type(1)').get_text()
        # country_element = "Ltd.China"
        # phone_element = soup.find('').get_text()
        # web_element = soup.find('').get_text()

        # print(name_main_element)
        # print(name_sub_element)
        # print(company_element)
        # print(country_element)
        # print(phone_element)
        # print(web_element)
