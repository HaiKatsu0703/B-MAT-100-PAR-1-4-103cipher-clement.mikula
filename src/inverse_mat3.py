#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## inverse_mat3
## File description:
## inverse_mat3
##

import math
import sys

def inverse_mat3(a):
    det = determinant_mat3(a)
    if determinant_mat3(a) != 0:
        res = []
        for i in range(len(a)):
            row = []
            for j in range(len(a)):
                row.append(1/det * cof(a, j, i))
            res.append(row) 
    return res