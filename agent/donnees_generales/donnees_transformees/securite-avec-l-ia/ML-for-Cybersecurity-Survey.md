---
titre: ML-for-Cybersecurity-Survey
categorie: securite-avec-l-ia
source: ML-for-Cybersecurity-Survey.pdf
taille: 359 Ko
Pages:           18
convertis_le: 2026-07-15 03:07:15
---

LOWER BOUNDS ON MAPPING CONTENT AND QUANTITATIVE FACTORIZATION
                                                                  THROUGH TREES

                                                                                GUY C. DAVID AND RAANAN SCHUL




arXiv:2107.01108v1 [math.MG] 2 Jul 2021
                                                  A BSTRACT. We give a simple quantitative condition, involving the “mapping content” of Azzam–Schul,
                                                  that implies that a Lipschitz map from a Euclidean space to a metric space must be close to factoring
                                                  through a tree. Using results of Azzam–Schul and the present authors, this gives simple checkable
                                                  conditions for a Lipschitz map to have a large piece of its domain on which it behaves like an orthogonal
                                                  projection. The proof involves new lower bounds and continuity statements for mapping content, and
                                                  relies on a “qualitative” version of the main theorem recently proven by Esmayli–Hajłasz.

                                                                                          1. I NTRODUCTION
                                             The goal of this paper is to explain a link between two questions that one can ask about a Lipschitz
                                          mapping from a Euclidean space into a metric space. We first describe these questions philosophically,
                                          and then give precise details.
                                             The first question is: Are there suitable coordinates on which f looks like a simple orthogonal
                                          projection? From a geometric perspective, the nice properties of such a projection are that the fibers of
                                          the mapping are parallel and are parametrized in a uniform way by Euclidean spaces of the expected
                                          dimension.
                                             As one cannot expect every Lipschitz map to look like a projection in coordinates, we ask instead:
                                          Question 1.1. Are there large pieces of the domain on which the restriction of f admits such a change
                                          of coordinates?
                                             In other words, we are looking for a large piece of the domain on which we have a (non-smooth)
                                          implicit function theorem. This question was explored in detail recently in [1, 10, 5], as we make
                                          precise and explain further below.
                                             It turns out that there are highly non-trivial mappings – first discovered by Kaufman [13] – that
                                          fail to admit any such pieces at all. Kaufman’s example is a Lipschitz map of [0, 1]3 onto [0, 1]2 that
                                          nonetheless fails in a precise way to behave like an orthogonal projection R3 → R2 on any set of
                                          positive measure.
                                             Kaufman’s example provides the link to our second question, because it factors through a tree.
                                          Definition 1.2. A metric tree is a geodesic metric space in which every geodesic triangle is isometric
                                          to a tripod.
                                            Date: July 5, 2021.
                                            2010 Mathematics Subject Classification. 28A75, 53C23, 30L99.
                                            G. C. David was partially supported by the National Science Foundation under Grants No. DMS-1758709 and DMS-
                                          2054004. R. Schul was partially supported by the National Science Foundation under Grant No. DMS-1763973.
                                                                                                     1
2                                   GUY C. DAVID AND RAANAN SCHUL

  We say that a Lipschitz map f : X → Y factors through a tree if there is a metric tree T and two
Lipschitz maps g : X → T and h : T → Y such that f = h ◦ g.
  If the two maps h and g are both L-Lipschitz, we say that f factors through a tree by L-Lipschitz
maps.
    Thus, the second question we ask about a given Lipschitz map f is:
Question 1.3. How can we tell whether f factors through a tree, or (taking the quantitative viewpoint)
is close to factoring through a tree?
  Our initial motivation for this question was to understand whether Kaufman-type examples are the
only ones that can provide negative answers to Question 1.1 in low-dimensional situations.
  Maps that factor through trees are degenerate in some topological ways. As a simple illustration,
the restriction of such a map to any Jordan curve in the domain must fail to be injective. Nonetheless,
such mappings can exhibit unexpected geometric complexity, as shown by Kaufman’s example, whose
behavior is quite surprising in view of the one-dimensionality of trees. Further examples of mappings
that factor through trees and nonetheless have “large” images appear in [1, Section 2].
  It turns out that the answers to both Questions 1.1 and 1.3 are governed by the same quantity, the
so-called “(n, m)-mapping content” first introduced in [1].
Definition 1.4. Let n, m be non-negative integers and let E ⊆ Q0 = [0, 1]n+m be a set. We define the
“(n, m)-mapping content” of f on E as
                                               X
                                                    n
                           H∞n,m
                                 (f, E) := inf    H∞  (f (Qi ))side(Qi )m ,
                                                  Qi

where the infimum is taken over all coverings {Qi } of E by dyadic cubes with disjoint interiors in Q0 .
          n
    Here H∞ refers to the n-dimensional Hausdorff content, defined in subsection 2.3.
                                                 n,m
Remark 1.5. We note that this definition of H∞       is precisely that used in [5]. It differs slightly from
that stated in [1, Equation (1.3)] in that the infimum is over coverings by dyadic cubes rather than
arbitrary cubes, although the results in [1] really only require dyadic cubes. The two definitions are
weakly comparable, in the sense that if one quantity is small than the other is small; this follows from
[5, Corollary E].
                   n,m
   The quantity H∞     serves in some sense as a “coarse” (and metric) analog of the L1 -norm of the
n-dimensional Jacobian of f , defined as the product of the n largest singular values of the derivative of
                                   n,m
f . Thus, a mapping with small H∞      might be viewed as highly compressing n-dimensional volumes
on some scales. This must be interpreted with care, however, given Kaufman’s example, which has
   2,1
H∞     = 0 but maps onto the unit square [0, 1]2 . This is discussed further in [5, Section 3].
   When n = 2, the present authors made the following conjecture in [5, Conjecture 1.13]:
Conjecture 1.6 ([5]). Let Q0 = [0, 1]2+m and let f : Q0 → `∞ be a 1-Lipschitz mapping.
                                  2,m
    • (Qualitative version) If H∞     (f, Q0 ) = 0, then f factors through a tree.
    • (Quantitative version) For every  > 0, there is a δ = δ(, m) with the following property: If
      H∞2,m
            (f, Q0 ) < δ, then there is a 1-Lipschitz map g : Q0 → `∞ that factors through a tree and
      satisfies supQ0 kg − f k∞ < .
        LOWER BOUNDS ON MAPPING CONTENT AND QUANTITATIVE FACTORIZATION THROUGH TREES                      3

  This conjecture was inspired by the techniques of [16] and the evidence of Kaufman’s example,
                                                                                     2,1
