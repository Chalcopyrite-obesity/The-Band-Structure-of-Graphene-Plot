import numpy as np
import matplotlib.pyplot as plt

# Constant
t = 2.7

# Define the three functions
def y1(x):
    return t * np.sqrt(5 + 4*np.cos(3*x/2))

def y2(x):
    return t * np.sqrt(
        3 + 2*np.cos(np.sqrt(3)*(x - 2*np.pi/3)) 
        - 4*np.cos((np.sqrt(3)/2)*(x - 2*np.pi/3))
    )

def y3(x):
    shift = (4*np.pi/(3*np.sqrt(3)) + 2*np.pi/3 + 2*np.pi/(3*np.sqrt(3)))
    return t * np.sqrt(
        3 + 2*np.cos(np.sqrt(3)*(x - shift)) 
        + 4*np.cos((np.sqrt(3)/2)*(x - shift))
    )

# Define the x-ranges
x1 = np.linspace(0, 2*np.pi/3, 300)
x2 = np.linspace(2*np.pi/3, 2*np.pi/3 + 2*np.pi/(3*np.sqrt(3)), 300)
x3 = np.linspace(2*np.pi/3 + 2*np.pi/(3*np.sqrt(3)),
                 2*np.pi/3 + 2*np.pi/(3*np.sqrt(3)) + 4*np.pi/(3*np.sqrt(3)), 300)

# Plot
plt.figure(figsize=(8,6))

# Positive branches
plt.plot(x1, y1(x1), 'b')
plt.plot(x2, y2(x2), 'b')
plt.plot(x3, y3(x3), 'b')

# Negative branches
plt.plot(x1, -y1(x1), 'r')
plt.plot(x2, -y2(x2), 'r')
plt.plot(x3, -y3(x3), 'r')

# Labels and title
plt.title("Band Structure of Pi Bond Overlap")
plt.xlabel("Reciprocal Distance (k)")
plt.ylabel("Energy (eV)")

# X-ticks at key points
xticks_positions = [x1[0], x1[-1], x2[-1], x3[-1]]
xticks_labels = [r'$\Gamma$', 'M', 'K', r'$\Gamma$']
plt.xticks(xticks_positions, xticks_labels)

plt.grid(True)
plt.show()