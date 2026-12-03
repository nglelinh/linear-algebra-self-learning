---
layout: post
title: "Eigenspaces and Multiplicities"
chapter: '09'
order: 3
owner: Nguyen Le Linh
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "The eigenspace Null(A − λI); algebraic and geometric multiplicity, and why the geometric never exceeds the algebraic."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you should be able to:

- find a basis of the eigenspace $E_\lambda = \operatorname{Null}(A - \lambda I)$;
- distinguish the algebraic and geometric multiplicity of an eigenvalue;
- use $1 \le$ geometric multiplicity $\le$ algebraic multiplicity to predict how many independent eigenvectors exist.

</div>

## A motivating example

The two matrices

$$
A = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}, \qquad B = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}
$$

have the same characteristic polynomial $(\lambda - 2)^2$ and the same double eigenvalue $\lambda = 2$. But $A = 2I$ doubles *every* vector: every direction is an eigendirection. $B$ is a shear combined with scaling and keeps only the $x$-axis: $B - 2I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ has a one-dimensional null space. Same "repetition count" in the characteristic polynomial, different numbers of eigendirections. This lesson names the two quantities.

## Eigenspaces

<div class="textbook-definition" markdown="1">
**Definition 1 (Eigenspace).** For an eigenvalue $\lambda$ of $A$, the *eigenspace* is

$$
E_\lambda = \operatorname{Null}(A - \lambda I) = \{v : Av = \lambda v\}.
$$

It consists of all eigenvectors for $\lambda$ together with $0$, and it is a subspace.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Algebraic and geometric multiplicity).** For an eigenvalue $\lambda$ of $A$:

- the *algebraic multiplicity* is the number of times $\lambda$ is a root of the characteristic polynomial (the exponent of $(\lambda - \lambda_0)$ in the factorization of $p_A$);
- the *geometric multiplicity* is $\dim E_\lambda$, the maximum number of independent eigenvectors for $\lambda$.
</div>

In the motivating example, $\lambda = 2$ has algebraic multiplicity $2$ for both matrices; its geometric multiplicity is $2$ for $A$ and $1$ for $B$.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** For every eigenvalue $\lambda$: $1 \le \text{geometric multiplicity} \le \text{algebraic multiplicity}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The geometric multiplicity is $\ge 1$ because $\lambda$ has at least one eigenvector. Let $g = \dim E_\lambda$, choose a basis $v_1, \dots, v_g$ of $E_\lambda$, extend it to a basis of $\mathbb{R}^n$, and put these vectors as the columns of $P$. Then $P^{-1}AP = \begin{bmatrix} \lambda I_g & * \\ 0 & C \end{bmatrix}$, since $A$ sends the first $g$ columns to $\lambda v_i$. Similar matrices share the characteristic polynomial, which here is $(\lambda_0 - \lambda)^g \det(C - \lambda I)$ (with $\lambda_0$ the eigenvalue in question), so $(\lambda - \lambda_0)^g$ divides $p_A$: the algebraic multiplicity is at least $g$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** For $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ (Example 2, Lesson 09-02), $p_A(\lambda) = -(\lambda - 4)(\lambda - 1)^2$.

- $\lambda = 1$, algebraic multiplicity $2$. $A - I$ is the all-ones matrix, of rank 1, so $\dim E_1 = 3 - 1 = 2$. Basis: $(1, -1, 0)$, $(1, 0, -1)$. Geometric multiplicity $2$.
- $\lambda = 4$, algebraic multiplicity $1$, so the geometric multiplicity is also $1$: $E_4 = \operatorname{span}\{(1, 1, 1)\}$.

The geometric multiplicities add up to $3$: $A$ has three independent eigenvectors, enough for a basis of $\mathbb{R}^3$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** For $C = \begin{bmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 5 \end{bmatrix}$ (upper triangular): eigenvalues $3$ (algebraic multiplicity $2$) and $5$ (algebraic multiplicity $1$). $C - 3I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ has rank 2, so $\dim E_3 = 1$, $E_3 = \operatorname{span}\{e_1\}$. The geometric multiplicities add up to only $2 < 3$: $C$ does not have three independent eigenvectors.
</div>

These two examples point to a criterion used in Lesson 09-04: a matrix has a basis of eigenvectors exactly when, for every eigenvalue, the geometric multiplicity equals the algebraic multiplicity (and the characteristic polynomial factors completely).

## Application: degenerate states in quantum mechanics

In quantum mechanics, the energy levels of a system are the eigenvalues of a symmetric operator (matrix) called the Hamiltonian, and the states are its eigenvectors. An energy level with geometric multiplicity greater than 1 is called *degenerate*: several independent states share one energy, usually because of a symmetry of the system (like $A$ in Example 1, which is symmetric under permuting the three coordinates). In a magnetic field the symmetry breaks and the degenerate level splits into several nearby levels (the Zeeman effect), visible in a spectrometer.

## Interactive (Minh hoạ)

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=shear" title="Interactive: eigenspaces and multiplicity" description="Compare 2I (every vector is an eigenvector) with a shear (double λ but only one eigen-direction) (Vietnamese UI)." height="660px" %}

## Exercises

**Exercise 1.** Find the eigenvalues, algebraic and geometric multiplicities, and bases of the eigenspaces of $\begin{bmatrix} 5 & 0 & 0 \\ 0 & 5 & 0 \\ 1 & 0 & 5 \end{bmatrix}$.

<details>
<summary>Answer</summary>

Lower triangular, so the only eigenvalue is $5$, with algebraic multiplicity $3$. $A - 5I$ has a single nonzero entry at position $(3, 1)$, so it has rank 1 and $\dim E_5 = 2$, with basis $e_2$, $e_3$.

</details>

**Exercise 2.** For which $a$ does $\begin{bmatrix} 1 & a \\ 0 & 1 \end{bmatrix}$ have geometric multiplicity $2$ for $\lambda = 1$?

<details>
<summary>Answer</summary>

We need $A - I = \begin{bmatrix} 0 & a \\ 0 & 0 \end{bmatrix}$ to have rank $0$, i.e. $a = 0$.

</details>

**Exercise 3.** Let $P$ be the projection onto a plane $W$ in $\mathbb{R}^3$. Find its eigenspaces and multiplicities.

<details>
<summary>Answer</summary>

$E_1 = W$ (multiplicity $2$) and $E_0 = W^\perp$ (multiplicity $1$). Algebraic and geometric multiplicities agree, since the geometric ones already add up to $3$.

</details>

**Exercise 4 (advanced).** Prove: if $AB = BA$ and $v \in E_\lambda(A)$, then $Bv \in E_\lambda(A)$. (Eigenspaces of $A$ are invariant under $B$.)

<details>
<summary>Answer</summary>

$A(Bv) = B(Av) = B(\lambda v) = \lambda (Bv)$. This is the key step in simultaneously diagonalizing commuting matrices.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The eigenspace $E_\lambda = \operatorname{Null}(A - \lambda I)$ consists of the eigenvectors for $\lambda$ and $0$.
- Algebraic multiplicity: number of times $\lambda$ is a root of $p_A$; geometric multiplicity: $\dim E_\lambda = n - \operatorname{rank}(A - \lambda I)$.
- $1 \le$ geometric $\le$ algebraic; the same characteristic polynomial does not mean the same number of eigendirections.
- There are $n$ independent eigenvectors exactly when every geometric multiplicity equals the algebraic one.
</div>