which provides a negative answer to Question 1.1, factors through a tree, and has H∞     equal to zero.
The same properties hold for the examples in [1, Section 2]. Essentially, the conjecture asks whether
Kaufman-type examples are the only examples of mappings with small mapping content, and hence
mappings providing negative answers to Question 1.1, in the case n = 2.
Remark 1.7. In the case n ≤ 1 or m = 0, mappings from [0, 1]n+m with vanishing or small H∞       n,m
                                                                                                     are
easy to characterize, while in the case n > 2 the problem appears difficult due to the constructions of
topologically non-trivial low-rank Lipschitz mappings in [16, 9]. Thus, the case n = 2 that we address
here is simply the first remaining open problem in a long list. This is discussed further in [5, Section
1.4].
                                                                 2,m
   Recently, Esmayli–Hajłasz [6] showed that a mapping with H∞       equal to zero must factor through
a tree, answering the qualitative cases of Question 1.3 and, equivalently, Conjecture 1.6. (This is the
equivalence “(e) ⇔ (a)” in [6, Theorem 1.1], combined with their Remark 1.2.)
Theorem 1.8 (Esmayli–Hajłasz [6]). Let Q0 = [0, 1]2+m and f : Q0 → Y be a Lipschitz map into a
                       2,m
metric space. Then H∞      (f, Q0 ) = 0 if and only if f factors through a tree. Moreover, in this case, if
f is 1-Lipschitz then f factors through a tree by 1-Lipschitz maps.
   Motivated by the more quantitative concerns of [1, 5], we use Theorem 1.8 to prove a quantitative
stability theorem: maps with small, but not necessarily vanishing, mapping content must be close to
factoring through trees.
   Our main theorem in this paper is the following, completely resolving Question 1.3 and finishing
the proof of Conjecture 1.6.
Theorem A. Let m be a non-negative integer. For every  > 0, there is a δ = δ(, m) > 0 with the
following property: Let f : Q0 := [0, 1]2+m → `∞ be a 1-Lipschitz map. If H∞2,m
                                                                                (f, Q0 ) < δ, then
                                     ∞
there is a 1-Lipschitz map g : Q0 → ` such that
                                        sup kg(x) − f (x)k∞ < 
                                       x∈Q0

and g factors through a tree by 1-Lipschitz maps.
  Conversely, for every 0 > 0, there is a δ 0 = δ(0 , m) > 0 such that if f, g : Q0 := [0, 1]2+m → `∞
are 1-Lipschitz maps, g factors through a tree by 1-Lipschitz maps, and
                                       sup kg(x) − f (x)k∞ < δ 0 ,
                                       x∈Q0
      2,m
then H∞   (f, Q0 ) < 0 .
Remark 1.9. As every separable metric space embeds isometrically in `∞ , the restriction in Conjec-
ture 1.6 and Theorem A that the target space is `∞ is no restriction at all; it simply allows for a cleaner
statement.
   Without the restriction to n = 2 in Theorem A, the result is false, as alluded to in Remark 1.7. On
the other hand, the assumption n = 2 enters this paper only through Theorem 1.8, so our methods in
fact show the following in all dimensions.
4                                   GUY C. DAVID AND RAANAN SCHUL

Theorem B. For every n, m and  > 0, there is a δ = δ(, n, m) > 0 with the following property: If
f : Q0 := [0, 1]n+m → `∞ is a 1-Lipschitz map and H∞n,m
                                                        (f, Q0 ) < δ, then there is a 1-Lipschitz map
           ∞
g : Q0 → ` such that
                                     sup kg(x) − f (x)k∞ < 
                                       x∈Q0
     n,m
and H∞   (g, Q0 ) = 0.
  Conversely, for every 0 > 0, there is a δ 0 = δ(0 , n, m) > 0 such that if f, g : Q0 := [0, 1]n+m → `∞
                        n,m
are 1-Lipschitz maps, H∞    (g, Q0 ) = 0, and
                                       sup kg(x) − f (x)k∞ < δ 0 ,
                                      x∈Q0
      n,m
then H∞   (f, Q0 ) < 0 .
   Thus, attempts at higher-dimensional generalizations of Theorem A could perhaps first proceed by
attempting to characterize maps with vanishing mapping content in higher dimensions. Progress on
this appears in [7, Corollary 7.22].
   Before proceeding with more precise motivation and a description of the remaining results of the
paper, we explicitly state a simple corollary of Theorem A which does not require the notion of map-
                                                              2,m                     2
ping content. This is just the case m = 0, in which case H∞       (f, Q0 ) is simply H∞ (f (Q0 )), the
standard 2-dimensional Hausdorff content of the image of f . Thus:
Corollary 1.10. For every  > 0, there is a δ = δ() > 0 with the following property: Let f : Q0 :=
[0, 1]2 → `∞ be a 1-Lipschitz map. If H∞
                                       2
                                         (f (Q0 )) < δ, then there is a map g : Q0 → `∞ such that
                                       sup kg(x) − f (x)k∞ < 
                                       x∈Q0

and g factors through a tree.
   In other words, a 1-Lipschitz map from a square can only compress 2-dimensional content insofar
as it is close to factoring through a tree.
1.1. Motivation from geometric measure theory: “Hard Sard sets”. As motivation, we now ex-
plain more precisely the connection between our results and Question 1.1.
   A classical result in geometric measure theory says that for a Lipschitz map f : Rn+m → Rn , the
pre-image of Hn –almost every point of f (Rn+m ) is m-rectifiable. (See, e.g., [8, Theorem 3.2.22].)
That is, almost every fiber of f can be covered by Lipschitz images of m-dimensional Euclidean space,
up to m-dimensional measure zero.
   As with many problems in geometric measure theory, there is a natural quantitative follow-up ques-
tion: is it possible to parametrize these fibers (or at least a large fraction of them) in a uniform way?
More specifically, is it possible to rearrange the domain (or at least a large fraction of it) so that the
fibers are parallel m-planes?
   The canonical example of a map whose fibers are parallel m-planes is a simple orthogonal projec-
tion, which connects this to Question 1.1. The recent works [1, 10, 5] all explore this question. We
first make more precise, with a definition from [1, 5], what we mean by “straightening out” or “making
parallel” the fibers of a mapping.
       LOWER BOUNDS ON MAPPING CONTENT AND QUANTITATIVE FACTORIZATION THROUGH TREES                        5




       F IGURE 1. A schematic diagram of a Hard Sard set in the case n = m = 1. The map
       g straightens out the (blue) fibers of f and the (red) transverse curves on which f is
       bi-Lipschitz.

