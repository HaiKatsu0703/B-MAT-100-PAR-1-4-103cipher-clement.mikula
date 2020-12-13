#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## matrix_to_string
## File description:
## matrix_to_string
##

import math
import sys

def matrix_to_string(a):
    msg = ""
    for i in range(len(a)):
        for j in range(len(a[0])):
            if round(a[i][j]) > 0 and round(a[i][j]) < 256:
                msg += chr(round(a[i][j]))
    return msg