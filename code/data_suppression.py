"""
NOTE: WORK-IN-PROGRESS
This file will create multiple versions of the main explanatory variables (firms and establishments from BDS)
using different methods to handle non-random data suppression. Specifically, BDS suppresses county-year observations of 
firm and establishment counts less than 3, meaning missing observations likely represent either 1 or 2 firms considering
the dataset contains many observations of 0.  
"""

import pandas as pd
pd.set_option('display.float_format', lambda x: f'{x:,.3f}')

panel = pd.read_csv('data_clean/panel.csv',
                    dtype={'full_fips':str})


######################################################
# SIMPLE IMPUTATION

# Imputing the expected value of firm count for panel observations
# assuming equal probability between 1 and 2 firms

panel['firms_si'] = panel['firms']
panel.loc[panel['firms_si'].isna(), 'firms_si'] = 1.5


# #################################################################
# CALCULATING FIRMS & ESTABS PER CAPITA

panel['firms_pc'] = (panel['firms'] / panel['POPESTIMATE']) * 10000
panel['firms_si_pc'] = (panel['firms_si'] / panel['POPESTIMATE']) * 10000


######################################################
# PER CAPITA BINS

# Constructing max and min estimates of firms per 10,000 people
variables = ['firms_pc_max', 'firms_pc_min']
for var in variables:
    panel[var] = panel['firms_pc']

panel.loc[panel['firms'].isna(), 'firms_pc_max'] = (2 / panel['POPESTIMATE']) * 10000
panel.loc[panel['firms'].isna(), 'firms_pc_min'] = (1 / panel['POPESTIMATE']) * 10000


# Investigating appropriate size for bins inclusive of suppressed data max and min values
panel['difference'] = panel['firms_pc_max'] - panel['firms_pc_min']

suppressed = panel[panel['firms'].isna()]
print(suppressed.describe())
# print(panel.describe())

# low_pop = panel[panel['POPESTIMATE'] <= 300]
# print(low_pop['full_fips'].value_counts())
# print(low_pop.describe())

# NOTE: Loving County, TX and Kalawao County, HI have extremely low populations and will be hard to bin
# NOTE: Any regression without entity fixed effects should have a regressor identifying very very small counties

big_diff = panel.loc[panel['difference'] > 15]
print(big_diff.describe())
print(big_diff['full_fips'].value_counts())
