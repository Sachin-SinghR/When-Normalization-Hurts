import pandas as pd

# 1. Load both CSV files
df_labels = pd.read_csv('data2.csv')
df_eval = pd.read_csv('translation_evaluation_results (1).csv')

# 2. Extract the 4th column (index 3, 'Hindi') as a clean boolean Series
is_true = (
    df_labels.iloc[:, 3].astype(str).str.strip().str.lower().isin(['true', '1'])
)

# 3. Build a lookup dictionary mapping 'raw' text -> True/False
# drop_duplicates prevents duplicate keys if 'raw' appears multiple times in data2.csv
label_map = (
    df_labels.assign(_keep=is_true)
    .drop_duplicates(subset=['raw'])
    .set_index('raw')['_keep']
)

# 4. Map labels onto 'raw text' in the evaluation file and filter for True
mask = df_eval['raw text'].map(label_map).fillna(False)
filtered_df = df_eval[mask]

# 5. Save the filtered rows to a new CSV
filtered_df.to_csv('Hindi_translated.csv', index=False)

print(f'Saved {len(filtered_df)} out of {len(df_eval)} rows.')