"""Run the full pipeline: download -> preprocess -> eda"""
import os
from scripts import download_data, preprocess, eda


def main():
    base = os.path.dirname(__file__)
    data_dir = os.path.join(base, 'data')
    outputs_dir = os.path.join(base, 'outputs')
    print('Downloading data...')
    download_data.main(data_dir)
    print('Preprocessing...')
    preprocess.main(data_dir, outputs_dir)
    print('Running EDA...')
    eda.main(os.path.join(outputs_dir, 'processed_confirmed.csv'))
    print('Done. Check the outputs/ directory for processed files and plots.')


if __name__ == '__main__':
    main()