Definition 1.11. Let Q0 = [0, 1]n+m and f : Q0 → Y be a Lipschitz map into a metric space. Let
E ⊆ Q0 = [0, 1]n+m and g : E → Rn+m be a bi-Lipschitz mapping. We call (E, g) a Hard Sard pair
for f if there is a constant CLip such that the following conditions hold.
  Write points of Rn+m as (x, y) with x ∈ Rn and y ∈ Rm . Let F = f ◦ g −1 . We ask that:
  (i) g extends to a globally CLip -bi-Lipschitz homeomorphism from Rn+m to Rn+m .
 (ii) If (x, y) and (x0 , y 0 ) are in g(E), then F (x, y) = F (x0 , y 0 ) if and only if x = x0 .
(iii) The map (x, y) 7→ (F (x, y), y) is CLip -bi-Lipschitz on the set g(E). In particular, for all y ∈ Rm ,
      the restriction F |(Rn ×{y})∩g(E) is CLip -bi-Lipschitz.
If E ⊆ Q0 is a set and there exists a mapping g : Rn+m → Rn+m satisfying (i)-(iii) for E, then we call
E a Hard Sard set for f .
   We think of g as a globally bi-Lipshitz change of coordinates that “straightens out” the fibers of f |E .
Since the linear projection mapping π(x, y) = x on Q0 satisfies all the properties requested for the
map F = f ◦ g −1 on g(E) in Definition 1.11, we interpret Definition 1.11 as saying that f “looks like
a projection” when restricted to E, up to globally a bi-Lipschitz change of coordinates g. See Figure
1.
   The motivation for both of the above definitions was Theorem I of Azzam and the second author in
[1]. That result was improved in [5] to the following theorem.
Theorem 1.12 (Theorem A of [5]). Let Q0 be the unit cube in Rn+m and let f : Q0 → X be a 1-
Lipschitz map into a metric space X with Hn (f (Q0 )) ≤ 1. Given any γ > 0, we can write Q0 =
6                                     GUY C. DAVID AND RAANAN SCHUL

                                                                n,m
E1 ∪ · · · ∪ EM ∪ G, where Ei are Hard Sard sets for f and H∞       (f, G) < γ. The constant M and the
constants CLip associated to the Hard Sard pairs (Ei , gi ) depend only on n, m, and γ.
  This theorem and [1, Theorem I] can be viewed as “quantitative implicit function theorems” for
Lipschitz maps into metric spaces. Compare also with the qualitative theorem of [10].
  Thus, in combination with Theorem 1.12 (or Theorem I of [1]), our Theorem A immediately implies
the following.
Corollary 1.13. Let Q0 be the unit cube in R2+m and let f : Q0 → `∞ be a 1-Lipschitz map with
Hn (f (Q0 )) ≤ 1.
  If
                                           sup kg(x) − f (x)k∞ ≥ 
                                          x∈Q0

for all mappings g : Q0 → `∞ that factor through trees, then f admits a Hard Sard set E with
Hn+m (E) > γ, where γ > 0 depends only on m and .
                                 n,m
Proof. By Theorem A, we have H∞      (f, Q0 ) bounded below depending only on . By Theorem 1.12,
                                       n,m
f then admits a Hard Sard set E with H∞    (f, E) (and the associated constants) bounded below. The
  n+m                                         n,m
H     -measure of E is then comparable to H∞      (f, E) by [5, Lemma 3.5].                      

1.2. Additional results on mapping content: lower bounds and continuity. Theorem A will fol-
low from Theorem 1.8 and a new lower bound (Theorem C) and continuity statement (Theorem D) for
mapping content, which apply for general n, m ∈ N. For the remainder of the document, we will fix
n, m non-negative integers. We will write Q0 = [0, 1]n+m and points of Rn+m as (x, y) where x ∈ Rn
and y ∈ Rm . Later on, we will specialize to the case n = 2 to prove Theorem A.
   Our theorem on lower-bounding mapping content is an extension of a result of Kinneberg [14,
                                                                                            d
Corollary 4.2]. Kinneberg’s result gives a simple way to lower bound the Hausdorff content H∞ (f ([0, 1]d ))
of the image of a continuous map defined on the unit cube, and we extend his methods to apply to the
                    n,m
mapping content H∞      .
   Continuing to set Q0 = [0, 1]n+m , we let
(1.1)                              (F1 , F10 ), (F2 , F20 ), . . . , (Fn+m , Fn+m
                                                                              0
                                                                                  )
denote all the pairs of opposite faces of ∂Q0 . Thus,
                        Fk = {(t1 , t2 , . . . , tk−1 , 0, tk+1 , . . . , tn+m ) : ti ∈ [0, 1]}
and
                       Fk0 = {(t1 , t2 , . . . , tk−1 , 1, tk+1 , . . . , tn+m ) : ti ∈ [0, 1]}.
Theorem C. Let f : Q0 → Y be a continuous map into a metric space. Then
                                                     n
                                                     Y
(1.2)                            n,m
                                H∞   (f, Q0 ) ≥            distY (f (Fk ), f (Fk0 )).
                                                     k=1
        LOWER BOUNDS ON MAPPING CONTENT AND QUANTITATIVE FACTORIZATION THROUGH TREES                     7

                                                        n,m
Moreover, the same lower bound holds for the quantity Ĥ∞   defined in (2.1):
                                                  n
                                                  Y
(1.3)                            n,m
                               Ĥ∞   (f, Q0 ) ≥         distY (f (Fk ), f (Fk0 )).
                                                  k=1

                 n,m                  n,m
  The quantity Ĥ∞   is a variant of H∞   introduced in [5, Section 1.4.2] that is more convenient in
some circumstances; see (2.1) below.
                                                 n,m             n
Remark 1.14. In the case m = 0, we have H∞           (f, Q0 ) = H∞ (f (Q0 )), so this agrees with [14,
Corollary 4.2]. Indeed, our proof follows the same path as Kinneberg’s proof, including relying on his
[14, Proposition 4.1].
Remark 1.15. Of course, the fact that we use only the first n pairs of sides in Theorem C is irrelevant,
as one can always reduce to this case.
   Theorem C is of interest in its own right, providing a simple lower bound for mapping content which
