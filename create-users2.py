#!/usr/bin/python3

# INET4031
# Ahman Brewah
# Date Created: 10/27/2025
# Last Modified: 10/27/2025

# os runs Linux commands
# re checks for comment lines
# sys reads the input file line by line
import os
import re
import sys

# ask user if they want to run a dry run or not
dry_run = input("Dry run? (Y/N): ").strip().lower()
# if user types Y, it will only print the commands and skipped lines
# if user types N, it will actually run the commands

def main():
    for line in sys.stdin:
        # check if line starts with #
        # if it does, we skip it
        match = re.match("^#", line)

        # remove spaces and split line by :
        fields = line.strip().split(':')

        # skip line if it's a comment or doesn't have 5 fields
        # in dry run, show skipped or bad lines
        # in normal run, it just skips silently
        if match or len(fields) != 5:
            if dry_run == "y":
                print("[DRY RUN] Bad or skipped line detected")
            continue

        # username and password for the account
        # gecos holds the name info stored in /etc/passwd
        username = fields[0]
        password = fields[1]
        gecos = "%s %s,,," % (fields[3], fields[2])

        # split group names if there are more than one
        groups = fields[4].split(',')

        # show which account is being created
        print("==> Creating account for %s..." % (username))
        cmd = "/usr/sbin/adduser --disabled-password --gecos '%s' %s" % (gecos, username)

        if dry_run == "y":
            print(f"[DRY RUN] {cmd}")
        else:
            os.system(cmd)

        # show that we're setting a password
        print("==> Setting the password for %s..." % (username))
        cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password, password, username)

        if dry_run == "y":
            print(f"[DRY RUN] {cmd}")
        else:
            os.system(cmd)

        # loop through each group in the list
        for group in groups:
            # if group is not '-', add user to group
            if group != '-':
                print("==> Assigning %s to the %s group..." % (username, group))
                cmd = "/usr/sbin/adduser %s %s" % (username, group)

                if dry_run == "y":
                    print(f"[DRY RUN] {cmd}")
                else:
                    os.system(cmd)

if __name__ == '__main__':
    main()
