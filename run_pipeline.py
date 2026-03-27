import argparse
from pathlib import Path
from horizon_pipeline.cleaning.sample_cleaner import clean_all_samples

def main():
    parser = argparse.ArgumentParser(
        description="Horizon Pipeline - Process and clean biomarker data from Horizon analysis system",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_pipeline.py -i "path/to/input" -o "path/to/orientation.xlsx" -out "path/to/output"
  python run_pipeline.py --input-folder ./data --orientation-file ./config/orientation.xlsx --output-folder ./results
        """
    )
    
    parser.add_argument(
        "-i", "--input-folder",
        required=True,
        type=str,
        help="Path to folder containing input CSV files to process"
    )
    
    parser.add_argument(
        "-o", "--orientation-file",
        required=True,
        type=str,
        help="Path to orientation Excel file defining biomarkers and cellular compartments"
    )
    
    parser.add_argument(
        "-out", "--output-folder",
        required=True,
        type=str,
        help="Path to output folder for cleaned CSV files and results"
    )
    
    args = parser.parse_args()
    
    # Validate paths
    input_path = Path(args.input_folder)
    orientation_path = Path(args.orientation_file)
    
    if not input_path.exists():
        print(f"Error: Input folder does not exist: {input_path}")
        return 1
    
    if not orientation_path.exists():
        print(f"Error: Orientation file does not exist: {orientation_path}")
        return 1
    
    print(f"Processing biomarker data...")
    print(f"  Input folder: {input_path}")
    print(f"  Orientation file: {orientation_path}")
    print(f"  Output folder: {args.output_folder}")
    
    try:
        result = clean_all_samples(
            input_folder=str(input_path),
            orientation_file=str(orientation_path),
            output_folder=args.output_folder
        )
        print(f"\n✓ Pipeline completed successfully!")
        print(f"  Results saved to: {args.output_folder}")
        return 0
    except Exception as e:
        print(f"\nError: {e}")
        return 1

if __name__ == "__main__":
    exit(main())