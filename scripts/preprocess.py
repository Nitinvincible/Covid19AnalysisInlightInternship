"""Preprocess JHU time series CSVs into tidy DataFrame and save processed outputs.

Produces:
- outputs/processed_confirmed.csv
- outputs/processed_deaths.csv
- outputs/summary_by_country.csv
"""
import os
import pandas as pd


def load_timeseries(path):
    df = pd.read_csv(path)
    # melt date columns into rows
    id_vars = [c for c in df.columns if not c.endswith("/") and c not in []]
    # JHU format: Province/State, Country/Region, Lat, Long, dates...
    date_cols = df.columns[4:]
    df_long = df.melt(id_vars=df.columns[:4].tolist(), value_vars=date_cols, var_name="Date", value_name="Value")
    df_long["Date"] = pd.to_datetime(df_long["Date"])  # parse dates
    return df_long


def aggregate_by_country(df_long):
    df = df_long.groupby(["Country/Region", "Date"])['Value'].sum().reset_index()
    df = df.sort_values(['Country/Region', 'Date'])
    return df


def save_outputs(df_confirmed, df_deaths, out_dir="../outputs"):
    os.makedirs(out_dir, exist_ok=True)
    confirmed_path = os.path.join(out_dir, 'processed_confirmed.csv')
    deaths_path = os.path.join(out_dir, 'processed_deaths.csv')
    summary_path = os.path.join(out_dir, 'summary_by_country.csv')
    df_confirmed.to_csv(confirmed_path, index=False)
    df_deaths.to_csv(deaths_path, index=False)
    # produce a latest summary
    latest = df_confirmed[df_confirmed['Date'] == df_confirmed['Date'].max()][['Country/Region','Value']].rename(columns={'Value':'Confirmed'})
    latest_deaths = df_deaths[df_deaths['Date'] == df_deaths['Date'].max()][['Country/Region','Value']].rename(columns={'Value':'Deaths'})
    summary = latest.merge(latest_deaths, on='Country/Region', how='outer').fillna(0)
    summary.to_csv(summary_path, index=False)
    print(f"Saved processed files to {out_dir}")


def main(data_dir="../data", out_dir="../outputs"):
    confirmed_csv = os.path.join(data_dir, 'time_series_covid19_confirmed_global.csv')
    deaths_csv = os.path.join(data_dir, 'time_series_covid19_deaths_global.csv')
    if not os.path.exists(confirmed_csv) or not os.path.exists(deaths_csv):
        raise FileNotFoundError('Expected input CSVs not found in data/. Run download_data.py or download manually from JHU repo')

    df_conf = load_timeseries(confirmed_csv)
    df_deaths = load_timeseries(deaths_csv)
    df_conf_country = aggregate_by_country(df_conf)
    df_deaths_country = aggregate_by_country(df_deaths)
    save_outputs(df_conf_country, df_deaths_country, out_dir=out_dir)


if __name__ == '__main__':
    main(os.path.join(os.path.dirname(__file__), '..', 'data'), os.path.join(os.path.dirname(__file__), '..', 'outputs'))
