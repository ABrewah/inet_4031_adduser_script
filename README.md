INET4031 Add Users Script and User List

Program Description

This program lets a user add multiple accounts to an Ubuntu system at once. Normally, you would use commands like adduser, passwd, and adduser username group one by one for each user. This script does all of that automatically by reading the information from a file. It saves time and reduces mistakes when setting up many accounts.

Program User Operation

The script reads an input file, creates each user listed in the file, sets their password, and adds them to any groups. If a line is marked to skip or missing info, it ignores it.

Input File Format

Each line in the file has this format:
username:password:lastname:firstname:groups
	•username = the account name
	•password = the password for the account
	•lastname and firstname = the name info stored in /etc/passwd
	•groups = the group(s) the user belongs to

Use “-” if the user doesn’t belong to any group.
Put “#” at the start of a line to skip that line.
If a line doesn’t have 5 fields, the script ignores it.

Example input file:
user04:pass04:Last04:First04:group01
user07:pass07:Last07:First07:-
#user08:pass08:Last08:First08:group01
user09:Last09:First09:group09

Command Execution

Before running the script, make it executable:
chmod a+x create-users.py

Run it in dry run mode:
./create-users.py < create-users.input

Run it for real:
sudo ./create-users.py < create-users.input

Dry Run
A dry run tests the script without making any changes. It prints out what commands would run but doesn’t add any users. This is useful to make sure everything works before using sudo to add accounts for real.
