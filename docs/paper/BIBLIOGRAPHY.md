# Bibliography — verified list

**Status:** bibliography for the \(f_4>0\) paper. The Sra entry is
verified in this repository (`docs/checkpoints/01_paper_sra.md`,
`docs/MATHEMATICS.md` §8). The entries marked **[S]** and **[C]** were
checked against standard bibliographic records on 2026-12-05
(publisher/library catalogues, zbMATH, Scopus/DOI), and DOIs were added
where available. Entries marked **[C]** are RH/Laguerre–Pólya context
and are not claims of implication; **[T]** are software/tool
references. This file is not provenance.

## A. Theta kernel, zeta function, sign regularity

1. **[V]** S. Sra, *Sharp order-four sign regularity of a Jacobi theta
   kernel*, v1, 10 October 2026, 11 pp., Hexagon:2610.00721v1,
   <https://suvrit.github.io/papers/csordas/>. No arXiv/DOI on the
   page.
   - Used for: the kernel \(\Phi\) (equation (1.1)), the identity
     \(H(z)=\int_0^\infty\Phi(t)\cos(zt)\,dt=\Xi(z/2)/8\), the
     Wronskian sign regularity \(W_1>0,W_2<0,W_3<0,W_4>0\), the
     failure of RR5, and Corollary 4.1 (\(f_1,f_2,f_3>0\), not \(f_4\)).
2. **[S]** E. C. Titchmarsh, *The Theory of the Riemann
   Zeta-Function*, 2nd ed., revised by D. R. Heath-Brown, Oxford
   University Press, 1986.
   - Used for: classical zeta/xi background, theta and cosine-transform
     context.
3. **[S]** H. M. Edwards, *Riemann's Zeta Function*, Academic Press,
   1974; Dover reprint 2001.
   - Used for: classical background and the Riemann \(\xi\) function.
4. **[S]** B. Riemann, *Ueber die Anzahl der Primzahlen unter einer
   gegebenen Grösse*, Monatsberichte der Berliner Akademie, 1859,
   671–680.
   - Used for: historical origin only.

## B. Total positivity and sign regularity

5. **[S]** S. Karlin, *Total Positivity*, Vol. I, Stanford University
   Press, 1968.
   - Used for: sign regularity and variation-diminishing terminology.
6. **[V]** S. Sra, see entry 1.
   - Used for: the order-four sign-regularity result and the kernel
     context.

## C. Laguerre–Pólya class, Jensen polynomials, RH context

These are **context only**: no implication from \(f_4>0\) to RH is
claimed or used.

7. **[C]** G. Pólya, *On the zeros of certain trigonometric integrals*,
   J. London Math. Soc. 1 (1926), 98–99, DOI
   <https://doi.org/10.1112/jlms/s1-1.1.98>.
   - Used for: classical context on cosine transforms with only real
     zeros.
   - Note: the earlier draft listed “On the zeros of certain
     polynomials”, 176–180; that reference was incorrect and has been
     replaced after verification.
8. **[C]** G. Csordas, T. S. Norfolk, R. S. Varga, *The Riemann
   hypothesis and the Turán inequalities*, Trans. Amer. Math. Soc. 296
   (1986), 521–541.
   - Used for: Jensen polynomials and the Laguerre–Pólya class.
9. **[C]** M. Griffin, K. Ono, L. Rolen, D. Zagier, *Jensen polynomials
   for the Riemann zeta function and other sequences*, Proc. Natl.
   Acad. Sci. USA 116 (2019), 11103–11110, DOI
   <https://doi.org/10.1073/pnas.1902572116>.
   - Used for: modern Jensen-polynomial context.
10. **[C]** B. Ya. Levin, *Distribution of Zeros of Entire Functions*,
    AMS Translations of Mathematical Monographs 5, 1964 (revised 1980).
    - Used for: Laguerre–Pólya class background.

## D. Interval arithmetic and software

11. **[S]** F. Johansson, *Arb: efficient arbitrary-precision
    midpoint-radius interval arithmetic*, IEEE Transactions on
    Computers 66(8) (2017), 1281–1292, DOI
    <https://doi.org/10.1109/TC.2017.2690633>.
    - Used for: the Arb/acb enclosure model and the trust model.
12. **[T]** The FLINT team, *FLINT: Fast Library for Number Theory*,
    <https://flintlib.org>.
    - Used for: the underlying arithmetic library.
13. **[T]** *python-flint 0.9.0*, <https://github.com/flintlib/python-flint>.
    - Used for: the Python interface used by the certificates.

## Citation plan

| Paper section | References |
|---|---|
| Introduction and context | 1, 2, 3, 5, 6 |
| Theta kernel and identity \(H=\Xi/8\) | 1, 2 |
| Sign regularity and \(f_1,f_2,f_3\) | 1, 5 |
| Computer-assisted method / Arb | 11, 12, 13 |
| RH outlook (context only) | 7, 8, 9, 10 |
| Historical remark | 4 |

## Rules

- Cite Sra for the kernel identity and the order-four result; do not
  attribute \(f_4>0\) to Sra.
- Cite the Laguerre–Pólya/Jensen literature only as context; no
  equivalence or implication with \(f_4>0\) is claimed.
- The **[S]** and **[C]** entries were checked against standard
  bibliographic records on 2026-12-05, with DOIs added where available;
  a journal submission should re-check the target journal's citation
  style.
- Do not add references that are not actually cited in the paper.
