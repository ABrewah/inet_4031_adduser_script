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

def main():
    for line in sys.stdin:
        # check if line starts with #
        # if it does, we skip it
        match = re.match("^#", line)

        # remove spaces and split line by :
        fields = line.strip().split(':')

        # skip line if it's a comment or doesn't have 5 fields
        if match or len(fields) != 5:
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
        # command to make the user without a password
        cmd = "/usr/sbin/adduser --disabled-password --gecos '%s' %s" % (gecos, username)
        #print(cmd)
        #os.system(cmd)

        # show that we're setting a password
        print("==> Setting the password for %s..." % (username))
        # this command sets the password for the user
        cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password, password, username)
        #print(cmd)
        #os.system(cmd)

        # loop through each group in the list
        for group in groups:
            # if group is not '-', add user to group
            if group != '-':
                print("==> Assigning %s to the %s group..." % (username, group))
                cmd = "/usr/sbin/adduser %s %s" % (username, group)
                #print(cmd)
                #os.system(cmd)

if __name__ == '__main__':
    main()
