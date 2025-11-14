import pandas as pd
import asyncio
import aiofiles
from typing import List
from io import StringIO

async def read_single_csv_async(file_path: str) -> pd.DataFrame:
    
    async with aiofiles.open(file_path, mode='r') as f:
        contents = await f.read()
        df = pd.read_csv(StringIO(contents))
        return df

async def async_read_csv_files_impl(file_paths: List[str]) -> pd.DataFrame:
    
    # Create tasks for all file reads
    tasks = [read_single_csv_async(file_path) for file_path in file_paths]
    
    # Wait for all tasks to complete
    dataframes = await asyncio.gather(*tasks)
    
    # Combine all dataframes into one
    result = pd.concat(dataframes, ignore_index=True)
    return result

def async_read_csv_files(file_paths: List[str]) -> pd.DataFrame:
    
    return asyncio.run(async_read_csv_files_impl(file_paths))