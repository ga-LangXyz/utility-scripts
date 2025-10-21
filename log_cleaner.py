#!/usr/bin/env python3

import os
import time
import argparse
from datetime import datetime, timedelta

def clean_old_logs(directory, days_old, dry_run=False):
    """
    Cleans log files older than a specified number of days in a given directory.

    Args:
        directory (str): The path to the directory containing log files.
        days_old (int): Files older than this many days will be deleted.
        dry_run (bool): If True, only print what would be deleted, don't actually delete.
    """
    if not os.path.isdir(directory):
        print(f"Error: Directory '{directory}' not found.")
        return

    print(f"Scanning directory: {directory} for log files older than {days_old} days...")
    current_time = datetime.now()
    cutoff_time = current_time - timedelta(days=days_old)
    deleted_count = 0
    skipped_count = 0

    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)

        if os.path.isfile(filepath):
            # Check if it's a log file (can extend this list)
            if filename.lower().endswith(('.log', '.txt', '.out')):
                try:
                    file_mod_timestamp = os.path.getmtime(filepath)
                    file_mod_datetime = datetime.fromtimestamp(file_mod_timestamp)

                    if file_mod_datetime < cutoff_time:
                        if dry_run:
                            print(f"[DRY RUN] Would delete: {filepath} (last modified: {file_mod_datetime.strftime('%Y-%m-%d %H:%M:%S')})")
                        else:
                            os.remove(filepath)
                            print(f"Deleted: {filepath} (last modified: {file_mod_datetime.strftime('%Y-%m-%d %H:%M:%S')})")
                        deleted_count += 1
                    else:
                        # print(f"Skipping: {filepath} (too new, modified: {file_mod_datetime.strftime('%Y-%m-%d %H:%M:%S')})")
                        skipped_count += 1
                except OSError as e:
                    print(f"Error processing file {filepath}: {e}")
                except Exception as e:
                    print(f"An unexpected error occurred with file {filepath}: {e}")
            # else:
            #     print(f"Skipping non-log file: {filepath}")

    if dry_run:
        print(f"\n[DRY RUN COMPLETE] Would have deleted {deleted_count} files.")
    else:
        print(f"\nClean-up complete. Deleted {deleted_count} files.")
    print(f"Skipped {skipped_count} files (either too new or not a recognized log file type).")

def main():
    parser = argparse.ArgumentParser(
        description="Clean log files older than a specified number of days in a given directory."
    )
    parser.add_argument(
        "directory",
        type=str,
        help="The path to the directory containing log files."
    )
    parser.add_argument(
        "--days",
        type=int,
        default=30,
        help="Files older than this many days will be deleted (default: 30)."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Perform a dry run; only print what would be deleted without actual deletion."
    )

    args = parser.parse_args()

    clean_old_logs(args.directory, args.days, args.dry_run)

if __name__ == "__main__":
    main()
