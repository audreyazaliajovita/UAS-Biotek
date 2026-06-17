import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

# Parameters
V1_max = 5.0
Km1 = 2.0
Ki = 3.0
X = 10
k2 = 1.0
k3 = 0.8
k4 = 0.3

def v1(P):
    return (V1_max * X) / ((Km1 + X) * (1 + P / Ki))

def odes(y, t):
    A, B, P = y
    rate1 = v1(P)
    v2 = k2 * A
    v3 = k3 * B
    v4 = k4 * A
    dAdt = rate1 - v2 - v4
    dBdt = v2 - v3
    dPdt = v3
    return [dAdt, dBdt, dPdt]

# Initial conditions
y0 = [0, 0, 0]
t = np.linspace(0, 48, 1000)

sol = odeint(odes, y0, t)
A, B, P = sol[:, 0], sol[:, 1], sol[:, 2]

plt.figure(figsize=(8, 5))
plt.plot(t, A, label='[A]')
plt.plot(t, B, label='[B]')
plt.plot(t, P, label='[P]')
plt.xlabel('Time (h)')
plt.ylabel('Concentration')
plt.title('Kinetic Simulation with Allosteric Inhibition of v1 by P')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('simulation_figure.png', dpi=150)
print("Saved figure.")
print("Final values: A=%.3f, B=%.3f, P=%.3f" % (A[-1], B[-1], P[-1]))