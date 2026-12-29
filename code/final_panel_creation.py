"""
This file merges the cleaned datasets into the final panel dataset for analysis. This file will be updated as new datasets are cleaned
and ready to be incorporated.
"""

# #################################################################
# SETUP

import pandas as pd

# Files
bds = pd.read_csv('data_clean/bds.csv',
                  dtype={'full_fips': str})

pop = pd.read_csv('data_clean/population.csv',
                  dtype = {'full_fips': str})

laus = pd.read_csv('data_clean/unemployment.csv',
                   dtype={'full_fips': str})

gini = pd.read_csv('data_clean/gini_panel.csv',
                   dtype={'full_fips': str})

poverty = pd.read_csv('data_clean/poverty.csv',
                      dtype={'full_fips': str})


# #################################################################
# VALIDATING MERGE KEYS

datasets = [bds, pop, laus, gini, poverty]

for data in datasets:
    assert not data.duplicated(
    subset=['full_fips', 'year']
    ).any()


# #################################################################
# MERGING DATASETS

panel = pd.merge(bds,
                 pop,
                 on=['full_fips', 'year'],
                 how='outer',
                 indicator=True,
                 validate='one_to_one'
)
assert panel.loc[panel['_merge'] != 'both'].empty
panel = panel.drop(columns={'_merge'})


panel = pd.merge(panel,
                 poverty,
                 on=['full_fips', 'year'],
                 how='outer',
                 validate='one_to_one'
)

# NOTE: Broomfield County did not legally exist until 2001, 
# unmatched in 2000 poverty dataset (not retroactively estimated)


panel = pd.merge(panel,
                 laus,
                 on=['full_fips', 'year'],
                 how='outer',
                 validate='one_to_one'
)
# Only unmatched observations are from Kalawao County (not measured in LAUS)


panel = pd.merge(panel,
                 gini,
                 on=['full_fips', 'year'],
                 how='left',
                 indicator='indicator',
                 validate='one_to_one')

# Only unmatched observations are from before the gini dataset starts in 2010
missing_gini_years = panel.loc[panel['indicator'] == 'left_only', 'year']
assert (missing_gini_years < 2010).all()
panel = panel.drop(columns={'indicator'})


# #################################################################
# VALIDATING FINAL MERGED PANEL

assert not panel.duplicated(
    subset=['full_fips', 'year']).any()


# #################################################################
# CALCULATING FIRMS & ESTABS PER CAPITA

panel['firms_pc'] = (panel['firms'] / panel['POPESTIMATE']) * 1000


# #################################################################
# FINAL CLEANUP & SAVING DATASET

panel.to_csv('data_clean/panel.csv', index=False)