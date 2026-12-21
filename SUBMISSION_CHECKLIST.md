# Final submission checklist

The lab asks for a GitHub repository link containing the items below. The files in this folder have been prepared; complete the account-based evidence before submitting.

## Required repository files

- [x] `index.html` and supporting `style.css` and `script.js`
- [x] `devices_raw.csv`
- [x] `devices_clean.csv`
- [x] `campus_helpdesk.db`
- [x] `queries.sql`
- [x] `backup_estimator.py`
- [x] `README.md`
- [x] `.gitignore`
- [x] `report.md` (fill in your name and add your real evidence screenshots)

## Complete these actions on your computer/accounts

- [ ] Run the web page with `python -m http.server 8000` and capture the real HTTP 200 and intentional HTTP 404 requests.
- [ ] Open the database in DB Browser for SQLite and run all three queries. Capture the table and results.
- [ ] Run the normal, invalid-input and low-space-warning cases for `backup_estimator.py`. Capture the terminal outputs.
- [ ] Follow `GIT_WORKFLOW.md`: make at least three meaningful commits, develop the low-space feature on a separate branch, push both branches, open a pull request, get a genuine classmate comment and merge it.
- [ ] Follow `TASK5_CLOUD_STEPS.md`: share `devices_clean.csv` with view-only access and remove access. If approved storage is unavailable, document the offline explanation instead.
- [ ] Add the screenshots to `screenshots/` using the names listed in `screenshots/README.md`.
- [ ] Replace `[Your name]` in `report.md`.
- [ ] Confirm the repository contains the merged final version of `backup_estimator.py`.
- [ ] Submit the actual GitHub repository URL to the instructor.

## Optional challenge

The report already includes a diagnosis plan for a classmate who cannot open the page: check the network connection, find the host's IP address with `ipconfig`, confirm the server is running, try `http://HOST-IP:8000`, check the firewall and inspect the HTTP status. Remember that `localhost` always refers to the computer where the browser is running.
