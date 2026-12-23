# CampusFix · F24-BSAI-0031

## Windows par chalana

1. ZIP ko Extract All karein. VS Code → File → Open Folder se woh folder kholein jahan manage.py hai.
2. Python 3.12, PostgreSQL server aur pgAdmin installed hon. Server localhost port 5432 par running ho. Pehli baar internet chahiye. Git history ke liye Git for Windows install ho.
3. VS Code terminal mein `.\START.cmd` chalayein. Ye .venv banata hai, dependencies install karta hai aur PostgreSQL ke postgres user ka password mangta hai. Typing screen par nazar nahi aayegi. Custom port ke liye PowerShell mein pehle `$env:PGPORT="5433"` set karein agar aapka port 5433 hai.
4. Script campusfix database banati hai agar missing ho. Existing campusfix database par bhi migrations chalengi. Is liye dedicated lab database use karein. Pehli dafa admin username admin rakhein, email blank chhor sakti hain aur apna strong password do baar dein. Demo records Django admin forms se add honge. Existing categories, tickets ya demo usernames hon to seed skip hoga.
5. Chrome mein http://127.0.0.1:8000/ kholein. Admin ke liye http://127.0.0.1:8000/admin/ use karein. Terminal khula rakhein. Ctrl+C se stop aur START.cmd se restart. VS Code mein Python Select Interpreter se .venv/Scripts/python.exe choose karein.
6. Demo users student1 aur staff1 ka password Lab!Desk8426 hai. Dono normal accounts hain. Local practice only. Public server par ye passwords aur DEBUG settings use na karein. Restart par secret key badalne se dobara login karna hoga.

## Sir ko demo

- student1 se login. New Ticket mein PC likhein, baqi fields fill karke Save karein. Error dikhayein. Title ko Lab PC offline kar ke Save karein. Detail par reporter automatic hai. Edit kar ke URL copy karein.
- Logout karein. staff1 se login kar ke wohi ticket kholein. Edit hidden hai. Copied edit URL paste karne par 403 milega. Apne projector ticket ko edit kar sakti hain.
- Admin mein Tickets, Categories aur Users kholein. Manual addition ke liye Categories → Add, phir Tickets → Add mein reporter aur category select karein. User ke liye Users → Add user, staff status unchecked rakhein.
- pgAdmin → Servers → PostgreSQL → Databases → campusfix → Schemas → public → Tables. Refresh karein. tickets_ticket, tickets_category aur auth_user dikhayein. campusfix par Query Tool khol kar Demo/tables.sql ki queries ek ek select kar ke F5 dabayein. Password column display na karein. Demo/results.txt test database ka sample output hai.
- VS Code PowerShell mein `git log --oneline` dikhayein. Python commands ke liye isi terminal mein pehle `$env:PGPASSWORD = [System.Net.NetworkCredential]::new('',(Read-Host -AsSecureString)).Password` se postgres password dein. Phir `.\.venv\Scripts\python.exe manage.py shell` mein queries.txt paste karein. exit() ke baad `.\.venv\Scripts\python.exe manage.py test` chalayein. Test database banane ki permission chahiye. Terminal close kar dein.
- Submission ke liye original ZIP use karein. Run ke baad .venv ko dobara ZIP mein na daalein.

## Viva practice

| Sawal | Jawab |
|---|---|
| Request kahan jati hai? | helpdesk_project/urls.py app ko include karta hai. tickets/urls.py path ko view se milata hai. View ORM se data leta hai aur templates se HTML banti hai. |
| Model aur migration? | tickets/models.py mein Python classes schema batati hain. makemigrations changes ki file banata hai. migrate usay PostgreSQL par apply karta hai. psycopg database driver hai. |
| Foreign key? | Aik category ke bohat se tickets ho sakte hain. Ticket row category_id aur reporter_id rakhti hai. SQL JOIN in IDs ko names se milata hai. |
| PROTECT aur CASCADE? | Used category delete nahi ho sakti. User delete karne par uske tickets bhi delete hote hain. |
| ListView aur DetailView? | tickets/views.py mein ListView multiple rows newest first deta hai. DetailView pk se aik row leta hai. select_related category aur reporter ko saath fetch karta hai. |
| Save kaise hota hai? | POST par tickets/forms.py ka clean_title trimmed title check karta hai. CreateView form_valid mein reporter request.user se set hota hai. get_absolute_url named route se detail page par le jata hai. |
| Login aur permission mein farq? | LoginRequiredMixin anonymous visitor ko login bhejta hai. UserPassesTestMixin edit par owner ID check karta hai. Sirf link chhupana kafi nahi kyun ke URL manually bhi khul sakta hai. |
| CSRF kyun? | Token Django ko forged form submissions reject karne mein help karta hai. Logout bhi POST hai. |
| Templates kahan hain? | templates/base.html common navbar aur Bootstrap rakhta hai. Baqi pages extends se layout use karte hain. tickets/static/desk.css styling hai. |
| ORM queries? | filter(priority="High") matching objects deta hai. category__name related table par condition hai. count() number deta hai. |
