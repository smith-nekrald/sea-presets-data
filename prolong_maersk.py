#!/usr/bin/env python3

import os

def prolong_set(dirname):
    lines = list()
    with open(os.path.join(dirname, "config.txt"), "r") as fconf:
        for line in fconf:
            if "TIME_MAX" in line:
                splitted = line.strip().split()
                splitted[1] = str(365 + 90 + 1)
                line = " ".join(splitted) + "\n"
            lines.append(line)

    with open(os.path.join(dirname, "config.txt"), "w") as fconf:
        for line in lines:
            fconf.write(line)



for dirname in os.listdir("./"):
    if os.path.isdir(dirname):
        tokens = dirname.split("_")
        ports = int(tokens[3])
        vessels = int(tokens[5])
        if "maersk" in dirname:
            prolong_set(dirname)

