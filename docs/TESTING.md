# Week 3 Testing Log

| # | Check | What I Did | Pass/Fail | Notes |
|---|---|---|---|---|
| 1 | All URLs work | Opened dashboard, students, departments, courses, enrollments | | |
| 2 | CRUD | Created, viewed, edited and deleted a test record in each app | | |
| 3 | ForeignKey rules | Deleted a department with students; deleted a test student with an enrollment | | |
| 4 | Form validation | Blank fields, duplicate email/roll/code, future birth date, duplicate enrollment | | |
| 5 | Image uploads | Added a student photo, then edited without choosing a new one | | |
| 6 | WhiteNoise | Ran collectstatic and checked styling with DEBUG=False | | |
| 7 | Invalid pages | Opened ?page=abc, ?page=0, ?page=999 | | |
| 8 | Filters and sort | Combined search, department, status and sort, then changed page | | |
| 9 | Delete confirmation | Opened a delete URL and confirmed nothing was deleted until submit | | |
| 10 | Console and logs | Checked the F12 console and runserver output | | |