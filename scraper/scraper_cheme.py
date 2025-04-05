import time
import requests
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
from core.by import By as by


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
        response = requests.get(current_url)
        soup = BeautifulSoup(response.text, 'html.parser')
        sj_list = soup.select("div.sj-list h4 > a:nth-of-type(1)")
        base_url = f"{by.SERVICE_CHEME}/product/"

        all_data = []
        for sj in sj_list:
            href = sj['href']
            full_url = f"{base_url}{href}"
            self.driver.get(full_url)
            detail_res = requests.get(full_url)
            detail_soup = BeautifulSoup(detail_res.content, 'html.parser')
            detail_pages = detail_soup.select("div.gys h6 a")

            for page in detail_pages:
                p_href = page['href']
                pages_url = f"{base_url}{p_href}"
                self.driver.get(pages_url)

                for dl in detail_soup.select("div.gys dd table"):
                    by_element = by.SITE_NAME_CHEME
                    country_element = "China"
                    cas_element = detail_soup.select_one('div.content > table > tr:nth-of-type(4) > td:nth-of-type(2)')
                    name_main_element = detail_soup.select_one('div.content > table > tr:nth-of-type(1) > td:nth-of-type(2)')
                    name_sub_element = detail_soup.select_one('div.content > table > tr > td:nth-of-type(2)')
                    company_element = dl.select_one('tr > td:nth-of-type(2) > a')
                    phone_element = dl.select_one('tr:nth-of-type(2) > td:nth-of-type(2)')
                    web_element = dl.select_one('tr:nth-of-type(4) > td:nth-of-type(2) > a')

                    all_data.append([
                        by_element,
                        country_element,
                        cas_element.text.strip() if cas_element else None,
                        name_main_element.text.strip() if name_main_element else None,
                        name_sub_element.text.strip() if name_sub_element else None,
                        company_element.text.strip() if company_element else None,
                        phone_element.text.strip() if phone_element else None,
                        web_element['href'] if web_element else None
                    ])

                time.sleep(1)

            time.sleep(5)

        return all_data
