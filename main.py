import warnings
warnings.filterwarnings("ignore", message=".*Python version 3.9.*")
warnings.filterwarnings("ignore", message=".*non-supported Python version.*")
from get_and_process_data import getAndProcessData
from write_to_sheets import writeToSheets
from google_sheets_service import GoogleSheets
from google_drive_service import GoogleDrive
from datetime import datetime
import argparse
import calendar
import os
from pathlib import Path

def get_spread_sheet_id(driveService, month):
    now = datetime.now()
    year = now.year
    month = month

    folder_id = driveService.find_folder_by_name(year)
    file_id = driveService.find_file_by_name(month, folder_id)
    return file_id

def getFilePath():
    # Automatically locates your system Downloads directory
    downloads_path = Path.home() / "Downloads"

    # Find all CSV files that start with 'Chase' (case-insensitive search)
    chase_files: list[Path] = []

    for f in downloads_path.glob("*.CSV"):
        if f.name.lower().startswith("chase"):
            chase_files.append(f)
    

    if not chase_files:
        raise FileNotFoundError("No Chase CSV files found in Downloads.")

    # Get the file with the most recent modification time
    latest_file = max(chase_files, key=lambda f: f.stat().st_mtime)

    return latest_file

def extractMonth(filePath):
    date = filePath.name.split("_")[-1].split(".")[0]
    month = date[4:6]
    return month
def main():
    sheetsService = GoogleSheets()
    driveService = GoogleDrive()    
    
    filePath = getFilePath() 
    month = extractMonth(filePath)
    data = getAndProcessData(filePath)
    file_id = get_spread_sheet_id(driveService, calendar.month_name[int(month)])

    writeToSheets(sheetsService, data, file_id)
    print("Done")
main()