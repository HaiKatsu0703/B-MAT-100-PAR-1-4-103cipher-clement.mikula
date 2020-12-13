#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## cryp
## File description:
## cryp
##

import math
import sys 

def crypt(msg, key, cryp):
    print("Encrypted message:")
    enc = str_to_matrix_n(msg, (len(k)))
    mul = matrix_mul(enc, k)
    for i in range(len(mul)):
        for j in range(len(mul[0])):
            if mul[i][j] != 0:
                print(mul[i][j], end = '')
                print(' ', end = '')