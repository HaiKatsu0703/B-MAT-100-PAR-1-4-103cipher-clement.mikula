#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## str_to_matrix_n
## File description:
## str_to_matrix_n
##

import math
import sys

def str_to_matrix_n(string, n):
    size = len(string)
    row = []
    matrix = []
    for i in range(size):
        row.append(ord(string[i]))
        if (i + 1) % n == 0:
            matrix.append(row)
            row = []
    while len(row) < n:
        row.append(0)
    matrix.append(row)
    return matrix