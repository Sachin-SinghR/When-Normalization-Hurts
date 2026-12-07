import pandas as pd

# 1. File paths (update these as needed)
input_csv = "02 final data for Comet score.csv"
output_csv = "03 Cleaned data for Comet score.csv"

# 2. Columns to check and clean
columns_to_clean = ["raw_translated", "normalized_translated"]


def remove_outer_quotes(text):
  if pd.isna(text):
    return text
  text = str(text).strip()
  
  # Check if the string starts and ends with matching double or single quotes
  if(text[0]=="\"" and text[-1]=="\""):
    new_text=text[1:-1].strip()
    print(new_text)
    return new_text 
    
  return text


# 3. Load, clean, and save
df = pd.read_csv(input_csv)

for col in columns_to_clean:
  if col in df.columns:
    df[col] = df[col].apply(remove_outer_quotes)
  else:
    print(f"Warning: Column '{col}' not found in the CSV.")

df.to_csv(output_csv, index=False)
print(f"Done! Cleaned CSV saved as '{output_csv}'")