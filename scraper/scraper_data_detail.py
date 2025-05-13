import pip_system_certs.wrapt_requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.proxy import Proxy, ProxyType
from core.by import By as by
from core.config import Config
from scraper.scraper_cheme_cn import ScraperChemeCN
from scraper.scraper_cheme_en import ScraperChemeEN
from scraper.scraper_echa import ScraperEcha
from scraper.scraper_iqvia import ScraperIqvia
from subprocess import CREATE_NO_WINDOW
# from webdriver_manager.microsoft import EdgeChromiumDriverManager
import keyring

import os
import time
import tempfile
import shutil


class ScraperDataDetail:

    def __init__(self, site_url, target_name, casno_list, callback):
        self.site_url = site_url
        self.target_name = target_name
        self.casno_list = casno_list
        self.callback = callback
        self.config = Config()

    def __del__(self):
        pass

    def open_browser(self):

        # proxy_ip = keyring.get_password(by.CONFIG_PROXY, by.PROXY_IP)
        # proxy_ip = proxy_ip if proxy_ip is not None else "0.0.0.0"

        # proxy_port = keyring.get_password(by.CONFIG_PROXY, by.PROXY_PORT)
        # proxy_port = proxy_port if proxy_port is not None else "0000"

        # print(proxy_ip)
        # print(proxy_port)

        os.environ['WDM_SSL_VERIFY'] = '0'
        # Create a unique temporary directory for the user data
        profile_path = tempfile.mkdtemp(prefix="profile_edge_")
        options = webdriver.EdgeOptions()
        options.add_argument(f'--user-data-dir={profile_path}')
        options.add_argument(f'--profile-directory={self.target_name}')
        options.add_argument('—ignore-certificate-errors')
        options.add_experimental_option("excludeSwitches", ['enable-automation', 'enable-logging'])
        options.page_load_strategy = 'eager'

        service = Service(executable_path="./core/msedgedriver.exe")
        # service = Service(EdgeChromiumDriverManager().install())
        service.creation_flags = CREATE_NO_WINDOW

        driver = webdriver.ChromiumEdge(service=service, options=options)

        try:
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
                time.sleep(10)
                driver = webdriver.ChromiumEdge(service=service, options=options)
                driver.get(self.site_url[1])
                cheme = ScraperChemeCN(driver, self.casno_list[1], self.callback)
                all_data.extend(cheme.startScraper())  # Add results to all_data
                time.sleep(10)
                driver = webdriver.ChromiumEdge(service=service, options=options)
                driver.get(self.site_url[2])
                echem = ScraperChemeEN(driver, self.casno_list[2], self.callback)
                all_data.extend(echem.startScraper())
                time.sleep(10)
                driver = webdriver.ChromiumEdge(service=service, options=options)
                driver.get(self.site_url[3])
                echa = ScraperEcha(driver, self.casno_list[3], self.callback)
                all_data.extend(echa.startScraper())
                return all_data
        finally:
            # Clean up the temporary profile directory
            driver.quit()
            shutil.rmtree(profile_path, ignore_errors=True)
