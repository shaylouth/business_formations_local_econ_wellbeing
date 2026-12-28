# Business Formation and Local Economic Wellbeing

## Project Summary
Motivated by recent literature on the spatial dynamics of entrepreneurship and economic development, as well as the widespread adoption of entrepreneurship and small business development programs as a means of community economic development, this project seeks to explore the impacts of new business formations on economic conditions across U.S. counties. 

Specifically, this project explores how new business formations impact poverty, unemployment, and inequality at the county-year level, and if county characteristics like prior unemployment, poverty, and inequality are associated with heterogeneity in these relationships.

In order to achieve this, I am constructing a nationwide county-year panel dataset spanning 24 years using data from Business Dynamics Statistics, American Community Survey, Bureau of Labor Statistics, and other Census data sources. I plan to analyze the relationship between new firm formations and measures of local economic well-being, including poverty, inequality, and employment outcomes using basic fixed effects panel models. Then I will examine if there is any heterogeneity in these associations by county characteristics like pre-existing poverty, gini index, immigrant population, and more.

## Current Status
Current work is focused on finalizing the dataset and exploring empirical strategies for analysis. I am currently conducting a preliminary analysis to assess baseline relationships. After this, I plan to incorporate additional county data and conduct a more detailed analysis to assess relationship heterogeneity. I have yet to choose specific estimators for this step, but I plan to use interaction terms for heterogeneity and I hope to explore dynamic models to further explore potential associations between pre-existing poverty and unemployment and the baseline relationship between business formations and poverty and unemployment over time.


## Project Structure
```text
business_formations_local_econ_wellbeing/
├── code/               # Python files for entire project pipeline
│    ├── geo_id.py                           # Creates geographic crosswalks using Census FIPS
│    ├── bds_cleaning.py                     # Cleans new firm & establishment data from BDS
│    ├── unemployment_cleaning.py            # Cleans unemployment data from BLS LAUS
│    ├── gini_cleaning.py                    # Cleans gini index data from ACS
│    ├── final_panel_creation.py             # Constructs panel from all cleaned data
│    └── baseline_analysis.py                # Initial (stage-one) analysis (in progress)
├── data_raw/            # Original source data (excluded from Git)
├── data_intermediate/   # Intermediate files
├── data_clean/          # Cleaned datasets
├── notebooks/           # Exploration and debugging
├── README.md            # README file
├── environment.yml      # Python dependencies
└── run_all.sh           # Executes project pipeline in order
```


## Data Sources

### *Business Dynamics Statistics (BDS)*
The primary explanatory variables in this project, county-level new employer firm and establishment counts,
come from the Business Dynamics Statistic's “County by Firm Age Coarse” dataset.

* ([BDS Datasets Site](https://www.census.gov/programs-surveys/bds/data.Datasets.html#list-tab-1518962401))
* ([Direct Dataset Download](https://www2.census.gov/programs-surveys/bds/tables/time-series/2023/bds2023_st_cty_fac.csv))


### *American Community Survey (ACS)*
Most of the economic well-being data used in this project comes from the U.S. Census Bureau's American Community Survey data.

* Gini Index: ([Download All Five Year Estimates](https://data.census.gov/table/ACSDT1Y2024.B19083?q=B19083:+GINI+INDEX+OF+INCOME+INEQUALITY&g=010XX00US$0500000))
    * Download all five year estimates
    * Place folder (name: gini) in data_raw/


### *US Bureau of Labor Statistics (LAUS)*
The unemployment data for this project comes from the U.S. Bureau of Labor Statistics' Local Area Unemployment Statistics (LAUS) program. The specific raw file this repository uses is the flat file *la.data.64.County*, which can be found here ([LAUS Flatfiles](https://download.bls.gov/pub/time.series/la/)).

To reproduce:
* Create folder called LAUS in data_raw/
* Download the following files into this folder:
    * *la.data.64.County*
    * *la.area*
    * *la.series*


## Reproducibility
A simple shell script (run_all.sh) is included to run the current data cleaning steps in order. In order for this to run successfully, the datasets mentioned above must be added to the `data_raw/` subdirectory, as the raw data files are not included in this repository. 

**Steps to Reproduce Project:**

1. Locally clone repository
2. Create and activate a conda environment
3. Install Python dependencies using the environment.yml file
4. Download required raw data, place in data_raw/ folder, and label accordingly as listed above 
5. Run the run_all.sh file with:
 ./run_all.sh
