#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## determinant_mat3
## File description:
## determinant_mat3
##

import math
import sys

def determinant_mat3(a):
    return a[0][0] * cof(a, 0, 0) + a[0][1] * cof(a,  0, 1) + a[0][2] * cof(a, 0, 2)