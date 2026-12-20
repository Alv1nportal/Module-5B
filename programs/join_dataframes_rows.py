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
