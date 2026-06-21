---
title: Perovskite variants — double & antiperovskites
tags:
  - perovskites
  - crystallography
  - spintronics
  - solid-electrolytes
  - level/2-advanced
level: 2
status: growing
date: 2026-06-21
---

Two structural derivatives of [[materials/perovskite-structure|the parent perovskite structure]] reuse
its corner-sharing octahedral framework but change *what occupies the sites*. **Double perovskites**
$A_2BB'X_6$ split the $B$ sublattice into two chemically distinct, rock-salt-ordered cations;
**antiperovskites** $X_3BA$ swap the roles of cation and anion relative to $ABX_3$. Both inherit the
perovskite lattice dynamics — including the octahedral-tilt instabilities — while adding their own
ordering and functional physics: half-metallic ferrimagnetism and lead-free photovoltaics for the
double perovskites; fast-ion conduction and magnetostructural negative thermal expansion for the
antiperovskites.

## Double perovskite $A_2BB'X_6$ (elpasolite)

A double perovskite is an $ABX_3$ framework in which two distinct cations $B$ and $B'$ alternate on the
octahedral sites in a three-dimensional **rock-salt (NaCl-type) ordering**: along every
$\langle 100\rangle$ pseudocubic direction the sequence is $\cdots B\,X\,B'\,X\,B\,X\,B'\cdots$, so each
$BX_6$ octahedron shares all six corners with $B'X_6$ octahedra and vice versa. The doubled chemical
periodicity doubles the cubic lattice parameter to $a \approx 2a_p$ and lowers the prototype symmetry
from $Pm\bar3m$ to the face-centered **$Fm\bar3m$** ($O_h^5$, No. 225) — the **elpasolite** structure
type, named for the mineral $\mathrm K_2NaAlF_6$. The general formula is $A_2BB'X_6$ (equivalently
$AB_{1/2}B'_{1/2}X_3$); when $B=B'$ it collapses back to the simple perovskite.

