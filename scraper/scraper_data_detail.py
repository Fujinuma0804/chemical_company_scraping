from subprocess import CREATE_NO_WINDOW
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import os
from core.by import By as by
from scraper.scraper_cheme_cn import ScraperChemeCN
from scraper.scraper_cheme_en import ScraperChemeEN
from scraper.scraper_echa import ScraperEcha
from scraper.scraper_iqvia import ScraperIqvia

# from webdriver_manager.microsoft import EdgeChromiumDriverManager


class ScraperDataDetail:

    def __init__(self, site_url, target_name, casno_list, callback):
        self.site_url = site_url
        self.target_name = target_name
        self.casno_list = casno_list
        self.callback = callback

    def __del__(self):
        pass

    def open_browser(self):
        os.environ["WDM_SSL_VERIFY"] = "0"
        profile_path = f"{os.getcwd()}\\profile_edge"
        os.makedirs(profile_path, exist_ok=True)

        options = webdriver.EdgeOptions()
        # options.add_argument(f'--user-data-dir={profile_path}')
        # options.add_argument(f'--profile-directory={self.target_name}')

        options.add_experimental_option("excludeSwitches", ["enable-logging"])
        options.add_experimental_option(
            "excludeSwitches", ["enable-automation", "enable-logging"]
        )
        options.page_load_strategy = "eager"

        service = Service(executable_path="./core/msedgedriver.exe")
        # service = Service(EdgeChromiumDriverManager().install())
        service.creation_flags = CREATE_NO_WINDOW
        driver = webdriver.ChromiumEdge(service=service, options=options)

        # driver.get(self.site_url)

        if self.target_name == by.SITE_NAME_CHEME:
            driver.get(self.site_url)
            cheme = ScraperChemeCN(driver, self.casno_list, self.callback)
            return cheme.startScraper()
        elif self.target_name == by.SITE_NAME_ECHEM:
            driver.get(self.site_url)
            echem = ScraperChemeEN(driver, self.casno_list, self.callback)
            return echem.startScraper()
        elif self.target_name == by.SITE_NAME_IQVIA:
            driver.get(self.site_url)
            iqvia = ScraperIqvia(driver, self.casno_list, self.callback)
            return iqvia.startScraper()
        elif self.target_name == by.SITE_NAME_ECHA:
            driver.get(self.site_url)
            echa = ScraperEcha(driver, self.casno_list, self.callback)
            return echa.startScraper()
        else:
            all_data = []
            driver.get(self.site_url[0])
            iqvia = ScraperIqvia(driver, self.casno_list[0], self.callback)
            all_data.extend(iqvia.startScraper())
            time.sleep(5)
            driver = webdriver.ChromiumEdge(service=service, options=options)
            driver.get(self.site_url[1])
            cheme = ScraperChemeCN(driver, self.casno_list[1], self.callback)
            all_data.extend(cheme.startScraper())  # Add results to all_data
            time.sleep(5)
            driver = webdriver.ChromiumEdge(service=service, options=options)
            driver.get(self.site_url[2])
            echem = ScraperChemeEN(driver, self.casno_list[2], self.callback)
            all_data.extend(echem.startScraper())
            time.sleep(5)
            driver = webdriver.ChromiumEdge(service=service, options=options)
            driver.get(self.site_url[3])
            echa = ScraperEcha(driver, self.casno_list[3], self.callback)
            all_data.extend(echa.startScraper())
            return all_data
