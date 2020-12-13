#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## transpose
## File description:
## transpose
##

import math
import sys

def transpose(A):
    R = []
    row = []
    for i in range(len(A[0])):
        for j in range(len(A)):
            row.append(A[j][i])
        R.append(row)
        row = []
    return R