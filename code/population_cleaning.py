"""
This file combines and cleans three U.S. Census Bureau county-level population files 
representing population estimates for 2000-2009, 2010-2019, and 2020-2023, which are 
combined and geographically harmonized to produce a panel for the full period.
"""

# SETUP
import pandas as pd

pop1 = pd.read_csv('data_raw/population/co-est00int-agesex-5yr.csv',
                    dtype={'STATE':str, 'COUNTY':str},
                    encoding="cp1252")
pop2 = pd.read_csv('data_raw/population/cc-est2020int-agesex-all.csv',
                    dtype={'STATE':str, 'COUNTY':str},
                    encoding="cp1252")
pop3 = pd.read_csv('data_raw/population/cc-est2025-agesex-all.csv',
                   dtype={'STATE':str, 'COUNTY':str},
                   encoding="cp1252")


###########################################################################################
#                               Correcting FIPS Codes
###########################################################################################
files = [pop1, pop2, pop3]

for file in files:
    file['STATE'] = file['STATE'].str.zfill(2)
    file['COUNTY'] = file['COUNTY'].str.zfill(3)
    file['full_fips'] = file['STATE'] + file['COUNTY']


###########################################################################################
#                               2000-2009 File Preparation
###########################################################################################

# Filtering
# NOTE: Using totals for now; next project stage will test different age groupings
pop1 = pop1[pop1['SEX'] == 0]
pop1 = pop1[pop1['AGEGRP'] == 0]

# Reshaping
pop1 = pd.wide_to_long(
    pop1,
    stubnames='POPESTIMATE',
    i=['STATE', 'COUNTY'],
    j='year'
)
pop1 = pop1.reset_index()
pop1 = pop1[['STATE', 'COUNTY', 'full_fips', 'year', 'CTYNAME', 'STNAME', 'POPESTIMATE']]

pop1 = pop1[pop1['year'] != 2010]


###########################################################################################
#                              2010-2019 File Preparation
###########################################################################################

pop2 = pop2[['STATE', 'COUNTY', 'full_fips', 'STNAME', 'CTYNAME', 'YEAR', 'POPESTIMATE']]

# Renaming years - census codes 2-11 represent the July 1 estimates for 2010-2019
YEAR_keep = list(range(2, 12))
pop2 = pop2[pop2['YEAR'].isin(YEAR_keep)]
pop2['YEAR'] = pop2['YEAR'] + 2008
pop2 = pop2.rename(columns={'YEAR':'year'})


###########################################################################################
#                              2020-2023 File Preparation
###########################################################################################

pop3 = pop3[['STATE', 'COUNTY', 'full_fips', 'STNAME', 'CTYNAME', 'YEAR', 'POPESTIMATE']]

# Renaming years - Census codes 2-6 represent the July 1 estimates for 2020-2024 
YEAR_keep = list(range(2, 7))
pop3 = pop3[pop3['YEAR'].isin(YEAR_keep)]
pop3['YEAR'] = pop3['YEAR'] + 2018
pop3 = pop3.rename(columns={'YEAR':'year'})


###########################################################################################
#                         CONCATENATING & CLEANING FILES
###########################################################################################

pop_full = pd.concat([pop1, pop2, pop3],
                     ignore_index=True)


# COMBINING BEDFORD CITY & BEDFORD COUNTY POPULATIONS

county = pop_full.loc[(pop_full['full_fips']== '51019')]
city = pop_full.loc[(pop_full['full_fips']== '51515')]

bedford = pd.merge(
    county,
    city.drop(columns=['COUNTY', 'full_fips', 'CTYNAME']),
    on=['year', 'STATE', 'STNAME'],
    how='outer')

# NOTE: Bedford City was combined with Bedford County in Census estimates starting in 2010; 
# Adding Bedford City's separate 2000-2009 population estimates to Bedford County.
bedford['POPESTIMATE'] = bedford['POPESTIMATE_x'] + bedford['POPESTIMATE_y'].fillna(0)

pop_full = pd.merge(
    pop_full,
    bedford.drop(columns=['CTYNAME', 'STNAME', 'STATE', 'COUNTY', 'POPESTIMATE_x', 'POPESTIMATE_y']),
    on=['year', 'full_fips'],
    how='outer',
    suffixes=('', '_new')
)

pop_full.loc[(pop_full['full_fips']=='51019'), 'POPESTIMATE'] = pop_full['POPESTIMATE_new']
pop_full = pop_full.drop(columns=['POPESTIMATE_new'])
pop_full = pop_full[pop_full['full_fips'] != '51515']


# RE-ASSIGNING SHANNON COUNTY, SD TO OGLALA LAKOTA COUNTY FIPS
# NOTE: County was renamed in 2015 and is represented by separate FIPS codes
pop_full.loc[pop_full['full_fips'] == '46113', 'full_fips'] = '46102'


# VALIDATING PANEL
assert not pop_full.duplicated(
    subset=['year', 'full_fips']
).any()


###########################################################################################
#                        FINAL CLEAN UP & SAVING
###########################################################################################

# Year and geography restrictions (Dropping post-2023 data, Connecticut & Alaska at current stage)
pop_full = pop_full[pop_full['year'] <= 2023]
excluded_states = ['02', '09'] 
pop_full = pop_full[~pop_full['STATE'].isin(excluded_states)]

pop_full = pop_full.drop(columns=['STATE', 'COUNTY', 'CTYNAME', 'STNAME'])


pop_full.to_csv('data_clean/population.csv', index=False)
