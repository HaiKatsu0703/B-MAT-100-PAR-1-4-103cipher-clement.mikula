#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## inverse
## File description:
## inverse
##

import math
import sys

def inverse(a):
    det = determinant(a)
    if determinant(a) != 0:
        res1 = 1/det * a[1][1]
        res2 = 1/det * (-a[0][1])
        res3 = 1/det * (-a[1][0])
        res4 = 1/det * a[0][0]
        resultat = [[res1, res2] , [res3, res4]]
    return resultat