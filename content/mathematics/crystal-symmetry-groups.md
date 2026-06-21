---
title: Crystal symmetry & space groups
tags:
  - group-theory
  - symmetry
  - level/0-foundations
level: 0
status: evergreen
date: 2026-06-21
---

The group theory that band and phonon theory rest on. A crystal Hamiltonian commutes with a
discrete group of rigid motions — the **space group** $\mathcal G$ — so its eigenstates carry
irreducible representations (irreps) of $\mathcal G$, and every degeneracy that is not an accident
of parameters is the dimension of one of those irreps. The whole apparatus below answers two
operational questions I keep returning to: *which* band or phonon contacts are forced by symmetry,
and *how few* independent quantities (force constants, hopping integrals, atomic displacements) a
calculation actually has to determine. The first is read off from the irreps of the **little group**
of a wavevector; the second from the orbit structure of the symmetry action on atoms and on the
force-constant tensor. This is why the [[physics/dynamical-matrix-asr|dynamical matrix]] has exactly
the degeneracies it does at high-symmetry points, and why a finite-displacement code displaces only
symmetry-inequivalent atoms in symmetry-inequivalent directions.

## Space groups and their action

A space-group element is a Seitz operator $\{R\,|\,\mathbf t\}$ acting on real space as
$$
\{R\,|\,\mathbf t\}\,\mathbf r = R\,\mathbf r + \mathbf t,
\qquad
\{R\,|\,\mathbf t\}\{R'\,|\,\mathbf t'\} = \{RR'\,|\,R\,\mathbf t' + \mathbf t\},
$$
with $R$ a point operation (a member of the crystallographic point group, $\det R=\pm1$) and
$\mathbf t$ a translation. The pure lattice translations $\{E\,|\,\mathbf R\}$, $\mathbf R$ a Bravais
vector, form an invariant abelian subgroup $\mathcal T \triangleleft \mathcal G$, and the quotient
$$
\mathcal G / \mathcal T \cong \mathcal P
$$
is the **point group** $\mathcal P$ of order $|\mathcal P|=h$ — the $R$'s that appear, stripped of
their translations. A space group is **symmorphic** if it has a setting in which every $\mathbf t$ is
a lattice vector, so $\mathcal G = \mathcal T \rtimes \mathcal P$ is a genuine semidirect product;
otherwise it is **non-symmorphic** and some operations carry an unavoidable fractional translation
$\mathbf t = \mathbf v_R + \mathbf R$ with $\mathbf v_R \notin \mathcal T$ — a **screw axis** (rotation
+ fractional translation along it) or a **glide plane** (mirror + fractional translation in it). These
fractional translations are not cosmetic: they are what protect the *stick-together* band and phonon
degeneracies at Brillouin-zone boundaries (the nonsymmorphic "extra" contacts), and they are the
reason the little-group representations at the zone edge can be projective rather than ordinary. Of
the 230 three-dimensional space groups, 73 are symmorphic.

## Bloch states as a representation of $\mathcal T$

Because $\mathcal T$ is abelian, its irreps are one-dimensional and labelled by a crystal momentum
$\mathbf k$ in the first Brillouin zone (BZ):
$$
\{E\,|\,\mathbf R\} : \ |\psi\rangle \mapsto e^{-i\mathbf k\cdot\mathbf R}\,|\psi\rangle .
$$
This is exactly Bloch's theorem read group-theoretically — $\mathbf k$ is the label of the irrep of
the translation subgroup that a state transforms in. The full space group then acts on this label.
For $g=\{R\,|\,\mathbf t\}\in\mathcal G$ and a Bloch state $|\psi_{\mathbf k}\rangle$, a one-line
computation using the multiplication rule shows
$$
\hat g\,|\psi_{\mathbf k}\rangle \ \text{transforms under } \mathcal T \text{ with momentum } R\mathbf k :
\qquad \hat g : \ \mathbf k \mapsto R\,\mathbf k ,
$$
i.e. the point part $R$ permutes the Bloch sectors $\mathbf k \to R\mathbf k$ (mod a reciprocal
lattice vector $\mathbf G$, since $\mathbf k$ lives in the BZ). The space group therefore does *not*
act within a single $\mathbf k$; it shuffles a whole set of $\mathbf k$'s into one another, and only a
subgroup fixes a given $\mathbf k$.