then implies the existence of Hard Sard sets as described above. In this paper, it will be used to prove
a continuity statement for mapping content.
   For this, we will use the following notion of distance for Lipschitz maps into arbitrary metric spaces,
which is essentially an ad hoc notion of Gromov-Hausdorff convergence which suffices for our pur-
poses.
Definition 1.16. Let f : Q0 → Y and g : Q0 → Z be continuous functions onto metric spaces Y and
Z. For  > 0, we will say that dist(f, g) <  if there are isometric embeddings
                                    ιY : Y → `∞ and ιZ : Z → `∞
such that
                                   sup kιY (f (x)) − ιZ (g(x))k∞ < .
                                  x∈Q0

Remark 1.17. To be concrete and avoid technicalities, we assume in the definition of dist that Y and
Z are the full images of f and g, respectively, hence the word “onto” in the definition. Of course, one
can always reduce to this case.
  Our continuity statement for mapping content is then the following result.
Theorem D. Let Q0 = [0, 1]n+m . Let fi : Q0 → Yi be a sequence of 1-Lipschitz maps onto metric
spaces Yi , and f : Q0 → Y another 1-Lipschitz map onto a metric space Y . Assume that dist(fi , f ) →
0 as n → ∞. Then
                      n,m                              n,m
                     H∞   (f, Q0 ) = 0 if and only if H∞   (fi , Q0 ) → 0 as i → ∞.
  Theorem D will then combine with Theorem 1.8 to prove Theorem A by a compactness argument.

Acknowledgments. The authors thank Behnam Esmayli and Piotr Hajłasz for comments, and for
sharing an early draft of [6].
8                                  GUY C. DAVID AND RAANAN SCHUL

                                          2. P RELIMINARIES
2.1. Dyadic cubes. We write Q0 for the unit cube in Rd , with d generally understood from context,
i.e.,
                                             Q0 = [0, 1]d .
We write ∆ for the collection of all dyadic cubes Q ⊆ Q0 , and ∆k for the collection of those dyadic
cubes with side length 2−k .
   If Q ∈ ∆, we write side(Q) for the side-length of Q. Thus, side(Q) = 2−k if and only if Q ∈ ∆k .
   If Q ∈ ∆ and C > 0, we write CQ for a cube with the same center but C times the side length.
In particular, if C is an odd positive integer, then CQ is a union of C d distinct cubes of the same side
length as Q.
   Lastly, we call a collection of cubes “almost-disjoint” if they have disjoint interiors. Such collec-
                                  n,m
tions arise in the definition of H∞   .

2.2. Metric derivatives. Let X be a metric space and f : Rd → X a 1-Lipschitz function. We will
use results from [5], which rely on results and notation from [2], which were in turn inspired by the
idea of metric differentiability in [15].
  For a cube Q ⊆ Rd let
                                      1
                      mdf (Q) :=           inf sup |d(f (x), f (y)) − kx − yk| ,
                                   side(Q) k·k x,y∈Q

where the infimum is taken over all seminorms k · k on Rd . If the function f is understood, we will
simply write md(Q). The quantity mdf (Q) measures how well the pullback of the distance in X
under f can be approximated by a seminorm in Q. For metric space valued functions, it serves as a
replacement for measuring “deviation from linearity”. This quantity is appealing because of the result
of [2], which is a quantitative differentiation result for Lipschitz mappings into metric spaces:
Theorem 2.1 ([2], Theorem 1.1). Let X be a metric space and f : Rd → X a 1-Lipschitz function.
Let  > 0 and C0 > 0. Then
                           X
                              {|Q| : Q ∈ ∆, mdf (C0 Q) > } ≤ C,d .

The constant C,d depends only on , C0 , and d but not on the space X or the function f .
   Here |Q| refers to the d-dimensional Lebesgue measure of Q. While we do not use Theorem 2.1
directly below, it is behind the proof of Lemma 5.1 from [5].
   For a cube Q, we let k · kQ denote a seminorm that gives rise to the infimum in the definition above
of md (repressing f in the notation). The existence of a minimizer follows from the observation that
the norm is determined by its unit ball, and such sets are compact under the Hausdorff metric.

2.3. Content, measure, and variations. We use |E| to denote the Lebesgue measure of a subset E
of some Euclidean space, with the dimension understood from context.
        LOWER BOUNDS ON MAPPING CONTENT AND QUANTITATIVE FACTORIZATION THROUGH TREES                      9

                                                                           k
  For a subset A of a metric space X, the k-dimensional Hausdorff content H∞ (A) is a well-used
notion (see, e.g., [11, Chapter 8]) and is defined as follows:
                                                     X
                                        k
                                      H∞  (A) = inf       diam(U )k ,
                                                      U ∈U

where the infimum is taken over all open covers U of A. (Small modifications of the definition, e.g.
                                                                                          k
to use covers by balls or arbitrary sets, yield comparable quantities.) The quantity H∞       is countably
sub-additive, but not in general a measure.
                                        n,m
   The notion of mapping content H∞         was defined above in Definition 1.4. As discussed in [1, 5],
H∞ serves in some sense as a “coarse” substitute for the L1 -norm of the n-dimensional Jacobian of
   n,m

f.
   In [5, Section 1.4.2], a variation of mapping content was defined that uses arbitrary sets in the cover,
rather than dyadic cubes.
                                                  X
                               n,m                     n
(2.1)                        Ĥ∞   (f, A) = inf       H∞ (f (Si ))diam(Si )m ,
                                                  i

where the infimum is over all countable covers {Si } of A by arbitrary subsets of Q0 . It is immediately
clear that
                                       n,m              n,m
(2.2)                                Ĥ∞   (f, A) .n,m H∞   (f, A),
   As discussed in [5], we do not know if the reverse inequality holds in (2.2). We do however know
          n,m                  n,m
that if Ĥ∞   (f, A) = 0 then H∞   (f, A) = 0. Indeed we have the following more quantitative state-
ment.
Theorem 2.2 (Corollary E of [5]). For each δ > 0, there is a δ 0 > 0 with the following property:
  If f : Q0 → X is a 1-Lipschitz mapping into a metric space, and A ⊆ Q0 has
                                             n,m
                                            H∞   (f, A) ≥ δ,
then
                                           n,m
                                         Ĥ∞   (f, A) ≥ δ 0 .
The number δ 0 depends only on δ, n, and m.

                                    3. FACTS ABOUT SEMINORMS
  Here we collect some lemmas about seminorms that we need, the main goal being Lemma 3.2
