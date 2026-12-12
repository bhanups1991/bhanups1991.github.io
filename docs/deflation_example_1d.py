import numpy as np
import matplotlib.pyplot as plt

# Smooth function f(x) = x^2 - 1 with roots at x = -1 and r = 1
f = lambda x: x**2 - 1.0
r = 1.0

# Create grid avoiding exact singularity at x = r
x_left = np.linspace(-1.8, r - 0.04, 400)
x_right = np.linspace(r + 0.04, 1.8, 200)

def deflated_norm(x, p):
    return np.abs(f(x)) / (np.abs(x - r) ** p)

# -------------------------------------------------------------------------
# Plot original and deflated residual norms
# -------------------------------------------------------------------------
plt.rcParams['font.family'] = 'serif'
plt.rcParams['mathtext.fontset'] = 'cm'
plt.style.use('dark_background')

fig, ax = plt.subplots(figsize=(9, 6.5))
fig.patch.set_facecolor('black')
ax.set_facecolor('black')

# Original residual |f(x)|
x_full = np.linspace(-1.8, 1.8, 500)
ax.plot(x_full, np.abs(f(x_full)), color='#ffffff', linewidth=2.0,
        label=r'Original residual \(\vert{}f(x)\vert{} = \vert{}x^2 - 1\vert{}\)')

# Deflated residual p = 1 (cancels linear decay -> approaches |f\'(1)| = 2)
ax.plot(x_left, deflated_norm(x_left, p=1), color='#00f3ff', linewidth=2.5,
        label=r'Deflated (\(p = 1\)): \(\lim_{x \to 1} \vert{}G(x)\vert{} = 2 > 0\)')
ax.plot(x_right, deflated_norm(x_right, p=1), color='#00f3ff', linewidth=2.5)
ax.plot([r], [2.0], 'o', color='#00f3ff', markersize=7)

# Deflated residual p = 2 (outweighs linear decay -> blows up to infinity)
ax.plot(x_left, deflated_norm(x_left, p=2), color='#ff4d6d', linewidth=2.2,
        linestyle='--', label=r'Deflated (\(p = 2\)): \(\lim_{x \to 1} \vert{}G(x)\vert{} = +\infty\)')
ax.plot(x_right, deflated_norm(x_right, p=2), color='#ff4d6d', linewidth=2.2,
        linestyle='--')

# Highlight known root r = 1 and remaining root x = -1
ax.axvline(r, color='#666666', linestyle=':', linewidth=1.2)
ax.plot([-1.0], [0.0], 'o', color='#50fa7b', markersize=8, zorder=5,
        label=r'Remaining root (\(x = -1\))')

# Axes limits and styling
ax.set_xlim(-1.8, 1.8)
ax.set_ylim(-0.3, 6.0)
ax.grid(True, color='#222222', linewidth=0.8, linestyle='-')
ax.axhline(0, color='#444444', linewidth=1.2)
ax.axvline(0, color='#444444', linewidth=1.2)

ax.set_xlabel(r'\(x\)', fontsize=17, color='white')
ax.set_ylabel(r'Residual Norm', fontsize=17, color='white')
ax.set_title(r'Brown–Gearhart Deflation at Known Root \(r = 1\)',
             fontsize=18.5, color='white', pad=15)

legend = ax.legend(fontsize=12.5, frameon=True, facecolor='#111111',
                   edgecolor='#444444', loc='upper left')
for text in legend.get_texts():
    text.set_color('white')

for spine in ax.spines.values():
    spine.set_edgecolor('#444444')

plt.tight_layout()
plt.show()