## The little group and the star of $\mathbf k$

The **little group** (little co-group, group of the wavevector) is the stabilizer of $\mathbf k$:
$$
\mathcal G_{\mathbf k} = \{\, \{R\,|\,\mathbf t\}\in\mathcal G \;:\; R\,\mathbf k = \mathbf k + \mathbf G \,\},
$$
the operations that map $\mathbf k$ to itself modulo a reciprocal-lattice vector. Its point part
$\mathcal P_{\mathbf k}\subseteq\mathcal P$ is the **little point group**. The orbit of $\mathbf k$
under the full point group,
$$
{}^*\mathbf k = \{\, R\,\mathbf k \;:\; R\in\mathcal P \,\},
$$
is the **star of $\mathbf k$**; by orbit–stabilizer its size is the index
$$
|{}^*\mathbf k| = [\mathcal P : \mathcal P_{\mathbf k}] = \frac{h}{|\mathcal P_{\mathbf k}|} .
$$
At a generic (low-symmetry) $\mathbf k$ the little group is just $\mathcal T$ (plus, whenever some
spatial operation $R$ — inversion, a two-fold axis, or a mirror — sends $\mathbf k\to-\mathbf k$, the
corresponding antiunitary element $\Theta R$ supplied by time reversal), the star has the full $h$ arms,
and the bands are non-degenerate. At a **high-symmetry point** $\mathbf k$ — $\Gamma$, a zone-boundary point, or a
point on a symmetry line — $\mathcal P_{\mathbf k}$ grows and the star shrinks. The physical irreps of
the full space group at momentum $\mathbf k$ are built by **induction** from the irreps of the little
group: an irrep of $\mathcal G$ associated with the star ${}^*\mathbf k$ is
$\mathrm{Ind}_{\mathcal G_{\mathbf k}}^{\mathcal G} D_{\mathbf k}$, of dimension
$|{}^*\mathbf k|\times \dim D_{\mathbf k}$ (one copy of $D_{\mathbf k}$ on each arm of the star). For
working purposes all the labelling and degeneracy information at a single $\mathbf k$ therefore lives
in the **small (allowed) irreps** $D_{\mathbf k}$ of $\mathcal G_{\mathbf k}$.

A subtlety that matters at zone boundaries: for a non-symmorphic group the little-group elements
carry their fractional translations $\{R\,|\,\mathbf v_R\}$, and the relevant representations are the
$\mathbf k$-dependent ones obeying
$$
D_{\mathbf k}(\{R\,|\,\mathbf v_R\})\,D_{\mathbf k}(\{R'\,|\,\mathbf v_{R'}\})
= e^{-i\,(R\mathbf k - \mathbf k)\cdot \mathbf v_{R'}}\; D_{\mathbf k}(\{RR'\,|\,\dots\}) ,
$$
a **projective** (ray) representation whenever the phase factor is nontrivial — generic on the BZ
surface. These extra phases enlarge the minimal dimension of the allowed irreps and so *force*
band/phonon sticking at the zone edge; this is the group-theoretic origin of the nonsymmorphic
degeneracies. (Below I keep $\mathbf k$ in the interior, where the phases are trivial and
$\mathcal P_{\mathbf k}$ acts like an ordinary point group, except where stated.)

## Compatibility relations