below.
Lemma 3.1. Let k · k be a seminorm on Rn+m . Then there is a linear map A : Rn+m → Rn+m such
that |Av| ≈ kvk for all v ∈ Rn+m . The implied constant depends only on n, m.
Proof. Let
                            V = (ker(k · k))⊥ = ({v : kvk = 0})⊥ ,
a subspace of Rn+m with some dimension k ∈ {0, . . . , n + m}.
10                                    GUY C. DAVID AND RAANAN SCHUL

   Let A0 : Rn+m → Rn+m be the orthogonal projection onto V . Notice that kA0 wk = kwk for all
w ∈ Rn+m , and that k · k is a a norm when restricted to V .
   Let K ⊂ V be the unit ball of k · k. A theorem of F. John says (see e.g. [3]) that there is an
ellipsoid E ⊂ K and such that K ⊂ kE, where k is the dimension of V . Let T be the linear map
taking E to the unit ball of Rk , viewed as embedded in Rn+m . Then for any unit vector v ∈ V we
have 1 ≤ |T (v)| ≤ k, and thus, setting A = T ◦ A0 we have for all w ∈ Rn+m that kwk = kA0 wk ≤
|Aw| ≤ kkA0 wk = kkwk. Since k ≤ n + m this completes the proof.                               
  The following fact about seminorms is now a consequence of Lemma 3.1 and the singular value
decomposition of matrices.
Lemma 3.2. Let k · k be a seminorm on Rn+m . Suppose that there is an n-dimensional subspace
P ⊆ Rn+m and a constant δ > 0 such that
                                          kvk ≥ δ|v| for all v ∈ P.
     Then there is an orthonormal basis {v1 , . . . , vn+m } of Rn+m such that
                                               n+m
                                               X                  n
                                                                  X
                                                     ai vi & δ          |ai |
                                               i=1                i=1
for all choices of a1 , . . . , an+m in R. The implied constant depends only on n, m.
Proof. Let A : Rn+m → Rn+m be as in Lemma 3.1.
  Let A = U SV ∗ denote the singular value decomposition of A, with singular values σ1 ≥ · · · ≥
σn+m . Thus, U and V ∗ are orthogonal (n+m)×(n+m) matrices and S is a diagonal (n+m)×(n+m)
matrix with the singular values along the diagonal. The max-min characterization of singular values
says that the nth largest singular value, σn , can be computed by
                                                  |Ax|                    kxk
                            σn = max min                & max min             ,
                                  dim(T )=n 06=x∈T |x|   dim(T )=n 06=x∈T |x|

where the maximum is over all subspaces T of dimension n in Rn+m .
  Taking T = P , we obtain
                                                   σn & δ > 0,
with implied constant depending only on n, m.
  For i = 1, . . . , n + m, let vi = (V ∗ )−1 (ei ), where {ei } is the standard basis of Rn+m . Then for any
choice of a1 , . . . , an+m in R, we have
                                        n+m                  n+m
                                                                         !
                                         X                   X
                                              ai vi & A            ai vi
                                         i=1                      i=1
                                                           n+m
                                                           X
                                                       =          ai Sei
                                                            i=1
                                                            X n
                                                       &δ         |ai |,
                                                            i=1
        LOWER BOUNDS ON MAPPING CONTENT AND QUANTITATIVE FACTORIZATION THROUGH TREES                        11

with implied constants depending only on n and m.                                                           

                             4. L OWER BOUNDS FOR MAPPING CONTENT
  This section is devoted to the proof of Theorem C.

4.1. A result of Kinneberg. We describe here the set-up of Kinneberg [14, Section 4] which we
require.
   Let g : [0, 1]d → X be a continuous map into a metric space. Let {Ui }i∈I be an open cover of
g([0, 1]d ). A “chain” of open sets from this collection is a finite sequence Ui1 , Ui2 , . . . , UiT such that
consecutive sets intersect. We say that the chain connects two subsets E, F ⊆ g([0, 1]d ) if E intersects
Ui1 and F intersects UiT .
   For each 1 ≤ k ≤ d, let
                                            wk : I → [0, ∞)
be a “weight function” defined on the sets of the cover.
  For subsets E, F ⊆ g([0, 1]d ), their “combinatorial distance” with respect to the above choices is
defined as
                                                         T
                                                         X
                                   distwk (E, F ) = inf    wk (it ),
                                                            t=1
where the infimum is taken over all chains Ui1 , . . . , UiT connecting E to F .
  Proposition 4.1 of [14] is then the following:
Proposition 4.1 (Kinneberg [14]). For any continuous g : [0, 1]d → X and any open cover {Ui }I and
weight functions wk as defined above, we have
                                  d
                                           !    d
                            X Y                Y
(4.1)                                wk (i) ≥     distwk (g(Fk ), g(Fk0 )).
                               i∈I   k=1             k=1

  Recall that {Fk , Fk0 } denote opposite faces of the boundary of the unit cube, as defined in (1.1).

4.2. The proof of Theorem C.
Proof of Theorem C. We will prove the second statement (1.3) of Theorem C, and then indicate the
minor modifications needed to obtain the first statement (1.2).
  Let f be as in the statement of the theorem. Let {Si }i∈I be an arbitrary cover of Q0 by sets Si . For
each i ∈ I, let {Uji }j∈Ji be an arbitrary open cover of f (Si ). Fix η > 0 arbitrary.
  For each i ∈ I and j ∈ Ji , let
                                Vji = Uji × Nη (Projy (Si )) ⊆ Y × [0, 1]m .
