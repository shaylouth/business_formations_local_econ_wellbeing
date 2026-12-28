#!/usr/bin/env bash
set -e

python3 code/geo_id.py
python3 code/unemployment_cleaning.py
python3 code/gini_cleaning.py
python3 code/bds_cleaning.py
python3 code/population_cleaning.py
python3 code/poverty.py
python3 code/final_panel_creation.py