The little group changes discontinuously as $\mathbf k$ moves: it is large at a high-symmetry point
and smaller on the lines and planes radiating from it, with the smaller groups being subgroups of the
larger, $\mathcal P_{\mathbf k_{\text{line}}} \subset \mathcal P_{\mathbf k_{\text{point}}}$.
**Compatibility relations** are the subduction (restriction) of each point's irreps onto the line's:
$$
D_{\mathbf k_{\text{point}}}^{(\mu)} \Big\downarrow_{\mathcal P_{\mathbf k_{\text{line}}}}
= \bigoplus_{\nu} m_{\mu\nu}\, D_{\mathbf k_{\text{line}}}^{(\nu)},
\qquad
m_{\mu\nu} = \frac{1}{|\mathcal P_{\mathbf k_{\text{line}}}|}
\sum_{g\in \mathcal P_{\mathbf k_{\text{line}}}} \chi^{(\mu)}(g)^*\,\chi^{(\nu)}(g) ,
$$
the standard reduction formula with the *characters* $\chi$ of the two groups. Physically: a level of
symmetry $\mu$ at the high-symmetry point must split into precisely the line irreps $\nu$ appearing in
this branching as you step away, and conversely two line branches can only reconnect at a point into
an irrep that subduces to both. Tracking these relations along a $\mathbf k$-path is what lets you
connect a band/phonon structure into continuous, non-crossing (within an irrep) sheets and decide
whether a crossing on a line is symmetry-allowed (different $\nu$) or must gap (same $\nu$). It is the
bookkeeping behind every correctly *connected* band diagram, and the first sieve for whether a
contact is robust — the entry point to symmetry-protected band/phonon topology, which the
[[mathematics/tight-binding-bloch|tight-binding]] and [[physics/chiral-phonons-te|chiral-phonon]]
analyses pick up.

## Site symmetry, Wyckoff positions, and the equivalent-atom orbit

The same group acts on the atoms. The **site-symmetry group** $\mathcal S_{\mathbf x}$ of a point
$\mathbf x$ in the cell is the subgroup of $\mathcal G$ that fixes $\mathbf x$,
$$
\mathcal S_{\mathbf x} = \{\, g\in\mathcal G \;:\; g\,\mathbf x = \mathbf x \,\},
$$
necessarily isomorphic to a crystallographic point group (it can contain no nontrivial pure
translation). The orbit $\mathcal G\,\mathbf x$ of symmetry-equivalent points is a **Wyckoff
position**; by orbit–stabilizer its multiplicity per primitive cell is
$$
m_{\mathbf x} = \frac{|\mathcal P|}{|\mathcal S_{\mathbf x}|} .
$$
A *special* position sits on one or more symmetry elements, so $\mathcal S_{\mathbf x}$ is nontrivial
and $m_{\mathbf x}$ is reduced; a *general* position has $\mathcal S_{\mathbf x}=\{E\}$ and full
multiplicity $|\mathcal P|$. Two consequences I lean on constantly:

- **Only inequivalent atoms (and inequivalent displacement directions) carry independent data.** The
  force constants, hopping integrals, multipoles, etc. on the atoms of one Wyckoff orbit are related
  by the space-group operations to those on a single representative. A finite-displacement phonon
  calculation therefore needs to perturb only **one atom per orbit**, and only along the directions
  not related by its site symmetry $\mathcal S_{\mathbf x}$: the remaining columns of the
  force-constant matrix are generated by symmetry. This is exactly the optimization
  [[methods/phonons-finite-displacement|finite-displacement phonons]] (phonopy and kin) perform —
  the number of independent supercell calculations is set by orbits and site symmetry, not by the raw
  atom count.
- **Site symmetry seeds orbital/band content.** The local representation furnished by an atom's
  orbitals at $\mathbf x$ is a representation of $\mathcal S_{\mathbf x}$; inducing it up the chain
  $\mathcal S_{\mathbf x}\to\mathcal G\to\mathcal G_{\mathbf k}$ gives the **band representation** — the
  symmetry content the orbitals are *required* to produce throughout the BZ. (Bands that cannot be
  written as such an induced representation are the topological/obstructed ones; this is the
  topological-quantum-chemistry viewpoint, and it is downstream of the little-group machinery here.)

