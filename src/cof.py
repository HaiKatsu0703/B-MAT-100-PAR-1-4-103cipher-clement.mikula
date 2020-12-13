#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## 103cipher
## File description:
## 103cipher
##

import math
import sys

def cof(a, i, j):
    neg = 1
    if (i + j) % 2 != 0:
        neg = -1
    l = []
    for n in range(len(a)):
        if n != i:
            for c in range(len(a)):
                if c != j:
                    l.append(a[n][c])
    det = determinant([[l[0], l[1]], [l[2], l[3]]])
    return det * neg