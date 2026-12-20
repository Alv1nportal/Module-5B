# Pandas Program: Join Two DataFrames Along Rows

## AIM

To write a Python program using Pandas to **join two DataFrames along rows** (row-wise concatenation) and assign all data to a new DataFrame.

---

## ALGORITHM

1. **Import Libraries**: Import the `pandas` library.
2. **Create First DataFrame**: Use a dictionary to create `student_data1`.
3. **Create Second DataFrame**: Use another dictionary to create `student_data2`.
4. **Concatenate DataFrames**: Use `pd.concat()` with `axis=0` to concatenate both DataFrames row-wise.
5. **Display Result**: Print the new combined DataFrame.

---

## Program
```python
import pandas as pd

student_data1 = pd.DataFrame({
    'student_id': ['S1', 'S2', 'S3'],
    'name': ['Danniella Fenton', 'Ryder Storey', 'Bryce Jensen'],
    'marks': [200, 210, 190]
})

student_data2 = pd.DataFrame({
    'student_id': ['S4', 'S5', 'S6'],
    'name': ['Scarlette Fisher', 'Carla Williamson', 'Dante Morse'],
    'marks': [201, 200, 198]
})

combined_df = pd.concat([student_data1, student_data2], axis=0, ignore_index=True)
print(combined_df)
```

## Output
![Join Two DataFrames Along Rows Output](outputs/join_dataframes_rows.png)

## Result
Thus, the Pandas program to join two DataFrames along rows using `pd.concat()` was executed successfully and the output was verified.
