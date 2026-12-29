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
bds = bds[bds['year'] >= 2000]
bds = bds[bds['year'] <= 2023]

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
# DATA SUPPRESSION HANDLING - SIMPLE IMPUTATION



######################################################
# DATA SUPPRESSION HANDLING - CATEGORIES



######################################################
# FINAL CLEANUP

# Dropping unnecessary variables
bds = bds[['year', 'full_fips', 'firms', 'estabs']]

bds.to_csv('data_clean/bds.csv', index=False)