The **ordering driver** is the contrast between $B$ and $B'$ in **charge** and **size**. A large
difference in oxidation state — the canonical case is $B^{2+}/B'^{6+}$ or $B^{3+}/B'^{5+}$ giving a
$\Delta q = 4$ or $2$ charge alternation — strongly favors the rock-salt arrangement, which maximizes
the separation of like charges and the electrostatic (Madelung) stabilization; an ionic-radius mismatch
reinforces it through strain. When the charge/size contrast is small the cations tend to **disorder**
onto a single averaged site (recovering an apparent simple-perovskite cell), and real samples often show
*partial* order quantified by a long-range order parameter $S$, with **antisite defects** ($B$ on a
$B'$ site) controlled by synthesis. Antisite disorder is not cosmetic: in the magnetic double
perovskites it directly suppresses the saturation magnetization and the spin polarization. As with the
single perovskite, a small tolerance factor drives **octahedral tilting** on top of the B-site order,
lowering $Fm\bar3m$ to tetragonal $I4/m$ ($a^0a^0c^-$) or monoclinic $P2_1/n$ ($a^-a^-c^+$) — the order
and the tilts are independent degrees of freedom that combine.

**Sr₂FeMoO₆.** The archetypal magnetic double perovskite: an ordered $\mathrm{Fe^{3+}/Mo^{5+}}$ (or the
charge-fluctuating $\mathrm{Fe^{2+}/Mo^{6+}}$ description) rock-salt arrangement that is a
**half-metallic ferrimagnet** with a Curie temperature $T_C \approx 415\,\mathrm K$, well above room
temperature, and a low-field magnetoresistance that makes it a long-standing **spintronics** target
(Kobayashi et al., *Nature* **395**, 677 (1998)). The Fe and Mo moments couple antiferromagnetically;
the mechanism is a **kinetically driven** double-exchange-like delocalization of the Mo $4d$ /
Fe $3d$ $t_{2g}$ minority electrons through the $X$ $p$ states, which opens a gap in the majority channel
and leaves only one spin at $E_F$ — hence half-metallicity, and hence the acute sensitivity to Fe/Mo
antisite disorder, which creates Fe–O–Fe antiferromagnetic bonds that eat into the net moment. The
intersite exchange constants that set $T_C$ are exactly the kind of quantity extracted by mapping
broken-symmetry DFT onto a spin Hamiltonian — see [[physics/exchange-tensors-from-dft|exchange tensors
from DFT]].

**Cs₂AgBiBr₆.** The leading **lead-free halide** double perovskite for photovoltaics and radiation
detection: the heterovalent substitution $2\,\mathrm{Pb^{2+}} \to \mathrm{Ag^+} + \mathrm{Bi^{3+}}$
replaces the toxic $\mathrm{Pb^{2+}}$ of MAPbI₃/CsPbI₃ while preserving charge neutrality and the
$A^+_2 B^+ B'^{3+}X_6^-$ framework, crystallizing in ordered $Fm\bar3m$. It is air-stable, but the
ordered rock-salt arrangement of the closed-shell Ag $4d^{10}$ and Bi $6s^2$ cations makes the
fundamental gap **indirect** and wide ($\sim 2\,\mathrm{eV}$), which — together with the same
$ns^2$-lone-pair/SOC electronic structure as the lead halides — limits single-junction efficiency and
keeps it a model system rather than a champion absorber.

## Antiperovskite (inverse perovskite) $X_3BA$

An antiperovskite has the **same $Pm\bar3m$ topology** as $ABX_3$ but with the **electropositive and
electronegative sublattices interchanged**. In the normal perovskite the small high-valent $B$ cation
sits at the octahedron center coordinated by six **anions** $X$. In the antiperovskite an
**electronegative** species — typically a nonmetal anion such as $\mathrm N$, $\mathrm O$, $\mathrm C$,
or a halide — occupies that octahedral center and is coordinated by six **metal cations**. The
composition is written $X_3BA$ (or $A_3BX$, conventions vary) to flag the inversion; concretely a
nitride antiperovskite $\mathrm{Mn_3GaN}$ has $\mathrm N^{3-}$ at the body center surrounded by an
octahedron of **Mn** atoms, with Ga at the corners — exactly the site that a metal cation occupies in
$ABX_3$ is here held by the anion, and exactly the site held by the anion in $ABX_3$ is here held by a
metal. It is called **"anti"** because the charge sense of the structure is reversed: the
formally negative species takes the cation site of the prototype and the metals take the anion sites,
inverting the Madelung potential relative to a normal perovskite. The crystal class is unchanged
($Pm\bar3m$ ideal), so antiperovskites support the same tilt/distortion crystallography.

**Magnetic nitride antiperovskites — Mn₃GaN, Mn₃NiN (and Mn₃$A$N generally).** The Mn atoms form a
corner-sharing octahedral network (geometrically a Mn sublattice on the face centers) that is
**geometrically frustrated**: the dominant antiferromagnetic Mn–Mn interactions on this lattice cannot
all be satisfied, and the ground state is a noncollinear triangular antiferromagnet (the $\Gamma^{5g}$ /
$\Gamma^{4g}$ 120° spin structures). The hallmark functional property is a first-order
**magnetostructural transition** at the magnetic ordering temperature that couples the noncollinear
magnetic order to a volume change, producing **negative thermal expansion** (the lattice *contracts* on
heating through a tunable window) and a large **barocaloric** response — strong magnetovolume coupling
makes these materials targets for solid-state cooling and zero-thermal-expansion composites. The
frustrated noncollinear magnetism and its coupling to the lattice are again a problem of mapping the
DFT energy surface onto exchange interactions ([[physics/exchange-tensors-from-dft|exchange tensors
from DFT]]).

**Li-/Na-rich antiperovskite solid electrolytes — Li₃OCl, Li₃OBr.** Here the inversion puts a small
electronegative species at the octahedron center: $\mathrm O^{2-}$ is octahedrally coordinated by six
$\mathrm{Li^+}$ (an $\mathrm{OLi_6}$ "anti-octahedron"), with the halide $\mathrm{Cl^-}/\mathrm{Br^-}$
on the perovskite $A$ site — i.e. $\mathrm{Li_3OCl}$ is the antiperovskite of an $ABX_3$ with $\mathrm
O$ playing the role normally taken by the $B$ cation. The functional payoff is **fast Li⁺-ion
conduction**: the framework supports low-barrier vacancy and interstitial-dumbbell migration of $\mathrm
{Li^+}$, making these antiperovskites candidate **solid electrolytes** for all-solid-state batteries.
Halide mixing ($\mathrm{Li_3OCl_{1-x}Br_x}$) and aliovalent doping tune the carrier concentration and
the activation energy. (The same structural family extends to $\mathrm{Na_3OBr}$ and hydride/nitride
analogues.)

## Beyond these two families

Double and antiperovskites are the cubic, fully-three-dimensional relatives. The other major axis of
perovskite chemistry is **dimensional reduction**: Ruddlesden–Popper phases $A_{n+1}B_nX_{3n+1}$
interleave $n$-octahedron-thick perovskite slabs with rock-salt $AX$ layers, and the layered / 2D halide
perovskites $A'_2A_{n-1}B_nX_{3n+1}$ (with a bulky organic spacer $A'$) realize natural quantum wells
with strong excitonic effects — distinct families, not treated here.

> [!abstract] Prerequisites
> [[materials/perovskite-structure|perovskite structure]] · [[mathematics/crystal-symmetry-groups|crystal symmetry]]

> [!cite] Key references
> - **Half-metallic double perovskite Sr₂FeMoO₆** — K.-I. Kobayashi, T. Kimura, H. Sawada, K. Terakura & Y. Tokura, *Nature* **395**, 677 (1998).
> - **Double-perovskite B-site ordering (review)** — M. T. Anderson, K. B. Greenwood, G. A. Taylor & K. R. Poeppelmeier, *Prog. Solid State Chem.* **22**, 197 (1993); S. Vasala & M. Karppinen, *Prog. Solid State Chem.* **43**, 1 (2015).
> - **Lead-free halide double perovskite Cs₂AgBiBr₆** — A. H. Slavney, T. Hu, A. M. Lindenberg & H. I. Karunadasa, *J. Am. Chem. Soc.* **138**, 2138 (2016).
> - **Antiperovskite negative thermal expansion (Mn₃$A$N)** — K. Takenaka & H. Takagi, *Appl. Phys. Lett.* **87**, 261902 (2005).
> - **Antiperovskite Li-ion electrolytes** — Y. Zhao & L. L. Daemen, *J. Am. Chem. Soc.* **134**, 15042 (2012).
