"""
GIT
---

Git is a software also known as version control system.

It track changes made in files(modules) over time.

(Each change is consider as a version)

It allows us to go backto previous version easily.
========================================================================================================

git --version       >>> to check the current version of the git installed
git config --list   >>> to get the configuration list in git
git status          >>> to check  the status of directory(folder) using git
git init            >>> initialize the git into the current working directory into staging area
git add .           >>> all the untracked files from the directory into staging area

staging area >> refers to the point were the files are ready to push git(for each changes)

git add app.py          >>> add only the app.py into the staging area 
git commit -m "message" >>> commit the current change (version) into the git repository

commit >> a snapshot of ur priject at a particular point

git log                >>> the entire history and list of all commits from the directory
git diff               >>>
git restore app.py     >>> to get the last modify work
git branch             >>> to list all the branch from the git
git branch development >>> create a new branch named development
git switch development >>> to switch the branch development
git remote add origin https >>>
"""