#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## 103cipher
## File description:
## 103cipher
##

from src.str_to_matrix import str_to_matrix
from src.str_to_matrix_n import str_to_matrix_n
from src.matrix_mul import matrix_mul
from src.determinant import determinant
from src.inverse import inverse
from src.transpose import transpose
from src.dec_to_mat import dec_to_mat
from src.matrix_to_string import matrix_to_string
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

def determinant_mat3(a):
    return a[0][0] * cof(a, 0, 0) + a[0][1] * cof(a,  0, 1) + a[0][2] * cof(a, 0, 2)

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

def cipher(msg, key, cryp):
    k = str_to_matrix(key)
    print("Key matrix:")
    for i in range(len(k)):
        for j in range(len(k[0])):
            print(k[i][j], end = '')
            if j != len(k[0]) - 1:
                print('\t', end = '')
        print()
    print()
    print()

    if cryp == "0":
        print("Encrypted message:")
        enc = str_to_matrix_n(msg, (len(k)))
        mul = matrix_mul(enc, k)
        for i in range(len(mul)):
            for j in range(len(mul[0])):
                if mul[i][j] != 0:
                    print(mul[i][j], end = '')
                    if j != len(mul[0]) - 1:
                        print(' ', end = '')
        print() 
    if cryp == "1":
        print("Decrypted message:")
        dec = dec_to_mat(msg, len(k))
        inv_key = inverse_mat3(k)
        mul = matrix_mul(dec, inv_key)
        mat_ascii = matrix_to_string(mul)
        print(mat_ascii)
    return 0

def main(argv):
    if len(argv) != 4:
        print("Wrong number of arguments")
        return 84
    else:
        cipher(argv[1], argv[2], argv[3])
    return 0

if (__name__ == "__main__"):
    main(sys.argv)
    sys.exit(84)
