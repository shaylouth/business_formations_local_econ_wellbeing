"""
This file cleans the census SAIPE poverty rate data for the period.
"""

# Setup
import pandas as pd

data = pd.read_csv('data_raw/poverty_rate.csv',
                   dtype={'GEOID':str, 'state':str, 'county':str})


# #########################################################################################
# DATA RESTRICTION

data = data.sort_values(by=['GEOID', 'YEAR'])

# Restricting data to current analysis period
data = data[data['YEAR'] >= 2000]
data = data[data['YEAR']<=2023]

# Restricting states (current project stage drops PR, AK, CT)
drop_states = ['02', '09', '72']
data = data[~data['state'].isin(drop_states)]


# #########################################################################################
# STANDARDIZATION

# Renaming variables
data = data.rename(columns={
    'YEAR':'year',
    'GEOID':'full_fips',
    'SAEPOVRTALL_PT':'poverty_rate',
    'SAEPOVALL_PT':'poverty_count',
    'SAEPOVU_ALL':'population'
})

# Merging in geo_id file
fips = pd.read_csv('data_intermediate/county_geo_id.csv',
                   dtype={'full_fips':str, 'county_fips':str, 'state_fips':str})
panel = pd.merge(data,
         fips,
         on = 'full_fips',
         how = 'left')
panel = panel.drop(columns={'county_name_match', 'state',
       'county', 'NAME', 'Unnamed: 0'})

# ///////////////////////////////////////////////////////////
# Combining bedford city, VA with bedford county, VA

county = panel[panel['full_fips'] == '51019']
city = panel[panel['full_fips'] == '51515']

combined = pd.merge(county,
                    city.drop(columns=['full_fips', 'STATE', 'state_fips', 'county_fips', 'COUNTY_NAME', 'STATE_NAME']),
                    on='year',
                    how='outer',
                    indicator='indicator',
                    suffixes=('_county', '_city'))

# Calculating combined area poverty rate directly
combined['poverty_rate_combined'
         ] = (
             (combined['poverty_count_county'] + combined['poverty_count_city'])
              ) / (combined['population_city'] + combined['population_county'])

# Filling in Census estimates for years after city-county combination
combined.loc[(combined['indicator'] == 'left_only'), 'poverty_rate_combined'
             ] = combined['poverty_rate_county']

combined = combined.drop(columns={'poverty_rate_city', 'STATE', 'state_fips',
       'county_fips', 'COUNTY_NAME', 'poverty_count_city', 'population_city',
       'poverty_count_county', 'population_county', 'indicator', 'poverty_rate_county'})

panel = pd.merge(panel,
                 combined.drop(columns={'STATE_NAME'}),
                 on=['year', 'full_fips'],
                 how='left')

panel.loc[(panel['full_fips']=='51019'), 'poverty_rate'] = panel['poverty_rate_combined']
panel = panel.drop(columns={'poverty_rate_combined'})
panel = panel[~(panel['full_fips'] == '51515')]

# //////////////////////////////////////////////////////////////////
# Renaming Shannon County to Oglala Lakota County
panel.loc[panel['full_fips'] == '46113', 'full_fips'] = '46102'


# #######################################################################
# SAVING RESULTS
panel = panel.drop(columns={'poverty_count', 'population', 'COUNTY_NAME',
                             'STATE_NAME', 'STATE', 'state_fips', 'county_fips'})


panel.to_csv('data_clean/poverty.csv', index=False)