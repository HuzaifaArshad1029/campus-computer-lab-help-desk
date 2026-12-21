# CS-117 Open-Ended Lab Report: Campus Computer Lab Help Desk

**Student:** [Your name]  
**Class:** 2K26-CS16  
**Project:** Campus Computer Lab Help Desk

## 1. Design and reason for the choices

I kept the solution small and split it into parts that are easy to test. The website gives students a simple reporting guide and tells them what information to provide. I used separate HTML, CSS and JavaScript files so the page structure, appearance and network-test button are not mixed together. The device records are stored in a CSV file and imported into SQLite, which makes it easier to search and count devices. The Python program handles the backup calculation separately.

## 2. Browser evidence: HTTP 200 and HTTP 404

The page is served locally with `python -m http.server 8000`. The browser successfully loads `index.html` and its stylesheet. I then used the **Run 404 demo** button to request `missing-resource-demo.txt`, which is intentionally not included in the folder.

- **HTTP 200:** the successful `index.html` or `style.css` request is shown below.

  ![Network panel showing a successful HTTP 200 request](screenshots/network-200.png)

- **HTTP 404:** the intentional request for `missing-resource-demo.txt` is shown below.

  ![Network panel showing the intentional HTTP 404 request](screenshots/network-404.png)

The 404 response does not mean the server is down. It means the server received the request but could not find that particular file. The successful page and stylesheet requests show that the server is still responding.

## 3. Data cleaning decisions and SQL results

I standardised the device types and statuses by trimming extra spaces and using consistent title case. The second `D203` row repeated the same device ID and assignee but had a blank status. The complete `D203` row already recorded the device as a printer needing repair, so I kept that complete record and removed the incomplete duplicate. The cleaned file therefore contains six unique devices.

The three queries in `queries.sql` answer these staff questions:

1. **Which devices need repair?** `D203` Printer (Lab A) and `D206` Desktop (Bilal).
2. **How many devices are recorded under each status?** Active: 3; Repair: 2; Spare: 1.
3. **Which devices are active?** `D201` Laptop (Ali), `D204` Laptop (Hina) and `D202` Desktop (Sara).

The imported table and individual query outputs are saved as evidence in `screenshots/database-table.png`, `screenshots/sql-repair-query.png`, `screenshots/sql-status-counts.png` and `screenshots/sql-active-devices.png`.

## 4. Backup estimator test cases

The program asks for a file count, each file size, available storage and transfer speed. It rejects zero, negative and non-numeric values. It uses 1 GB = 1024 MB and estimates transfer time with `(total MB × 8) ÷ speed in Mbps`. The additional feature warns when 20% or less of the storage will remain.

| Test | Input | Predicted result | Actual result |
|---|---|---|---|
| Normal | 3 files: 100, 200 and 50 MB; storage: 1 GB; speed: 50 Mbps | Total 350 MB; it fits in 1024 MB; estimated time 56 seconds | The program returned 350.00 MB, 56.00 seconds and confirmed that the backup fits. |
| Invalid value | 2 files; enter 0 MB for file 1, then 150 MB; file 2 is 50 MB; storage: 1 GB; speed: 20 Mbps | The zero value is rejected and the program asks again. The accepted total is 200 MB and the estimate is 80 seconds. | The zero value was rejected; after entering 150 MB, the program accepted the inputs and returned 200.00 MB and 80.00 seconds. |
| Extra feature | 1 file of 900 MB; storage: 1 GB; speed: 50 Mbps | The backup fits, but only 124 MB remains, so the low-space warning should appear. Estimated time: 144 seconds. | The program returned 900.00 MB, 144.00 seconds, 124.00 MB remaining and displayed the low-space warning. |

The terminal evidence is saved as `screenshots/backup-normal-test.png`, `screenshots/backup-invalid-test.png` and `screenshots/backup-low-space-warning.png`.

## 5. Cloud and virtual machine plan

The working CSV files and SQLite database stay on the computer while they are being edited. A backup copy of the fictional cleaned CSV and database can be stored in the university-approved OneDrive account. OneDrive is **SaaS**. The source code can be kept in the GitHub repository, which is also a **SaaS** platform. I would use Oracle VirtualBox on the local computer to run an Ubuntu virtual machine for Linux practice. VirtualBox is local virtualisation software, not a hosted cloud service, so it is not classified as IaaS, PaaS or SaaS in this setup. A hosted virtual machine would normally be IaaS, but it is not required for this small lab.

For the view-only sharing task, I will share the fictional `devices_clean.csv` file through the approved cloud account, set the permission to **Can view**, and then remove the recipient's access. I will capture evidence before and after removing access.

| Risk | How to reduce it |
|---|---|
| Someone gets access to the shared file | Use view-only permissions, share only with the intended classmate, and remove access after the demonstration. |
| A local file is lost or overwritten | Keep a separate cloud backup and use version history; check the backup after uploading. |
| Malware or an unsafe setting affects the Linux test environment | Keep Ubuntu updated, use a standard user account and take a VirtualBox snapshot before testing unfamiliar tools. |

Evidence to add after completing the sharing task: `screenshots/cloud-view-only.png` (before removal) and `screenshots/cloud-access-revoked.png` (after removal).

## 6. Problem faced and possible improvement

The main data issue was the repeated `D203` ID. Keeping both rows would have counted one physical device twice, while keeping the row with the blank status would have left an incomplete record. I compared the two entries, kept the complete repair record and documented the decision. One improvement would be to connect the website to a small ticket database so that reports could be submitted and tracked instead of only explaining how to contact the lab team.

## Optional challenge: page does not open on a classmate's computer

I would check the connection first and make sure both computers are on a network that allows them to communicate. Next, I would find the host computer's local IP address using `ipconfig`. I would confirm that the Python server is still running on port 8000, then ask the classmate to open `http://HOST-IP:8000` rather than `localhost`. Finally, I would check the firewall and the HTTP status in the browser. `localhost` points back to the computer currently being used, so on the classmate's computer it would not point to my computer.

## Evidence still to add before submission

- [ ] Actual browser screenshots showing HTTP 200 and 404.
- [ ] DB Browser and SQL query result screenshots.
- [ ] Terminal screenshots of the normal, invalid-input and low-space-warning tests.
- [ ] GitHub commit history (`screenshots/github-commits.png`), the pull request with a classmate's comment (`screenshots/github-pull-request-comment.png`) and the merged status (`screenshots/github-pull-request-merged.png`).
- [ ] Cloud view-only sharing (`screenshots/cloud-view-only.png`) and access-revoked (`screenshots/cloud-access-revoked.png`) screenshots.
- [ ] Replace the student name and submit the actual GitHub repository URL.
