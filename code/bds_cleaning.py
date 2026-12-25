"""
This file cleans data from the Census Business Dynamics Statistics (BDS) to obtain
new firm and new establishment data.
"""
# SETUP

import pandas as pd

bds = pd.read_csv('data_raw/bds2023_st_cty_fac.csv',
    dtype={'st':str, 'cty':str})


######################################################
# DATA RESTRICTION

# Creating combined state-county unique FIPS code
bds['full_fips'] = bds['st'] + bds['cty']
column = bds.pop('full_fips')
bds.insert(1, 'full_fips', column)

# Dropping state aggregate observations
bds = bds[bds['cty'] != '999']

# Restricting by firm age
bds = bds[bds['fagecoarse'] == 'a) 0']

# Restricting states (current project stage drops PR, AK, CT)
drop_states = ['02', '09', '72']
bds = bds[~bds['st'].isin(drop_states)]

# Restricting years (current project 2005-2021)
bds = bds[bds['year'] >= 2005]
bds = bds[bds['year'] <= 2021]

# Dropping unnecessary variables
bds = bds[['year', 'full_fips', 'st', 'cty', 'firms', 'estabs']]


######################################################
# CORRECTING DATA TYPES

variables = bds.columns.drop(['year', 'full_fips', 'st', 'cty'])
for var in variables:
    assert not bds[var].isna().any()
    bds.loc[bds[var] == 'D', var] = pd.NA
    bds[var] = pd.to_numeric(bds[var])


######################################################
# GEOGRAPHIC STANDARDIZATION

# Merging in geographic crosswalk file
geo = pd.read_csv('data_intermediate/county_geo_id.csv', 
    dtype={'state_fips':str, 'county_fips':str, 'full_fips':str})

panel = pd.merge(
    bds,
    geo,
    on=['full_fips'],
    how='left',
    indicator=True
)

# Combining Kalawao County with Maui County to match other datasets
maui = panel.loc[(panel['full_fips'] == '15005') | (panel['full_fips'] == '15009')]
maui = maui.sort_values(by=['year', 'cty'])
assert len(maui) == 34

maui = maui.groupby(['year'], as_index=False).agg(
    firms_combined = ('firms', lambda values: values.sum(skipna=False)),
    estabs_combined = ('estabs', lambda values: values.sum(skipna=False)), 
    maui_firms = ('firms', 'last'), 
    maui_estabs = ('estabs', 'last'), 
    full_fips = ('full_fips', 'last')
).reset_index()

# NOTE: Keeping main firms, estabs counts as missing for aggregated Maui where Kalawao is suppressed
# but retaining Maui original counts separately for sensitivity testing

panel = pd.merge(panel, 
                 maui,
                 on = ['year', 'full_fips'],
                 how='left'
)

panel.loc[panel['full_fips'] == '15009', 'firms'] = panel['firms_combined']
panel.loc[panel['full_fips'] == '15009', 'estabs'] = panel['estabs_combined']
panel = panel.drop(columns=['firms_combined', 'estabs_combined'])

panel = panel[panel['full_fips'] != '15005']


######################################################
# FINAL CLEANUP

# Dropping unnecessary variables
panel = panel[['year', 'full_fips', 'firms', 'estabs', 'maui_firms', 'maui_estabs']]

panel.to_csv('data_clean/bds_clean.csv')