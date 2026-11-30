import numpy as np
import timeit
from IT25ta_WIN_16_S10_Aufg3 import Name_S10_Aufg3a
from IT25ta_WIN_16_S06_Aufg2 import Name_S06_Aufg2

dim = 3000
A = np.diag(np.diag(np.ones((dim, dim)) * 4000)) + np.ones((dim, dim))

dum1 = np.arange(1, int(dim / 2 + 1), dtype=np.float64).reshape((int(dim / 2), 1))
dum2 = np.arange(int(dim / 2), 0, -1, dtype=np.float64).reshape((int(dim / 2), 1))

x = np.append(dum1, dum2, axis=0)
b = A @ x
x0 = np.zeros((dim, 1))
tol = 1e-4


print(timeit.timeit(lambda: Name_S10_Aufg3a(A, b, x0, tol, "jacobi"), number=1)) #2s
print(timeit.timeit(lambda: Name_S10_Aufg3a(A, b, x0, tol, "gauss"), number=1)) #0.8s
print(timeit.timeit(lambda: Name_S06_Aufg2(A, b), number=1)) #9.5s
print(timeit.timeit(lambda: np.linalg.solve(A, b), number=1)) #0.01s
