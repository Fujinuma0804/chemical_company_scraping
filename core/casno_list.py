import os
import pandas as pd
from core.by import By as MyBy


class CasnoList:

    COL_CAS_NO = 0
    COL_IQ_VIA = 1
    COL_CHEM_E = 2
    COL_E_CHEM = 3
    COL_ECHA = 4

    df_casno = None
    data = []

    def __init__(self, file_url):
        self.CAL_LIST_FILE = file_url
        self.load()

    def load(self):
        if not os.path.exists(self.CAL_LIST_FILE):
            raise Exception(f'ファイルが存在しません。{self.CAL_LIST_FILE}')
        self.df_casno = pd.read_excel(self.CAL_LIST_FILE)

    def save(self):
        self.df_casno.to_excel(self.CAL_LIST_FILE, index=False)

    def size(self):
        return len(self.df_casno)

    def get_cas_no(self, row):
        return self.df_casno.iloc[row, self.COL_CAS_NO]

    def get_iq_via(self, row):
        return self.df_casno.iloc[row, self.COL_IQ_VIA] == 'o'

    def get_chem_e(self, row):
        return self.df_casno.iloc[row, self.COL_CHEM_E] == 'o'

    def get_e_chem(self, row):
        return self.df_casno.iloc[row, self.COL_E_CHEM] == 'o'

    def get_echa(self, row):
        return self.df_casno.iloc[row, self.COL_ECHA] == 'o'

    def get_casno_list_for_chem_e(self):
        list = []
        for index, row in self.df_casno.iterrows():
            if row[self.COL_CHEM_E] == 'o':
                list.append(row[self.COL_CAS_NO])
        return list

    def get_casno_list(self, site_name):
        list = []
        for index, row in self.df_casno.iterrows():
            colindex = -1
            if site_name == MyBy.SITE_NAME_IQVIA:
                colindex = self.COL_IQ_VIA
            elif site_name == MyBy.SITE_NAME_CHEME:
                colindex = self.COL_CHEM_E
            elif site_name == MyBy.SITE_NAME_ECHEM:
                colindex = self.COL_E_CHEM
            elif site_name == MyBy.SITE_NAME_ECHA:
                colindex = self.COL_ECHA
            else:
                continue
            if row[colindex] == 'o':
                list.append(row[self.COL_CAS_NO])
        return list

    def get_all_casno_list(self):
        list = []
        list.append(self.get_casno_list(MyBy.SITE_NAME_IQVIA))
        list.append(self.get_casno_list(MyBy.SITE_NAME_CHEME))
        list.append(self.get_casno_list(MyBy.SITE_NAME_ECHEM))
        list.append(self.get_casno_list(MyBy.SITE_NAME_ECHA))
        return list
