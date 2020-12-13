#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## matrix_mul
## File description:
## matrix_mul
##

import math
import sys

def matrix_mul(A, B):
    resultat = []
    row = []
    res = 0
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(A[0])):
                res += A[i][k] * B[k][j]
            row.append(res)
            res = 0
        resultat.append(row)
        row = []
    return resultat