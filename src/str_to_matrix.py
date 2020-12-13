#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## str_to_matrix
## File description:
## str_to_matrix
##

import math
import sys

def str_to_matrix(string):
    size = len(string)
    n = 1
    while (n * n < size):
        n += 1
    row = []
    matrix = []
    for i in range(size):
        row.append(ord(string[i]))
        if (i + 1) % n == 0:
            matrix.append(row)
            row = []
    i += 1
    while i < n * n:
        row.append(0)
        i += 1
    matrix.append(row)
    return matrix