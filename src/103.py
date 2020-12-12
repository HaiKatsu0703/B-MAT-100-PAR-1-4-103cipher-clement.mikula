#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## 103cipher
## File description:
## 103cipher
##

import math
import sys

def str_to_matrix(string):
    size = len(string)
    n = 1
    while (n * n < size):
        n += 1
    row = []
    matrix = []
    for i in range(size):
        row.append(ord(string[i]))
        if (i + 1) % n == 0:
            matrix.append(row)
            row = []
    i += 1
    while i < n * n:
        row.append(0)
        i += 1
    matrix.append(row)
    return matrix

def str_to_matrix_n(string, n):
    size = len(string)
    row = []
    matrix = []
    for i in range(size):
        row.append(ord(string[i]))
        if (i + 1) % n == 0:
            matrix.append(row)
            row = []
    while len(row) < n:
        row.append(0)
    matrix.append(row)
    return matrix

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

def transpose(A):
    R = []
    row = []
    for i in range(len(A[0])):
        for j in range(len(A)):
            row.append(A[j][i])
        R.append(row)
        row = []
    return R

def determinant(a):
    res1 = a[0][0] * a[1][1]
    res2 = a[0][1] * a[1][0]
    res = res1 - res2
    return res

def inverse(a):
    det = determinant(a)
    if determinant(a) != 0:
        res1 = 1/det * a[1][1]
        res2 = 1/det * (-a[0][1])
        res3 = 1/det * (-a[1][0])
        res4 = 1/det * a[0][0]
        resultat = [[res1, res2] , [res3, res4]]
    return resultat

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


def matrix_to_string(a):
    msg = ""
    for i in range(len(a)):
        for j in range(len(a[0])):
            if round(a[i][j]) > 0 and round(a[i][j]) < 256:
                msg += chr(round(a[i][j]))
    return msg
    

def cipher(msg, key, cryp):
    k = str_to_matrix(key)
    print("Key matrix:")
    for i in range(len(k)):
        for j in range(len(k[0])):
            print(k[i][j], end = '')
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