## Symmetry-adapted normal modes at a high-symmetry point

The cleanest payoff is the **symmetry-adapted (normal-mode) decomposition**, which says *in advance*
how a phonon or tight-binding block at a high-symmetry $\mathbf k$ splits, and supplies a basis that
makes it block-diagonal. Take the $3N$-dimensional space of atomic displacements in the cell (or the
$M$-dimensional space of orbitals). The little point group $\mathcal P_{\mathbf k}$ acts on it through
the **mechanical (displacement) representation** $\Gamma^{\text{mech}}_{\mathbf k}$, whose character is
computed from a single geometric rule — only atoms left in place by $g$ (up to a lattice translation,
with the appropriate Bloch phase at $\mathbf k\ne\Gamma$) contribute, weighted by how a polar vector
transforms under $g$:
$$
\chi^{\text{mech}}_{\mathbf k}(g)
= \sum_{a\,:\, g\,\mathbf x_a = \mathbf x_a (\mathrm{mod}\,\mathcal T)} e^{i\,\mathbf k\cdot \Delta\mathbf R_a(g)}\;
\big[\, \pm 1 + 2\cos\theta_g \,\big],
$$
with $\theta_g$ the rotation angle of $R$ and the sign $+$ for proper, $-$ for improper operations
($\big[\pm1+2\cos\theta\big]$ is the character of the vector representation). Reducing it,
$$
\Gamma^{\text{mech}}_{\mathbf k} = \bigoplus_{\mu} n_\mu\, D^{(\mu)}_{\mathbf k},
\qquad
n_\mu = \frac{1}{|\mathcal P_{\mathbf k}|}\sum_{g\in\mathcal P_{\mathbf k}}
\chi^{(\mu)}_{\mathbf k}(g)^*\,\chi^{\text{mech}}_{\mathbf k}(g) ,
$$
tells you immediately the irrep labels of the modes and their degeneracies: each $D^{(\mu)}_{\mathbf k}$
of dimension $d_\mu$ contributes an $n_\mu$-fold set of $d_\mu$-fold degenerate
modes. **A two- or three-dimensional irrep is a symmetry-enforced double or triple degeneracy** — this
is precisely the source of the degeneracies the [[physics/dynamical-matrix-asr|dynamical matrix]]
exhibits at $\Gamma$ and at the high-symmetry zone points; the dynamical matrix, restricted to such a
$\mathbf k$, must commute with every $D_{\mathbf k}(g)$, so by Schur's lemma it is constant
($\propto\!\mathbb 1$) on each irrep block and its eigenvalues come in the multiplicities $d_\mu$. The
explicit **projection operators**
$$
\hat P^{(\mu)}_{rs} = \frac{d_\mu}{|\mathcal P_{\mathbf k}|}
\sum_{g\in\mathcal P_{\mathbf k}} D^{(\mu)}_{\mathbf k}(g)^*_{rs}\,\hat g
$$
applied to the displacement (or orbital) basis return the symmetry-adapted vectors that bring
$D(\mathbf k)$ (or $H(\mathbf k)$) to block-diagonal form, one block per irrep — turning a
$3N\times 3N$ ($M\times M$) diagonalization into a set of small ones and labelling every eigenvector by
its transformation properties for free. At $\Gamma$ the three acoustic modes are the polar-vector
irrep $\Gamma_{\text{vec}}$ (the translational representation), which the acoustic sum rule pins to
$\omega=0$; the optical modes fill out the remainder of $\Gamma^{\text{mech}}_{\Gamma}$, and their
infrared/Raman activity is just whether $\mu$ matches a vector/quadratic-form irrep.

## Time reversal and antiunitary corepresentations

