import os
import subprocess

# --- Configuration ---
INPUT_FOLDER = 'D:/MERRA2_CNN_HAQAST_PM25/global'  # Input data directory
OUTPUT_FOLDER = 'D:/MERRA2_CNN_HAQAST_PM25/indonesia' # Output directory for cropped files
EXTENSIONS = ('.nc', '.nc4', '.ncf', '.netcdf')    # Supported file extensions

# Crop range (longitude/latitude)
LON_RANGE = (95.0, 141.0) # Indonesia approximate longitude range
LAT_RANGE = (-10.0, 5.0) # Indonesia approximate latitude range
# ---------------

def batch_crop():
    # Validate input directory before calling os.listdir
    if not os.path.isdir(INPUT_FOLDER):
        print(f"Error: Input folder does not exist or is not readable: {INPUT_FOLDER}")
        return

    # Create output directory if needed
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)
        print(f"Created directory: {OUTPUT_FOLDER}")

    # Get file list
    files = [f for f in os.listdir(INPUT_FOLDER) if f.lower().endswith(EXTENSIONS)]
    
    if not files:
        print(f"No matching files found. Supported extensions: {', '.join(EXTENSIONS)}")
        return

    print(f"Starting processing: {len(files)} file(s) found...")

    for filename in files:
        input_path = os.path.join(INPUT_FOLDER, filename)
        output_path = os.path.join(OUTPUT_FOLDER, filename)

        # Build NCO command
        # -O: overwrite existing output file
        # -d: dimension slicing
        cmd = [
            'ncks', '-O',
            '-d', f'lon,{LON_RANGE[0]},{LON_RANGE[1]}',
            '-d', f'lat,{LAT_RANGE[0]},{LAT_RANGE[1]}',
            input_path,
            output_path
        ]

        try:
            print(f"Processing: {filename} ...", end='\r')
            subprocess.run(cmd, check=True, capture_output=True, text=True)
        except subprocess.CalledProcessError as e:
            stderr_msg = (e.stderr or "").strip()
            print(f"\nError while processing {filename}.")
            print(f"Command: {' '.join(cmd)}")
            if stderr_msg:
                print(f"ncks message: {stderr_msg}")
            print("Hint: Latitude/longitude dimensions may not be named 'lon'/'lat' (e.g., 'longitude'/'latitude').")
            print("Try 'ncks -m your_file.nc4' to inspect dimension names, then update the -d arguments.")
        except FileNotFoundError:
            print("\nError: 'ncks' command not found. Please run this script in an environment where NCO is installed.")
            return

    print(f"\nAll files have been processed. Output saved to: {OUTPUT_FOLDER}")

if __name__ == "__main__":
    batch_crop()