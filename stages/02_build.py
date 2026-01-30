import pandas as pd
import os
import sys

def build_brick():
    input_file = "download/PFAS_Suspect_List.xlsx"
    output_file = "brick/data.parquet"
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        sys.exit(1)
        
    print(f"Reading {input_file}...")
    # Load the excel file
    # Note: Sometimes there are multiple sheets or header rows. 
    # I'll assume the first sheet and first row as header for now.
    df = pd.read_excel(input_file)
    
    print("Columns found:", df.columns.tolist())
    
    # Basic cleaning
    # Remove empty rows or columns if any
    df = df.dropna(how='all')
    df = df.dropna(axis=1, how='all')
    
    # Ensure column names are string
    df.columns = [str(c).strip() for c in df.columns]
    
    # Save to parquet
    print(f"Saving to {output_file}...")
    os.makedirs("brick", exist_ok=True)
    df.to_parquet(output_file, index=False)
    print(f"Saved {len(df)} records.")

if __name__ == "__main__":
    build_brick()
