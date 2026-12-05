# Group 4 - Campus Student Club Membership

## Assignment type
The lecturer provides the complete working application. Your group must **understand, test, explain, document and make one small code modification per student**. You do not have to develop it from scratch. **UML is NOT required.** Git and GitHub **ARE required**.

## Files
- `main.py`: Python code containing the two classes `ClubMember` and `StudentClub`.
- `members.txt`: text-file sample data. The application changes this file when data is added or updated.
- `STUDENT_ASSIGNMENT.docx` / `.pdf`: exact tasks, demo, small changes, GitHub, slides, report and tests.

## Run the system
1. Install Python 3.8 or newer (no additional packages are needed).
2. Open a terminal **in this folder** (same location as `main.py`).
3. Run: `python main.py` (on some systems: `python3 main.py`).
4. Use the numbered menu. Type the number and press Enter.
5. After adding/changing information, open `members.txt` to see the saved values.
6. Exit and restart to prove the updated data is preserved.

## Git and GitHub team workflow
1. Make one repository for your group and invite every member as a collaborator.
2. Clone the repository. Add the starting files and commit.
3. Work on `main.py` **one student at a time**. Before each edit: `git pull`.
4. After a working change: `git add .`, `git commit -m "Describe my change"`, `git push`.
5. Each student needs at least two meaningful commits: one for their small Python change and another for a genuinely useful README/code-explanation improvement.
6. Include the repository link and commit-history evidence in the group report.

## What to submit
- GitHub repository (including working code and sample data)
- Group PDF report (6-8 meaningful pages)
- Group PowerPoint presentation (8 slides, about 6-8 minutes)
- Live system demonstration; every member explains part of the code and their individual change

## Important
Do not add UML, a database, new classes, external libraries, or a GUI. Preserve the original features. The code includes beginner-friendly comments to help you study.

## Student A
- Chan Nyein Min
- I modified the view_members() method in main.py to display the total number of club members.
- This modified step helps user to understand how many members are currently registered in the student club.

## Student B
- Pyae Htoo Aung
- Updated at filter_department() method to display the total number of members in selected department.
- This helps users to understand how many members are registered in each department.

## Student C
- Sa I Judson
- I modified the change_contact() method in main.py to display the new contact number after updating a club member's contact information.
- This modification make sure that the system updated the new contact number.
