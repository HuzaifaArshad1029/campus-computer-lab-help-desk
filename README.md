# Campus Computer Lab Help Desk

A small CS-117 open-ended lab project. It brings together a one-page help desk website, cleaned computer-lab device records, an SQLite database with useful queries, and a Python backup-size and transfer-time estimator.

All device and assignee information in this project is fictional.

## Project files

| File | Purpose |
|---|---|
| `index.html` | Help desk page and reporting instructions |
| `style.css` | Local stylesheet used by the web page |
| `script.js` | Triggers the intentional missing-file request used for the HTTP 404 demonstration |
| `devices_raw.csv` | Starter device data, including the original inconsistencies |
| `devices_clean.csv` | Cleaned version of the device records |
| `campus_helpdesk.db` | SQLite database containing the cleaned records |
| `create_database.py` | Rebuilds the SQLite database from `devices_clean.csv` |
| `queries.sql` | Three SQL queries for lab staff |
| `backup_estimator.py` | Validates input, totals file sizes, checks storage and estimates transfer time |
| `report.md` | Lab report draft; add your own screenshots and GitHub/cloud evidence |
| `GIT_WORKFLOW.md` | Suggested Git and GitHub steps for the required commits, branch and pull request |
| `TASK5_CLOUD_STEPS.md` | Steps to share the fictional CSV as view-only and remove access |
| `SUBMISSION_CHECKLIST.md` | Final file and evidence checklist |

## Software needed

- Python 3
- A modern browser such as Chrome or Edge
- Git
- DB Browser for SQLite (recommended for viewing the database and running the queries)
- A GitHub account
- The university-approved cloud storage service, such as the institution's Microsoft OneDrive, for the view-only sharing task

No Python packages need to be installed. The database builder uses Python's built-in `csv`, `sqlite3` and `pathlib` modules. The website uses local HTML, CSS and JavaScript files and does not need an internet connection.

## Run the help desk page

1. Open Command Prompt or PowerShell.
2. Change to the project folder. For example, if it is on your Desktop:

   ```powershell
   cd "$HOME\Desktop\campus_helpdesk_project"
   ```

3. Start the local web server:

   ```powershell
   python -m http.server 8000
   ```

4. Open `http://localhost:8000` in your browser.
5. Open Developer Tools with `F12`, select **Network**, and refresh the page. The request for `index.html` or `style.css` should show status **200**.
6. Click **Run 404 demo** on the page. In the Network panel, find `missing-resource-demo.txt`; it should show status **404**. The missing file is intentional. The server is still responding to requests.
7. Take the two required Network screenshots and save them in the `screenshots` folder. See `report.md` for the filenames to use.
8. Stop the server with `Ctrl+C` in the terminal when finished.

Keep the terminal window open while testing the page. The server must be running for `localhost:8000` to work.

## Rebuild and inspect the SQLite database

The supplied `campus_helpdesk.db` is already populated. To rebuild it from the cleaned CSV, run this from the project folder:

```powershell
python create_database.py
```

Open `campus_helpdesk.db` in DB Browser for SQLite. Select **Browse Data** and choose the `devices` table to view the six records. To run the staff questions, open `queries.sql`, copy one query at a time into the **Execute SQL** tab, and press **Execute All**.

## Run the backup estimator

From the project folder, run:

```powershell
python backup_estimator.py
```

Enter a positive whole number for the number of files, a positive size in MB for every file, a positive storage amount in GB, and a positive transfer speed in Mbps. The program rejects zero, negative and non-numeric entries. It uses `1 GB = 1024 MB` and estimates seconds with `(total MB * 8) / speed in Mbps`. Its extra feature warns when 20% or less of the available storage will remain.

## Git and GitHub

Follow `GIT_WORKFLOW.md` to create at least three meaningful commits, create a separate feature branch for the low-space warning, push the branches, and open a pull request. A classmate must leave a genuine comment on the pull request before you merge it. The repository link you submit is the URL of your own GitHub repository; it cannot be filled in until you create that repository under your account.

For the cloud sharing and access-removal demonstration, follow `TASK5_CLOUD_STEPS.md`. For a complete final check, use `SUBMISSION_CHECKLIST.md`.

## Screenshots and report

The screenshots must come from your own browser, DB Browser, terminal and accounts. Save the evidence in `screenshots/` and update the screenshot references in `report.md`. Do not write that a pull request was reviewed, a cloud file was shared, or access was revoked until you have completed those steps yourself.
