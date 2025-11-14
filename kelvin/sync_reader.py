import pandas as pd
from typing import List

def read_csv_files(file_paths: List[str]) -> pd.DataFrame:
    
    dataframes = []
    
    for file_path in file_paths:
        df = pd.read_csv(file_path)
        dataframes.append(df)
    
    result = pd.concat(dataframes, ignore_index=True)
    return result