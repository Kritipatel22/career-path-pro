import pandas as pd

# Absolute path to dataset (safe on Windows)
data_path = r"C:\Users\KRITI\OneDrive\Desktop\career-path-pro\data\college_student_placement_dataset.csv"

df = pd.read_csv(data_path)
print(df.head())
