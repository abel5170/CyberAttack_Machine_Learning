
import zipfile
import os

zip_path = "both streams.zip"  # change this to your actual zip file name
extract_folder = "extracted_csvs"

with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall(extract_folder)
    print("Extracted files:", zip_ref.namelist())  # 👈 ADD THIS


###




print("✅ ZIP file extracted.")

##now we run the next code here###

import pandas as pd
import numpy as np
import glob


def calculate_rms(file_path):
    df = pd.read_csv(file_path)
    signal = df.iloc[:, 0].values  # assuming signal is in the first column
    rms = np.sqrt(np.mean(np.square(signal)))
    return rms


# Store data and labels
rms_data = []
labels = []

# Loop over all CSVs in the extracted folder
for file in glob.glob(f"{extract_folder}/*.csv"):
    rms = calculate_rms(file)
    label = os.path.basename(file).split('.')[0].lower()  # 'Youtube', 'browser', etc.

    rms_data.append(rms)
    labels.append(label)

print("✅ RMS values calculated.")
print("RMS data:", rms_data)
print("Labels:", labels)
