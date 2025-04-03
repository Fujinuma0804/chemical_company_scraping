from selenium.webdriver.common.by import By


class ScraperCheme:

    def __init__(self, driver, casno_list, callback):
        self.driver = driver
        self.casno_list = casno_list
        self.callback = callback

    def startScraper(self):
        element = self.driver.find_element(By.ID, 'key')
        element.send_keys("24-17-4")
        element.submit()
