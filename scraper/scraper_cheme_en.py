import time
# import requests
# import certifi
import urllib3
from bs4 import BeautifulSoup
from core.by import By as by

# Disable warnings for unverified HTTPS requests (if using verify=False)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class ScraperChemeEN:

    def __init__(self, driver, casno_list, callback):
        self.driver = driver
        self.casno_list = casno_list
        self.callback = callback

    def startScraper(self):  # sourcery skip: hoist-statement-from-loop
        try:
            all_scraper_data = []
            for i in range(len(self.casno_list)):
                self.callback(f"{i + 1} of {len(self.casno_list)}")
                cas_no = self.casno_list[i]
                current_url = f"{by.SERVICE_ECHEM}Products/?f=plist&terms={cas_no}"
                self.driver.get(current_url)

                # Use certifi for SSL verification
                # response = requests.get(current_url, verify=certifi.where())
                # soup = BeautifulSoup(response.text, 'html.parser')
                soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                search_pages = soup.select("p.page a")
                search_list = soup.select("span.search_list a")
                for page in search_pages:
                    c_href = page['href']
                    c_pages_url = f"{c_href}"
                    self.driver.get(c_pages_url)
                    time.sleep(1)

                    for sl in search_list:
                        href = sl['href']
                        full_url = f"{href}"
                        self.driver.get(full_url)

                        # detail_res = requests.get(full_url)
                        # detail_soup = BeautifulSoup(detail_res.content, 'html.parser')
                        detail_soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                        detail_pages = detail_soup.select("p.page a")

                        for page in detail_pages:
                            p_href = page['href']
                            pages_url = f"{p_href}"
                            self.driver.get(pages_url)
                            # detail_res = requests.get(pages_url)
                            # detail_soup = BeautifulSoup(detail_res.content, 'html.parser')
                            detail_soup = BeautifulSoup(self.driver.page_source, 'html.parser')

                            for dl in detail_soup.select("div.main table.tab_bottom"):
                                by_element = by.SITE_NAME_ECHEM
                                country_element = "China"
                                cas_element = cas_no
                                email_element = None
                                name_main_element = detail_soup.select_one('div.site')
                                
                                name_sub_element = None
                                company_element = dl.select_one('div.main table a')
                                phone_element = dl.select_one('div.main table.tab_bottom tr:nth-of-type(3) > td:nth-of-type(2)')
                                phone_text = f" {phone_element.text.strip()}" if phone_element else None
                                web_element = dl.select_one('div.main table.tab_bottom tr:nth-of-type(4) > td:nth-of-type(4) > a')

                                all_scraper_data.append([
                                    by_element,
                                    cas_element,
                                    name_main_element.text.split('>')[-1].replace(" Suppliers List", "").strip() if name_main_element else None,
                                    name_sub_element,
                                    company_element.text.strip() if company_element else None,
                                    country_element,
                                    phone_text,
                                    email_element,
                                    web_element.text.strip() if web_element else None
                                ])

                            time.sleep(1)
                        time.sleep(1)
                    time.sleep(1)
                time.sleep(1)

        finally:
            self.callback("Completed!!!")
            self.driver.close()

        return all_scraper_data
