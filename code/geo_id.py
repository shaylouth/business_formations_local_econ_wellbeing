"""
This file creates a standardized geography to use across files 
from different data sources."""

import pandas as pd

################# County FIPS ###################
# Reading in County FIPS Codes from Census.gov
county_fips = pd.read_csv(
    "https://www2.census.gov/geo/docs/reference/codes2020/national_county2020.txt",
    sep="|",
    dtype={
        "STATEFP": str,
        "COUNTYFP": str
    })

# Updating variable names and dropping unnecessary variables
county_fips = county_fips.rename(columns = {'STATEFP': 'state_fips', 'COUNTYFP': 'county_fips', 'COUNTYNAME': 'COUNTY_NAME'})
county_fips = county_fips.drop(columns = ['CLASSFP', 'FUNCSTAT', 'COUNTYNS'])

# Adding combined 5 digit state+county fips for unique a county identifier
county_fips['full_fips'] = county_fips['state_fips'] + county_fips['county_fips']

################# Adding State Names ###################
# NOTE: State Names needed for gini data cleaning

# Reading in State FIPS Codes from Census.gov
state_fips = pd.read_csv(
    "https://www2.census.gov/geo/docs/reference/codes2020/national_state2020.txt",
    sep="|", 
        dtype={
        "STATEFP": str
    })

# Dropping extra columns and updating State FIPS variable name
state_fips = state_fips.drop(columns = ['STATENS'])
state_fips = state_fips.rename(columns = {'STATEFP': 'state_fips'})

# Merge with county FIPS
county_fips = pd.merge(
    county_fips,
    state_fips,
    on=['state_fips', 'STATE']
)

################# Creating Simplified County Names ###################
# Creating a second county_names variable stripping diacritics/accents and capitalization for
# matching with other files without diacritics/accents

county_fips['county_name_match'] = county_fips['COUNTY_NAME'].str.lower()
mask = county_fips['county_name_match'].str.contains('ñ')
county_fips['county_name_match'] = county_fips['county_name_match'].str.replace(
    'ñ',
    'n',
    regex = False
)

assert not county_fips['county_name_match'].str.contains('ñ').any()


################# Matching Dataset Restriction Decisions ###################
# Dropping unnecessary geographic units that are excluded from the analysis at the present stage
excluded_states = ['CT', 'PR', 'AK']
county_fips = county_fips[~county_fips['STATE'].isin(excluded_states)]



county_fips.to_csv('data_intermediate/county_geo_id.csv', index=False)