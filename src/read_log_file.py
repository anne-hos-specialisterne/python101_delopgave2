

import os

print(os.path)

with open("app_log.txt") as file:
    print("hello")
    for line in file:
        if "WARNING" in line:
            print(line)
            with open('../data/warnings.txt') as warning_file:
                warning_file.write(line)
