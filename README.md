# CampusFix | Campus IT Help Desk

**CS3633 · Web Programming Finalterm Lab · F24-BSAI-A-0031**

CampusFix gives students and staff one place to report IT problems, from a missing mouse to a campus Wi-Fi outage. Signed-in users can read every ticket. Only the person who reported a ticket can edit it through the help desk.

## Screenshots

### Ticket dashboard

![CampusFix dashboard with ticket counts, search, filters and a priority chart](Demo/Tickets.png)

Select **My tickets** to see your own reports. Search by title, category or reporter, or select a priority in the chart legend to filter the list. The chart always summarizes all tickets.

### Login

![CampusFix login page with username and password fields](Demo/Login.png)

Django redirects visitors to the login page and returns them to the requested ticket after sign-in.

## Run on Windows

1. Install Python 3.12 and PostgreSQL. Start the local PostgreSQL server. The default connection uses the `postgres` role on port `5432`.
2. Download and extract the project or clone this repository. In VS Code, open the folder containing `manage.py`.
3. In the PowerShell terminal, run `.\START.cmd`. The launcher creates `.venv` and installs the packages in [requirements.txt](requirements.txt). The first run needs internet access.
4. Enter the PostgreSQL password when prompted. The setup script creates the `campusfix` database if needed, applies migrations and prompts you to create a Django administrator on the first run. Use a dedicated lab database.
5. Open [CampusFix](http://127.0.0.1:8000/) or [Django admin](http://127.0.0.1:8000/admin/). Keep the terminal open while using the application. Press Ctrl+C to stop the server.

For a different PostgreSQL role or port, set `PGUSER` or `PGPORT` in the terminal before launching. The database role needs permission to create the database if it does not exist.

## Try the demo

On a fresh database, setup adds two categories, three sample tickets and two regular users. Both demo accounts use the local-only password `Lab!Desk8426`. Keep these accounts and development settings off public servers.

1. Sign in as `student1` and select **+ New Ticket**. Enter a title shorter than five characters to see the validation message.
2. Save a valid ticket. CampusFix assigns the signed-in user as the reporter and records the creation time.
3. Open **Edit** and copy the edit URL. Sign out, then sign in as `staff1`.
4. Open the same ticket. The Edit link is hidden. Visiting the copied edit URL returns **403 Forbidden**.

## Project guide

| Component | Responsibility |
| --- | --- |
| [Models](tickets/models.py) | Define categories and tickets. A category with tickets cannot be deleted. Deleting a reporter removes their tickets. |
| [Views](tickets/views.py) | Use Django generic views to list, display, create and update tickets. Enforce login and ownership checks. |
| [Forms](tickets/forms.py) | Validate titles and limit the fields a user can submit. |
| [Templates](templates/) and [static files](tickets/static/) | Render the Bootstrap interface and implement search, priority filters and the chart in JavaScript. |
| [Setup](setup_lab.py) | Connect to PostgreSQL through psycopg, run migrations and load sample records. |
| [Tests](tickets/tests.py) | Check access restrictions, validation, ordering and database relationships. |

## Inspect the database and run tests

In pgAdmin, select **campusfix → Schemas → public → Tables**. Open `tickets_ticket` or `tickets_category` and choose **View/Edit Data → All Rows**. Run [tables.sql](Demo/tables.sql) in the campusfix Query Tool to display tickets with category names and reporter usernames.

After setup, use a PowerShell terminal in the project folder. The following commands prompt for the database password, run the [ORM queries](queries.txt) and execute the Django tests. The test runner requires permission to create a temporary database.

```powershell
$env:PGPASSWORD = [System.Net.NetworkCredential]::new('', (Read-Host 'PostgreSQL password' -AsSecureString)).Password
Get-Content .\queries.txt | .\.venv\Scripts\python.exe manage.py shell
.\.venv\Scripts\python.exe manage.py test
Remove-Item Env:PGPASSWORD
```
