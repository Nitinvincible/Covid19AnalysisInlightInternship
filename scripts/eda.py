"""Exploratory Data Analysis: line charts and heatmap of top affected countries."""
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def plot_top_countries(confirmed_df, top_n=10, out_dir='../outputs'):
    os.makedirs(out_dir, exist_ok=True)
    latest = confirmed_df[confirmed_df['Date'] == confirmed_df['Date'].max()]
    top = latest.nlargest(top_n, 'Value')['Country/Region'].tolist()
    df_top = confirmed_df[confirmed_df['Country/Region'].isin(top)]
    plt.figure(figsize=(10,6))
    sns.lineplot(data=df_top, x='Date', y='Value', hue='Country/Region')
    plt.title(f'Top {top_n} countries - Confirmed cases over time')
    plt.ylabel('Confirmed cases')
    plt.tight_layout()
    out_path = os.path.join(out_dir, f'top_{top_n}_countries_confirmed.png')
    plt.savefig(out_path)
    plt.close()
    print('Saved', out_path)


def plot_heatmap(confirmed_df, out_dir='../outputs'):
    os.makedirs(out_dir, exist_ok=True)
    # pivot recent 30 days per country
    last_date = confirmed_df['Date'].max()
    recent = confirmed_df[confirmed_df['Date'] >= (last_date - pd.Timedelta(days=29))]
    pivot = recent.pivot_table(index='Country/Region', columns='Date', values='Value', aggfunc='max').fillna(0)
    # select top 30 countries by latest
    top30 = pivot[pivot.columns[-1]].nlargest(30).index
    pivot_top = pivot.loc[top30]
    plt.figure(figsize=(12,10))
    sns.heatmap(pivot_top, cmap='Reds')
    plt.title('Heatmap of confirmed cases (last 30 days) for top 30 countries')
    plt.tight_layout()
    out_path = os.path.join(out_dir, 'heatmap_top30_30days.png')
    plt.savefig(out_path)
    plt.close()
    print('Saved', out_path)


def main(processed_confirmed='../outputs/processed_confirmed.csv'):
    if not os.path.exists(processed_confirmed):
        raise FileNotFoundError('Processed confirmed CSV not found. Run preprocess.py first.')
    df = pd.read_csv(processed_confirmed, parse_dates=['Date'])
    plot_top_countries(df, top_n=10, out_dir=os.path.join(os.path.dirname(__file__), '..', 'outputs'))
    plot_heatmap(df, out_dir=os.path.join(os.path.dirname(__file__), '..', 'outputs'))


if __name__ == '__main__':
    main()
