# batch_ncks.py README

## Overview
`batch_ncks.py` batch-crops NetCDF files using `ncks` (NCO).

The script:
- Reads all supported NetCDF files from an input folder
- Crops each file by longitude and latitude range
- Writes cropped files to an output folder (same file names)

## Requirements
- Python 3.8+
- NCO installed (`ncks` must be available in your shell)

Quick check:

```powershell
ncks --version
```

## Default Configuration
Defined at the top of `batch_ncks.py`:

- `INPUT_FOLDER`: `D:/MERRA2_CNN_HAQAST_PM25/global` # Adjust to your input data directory
- `OUTPUT_FOLDER`: `D:/MERRA2_CNN_HAQAST_PM25/indonesia` # Adjust to your desired output directory
- `LON_RANGE`: `(95.0, 141.0)` # Adjust to your desired longitude range
- `LAT_RANGE`: `(-10.0, 5.0)` # Adjust to your desired latitude range

## Command Used Per File
For each input file, the script runs:

```text
ncks -O -d lon,<lon_min>,<lon_max> -d lat,<lat_min>,<lat_max> <input_file> <output_file>
```

- `-O`: overwrite output file if it already exists
- `-d`: slice by a dimension range

## Troubleshooting
### 1) "ncks command not found"
Cause:
- NCO is not installed, or `ncks` is not on `PATH`.

Fix:
- Activate the environment where NCO is installed, or
- Add NCO binaries to `PATH`.

### 2) Error while processing a file
The script prints the full command and `ncks` stderr.

Common causes:
- Corrupted input file
- No permission to read input or write output
- Dimension-name mismatch (`lon/lat` vs `longitude/latitude`)

Check dimensions with:

```powershell
ncks -m D:/MERRA2_CNN_HAQAST_PM25/global/your_file.nc4
```

If dimension names differ, update the two `-d` lines in `batch_ncks.py`.

## Notes
- The script currently does not recurse into subfolders.
- Output files keep the same filenames as inputs.
