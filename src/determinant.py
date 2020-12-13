#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## determinant
## File description:
## determinant
##

import math
import sys

def determinant(a):
    res1 = a[0][0] * a[1][1]
    res2 = a[0][1] * a[1][0]
    res = res1 - res2
    return res