One caveat completes the picture. Time reversal $\Theta$ is antiunitary and acts as
$\mathbf k \to -\mathbf k$, so it relates $\mathcal G_{\mathbf k}$ to $\mathcal G_{-\mathbf k}$ and can
*glue* otherwise distinct small irreps into a single physical **corepresentation**. Which of three
cases obtains is fixed by the **Herring (Wigner–Dimmock) criterion** — the antiunitary, corepresentation
analogue of the Frobenius–Schur reality test. It sums the *unitary* small-irrep character
$\chi_{\mathbf k}$ not over the little group but over its **antiunitary** elements
$a=\{\Theta R\,|\,\dots\}$ — those built from $\Theta$ composed with the spatial operations $R$ that send
$\mathbf k\to-\mathbf k$ (mod $\mathbf G$), for which $a^2$ lands back in the unitary little group
$\mathcal P_{\mathbf k}$:
$$
\frac{1}{|\mathcal P_{\mathbf k}|}\sum_{a\ \text{antiunitary}}\chi_{\mathbf k}\!\big(a^2\big)
= \begin{cases}
+1 & \text{(a) real: } D_{\mathbf k}\cong D_{\mathbf k}^{*}\text{ — no extra degeneracy;}\\[2pt]
\phantom{+}0 & \text{(b) complex: } D_{\mathbf k}\text{ glued to a distinct } D_{\mathbf k}^{*};\\[2pt]
-1 & \text{(c) pseudoreal (quaternionic): } D_{\mathbf k}\text{ doubled,}
\end{cases}
$$
with $|\mathcal P_{\mathbf k}|$ the order of the unitary little co-group (the antiunitary coset has the
same number of elements). Writing the sum instead as $\sum_{g}\chi(g^2)$ over the *unitary*
$\mathcal P_{\mathbf k}$ would be the ordinary Frobenius–Schur indicator — the self-reality of
$D_{\mathbf k}$ alone, blind to the $\Theta$-induced gluing. For
phonons (spinless, $\Theta^2=+1$) it forces the extra degeneracy $\omega(\mathbf k)=\omega(-\mathbf k)$
and can merge complex-conjugate irreps at $\Gamma$; for electrons with spin–orbit coupling
($\Theta^2=-1$) it is the source of Kramers degeneracy and of the doubled little-group
(double-group) representations one must use. I flag it here because it changes the *counted*
degeneracies and the allowed contacts — and so it is part of the same compatibility/star analysis,
not an afterthought.

> [!abstract] Prerequisites
> elementary group theory (groups, subgroups, cosets, conjugacy classes; representations, characters,
> the orthogonality and reduction formulae, Schur's lemma) · Bloch's theorem and the reciprocal
> lattice / Brillouin zone (the irreps of the translation group)

**Builds toward:** [[physics/dynamical-matrix-asr|dynamical matrix]] · [[methods/phonons-finite-displacement|finite-displacement phonons]] · [[mathematics/tight-binding-bloch|tight-binding & Bloch's theorem]] · [[physics/chiral-phonons-te|chiral phonons]]

> [!cite] Key references
> - **The little-group / group-of-the-wavevector method** — L. P. Bouckaert, R. Smoluchowski & E. Wigner, *Phys. Rev.* **50**, 58 (1936).
> - **Comprehensive treatments** — C. J. Bradley & A. P. Cracknell, *The Mathematical Theory of Symmetry in Solids* (Oxford University Press, 1972) (space groups, stars, little groups, corepresentations); T. Inui, Y. Tanabe & Y. Onodera, *Group Theory and Its Applications in Physics* (Springer, 1990); G. F. Koster, J. O. Dimmock, R. G. Wheeler & H. Statz, *Properties of the Thirty-Two Point Groups* (MIT Press, 1963) (character and coupling tables).
> - **Computational tools** — M. I. Aroyo et al., the Bilbao Crystallographic Server (Wyckoff positions, $k$-vector tables, compatibility relations, band/representation analysis); *Z. Kristallogr.* **221**, 15 (2006) and *Acta Cryst. A* **62**, 115 (2006).
> - **Time reversal** — C. Herring, *Phys. Rev.* **52**, 361 (1937).
