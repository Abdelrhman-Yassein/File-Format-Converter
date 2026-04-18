"""
FILE-FORMAT-CONVERTER: CSV to JSON Conversion Utility

This module provides functionality to convert retail database CSV files to JSON format
with schema-based column mapping. It processes multiple datasets in batch mode.

Main Functions:
    - get_column_name(): Extract schema columns sorted by position
    - read_csv(): Load CSV with schema-defined column names
    - to_json(): Convert DataFrame to JSON and save to disk
    - file_converter(): Convert all CSV files for a single dataset
    - process_all_files(): Orchestrate batch conversion of all datasets

Workflow:
    1. Load schemas from 'data/retail_db/schemas.json'
    2. For each dataset, find all 'part-*' CSV files
    3. Read CSV with column names from schema
    4. Convert DataFrame to JSONL format
    5. Save to 'data/retail_db_json/{dataset_name}/'

Source: data/retail_db/{dataset_name}/part-*
Output: data/retail_db_json/{dataset_name}/*.json
"""

from pathlib import Path
import pandas as pd
import glob
import json
import sys
import os


def get_column_name(schemas, ds_name, sorting_key='column_position'):
    column_details = schemas[ds_name]
    sorted_column_details = sorted(
        column_details, key=lambda col: col[sorting_key])
    return list(map(lambda col: col['column_name'], sorted_column_details))


def read_csv(file, schemas):
    for ds_name in schemas.keys():
        if ds_name in file:
            column_names = get_column_name(schemas, ds_name)
            df = pd.read_csv(file, names=column_names)
            return df, ds_name


def to_json(df, ds_name, file, tgt_base_dir):
    os.makedirs('{}/{}'.format(tgt_base_dir, ds_name), exist_ok=True)
    df.to_json('{}/{}/{}.json'.format(tgt_base_dir, ds_name,
               Path(file).stem), orient='records', lines=True)


def file_converter(src_base_dir, tgt_base_dir, ds_name):
    src_file_names = glob.glob("{}/{}/part-*".format(src_base_dir, ds_name))
    if len(src_file_names) == 0:
        raise NameError('no files found for the {} dataset'.format(ds_name))
        
    
    for file in src_file_names:
        schemas = json.load(
            open('{}/schemas.json'.format(src_base_dir), 'r'))
        df, _ = read_csv(file, schemas)
        to_json(df, ds_name, file, tgt_base_dir)
    print('the {} dataset is converted to json format'.format(ds_name))


def process_all_files(ds_names=None):
    tgt_base_dir = os.environ.get('TGT_BASE_DIR', 'data/retail_db_json')
    src_base_dir = os.environ.get('SRC_BASE_DIR', 'data/retail_db')
    schemas = json.load(open('{}/schemas.json'.format(src_base_dir), 'r'))

    if not ds_names:
        ds_names = list(schemas.keys())

    for ds_name in ds_names:
        try:
            print('processing the {} dataset'.format(ds_name))  
            file_converter(src_base_dir, tgt_base_dir, ds_name)
        except NameError as e:
            print("Error processing {}: {}".format(ds_name, e) )
            pass


if __name__ == "__main__":
    ds_names = json.loads(sys.argv[1]) if len(sys.argv) > 1 else None
    process_all_files(ds_names)
