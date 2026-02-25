

import os


with open("./data/app_log.txt", "r") as file:
    for line in file:
        if "WARNING" in line:
            with open('./data/warnings.txt', 'a') as warning_file:
                warning_file.write(line)
        if "ERROR" in line:
            with open('./data/errors.txt', 'a') as error_file:
                error_file.write(line)
