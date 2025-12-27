import os
import subprocess
from datetime import datetime, timedelta

# 1. CONFIGURATION
# ----------------
pattern = [
    "       ***** ***** ", # Sunday
    "     ** ** ** ** ", # Monday
    "    ** ** ** ** ", # Tuesday
    "    ** ** ** ** ", # Wednesday
    "     ** ** ** ** ", # Thursday
    "       ***** ***** ", # Friday
    "                                   "  # Saturday
]

# Start Date: November 2, 2025
start_date_str = "2025-11-02"

# 2. THE ENGINE
# -------------
def generate_commits():
    start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
    
    for row_idx, row_string in enumerate(pattern):
        for col_idx, char in enumerate(row_string):
            
            # Calculate the exact date
            days_offset = (col_idx * 7) + row_idx
            current_date = start_date + timedelta(days=days_offset)
            
            # Format date for Git (Noon)
            date_str = current_date.strftime("%Y-%m-%d 12:00:00")
            
            commit_count = 0
            if char == '*': commit_count = 1
            elif char == '#': commit_count = 5
            
            if commit_count > 0:
                print(f"Drawing on {date_str} ({commit_count} commits)")
                for i in range(commit_count):
                    make_commit(date_str)

def make_commit(date_string):
    # 1. Change a file so Git sees a change
    with open("canvas.txt", "a") as f:
        f.write(f"Pixel at {date_string}\n")
    
    # 2. Stage the file
    subprocess.run(["git", "add", "canvas.txt"], shell=True)
    
    # 3. Commit with specific date environment variables
    # We copy the current environment and add our date variables
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = date_string
    env["GIT_COMMITTER_DATE"] = date_string
    
    # Run git commit using the modified environment
    # stdout=subprocess.DEVNULL hides the output (works on Windows & Linux)
    subprocess.run(
        ["git", "commit", "-m", "painting"], 
        env=env, 
        shell=True, 
        stdout=subprocess.DEVNULL, 
        stderr=subprocess.DEVNULL
    )

if __name__ == "__main__":
    generate_commits()
    print("Painting complete! Run 'git push' to apply.")