Here Projy denotes the map (x, y) 7→ y from [0, 1]n+m to [0, 1]m , and Nη (·) denotes the open η-
neighborhood of a set in [0, 1]m . The purpose of taking the neighborhood Nη in [0, 1]m is just to
ensure that each set Vji is open.
12                                      GUY C. DAVID AND RAANAN SCHUL

     We now define weights wk (i, j) ∈ [0, ∞) for 1 ≤ k ≤ n + m, i ∈ I, and j ∈ Ji .
                                      (
                                        diam(Uji )       1≤k≤n
                         wk (i, j) =
                                        diam(Si ) + 2η n + 1 ≤ k ≤ n + m
We will apply Theorem 4.1 to the function h : Q0 → Y × [0, 1]m defined by h(x, y) = (f (x, y), y). We
equip Y ×[0, 1]m with the metric dY ×[0,1]m defined as dY ×[0,1]m ((p, t), (q, s)) = max{dY (p, q), |t−s|}.
In this application, the open cover of Theorem 4.1 will be {Vji }, and the weights wk (i, j) will be as
defined above. The left-hand side of (4.1) is then
                                                                   !
                  X X n+m  Y               X X
(4.2)                          wk (i, j) =           diam(Uji )n (diam(Si ) + 2η)m .
                    i∈I j∈JI k=1                  i∈I    j∈Ji

After taking the infimum over all choices of {Si }, {Uji }, and η, this yields exactly Ĥ∞    n,m
                                                                                                  (f, Q0 ).
  We now lower bound the right-hand side of (4.1). First, for 1 ≤ k ≤ n, we have
                                              X
              distwk (h(Fk ), h(Fk0 )) = inf{   wk (Vjitt ) : {Vjitt } connects h(Fk ), h(Fk0 )}
                                                   t
                                                  X
                                        = inf{          diam(Uji ) : {Vjitt } connects h(Fk ), h(Fk0 )}
                                                   t
                                              X
                                        ≥ inf{  diam(Uji ) : {Ujitt } connects f (Fk ), f (Fk0 )}
                                                   t
                                        ≥ distY (f (Fk ), f (Fk0 )).
     Next, consider n + 1 ≤ k ≤ n + m. Let
                           A = {(y1 , . . . , yk−n−1 , 0, yk−n+1 , . . . , ym } ⊆ [0, 1]m
and
                           B = {(y1 , . . . , yk−n−1 , 1, yk−n+1 , . . . , ym } ⊆ [0, 1]m .
We then have
                                            X
          distwk (h(Fk ), h(Fk0 )) = inf{       wk (Vjitt ) : {Vjitt } connects h(Fk ), h(Fk0 )}
                                            t
                                            X
                                   = inf{       (diam(Si ) + 2η) : {Vjitt } connects h(Fk ), h(Fk0 )}
                                            t
                                         X
                                   ≥ inf{ (diam(Si ) + 2η) : {Nη (Projk (Si ))} connects A, B}
                                            t
                                   ≥1
It follows that the right-hand side of (4.1) is bounded below by
                                            n
                                            Y
                                                  distY (f (Fk ), f (Fk0 )),
                                            k=1
       LOWER BOUNDS ON MAPPING CONTENT AND QUANTITATIVE FACTORIZATION THROUGH TREES                      13

independently of the choice of sets {Si }, open sets {Uji }, and η > 0. Taking the infimum over all these
choices, we obtain (1.3).
   The proof of (1.2) is the same, with the following minor modifications: The sets Si are replaced
by almost-disjoint dyadic cubes Qi . The role of the open sets Uij and parameter η > 0 remain the
same. The weight wk (i, j) is the same as before if 1 ≤ k ≤ n and changes to side(Qi ) + 2η if
n + 1 ≤ k ≤ n + m.
   With these modifications, taking the infimum over all collections {Qi }, {Uji }, and parameters η > 0
                               n,m
in the analog of (4.2) yields H∞   (f, Q0 ), and the calculations with the modified weights wk (i, j) yield
the same lower bound.                                                                                    
  Theorem C will enter the proof of Theorem D through the following corollary.
Corollary 4.2. Let f : Q0 → Y be 1-Lipschitz and c, η > 0. Let Q ⊆ Q0 be a cube, and let k · k be a
seminorm such that
                      |d(f (x), f (y)) − kx − yk| < ηside(3Q) for all x, y ∈ 3Q.
  Suppose that there is an n-plane P ⊆ Rn+m such that kvk ≥ c|v| for all v ∈ P .
  If η is sufficiently small, depending only on n, m, c, then
                                            n,m
                                           H∞   (f, Q) & |Q|,
with implied constant depending only on n, m, and c.
Proof. Let v1 , . . . , vn+m be an orthonormal basis of Rn+m “adapted” to k · k, as provided by Lemma
3.2. Let Q0 ⊆ Q be a rotated cube with side(Q0 ) ≈n,m side(Q) oriented along the axes v1 , . . . , vn+m .
Let {(Fk , Fk0 )}n+m                                        0
                 k=1 denote the pairs of opposite faces of Q .
  Let 1 ≤ k ≤ n and let x ∈ Fk , x0 ∈ Fk0 . Let v = x0 − x. Writing v = n+m
                                                                          P
                                                                              i=1 ai vi in the new basis,
we have ak & side(Q). By choice of seminorm,
                                  d(f (x), f (x0 )) ≥ kvk − 3ηside(Q).
By Lemma 3.2, kvk & c|ak | & cside(Q), with implied constant depending only on n, m. Thus, if η is
chosen sufficiently small depending on n, m, and c, then d(f (x), f (x0 )) is bounded below away from
zero by aside(Q), for some constant a depending only on n, m, and c.
  This proves that
                           dist(f (Fk ), f (Fk0 )) ≥ aside(Q) for 1 ≤ k ≤ n,
and therefore by statement (1.3) of Theorem C (rescaled and rotated to apply to Q0 ) that
                                            n,m
                                          Ĥ∞   (f, Q0 ) & |Q0 |,
with implied constant depending on n, m, and c.
  Therefore, we have
                 n,m
                H∞                   n,m
                     (f, Q0 ) &n,m Ĥ∞                n,m
                                         (f, Q0 ) ≥ Ĥ∞   (f, Q0 ) &n,m,c |Q0 | &n,m |Q|.
                                                                                                        
14                                    GUY C. DAVID AND RAANAN SCHUL

                          5. Z ERO MAPPING CONTENT PASSES TO THE LIMIT
   This section is devoted to the proof of Theorem D. We begin with some lemmas. The first is Lemma
7.3 of [5] (stated in a slightly different way).
Lemma 5.1. Given δ > 0, there is a constant c > 0, depending only on n, m, and δ, with the following
property.
  Let Q0 = [0, 1]n+m and let f : Q0 → Y be 1-Lipschitz. Suppose that H∞   n,m
                                                                              (f, Q0 ) = δ > 0 and
η > 0. Then there is a cube Q ⊆ Q0 such that
                                                mdf (3Q) < η
and an n-plane P in Rn+m such that
(5.1)                                    kvkQ ≥ c|v| for all v ∈ P.
Moreover, the size of the cube Q can be bounded below by a constant depending only on n, m, δ, and
η.
Remark 5.2. In fact, the proof in [5] shows that P can be chosen to be a coordinate plane, though we
do not need this here.
Proof of Theorem D. Let {fi : Q0 → Yi } and f : Q0 → Y be as in the statement of Theorem D.
                        n,m                                      n,m
  Suppose first that H∞     (f, Q0 ) = δ > 0; we will show that H∞   (fi , Q0 ) → 0.
  Let c > 0, depending on δ, n, m, be as in Lemma 5.1. Let η be chosen sufficiently small, depending
on n, m, c, as required by Corollary 4.2.
  By Lemma 5.1, we may find a cube Q ⊆ Q0 such that
                                              mdf (3Q) < η/10
and such that there is an n-plane P as in (5.1), with respect to a seminorm k · kQ on Rn+m such that
                                                          η
                      |d(f (x), f (y)) − kx − ykQ | < side(3Q) for all x, y ∈ 3Q.
                                                        10
                                                         η
   Choose i0 sufficiently large so that dist(fi , f ) < 10 side(Q) for all i ≥ i0 . The same seminorm k · kQ
satisfies
                                                    3η
               |d(fi (x), fi (y)) − kx − ykQ | < side(3Q) for all x, y ∈ 3Q and i ≥ i0
                                                    10
It follows from Corollary 4.2 that
                                            n,m
                                          H∞    (fi , Q) &n,m,δ |Q|
                                                                          n,m
for all i sufficiently large, which contradicts the assumption that H∞        (fi , Q0 ) → 0.
   For the converse statement, we continue to assume that dist(fi , f ) → 0, but now we suppose that
  n,m                           n,m
H∞    (f, Q0 ) = 0 and that H∞      (fi , Q0 ) does not tend to zero. In that case, passing to a subsequence
                                                                                          n,m
(which we rename {fi } to keep the notation the same) yields δ > 0 such that H∞               (fi , Q0 ) ≥ δ > 0.
Exactly as before, we set c = c(δ, n, m) > 0 as in Lemma 5.1 and η = η(n, m, c) sufficiently small as
required by Corollary 4.2.
        LOWER BOUNDS ON MAPPING CONTENT AND QUANTITATIVE FACTORIZATION THROUGH TREES                    15

    It follows that for each i, there is a dyadic cube Qi ⊆ Q0 and an n-plane Pi as in (5.1), with respect
to a seminorm k · ki on Rn+m such that
                                                        η
                      |d(fi (x), fi (y)) − kx − yki | < side(3Qi ) for all x, y ∈ 3Qi .
                                                       10
Moreover, Lemma 5.1 guarantees that side(Q) ≥ s0 , for some s0 depending only on n, m, δ, η, and
hence n, m, δ.
    Choose any i sufficiently large so that dist(f, fi ) < ηs0 /10 ≤ ηside(Qi )/10. The same seminorm
k · ki satisfies
                                                   3η
                 |d(f (x), f (y)) − kx − yki | < side(3Q) for all x, y ∈ 3Qi and i ≥ i0
                                                   10
It therefore again follows from Corollary 4.2 that
                              n,m             n,m
                             H∞   (f, Q0 ) ≥ H∞   (f, Qi ) &n,m,δ |Qi | > 0
                                   n,m
contradicting the assumption that H∞   (f, Q0 ) = 0.
                                                                                                       

                           6. P ROOFS OF T HEOREM B AND T HEOREM A
  In this section, we prove the two approximation theorems, Theorems B and A. The latter will be an
immediate corollary of the former and Theorem 1.8.
  We first need a Gromov-Hausdorff type compactness lemma.
Lemma 6.1. Fix d ∈ N. Let fi : [0, 1]d → Yi be a sequence of 1-Lipschitz mappings onto metric
spaces Yi . Then there is a 1-Lipschitz mapping f : [0, 1]d → Y onto a metric space and a subsequence
{fik } such that
                                           dist(fik , f ) → 0.
Proof. We will first use Gromov’s compactness theorem (see [4, Theorem 7.4.15]) to argue that a
subsequence of the spaces Yi converge in the Gromov-Hausdorff topology. First of all, each Yi has
                                                      √
(6.1)                     diam(Yi ) ≤ diam([0, 1]d ) = d uniformly in i,
as a 1-Lipschitz image of the unit cube. Second of all, for every  > 0, let N (X, ) be the maximal size
of an -separated set in a metric space X. Observing that the pre-image of an -separated set under a
1-Lipschitz map is again -separated, we have
(6.2)                        N (Yi , ) ≤ N ([0, 1]d , ) . −d uniformly in i.
The properties (6.1) and (6.2) of the sequence {Yi } imply that the sequence contains a Gromov-
Hausdorff convergent subsequence, by [4, Theorem 7.4.15]. For convenience, let us continue to label
this subsequence {Yi }.
   We may now find isometric embeddings ιi : Yi → `∞ and a compact subset Y ⊆ `∞ such that
                                          dHaus (ιi (Yi ), Y ) → 0,
where dHaus denotes the Hausdorff distance in `∞ . (See [12, Proposition 2.8].)
16                                   GUY C. DAVID AND RAANAN SCHUL

  By a standard diagonalization argument, we may now extract a subsequence {fik } of our original
sequence and a 1-Lipschitz map f : Q0 → Y such that
                                        sup kιik ◦ fik − f k∞ → 0.
                                        Q0

It follows that
                                             dist(fik , f ) → 0.
                                                                                                        
     We will also use the following simple fact.
Lemma 6.2. Let f : Q0 → Y and φ : Y → Z be 1-Lipschitz maps. Then
                                     n,m                 n,m
                                    H∞   (φ ◦ f, Q0 ) ≤ H∞   (f, Q0 ).
Proof. This follows immediately from the definition of mapping content and the fact that
                                       n               n
                                      H∞ (φ(f (Q))) ≤ H∞ (f (Q))
for every cube Q.                                                                                       
Proof Theorem B. We begin with the first statement in the theorem: small mapping content implies
close to factoring through a tree. Suppose that the first statement in the theorem were false. There
would then be an  > 0 and a sequence fi : Q0 → `∞ of 1-Lipschitz maps such that
                                              n,m
                                             H∞   (fi , Q0 ) → 0
but
(6.3)                                        sup kfi − gk∞ ≥ 
                                             Q0

for all i and all 1-Lipschitz maps g : Q0 → `∞ with H∞
                                                     n,m
                                                         (g, Q0 ) = 0.
   By Lemma 6.1, there is a 1-Lipschitz map f from Q0 onto a metric space Y such that
                                              dist(fi , f ) → 0.
                           n,m
By Theorem D, we have H∞       (f, Q0 ) = 0.
  Choose i large such that dist(fi , f ) < , and write Yi = fi (Q0 ). There are isometric embeddings
                                                  ι : Yi → `∞
and
                                                  ι0 : Y → `∞
such that
                                        sup kι ◦ fi − ι0 ◦ f k∞ < .
                                        Q0

   Let j : ι(Yi ) → Yi ⊆ ` be the inverse of ι. We may extend j to a 1-Lipschitz map from `∞ to
                            ∞

itself. Let g = j ◦ ι0 ◦ f . Note that, like f , g is a 1-Lipschitz map with H∞
                                                                              n,m
                                                                                  (g, Q0 ) = 0, by Lemma
6.2.
        LOWER BOUNDS ON MAPPING CONTENT AND QUANTITATIVE FACTORIZATION THROUGH TREES                          17

  In addition,
                              sup kfi − gk∞ = sup kj ◦ ι ◦ fi − j ◦ ι0 ◦ f k∞
                              Q0                    Q0

                                                 ≤ sup kι ◦ fi − ι0 ◦ f k∞
                                                    Q0
                                                 <
This contradicts (6.3) and so completes the proof of the first half of Theorem B.
   We now consider the second, converse statement. Suppose that the second statement in the theorem
were false. There would then be an  > 0 and two sequences fi , gi : Q0 → `∞ of 1-Lipschitz maps
such that
      • supQ0 kfi − gi k∞ → 0,
      • Hn,m (gi , Q0 ) = 0 for each i, and
          n,m
      • H∞      (fi , Q0 ) ≥  for each i and some fixed  > 0.
By passing to a subsequence, we may again assume that there is a 1-Lipschitz map f : Q0 → Y such
that dist(fi , f ) → 0.
   There are isometric embeddings ιi : fi (Q0 ) → `∞ , ι : f (Q0 ) → `∞ such that
                                            sup kιi ◦ fi − ι ◦ f k.
                                             Q0

As before, we may extend ιi and ι to be 1-Lipschitz maps defined on all of `∞ . Let j be the inverse of
ι|f (Q0 ) , extended to be a 1-Lipschitz map on `∞ .
   It follows that
               sup kf − j ◦ ιi ◦ gi k∞ = sup kj ◦ ι ◦ f − j ◦ ιi ◦ gi k∞
                 Q0                         Q0

                                        ≤ sup kι ◦ f − ιi ◦ gi k∞
                                            Q0

                                        ≤ sup kι ◦ f − ιi ◦ fi k∞ + sup kιi ◦ fi − ιi ◦ gi k∞
                                            Q0                          Q0

                                        ≤ sup kι ◦ f − ιi ◦ fi k∞ + sup kfi − gi k∞
                                            Q0                          Q0
                                        →0
                                             n,m
Therefore, dist(f, j ◦ ιi ◦ gi ) → 0. Since H∞   (gi , Q0 ) = 0 for each i, the same holds for ιi ◦ gi by
                                               n,m
Lemma 6.2. It follows from Theorem D that H∞       (f, Q0 ) = 0.
                                                       n,m
  Again by Theorem D, we must therefore have H∞            (fi , Q0 ) → 0, but this contradicts one of the
defining properties of fi .                                                                             
Proof of Theorem A. The theorem now follows immediately from Theorem B and Theorem 1.8.                       

                                                  R EFERENCES
 [1] Jonas Azzam and Raanan Schul. Hard Sard: quantitative implicit function and extension theorems for Lipschitz
     maps. Geom. Funct. Anal., 22(5):1062–1123, 2012.
18                                       GUY C. DAVID AND RAANAN SCHUL

 [2] Jonas Azzam and Raanan Schul. A quantitative metric differentiation theorem. Proc. Amer. Math. Soc., 142(4):1351–
     1357, 2014.
 [3] Keith Ball. Ellipsoids of maximal volume in convex bodies. Geometriae Dedicata, 41(2):241–250, 1992.
 [4] Dmitri Burago, Yuri Burago, and Sergei Ivanov. A course in metric geometry, volume 33. American Mathematical
     Soc., 2001.
 [5] Guy C. David and Raanan Schul. Quantitative decompositions of Lipschitz mappings into metric spaces. arXiv
     preprint arXiv:2002.10318, 2020.
 [6] Behnam Esmayli and Piotr Hajłasz. Lipschitz mappings, metric differentiability, and factorization through metric
     trees. arXiv preprint arXiv:2106.15763, 2021.
 [7] Behnam Esmayli and Piotr Hajłasz. The coarea inequality. arXiv preprint arXiv:2006.00419, 2020.
 [8] H. Federer. Geometric measure theory. Die Grundlehren der mathematischen Wissenschaften, Band 153. Springer-
     Verlag New York Inc., New York, 1969.
 [9] P. Goldstein, P. Hajłasz, and P. Pankka. Topologically nontrivial counterexamples to Sard’s theorem. International
     Mathematics Research Notices, 08 2018. rny179.
[10] P. Hajł asz and S. Zimmerman. An implicit function theorem for Lipschitz mappings into metric space. Indiana Univ.
     Math. J., 69(1):205–228, 2020.
[11] J. Heinonen. Lectures on analysis on metric spaces. Universitext. Springer-Verlag, New York, 2001.
[12] J. Heinonen. Geometric embeddings of metric spaces. Number 90. University of Jyväskylä, 2003.
[13] R. Kaufman. A singular map of a cube onto a square. J. Differential Geom., 14(4):593–594 (1981), 1979.
[14] Kyle Kinneberg. Discrete length-volume inequalities and lower volume bounds in metric spaces. Mathematische
     Zeitschrift, 282(3-4):747–768, 2016.
[15] B. Kirchheim. Rectifiable metric spaces: local structure and regularity of the Hausdorff measure. Proc. Amer. Math.
     Soc., 121(1):113–123, 1994.
[16] Stefan Wenger and Robert Young. Lipschitz homotopy groups of the Heisenberg groups. Geom. Funct. Anal.,
     24(1):387–402, 2014.

     D EPARTMENT OF M ATHEMATICAL S CIENCES , BALL S TATE U NIVERSITY, M UNCIE , IN 47306
     Email address: gcdavid@bsu.edu

     D EPARTMENT OF M ATHEMATICS , S TONY B ROOK U NIVERSITY , S TONY B ROOK , NY 11794-3651
     Email address: schul@math.sunysb.edu
