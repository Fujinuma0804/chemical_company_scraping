import time


class Scraper:
    def __init__(self, casno_list, target_name, cb):
        self.casno_list = casno_list
        self.target_name = target_name
        self.cb = cb

    def start(self):
        for i in range(len(self.casno_list)):
            time.sleep(1.0)
            self.cb(f"{i} of {len(self.casno_list)}")
        self.cb("completed...")

