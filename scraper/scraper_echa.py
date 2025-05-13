import re
import time
from bs4 import BeautifulSoup
# import requests
from core.by import By as by
# import certifi
import urllib3

# Disable warnings for unverified HTTPS requests (if using verify=False)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class ScraperEcha:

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

                current_url = f"{by.SERVICE_ECHA}products/{cas_no}C.htm"
                self.driver.get(current_url)
                time.sleep(1)
                soup = BeautifulSoup(self.driver.page_source, "html.parser")
                name_main_element = soup.select_one(
                    "div.right-side table.right > tbody > tr:nth-of-type(2) > td:nth-of-type(2)"
                )

                for row in soup.select(
                    "div.right-side table.right > tbody > tr:nth-of-type(3)"
                ):
                    if row.find(
                        "td", text=re.compile(r"Synonyms|别名")
                    ):
                        name_sub_element = row.select_one("td:nth-child(2)")
                        break
                    else:
                        name_sub_element = None
                        break

                # name_sub_element = soup.select_one(
                #     "div.right-side table.right > tbody > tr:nth-of-type(3) > td:nth-of-type(2)"
                # )

                # cas_element = soup.select_one(
                #     "div.right-side table.right > tbody > tr:nth-of-type(9) > td:nth-of-type(2)"
                # )
                items = soup.select_one(
                    "div.container table.left:last-child > caption > a"
                )
                time.sleep(1)
                href = items["href"]
                full_url = f"{by.SERVICE_ECHA}{href}"
                self.driver.get(full_url)
                time.sleep(1)
                # all_res = requests.get(full_url, verify=certifi.where())
                # all_soup = BeautifulSoup(all_res.content, "html.parser")
                all_soup = BeautifulSoup(self.driver.page_source, "html.parser")
                all_items = all_soup.select(
                    "div.right-side table.right tr:has(a[href*='/webs/']) a[href*='/webs/']"
                )

                for item in all_items:
                    href = item["href"]
                    all_url = f"{by.SERVICE_ECHA}{href}"
                    # all_res = self.driver.get(all_url)
                    self.driver.get(all_url)
                    time.sleep(1)

                    # detail_res = requests.get(all_url, verify=certifi.where())
                    detail_soup = BeautifulSoup(self.driver.page_source, "html.parser")

                    by_element = by.SITE_NAME_ECHA
                    company_element = detail_soup.select_one(
                        "div.container div.left-side div.left-wrapper table.left tbody tr th"
                    )
                    phone_element = detail_soup.select_one(
                        "div.left-side table.left:nth-child(2) tr:nth-child(2) td:nth-child(2)"
                    )

                    for row in detail_soup.select(
                        "div.left-side table.left:nth-child(2) tr"
                    ):
                        if row.find(
                            "td", text=re.compile(r"中国")
                        ):
                            country_element = "中国"
                            break
                        elif row.find(
                            "td", text=re.compile(r"公司驻地|Location")
                        ):  # Use regex to find "公司驻地" or "Location"
                            country_element = row.select_one("td:nth-child(2)").text
                            break

                    for row in detail_soup.select(
                        "div.left-side table.left:nth-child(2) tr"
                    ):
                        if row.find("img", alt="email"):
                            email_element = row.select_one("td:nth-child(2)")
                            break

                    web_element = detail_soup.select_one(
                        "div.left-side table.left:nth-child(2) tr:nth-child(1) a"
                    )

                    all_scraper_data.append(
                        [
                            by_element,
                            cas_no,
                            # cas_element.text.strip() if cas_element else None,
                            (
                                name_main_element.text.strip()
                                if name_main_element
                                else None
                            ),
                            name_sub_element.text.strip() if name_sub_element else None,
                            company_element.text.strip() if company_element else None,
                            country_element,
                            phone_element.text.strip() if phone_element else None,
                            email_element.text.strip() if email_element else None,
                            web_element.text.strip() if web_element else None,
                        ]
                    )
                    time.sleep(1)
                time.sleep(1)
            time.sleep(1)

        finally:
            self.callback("Completed!!!")
            self.driver.close()

        return all_scraper_data
