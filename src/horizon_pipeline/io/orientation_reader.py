import pandas as pd

def load_orientation_file(path):
    df = pd.read_excel(path)

    # Normalize column names
    df.columns = df.columns.str.lower().str.strip()

    # Clean biomarker names (preserve capitalization)
    df["biomarkers"] = df["biomarkers"].astype(str).str.strip()

    # Normalize compartment names (title case)
    df["compartment"] = df["compartment"].astype(str).str.strip().str.title()

   

    return df
