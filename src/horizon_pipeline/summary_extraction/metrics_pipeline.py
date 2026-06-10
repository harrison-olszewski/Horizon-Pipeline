import os
import pandas as pd
from pathlib import Path

from horizon_pipeline.io.orientation_reader import load_orientation_file
from horizon_pipeline.summary_extraction.phenotype_counter import (count_phenotypes_in_folder, count_phenotypes_by_roi)
from horizon_pipeline.summary_extraction.density_calculator import (calculate_densities, calculate_roi_densities)
from horizon_pipeline.summary_extraction.percentage_calculator import (calculate_percentages, calculate_roi_percentages)

def flatten_roi_dict(nested_dict):
    """
    Convert:
        {sample: {ROI: {metric: value}}}
    Into a flat table:
        sample | ROI | metric1 | metric2 | ...
    """
    rows = []
    for sample, roi_dict in nested_dict.items():
        for roi, metrics in roi_dict.items():
            row = {"sample": sample, "ROI": roi}
            row.update(metrics)
            rows.append(row)
    return pd.DataFrame(rows)


def run_metrics_pipeline(orientation_path, cleaned_csv_folder, output_folder):
    print("\n=== Running Metrics Pipeline ===")

    # Create summary folder
    summary_folder = Path(output_folder) / "summary"
    summary_folder.mkdir(exist_ok=True)

    output_excel_path = summary_folder / "metrics_output.xlsx"

    
    # Load orientation file
    orientation = load_orientation_file(orientation_path)
    phenotypes = orientation.phenotypes
    biomarkers = orientation["biomarkers"].tolist()
    percentage_rules = orientation.percentage_rules

    # Count phenotypes
    counts = count_phenotypes_in_folder(cleaned_csv_folder, phenotypes, biomarkers)
    roi_counts = count_phenotypes_by_roi(cleaned_csv_folder, phenotypes, biomarkers)

    # Extract sample areas
    area_dict = {}
    for file in os.listdir(cleaned_csv_folder):
        if file.lower().endswith(".csv"):
            sample = os.path.splitext(file)[0]
            print("Reading:", os.path.join(cleaned_csv_folder, file))
            df = pd.read_csv(os.path.join(cleaned_csv_folder, file))
            area_dict[sample] = df["sample_area"].iloc[0]

    # Compute densities
    densities = calculate_densities(counts, area_dict)
    roi_densities = calculate_roi_densities(roi_counts, area_dict)

    # Compute percentages
    percentages = calculate_percentages(counts, percentage_rules)
    roi_percentages = calculate_roi_percentages(roi_counts, percentage_rules)
    
    # Flatten ROI dictionaries for Excel output
    roi_counts_df = flatten_roi_dict(roi_counts)
    roi_densities_df = flatten_roi_dict(roi_densities)
    roi_percentages_df = flatten_roi_dict(roi_percentages)

    # Write Excel output
    with pd.ExcelWriter(output_excel_path) as writer:
        pd.DataFrame.from_dict(counts, orient="index").to_excel(writer, sheet_name="Counts")
        pd.DataFrame.from_dict(densities, orient="index").to_excel(writer, sheet_name="Densities")
        pd.DataFrame.from_dict(percentages, orient="index").to_excel(writer, sheet_name="Percentages")
        roi_counts_df.to_excel(writer, sheet_name="ROI_Counts", index=False)
        roi_densities_df.to_excel(writer, sheet_name="ROI_Densities", index=False)
        roi_percentages_df.to_excel(writer, sheet_name="ROI_Percentages", index=False)

    print(f"\nMetrics complete. Output saved to:\n{output_excel_path}")


if __name__ == "__main__":
    print("\n=== Metrics Pipeline CLI ===")
    orientation_path = input("Enter orientation file path: ").strip()
    cleaned_folder = input("Enter folder containing cleaned CSVs: ").strip()
    output_folder = input("Enter output folder path: ").strip()

    run_metrics_pipeline(
        orientation_path,
        cleaned_folder,
        output_folder
    )
