from core.by import By
from scraper.scraper_data_detail import ScraperDataDetail


class Scraper:
    def __init__(self, casno_list, target_name, cb):
        self.casno_list = casno_list
        self.target_name = target_name
        self.cb = cb

    def start(self):
        self.cb("Initializing...")
        site_url = self.state_url()
        cdds = ScraperDataDetail(site_url, self.target_name, self.casno_list, self.cb)
        return cdds.open_browser()

    def state_url(self):
        if self.target_name == By.SITE_NAME_IQVIA:
            return By.SERVICE_IQVIA
        elif self.target_name == By.SITE_NAME_CHEME:
            return By.SERVICE_CHEME
        elif self.target_name == By.SITE_NAME_ECHEM:
            return By.SERVICE_ECHEM
        elif self.target_name == By.SITE_NAME_ECHA:
            return By.SERVICE_ECHA
        else:
            return By.ALL_SITE
