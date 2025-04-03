"""
The By implementation.
"""


class By(object):

    SITE_NAME_IQVIA = 'IQVIA'
    SITE_NAME_CHEME = 'Chemnet(CN)'
    SITE_NAME_ECHEM = 'Chemnet(EN)'
    SITE_NAME_ECHA = 'Chemblink'

    # SERVICE_IQVIA = 'https://www.customerportal.iqvia.com'
    # SERVICE_ECHEM = 'www.e-chemsearch.jp'

    # MAX_GET_ROWS = 0
#    MAX_GET_ROWS = 10

# 1. IQVIA: https://www.customerportal.iqvia.com
# 2. Chemnet (free) Chinese site: https://china.chemnet.com/ 
# English site: https://www.chinachemnet.com/ 
# 3. chemBlink https://www.chemblink.com/indexC.htm