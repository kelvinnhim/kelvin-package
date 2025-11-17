import kelvin
import time

list_of_file_paths = ['sample.csv'] * 10000  # Make the number of rows large. (~= 500,000 rows)

st = time.time()
r = kelvin.read_csv_files(list_of_file_paths)
ft = time.time()

r2 = kelvin.async_read_csv_files(list_of_file_paths)
ft2 = time.time()

print(ft-st, ft2-ft)