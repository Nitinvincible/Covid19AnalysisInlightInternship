COVID-19 Data Analysis
======================


Project Objective
-----------------
Analyze global COVID-19 data (Johns Hopkins dataset) to track infection trends and recovery rates, identify regional hot spots, and provide actionable insights for policy makers.

Guidelines & Process
--------------------
This project follows a reproducible data science workflow:

1. **Data Collection**
  - Download global COVID-19 case data from the Johns Hopkins University (JHU) CSSE repository.
  - Download the Our World In Data (OWID) COVID-19 dataset for cross-checking and population/testing data.
  - All downloads are automated in the pipeline, but you can also download manually if needed.

2. **Data Exploration**
  - Track daily infection rates and recoveries.
  - Identify regional trends and high-risk areas.

3. **Data Preprocessing**
  - Fill missing values in infection reports.
  - Convert date columns for time-series analysis.
  - Aggregate data by country and date.

4. **Exploratory Data Analysis (EDA)**
  - Create line charts to show case growth trends for top countries.
  - Use heatmaps to identify the most affected regions over recent days.

5. **Feature Engineering & Selection**
  - Compute daily new cases, 7-day rolling averages, and per-capita metrics using population data from OWID.
  - Focus on key factors like population density and testing rates (extendable).

6. **Cross-Checking**
  - Compare JHU country-level totals with OWID to highlight discrepancies and ensure data accuracy.

7. **Conclusion**
  - Provide insights for better health policies and pandemic response strategies.

How We Did It
-------------
- All steps are implemented in both Python scripts and a single Jupyter notebook (`notebooks/COVID19_full_pipeline.ipynb`).
- The pipeline is fully automated: it downloads, preprocesses, analyzes, and saves outputs with a single command.
- The notebook is self-contained and can be run cell-by-cell for interactive exploration and visualization.

Project Structure
-----------------

Structure
---------
- `data/` - downloaded CSV files (time series for confirmed, deaths, recovered)
- `notebooks/` - optional Jupyter notebooks for interactive EDA
- `scripts/` - Python scripts for downloading, preprocessing and plotting
- `outputs/` - generated plots and processed CSVs
- `requirements.txt` - Python dependencies
- `run_all.py` - simple runner to download and run preprocessing and EDA


Quick Start
-----------
1. Create a Python virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Run the full pipeline (downloads, preprocesses, analyzes, and saves outputs):
   ```powershell
   python run_all.py
   ```
3. Or, open the notebook for interactive analysis:
   ```powershell
   python -m pip install jupyterlab
   jupyter lab
   # Open notebooks/COVID19_full_pipeline.ipynb and run all cells
   ```

Outputs
-------
- All processed CSVs and plots are saved in the `outputs/` directory:
  - `processed_confirmed.csv`, `processed_deaths.csv`, `processed_recovered.csv`
  - `features_confirmed.csv` (with daily new cases, rolling averages, per-capita)
  - `notebook_top_10_confirmed.png`, `notebook_heatmap_top30_30days.png`

Manual Data Download (if needed)
-------------------------------
If automatic download is blocked by network restrictions, download these files manually from the JHU repo and place them in `data/`:
  - time_series_covid19_confirmed_global.csv
  - time_series_covid19_deaths_global.csv
  - time_series_covid19_recovered_global.csv
And from OWID:
  - owid-covid-data.csv

Extending the Project
---------------------
- Add more features (testing rates, healthcare capacity, etc.) by joining additional datasets in the notebook or scripts.
- Build dashboards or interactive reports using Streamlit or Plotly Dash.
- Add unit tests for data processing functions.

For questions or improvements, see the notebook for step-by-step code and comments.
