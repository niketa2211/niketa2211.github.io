import pandas as pd
import numpy as np
from pathlib import PureWindowsPath as PW
#ARGUMENTS OF read_csv method
path = PW(r"C:\Users\NIKETA HAZARIKA\OneDrive\Desktop\VS CODE\Machine Learning\Data Loading and exploration\CSV file.txt")
##read_path = path.replace("\\", "/")
DF=pd.read_csv(path)
#print (DF["Name"])
#print (DF.info())
print (DF.isnull().sum())
