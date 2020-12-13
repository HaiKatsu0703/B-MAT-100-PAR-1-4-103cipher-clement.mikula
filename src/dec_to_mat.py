#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## dec_to_mat
## File description:
## dec_to_mat
##

import math
import sys

def dec_to_mat(dec, n):
    l = dec.split()
    res = []
    row = []
    i = 0
    for e in l:
        row.append(int(e))
        if (i + 1) % n == 0:
            res.append(row)
            row = []
        i += 1
    while len(row) < n:
        row.append(0)
    res.append(row)
    return res 