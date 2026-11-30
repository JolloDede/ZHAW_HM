import numpy as np
import matplotlib.pyplot as plt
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

xJacobi, nJacobi, _ = Name_S10_Aufg3a(A, b, x0, tol, "jacobi")
xGaussSeidel, nGaussSeidel, _ = Name_S10_Aufg3a(A, b, x0, tol, "gauss")
_, _, xGauss = Name_S06_Aufg2(A, b)

xExakt = x.flatten()
errJacobi = np.abs(xJacobi.flatten() - xExakt)
errGaussSeidel = np.abs(xGaussSeidel.flatten() - xExakt)
errGauss = np.abs(xGauss.flatten() - xExakt)

i = np.arange(1, dim + 1)
plt.figure(figsize=(10, 6))
plt.semilogy(i, errJacobi, label="Jacobi")
plt.semilogy(i, errGaussSeidel, label="Gauss-Seidel")

plt.semilogy(i, errGauss + np.finfo(float).eps, label="Gauss (direkt)")
plt.axhline(tol, color="k", linestyle="--", label="tol = 1e-4")
plt.xlabel("Index i")
plt.ylabel("Fehler")
plt.legend()
plt.grid(True, which="both", alpha=0.3)
plt.show()

"""
- Alle drei Verfahren liefern Fehler unter der Toleranz tol = 1e-4.
- Gauss (direktes Verfahren) ist am genauesten, es gibt nur die Rundungsfehler
- Jacobi hat in jedem Element praktisch denselben Fehler
- Gauss-Seidel ist schon nach 11 Iterationen genauer als Jacobi
"""
