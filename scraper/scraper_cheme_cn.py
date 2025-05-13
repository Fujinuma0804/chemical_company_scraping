import time
# import requests
from bs4 import BeautifulSoup
from core.by import By as by


class ScraperChemeCN:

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

                base_url = f"{by.SERVICE_CHEME}/product/"
                current_url = f"{base_url}search.cgi?type=word&f=plist&terms={cas_no}"
                self.driver.get(current_url)
                # response = requests.get(current_url, verify=False)
                soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                sj_list = soup.select("div.sj-list h4 > a:nth-of-type(1)")
                casno_pages = soup.select("div.sj-list h6 a")
                for casno_page in casno_pages:
                    c_href = casno_page['href']
                    c_pages_url = f"{base_url}{c_href}"
                    self.driver.get(c_pages_url)

                    for sj in sj_list:
                        href = sj['href']
                        full_url = f"{base_url}{href}"
                        self.driver.get(full_url)
                        # detail_res = requests.get(full_url, verify=False)
                        detail_soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                        detail_pages = detail_soup.select("div.gys h6 a")

                        for page in detail_pages:
                            p_href = page['href']
                            pages_url = f"{base_url}{p_href}"
                            self.driver.get(pages_url)
                            # detail_res = requests.get(pages_url, verify=False)
                            detail_soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                            time.sleep(1)
                            name_main_element = detail_soup.select_one('div.content table tbody tr:nth-of-type(1) td:nth-of-type(2) ')
                            # name_main_element = detail_soup.select_one('div.content > table > tr:nth-of-type(2) > td:nth-of-type(2)')
                            name_sub_element = detail_soup.select_one('div.content table tbody tr:nth-of-type(2) > td:nth-of-type(2)')
                            # print("name_main_element============>>>", name_main_element)
                            # print("name_sub_element============>>>", name_sub_element)

                            for dl in detail_soup.select("div.gys dd table"):
                                by_element = by.SITE_NAME_CHEME
                                country_element = "China"
                                cas_element = cas_no
                                # name_main_element = detail_soup.select_one('div.content > table > tr:nth-of-type(2) > td:nth-of-type(2)')
                                company_element = dl.select_one('tr > td:nth-of-type(2) > a')
                                phone_element = dl.select_one('tr:nth-of-type(2) > td:nth-of-type(2)')
                                phone_text = f" {phone_element.text.strip()}" if phone_element else None
                                web_element = dl.select_one('tr:nth-of-type(4) > td:nth-of-type(2) > a')
                                email_element = None

                                all_scraper_data.append([
                                    by_element,
                                    cas_element,
                                    name_main_element.text.strip() if name_main_element else None,
                                    name_sub_element.text.strip() if name_sub_element else None,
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
