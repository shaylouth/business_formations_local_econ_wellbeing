'''
This file is will execute the first stage analysis of this project,
including descriptive statistics and a baseline fixed-effects panel regression.
'''

# ##########################################
# SETUP 

import pandas as pd
import matplotlib
import numpy as np
from linearmodels import PanelOLS
import statsmodels.api as sm


panel = pd.read_csv('data_clean/panel.csv',
                    dtype={'full_fips': str})

panel = panel.set_index(['full_fips', 'year'])


# ##########################################
# BASELINE FIXED EFFECTS PANEL REGRESSIONS

print('///////// Poverty Baseline Model ////////////////')
model = PanelOLS.from_formula(
    'poverty_rate ~ firms_pc + EntityEffects + TimeEffects',
    data=panel
)

results = model.fit(
    cov_type='clustered',
    cluster_entity=True
)

print(results.summary)
print('')
print('')
print('')
print('///////// Unemployment Baseline Model ////////////////')
model = PanelOLS.from_formula(
    'unemployment_rate ~ firms_pc + EntityEffects + TimeEffects',
    data=panel
)

results = model.fit(
    cov_type='clustered',
    cluster_entity=True
)

print(results.summary)
print('')
print('')
print('')
print('///////// Gini Baseline Model ////////////////')
model = PanelOLS.from_formula(
    'gini ~ firms_pc + EntityEffects + TimeEffects',
    data=panel
)

results = model.fit(
    cov_type='clustered',
    cluster_entity=True
)

print(results.summary)
print('')
print('')
print('')