import numpy as np
import numpy.linalg as linalg
import math

def aPriori(tol, x, xLast, B):
    return math.ceil(np.log((tol * (1 - linalg.norm(B, np.inf)) / linalg.norm(x - xLast, np.inf))) / np.log(linalg.norm(B, np.inf)))

def aPosteriori(B, x, xLast):
    return linalg.norm(B, np.inf) / (1 - linalg.norm(B, np.inf)) * linalg.norm(x - xLast, np.inf)

# opt: "jacobi" | "gauss"
# tol = fehlertoleranz
def Name_S10_Aufg3a(A, b, x0, tol, opt):

    n = 0

    L = np.tril(A, -1)
    D = np.diag(np.diag(A))
    R = np.triu(A, 1)

    xLast = x0

    if opt == "jacobi":

        Dinv = linalg.inv(D)
        B = - Dinv @ (L + R)

        if linalg.norm(B, np.inf) >= 1:
            raise 'invalid'

        while True:
            n += 1
            
            x0 = B @ x0 + (Dinv @ b)

            if n == 1:
                n2 = aPriori(tol, x0, xLast, B)
            
            if aPosteriori(B, x0, xLast) < tol:
                break
            xLast = x0

    elif opt == 'gauss':
        DLinv = linalg.inv(D + L)
        B = - DLinv @ R

        if linalg.norm(B, np.inf) >= 1:
            raise 'invalid'
        
        while True:
            n += 1
            
            x0 = B @ x0 + DLinv @ b

            if n == 1:
                n2 = aPriori(tol, x0, xLast, B)

            if aPosteriori(B, x0, xLast) < tol:
                break
            xLast = x0

    # xn is iterationsvektor nach n iterationen
    # n2 = benötigte Schritte gemäss a-priori
    return [x0, n, n2]
