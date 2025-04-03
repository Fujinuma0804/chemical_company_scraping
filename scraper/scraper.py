# import time

from core.by import By
from scraper.chemical_data_detail_scraper import ChemicalDataDetailScraper


class Scraper:
    def __init__(self, casno_list, target_name, cb):
        self.casno_list = casno_list
        self.target_name = target_name
        self.cb = cb

    def start(self):
        self.cb("Initializing...")
        site_url = self.state_url()
        cdds = ChemicalDataDetailScraper(site_url, self.target_name, self.casno_list, self.cb)
        cdds.open_browser()

        # try:

        #     for i in range(len(self.casno_list)):
        #         time.sleep(1.0)
        #         self.cb(f"{i} of {len(self.casno_list)}")
        # except Exception as e:
        #     raise e
        # finally:
        #     self.cb("completed")
        #     del cdds

    def state_url(self):
        if self.target_name == By.SITE_NAME_IQVIA:
            return By.SERVICE_IQVIA
        elif self.target_name == By.SITE_NAME_CHEME:
            return By.SERVICE_CHEME
        elif self.target_name == By.SITE_NAME_ECHEM:
            return By.SERVICE_ECHEM
        else:
            return By.SITE_NAME_ECHA
