"""
This is a work-in-progress file which will eventually submit API requests and download 
raw data files, setting up the data_raw folder as necessary to run the full project pipeline.

Currently, this file may be used to download the Census SAIPE program's poverty estimates as
required to run the full project pipeline, but it is necessary to enter a valid Census API Key in
the terminal when prompted. See README for more information.
"""

# Setup
import requests
import pandas as pd
from getpass import getpass
from urllib.request import urlretrieve


# ############################################################################
# Obtaining Poverty Rate & Population (Census SAIPE)

census_key = getpass('Census API Key:')

url = "https://api.census.gov/data/timeseries/poverty/saipe"

params = {
    "get": "NAME,GEOID,YEAR,SAEPOVRTALL_PT,SAEPOVU_ALL,SAEPOVALL_PT",
    "for": "county:*",
    "in": "state:*",
    "key": census_key,
}

response = requests.get(url, params=params, timeout=30)
rows = response.json()
poverty_rate = pd.DataFrame(rows[1:], columns=rows[0])

poverty_rate.to_csv('data_raw/poverty_rate.csv')
print(poverty_rate.head())

# W-I-P BELOW #################################################################

# #############################################################################
# County Population Data

# # 2020-2025 Data
# url = 'https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/asrh/cc-est2025-agesex-all.csv'
# data_1 = pd.read_csv(url)
# print(data_1.head())

# 2010-2019 URL:
# 'https://www2.census.gov/programs-surveys/popest/datasets/2010-2020/intercensal/county/asrh/cc-est2020int-agesex-all.csv'

# 2000-2009 URL:
# 'https://www2.census.gov/programs-surveys/popest/datasets/2000-2010/intercensal/county/co-est00int-agesex-5yr.csv'
# Documentation bc it is different than the other two:
# https://www2.census.gov/programs-surveys/popest/technical-documentation/file-layouts/2000-2010/intercensal/county/co-est00int-agesex-5yr.pdf

# #############################################################################
# Unemployment Data (LAUS)

# urlretrieve('https://download.bls.gov/pub/time.series/la/la.data.64.County',
#             'data_raw_test/la.data.64.County')


# urlretrieve(
#     "https://download.bls.gov/pub/time.series/la/la.area",
#     "data_raw_test/la.area"
# )