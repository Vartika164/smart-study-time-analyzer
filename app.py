import pandas as pd
#LOAD STUDY DATA
df=pd.read_csv("study_data.csv")
print("study time dataset:")
print(df)
#DATASET INFORMATION
print("\nDataset info:")
print(df.info())
print("\nBaisc statistics:")
print(df.describe())
print("\nAverage study hours:",
df["study_hours"].mean())
print("Average sleep hours:",
df["sleep_hours"].mean())
print("Average screen time:",
df["screen_time"].mean())
      

