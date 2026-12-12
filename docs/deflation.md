# Deflation Operators and Continuous Fréchet Differentiability

### Deflation in Nonlinear Root-Finding

When solving a nonlinear system of equations $F(z) = 0$, standard iterative solvers (such as Newton's method) typically converge to a single solution depending on the initial guess. However, nonlinear problems—especially in solid mechanics, bifurcation analysis, and partial differential equations—often admit multiple distinct solutions.

Once a root $r$ has been found ($F(r) = 0$), **deflation** modifies the original residual operator $F(z)$ into a new deflated operator $G(z)$ so that the solver is pushed away from $r$ toward other solutions:

$$G(z) = M(z; r) F(z)$$

Here, $M(z; r)$ is called a **deflation operator**. A classic choice is the Brown–Gearhart deflation operator:

$$M(z; r) = \frac{I_V}{\|z - r\|_Z^p}, \quad p \ge 1$$

where $I_V$ is the identity operator on the target space $V$, and $p$ controls how strongly the operator penalizes proximity to the known root $r$.

> *"This is known to be a deflation operator in the case where $F$ is continuously Fréchet differentiable."*

To understand why this statement holds, we need to examine two things: what it means for $F$ to be continuously Fréchet differentiable, and how that smoothness prevents $G(z)$ from collapsing to zero near $r$.

---

### The Fréchet Derivative in Banach Spaces

In single-variable calculus, a function $f: \mathbb{R} \to \mathbb{R}$ is differentiable at a point $r$ if it can be locally approximated by a linear function using its slope $f'(r)$:

$$f(z) = f(r) + f'(r)(z - r) + o(|z - r|)$$

where $o(|z - r|)$ denotes a remainder term that vanishes faster than $|z - r|$ as $z \to r$.

In infinite-dimensional settings (such as function spaces in finite element analysis), $F: Z \to V$ maps between **Banach spaces** (complete normed vector spaces). The **Fréchet derivative** $DF(r)$ generalizes the ordinary derivative from a scalar slope or Jacobian matrix to a **bounded linear operator**:

$$DF(r) \in L(Z, V)$$

where $L(Z, V)$ denotes the space of all bounded (continuous) linear operators mapping $Z$ into $V$. Equipped with the operator norm

$$\|T\|_{L(Z,V)} = \sup_{\|v\|_Z \le 1} \|T(v)\|_V$$

the space $L(Z, V)$ is itself a Banach space.

* **Fréchet Differentiable:** $F$ is Fréchet differentiable at $r$ if there exists a bounded linear operator $DF(r) \in L(Z, V)$ such that

  $$\lim_{\|h\|_Z \to 0} \frac{\|F(r + h) - F(r) - DF(r)(h)\|_V}{\|h\|_Z} = 0$$

* **Continuously Fréchet Differentiable ($C^1$):** Not only does $DF(z)$ exist at every point, but the mapping $z \mapsto DF(z)$ is continuous with respect to the operator norm. This ensures there are no sudden jumps in the local linearization of $F$.

---

### Why $C^1$ Smoothness Guarantees the Deflation Property

For $M(z; r)$ to qualify as a valid **deflation operator**, it must satisfy the **deflation property**: for any sequence $z_k \to r$ (with $z_k \neq r$), the norm of the deflated residual must **not** converge to zero:

$$\liminf_{z \to r} \|M(z; r) F(z)\|_V > 0$$

Let us walk through how continuous Fréchet differentiability guarantees this inequality for $M(z; r) = \frac{I_V}{\|z - r\|_Z^p}$ with $p \ge 1$.

**Step 1: Local Linear Expansion**

Since $F$ is Fréchet differentiable at $r$ and $F(r) = 0$, setting $h = z - r$ gives the first-order expansion:

$$F(z) = \underbrace{F(r)}_{0} + DF(r)(z - r) + o(\|z - r\|_Z)$$

which simplifies to:

$$F(z) = DF(r)(z - r) + o(\|z - r\|_Z)$$

**Step 2: Lower Bound at a Regular Root**

At a regular (isolated, simple) root $r$, the linearized operator $DF(r)$ is invertible with a bounded inverse. Consequently, there exists a positive constant $c > 0$ such that:

$$\|DF(r)(z - r)\|_V \ge c \|z - r\|_Z$$

Applying the reverse triangle inequality to our expansion of $F(z)$ yields:

$$\|F(z)\|_V \ge c \|z - r\|_Z - o(\|z - r\|_Z)$$

This shows that near $r$, $\|F(z)\|_V$ shrinks at a linear rate proportional to $\|z - r\|_Z^1$.

**Step 3: Canceling or Outweighing the Decay**

Now we apply the deflation operator $M(z; r)$ and evaluate the norm of the deflated residual $G(z) = M(z; r)F(z)$:

$$\|M(z; r)F(z)\|_V = \frac{\|F(z)\|_V}{\|z - r\|_Z^p} \ge \frac{c \|z - r\|_Z - o(\|z - r\|_Z)}{\|z - r\|_Z^p}$$

Taking the limit as $z \to r$ reveals why the exponent condition $p \ge 1$ is required:

* **Case $p = 1$ (Exact Cancellation):** The factor $\|z - r\|_Z^{-1}$ cancels the linear decay of $\|F(z)\|_V$, leaving a strictly positive lower bound:

  $$\liminf_{z \to r} \|M(z; r)F(z)\|_V \ge c > 0$$

* **Case $p > 1$ (Outweighing the Decay):** The factor $\|z - r\|_Z^{-p}$ grows faster than $\|F(z)\|_V$ shrinks, causing the deflated residual to blow up:

  $$\lim_{z \to r} \|M(z; r)F(z)\|_V = +\infty$$

In both cases, $M(z; r)F(z)$ cannot vanish as $z \to r$, preventing the nonlinear solver from reconverging to the already-known root $r$.

---

### Recap

* **Deflation** modifies a nonlinear system $F(z) = 0$ into $M(z; r)F(z) = 0$ so iterative solvers avoid previously found roots $r$.
* **Continuous Fréchet differentiability** ensures $F(z)$ behaves locally like a bounded linear operator $DF(r)(z - r)$, causing $\|F(z)\|_V$ to decay at the rate $\|z - r\|_Z^1$ near a regular root.
* Choosing $p \ge 1$ in $M(z; r) = \frac{I_V}{\|z - r\|_Z^p}$ either **cancels** ($p = 1$) or **outweighs** ($p > 1$) that linear decay, guaranteeing that the deflated residual remains bounded away from zero as $z \to r$.
* When $F$ lacks $C^1$ smoothness (for example, in non-smooth or contact mechanics problems with Signorini conditions), this standard linear bound does not automatically hold, requiring further analysis to verify deflation.


### Numerical Illustration in 1D

To see this behavior concretely, consider the smooth scalar function \(f(x) = x^2 - 1\), which has two simple roots at \(r = 1\) and \(x = -1\). Suppose a solver has already found \(r = 1\) (where \(f'(1) = 2\)). Applying the deflation operator \(M(x; 1) = \vert{}x - 1\vert{}^{-p}\) gives the deflated residual norm \(\vert{}G(x)\vert{} = \frac{\vert{}x^2 - 1\vert{}}{\vert{}x - 1\vert{}^p}\):

* For **\(p = 1\)**, \(\vert{}G(x)\vert{} = \vert{}x + 1\vert{}\), which approaches \(\vert{}f'(1)\vert{} = 2 > 0\) as \(x \to 1\).
* For **\(p = 2\)**, \(\vert{}G(x)\vert{} = \frac{\vert{}x + 1\vert{}}{\vert{}x - 1\vert{}}\), which diverges to \(+\infty\) as \(x \to 1\).
* In both cases, the second root at \(x = -1\) remains intact (\(\vert{}G(-1)\vert{} = 0\)).

```python title="deflation_operator.py" linenums="1"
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
```