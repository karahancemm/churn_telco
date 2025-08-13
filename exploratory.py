import kagglehub
import shutil
import pandas as pd
import numpy as np

folder_project = '/Users/cemkarahan/Desktop/Python_Projects/churn_telco/'
"""# Download latest version
path = kagglehub.dataset_download('blastchar/telco-customer-churn')

shutil.copytree(path, folder_project, dirs_exist_ok = True)"""

df_telco = pd.read_csv(folder_project + 'WA_Fn-UseC_-Telco-Customer-Churn.csv')






