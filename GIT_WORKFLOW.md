# Git and GitHub checklist

These commands are written for Windows PowerShell. Run them from the project folder. They create three meaningful commits on `main`, then add the estimator's low-space warning on a separate feature branch. The `.git-setup` folder is a local helper and is excluded by `.gitignore`.

## 1. Set your Git identity once

Use the name and email associated with your own GitHub account:

```powershell
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

## 2. Create the first three commits

Start the repository and commit the web page:

```powershell
git init -b main
git add index.html style.css script.js
git commit -m "Build the campus computer lab help desk page"
```

Commit the cleaned records, database and SQL queries:

```powershell
git add devices_raw.csv devices_clean.csv campus_helpdesk.db create_database.py queries.sql
git commit -m "Clean device records and add SQLite queries"
```

Before the third commit, temporarily place the baseline estimator in the main branch. This version includes validation, the storage check and the time calculation, but not the extra low-space warning:

```powershell
Copy-Item .git-setup\backup_estimator_base.py backup_estimator.py -Force
git add backup_estimator.py README.md .gitignore report.md GIT_WORKFLOW.md TASK5_CLOUD_STEPS.md SUBMISSION_CHECKLIST.md screenshots\README.md
git commit -m "Add backup estimator and project documentation"
```

## 3. Develop the extra feature on a separate branch

Create the feature branch and replace the baseline script with the completed version. This version adds the warning when 20% or less of storage remains:

```powershell
git switch -c feature/low-space-warning
Copy-Item .git-setup\backup_estimator_final.py backup_estimator.py -Force
git add backup_estimator.py
git commit -m "Add low-space warning to backup estimator"
```

At this point, keep the feature branch checked out. The final version of `backup_estimator.py` is in your working folder.

## 4. Create a GitHub repository and push both branches

1. Open [https://github.com/new](https://github.com/new).
2. Name the repository `campus-computer-lab-help-desk`.
3. Choose **Public** or the visibility required by your instructor. Do not add a README, licence or `.gitignore` on GitHub because those files are already in this project.
4. Create the repository and copy its HTTPS URL. It will look like `https://github.com/YOUR-USERNAME/campus-computer-lab-help-desk.git`.
5. Back in PowerShell, replace the example URL with your real URL:

   ```powershell
   git remote add origin https://github.com/YOUR-USERNAME/campus-computer-lab-help-desk.git
   git push -u origin main
   git push -u origin feature/low-space-warning
   ```

If Git asks you to sign in, complete the browser sign-in prompt. Do not put your password or access token into this project or report.

## 5. Open the pull request and get a classmate's comment

1. Open your GitHub repository. GitHub should offer to compare the recently pushed `feature/low-space-warning` branch with `main`. Select **Compare & pull request**.
2. Set the title to `Add low-space warning to backup estimator` and explain that the feature warns users when the remaining storage is 20% or less.
3. Create the pull request with `main` as the base and `feature/low-space-warning` as the compare branch.
4. Ask a classmate to open the PR and leave a genuine comment. For example, they can review whether the warning condition and message are clear. Do not write a comment on their behalf.
5. After the comment appears, take a screenshot showing the PR and the classmate's comment.
6. Use **Merge pull request**, confirm the merge, and take a screenshot showing the merged status.
7. Synchronise your local `main` branch:

   ```powershell
   git switch main
   git pull origin main
   ```

## 6. Check your commit history and repository link

Run:

```powershell
git log --oneline --decorate --all
git status
```

Your GitHub submission link will be:

```text
https://github.com/YOUR-USERNAME/campus-computer-lab-help-desk
```

Replace `YOUR-USERNAME` with your actual GitHub username. Submit the actual repository URL, not the example above.
