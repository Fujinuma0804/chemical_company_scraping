"""
The By implementation.
"""


class By(object):

    SITE_NAME_ALL = "All"
    SITE_NAME_IQVIA = "IQVIA"
    SITE_NAME_CHEME = "Chemnet(CN)"
    SITE_NAME_ECHEM = "Chemnet(EN)"
    SITE_NAME_ECHA = "Chemblink"

    SERVICE_IQVIA = "https://www.customerportal.iqvia.com"
    SERVICE_CHEME = "https://china.chemnet.com"
    SERVICE_ECHEM = "https://www.chinachemnet.com/"
    SERVICE_ECHA = "https://www.chemblink.com/"

    ALL_SITE = [SERVICE_IQVIA, SERVICE_CHEME, SERVICE_ECHEM, SERVICE_ECHA]

    SERVICE_OTHER_IQVIA = "https://chemicalintelligence.customerportal.iqvia.com/"

    CONFIG_IQVIA = "IQ_VIA"
    CONFIG_PROXY = "PROXY"
    PROXY_IP = "PROXY_IP"
    PROXY_PORT = "PROXY_PORT"
