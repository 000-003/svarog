---
titre: Deep-Learning-Cybersecurity-Applications
categorie: securite-avec-l-ia
source: Deep-Learning-Cybersecurity-Applications.pdf
taille: 2970 Ko
Pages:           28
convertis_le: 2026-07-15 03:07:15
---

Electronic Descriptors for Supervised
                                                                        Spectroscopic Predictions




arXiv:2205.12074v2 [cond-mat.mtrl-sci] 18 Oct 2022
                                                     Carlos Manuel de Armas-Morejón,∗,† Luis A. Montero-Cabrera,∗,† Angel Rubio,∗,‡

                                                                                and Joaquim Jornet-Somoza∗,¶,‡

                                                     †Laboratorio de Química Computacional y Teórica, Facultad de Química, Universidad de
                                                                               La Habana, 10400. La Habana, Cuba.
                                                     ‡Theory Department, Max Planck Institute for the Structure and Dynamics of Matter and
                                                     Center for Free-Electron Laser Science, Luruper Chaussee 149, 22761 Hamburg, Germany
                                                       ¶Nano-Bio Spectroscopy Group, Departamento de Polímeros y Materiales Avanzados:
                                                         Fisica, Química y Tecnología, Universidad del País Vasco UPV/EHU- 20018 San
                                                                                          Sebastián, Spain.

                                                            E-mail: carlosdearmasm@gmail.com; lmc@fq.uh.cu; angel.rubio@mpsd.mpg.de;
                                                                                      j.jornet.somoza@gmail.com


                                                                                              Abstract

                                                            Spectroscopic properties of molecules holds great importance for the description of

                                                         the molecular response under the effect of an UV/Vis electromagnetic radiation. Com-

                                                         putationally expensive ab initio (e.g. MultiConfigurational SCF, Coupled Cluster) or

                                                         TDDFT methods are commonly used by the quantum chemistry community to compute

                                                         these properties. In this work, we propose a (supervised) Machine Learning approach to

                                                         model the absorption spectra of organic molecules. Several supervised ML methods have

                                                         been tested such as Kernel Ridge Regression (KRR), Multiperceptron Neural Networs

                                                         (MLP) and Convolutional Neural Networks. 1,2 The use of only geometrical descriptors

                                                                                                   1
      (e.g. Coulomb Matrix) proved to be insufficient for an accurate training. 1 Inspired on

      the TDDFT theory, we propose to use a set of electronic descriptors obtained from

      low-cost DFT methods: orbital energy differences (∆ia = a − i ), transition dipole

      moment between occupied and unoccupied Kohn-Sham orbitals (hφi |r|φa i) and charge-

      transfer character of mono-excitations (Ria ). We demonstrate that with this electronic

      descriptors and the use of Neural Networks we can predict not only a density of excited

      states, but also getting very good estimation of the absorption spectrum and charge-

      transfer character of the electronic excited states, reaching results close to the chemical

      accuracy ( ∼ 2 kcal/mol or ∼ 0.1 eV).



1     Introduction
    The absorption spectra hold great importance for discovering photo-electric features in
material science. The design of new photo-sensitive devices and materials for the energy
industry as well as healthcare became a hot topic in the last decades. The increase of the
experimental and ab-initio theoretical databases 1,3 on materials pushed forward a new way
for their discovery and design, but usually they do not incorporate all the required spectro-
scopic information. Then, researchers rely on quantum mechanics techniques, usually Time-
Dependent Density Functional Theory (TDDFT) 4,5 or multiconfigurational wave-function
methods, 6 for an accurate prediction of properties and characterization. However, these
type of calculation are usually complex to perform and to understand for non trained re-
searchers, particularly when trying to get reliable predictions of absorption spectra from an
initial selection within several candidates.
    Recently, Machine Learning (ML) algorithms have attracted the interest of the re-
search community because the plauseible results obtained predicting materials properties
with good accuracy. 1,7 ML algorithms have been used, for example, for property classifi-
cations and group discovery, 8–10 as well as ground-state material and molecular property
predictions. 7,11–13
    A profound research on several ML methods to be chosen, such as supervised or un-

                                                  2
supervised models, kernel regression methods or neural networks, etc, is required for each
type of target property. Moreover, the choice of the appropriate molecular descriptors has
to be made carefully in order to fulfill some desired criteria: 1) simplicity: must be easy
to produce, 2) representability: must contain the required information correlated to the
target property and 3) specificity: must be unique enough to distinguish between different
molecules. 14 Several descriptors have been proposed in the literature with different levels of
applications. 9,15–36,36–45 Ouyang et al. 9 propose also the SISSO method for construct these
molecular or material descriptors base on algebraic combinations of atomic properties.
   Several attempts have been made to predict theoretical spectroscopic properties for
molecules 1,13 and materials. 12,14,15,46 The seminal work done by Ramakrishnan et al. 1 pro-
posed a kernel ridge regression model that can predict the first excited state with good results.
Besides they proposed a method called ∆M L for the estimation of the shift between two
databases obtained using different Exchange-Correlation (XC) functionals. In that work, the
authors used the so called Coulomb Matrix 7 as a geometrical descriptor, which has gained
notoriety because of its low computational requirements and its good performance for pre-
dicting molecular properties. 1,2 However, it proved to be insufficient for the proper prediction
of the transition probability. 1 In a recent work, Westermayr et al. found a machine learning
model based on the use of a complex Neural Network that using many conformers of the
same molecule as a training set can be used to accurately predict its absorption spectra. 47
   In this work, we propose for the first time the use of some calculated electronic properties
in order to well characterize the spectroscopic fingerprint of small molecules. By using
a simple Convolutional Neural Network model trained by low-cost theoretical electronic
calculations obtained from a 21k molecular database we can predict excitation energies with
the corresponding charge transfer character and oscillator strength of small molecules. The
results presented in this paper are obtained by employing electronic descriptors from ground-
state DFT calculations using a LDA XC-functional to predict the absorption spectra at a
TDDFT level using the PBE0 hybrid XC-functional. The validity of the selected model is


                                               3
contrasted with different Neural Network schemes, and the limitations are described on the
base of obtained results.

1.1    Molecular database and Descriptor Selection.

In this work, we use a subset of the GDB-8 molecular database also used by Ramakrishnan
et al. 1,3,48 It consists of 21k small organic molecules with relaxed geometries as computed by
using DFT at the B3LYP|6-31(2df,p) level. The selected molecules contain up to 8 carbon
(C), oxygen (O), nitrogen (N) and/or fluor (F) atoms, being the number of Hydrogen atoms
the required to make neutral the molecular charges. Hereon we will refer it as the 8CONF
database.
   Although the Sorted Coulomb Matrix and its variants have previously shown good results
for the prediction of excitation energy levels and density of states, 1 the use of only geomet-
rical molecular descriptors proved to be insufficient for the correct prediction of transition
moments or oscillator strengths.
   For that reason, we propose to use an electronic molecular descriptor from low-cost the-
oretical calculations (ground-state LDA) to predict accurate spectroscopic properties com-
puted at TDDFT level with an hybrid exchange-correlation functional (TDDFT-PBE0).
   The choice of the electronic descriptor has been made regarding the linear-response
time-dependent DFT formulation (LR-TDDFT). 4,5 This approach aims to solve the time-
dependent Shrödinger equation,


                                        ∂Ψ (t)
                       Ĥ(t)Ψ (t) = i          ,   Ĥ(t) = T̂ + V̂ee + V̂ext (t)           (1)
                                         ∂t

   where Ĥ is the system Hamiltonian composed by a kinetic part (T̂ ), an electron-electron
potential component (V̂ee ), and the all-other type of interaction contained in the time-
dependent external potential term V̂ext (t). Usually, the latter contains the nuclei-electron
and external field interaction.
   In LR-TDDFT the time-dependent evolution of the non-interacting system under an ex-


                                                   4
ternal field is described by the non-interacting density-density response function χs (r, r 0 , ω),

                                                                (0)∗     (0)      (0)∗    (0)
                                      X                        ϕk (r)ϕj (r)ϕj (r 0 )ϕk (r 0 )
             χs (r, r 0 , ω) = lim+         (fk − fj )δσk σj                                    (2)
                             η→0
                                      k,j
                                                                    ω − (j − k ) + iη

   where ϕi stands for a Kohn-Sham orbital, j and fi the respective corresponding en-
ergy and occupation, and δσk σj is a Kronecker delta orbital j and k spin functions.ω is the
frequency of the perturbing external field and η is a positive infinitesimal.
   This function has poles on the excitation energy of the KS system. In order to obtain the
excitation energies of the full interacting system we have to solve the Dyson like equation.
Casida et al. proposed a matrix formulation to solve this equation and he obtained the well-
known Casida’s equation. 49 By solving this equation, the excitation energy levels and oscil-
lator strengths are obtained as a combination of the bi-orbital function Φia (r) = ϕ∗i (r)ϕa (r)
where subindices a and i correspond to unoccupied and occupied states respectively.
   In the present work, we use the excitation energies and oscillator strengths of 15k
molecules computed using the Casida’s equations at the PBE0 functional level in the ground-
state, both to train our ML model and as targets to validate it.
   Let us return to the LR-TDDFT formulation in order to define the descriptors we will use.
The time-evolution of the polarizability function is defined n LR-TDDFT as the dipole-dipole
response function, which in the space of frequencies takes the form,

                                        ∞
                                               (                                      )
                                        X          2Ωn hΨ0 |r̂ν |Ψn ihΨn |r̂λ |Ψ0 i
                          αµλ (ω) =                                                             (3)
                                        n=1
                                                             Ω2n − ω 2

   where, Ψ0 is the ground-state wave-function, Ψn is the n-th excited state wave-function,
Ωn is the excitation energy of the n-th excited state, µ, λ are directions in the space, and r̂ν
is the dipole operator in the ν direction.
   This function has also poles in the excitation energies of the system and the corresponding
oscillation strengths are proportional to the numerator. Therefore, it is then also used to
compute the absorption spectra of molecular systems.


                                                         5
    Based on equation 3 and the use of bi-orbital functions representing monoelectronic
excitations, we propose to use the following electronic descriptors:

   1. Orbital energy difference: ∆ia = a − i .

   2. Kohn-Sham transition moment: µ2ia = |hϕi |r|ϕa i|2

    Nevertheless, the only use of these two properties does not fulfill the desired criteria of
specificity described above. The calculated oscillator strengths depend on orbital overlapping
between unoccupied and occupied states, and are hence proportional to transition dipole
moments. Besides, a work of Guido et al. 19 proposes an easy way to evaluate the charge
transfer character of an excitation by defining a new index, ∆r:

                                               P2
                                               Kia Ria
                                           i,a
                                       ∆r = P 2                                             (4)
                                                Kia
                                                 i,a

                                Ria = |hϕa |r|ϕa i − hϕi |r|ϕi i|.                          (5)

                                       Kia = Xia + Yia                                      (6)

    where intervene the excitation Xia and de-excitation Yia coefficients of the non-Hermitean
solution corresponding to the TD formalism.
    Following that index and knowing that only symmetrically similar mono-excitation con-
tributes to the real excited state (Figure 1), we decided to also include the charge transfer
character of the KS-monoexcitation as a descriptor, as well as the TDDFT charge transfer
index of the excited state as a target property to predict.
    Consequently, in this work we propose the use of the combination of three electronic
descriptors, namely i) ∆ia , ii) µ2ia and iii) Ria , computed at ground-state LDA XC-functional
level and LCAO (LDA), for the twenty lowest-lying mono-electronic transitions to predict
three spectroscopic properties for the first ten excitation: a) excitation energy (ΩI ), b)
oscillator strength (f oscI ) and c) charge transfer character (∆r) at the PBE0 accuracy
level.

                                                6
Figure 1: Example for four selected molecules from the 8CONF of correlation between
orbital energy differences and LR-TDDFT calculated excitation energies ΩLDAI   (First row
from top to down). The second row shows the calculated discrete absorption spectra for
those molecules corresponding to such excitation energies. Transparency is proportional to
the Casida’s coefficient, and color to the charge transfer character.


1.2    Supervised Machine Learning models

In this work we use Neural Networks (NN) because their recognised versatility to find hidden
correlations between properties. We explore different NN models such as the Multi-Layer
Perceptron (MLP) and the Convolution Neural Network (CNN). Each model depends on a
group of internal variables known as hyper-parameters such as the number of hidden layers,
the number of neurons per layer, the number of learning iterations (also known as epochs),
the activation functions and many other. Some of these variables need to be optimised
to fine-tune the NN. Hyper-parameter optimizations hold great importance in the correct
behaviour of the NN. The values can be empirically selected, but the best combination can
be only achieved by a systematic search. Then, we applied a Bayesian Optimization as
implemented in scikit-learn 50 to find the optimal values for the number of hidden layers and



                                             7
the number of epoch.
    Another important issue is how to feed the data to the NN. The flexibility of the NN allows
many configurations for introducing the descriptors into the model. Consider dm,n an element
of the input tensor D, where n is the descriptor property (∆ia , µ2ia or Ria ) and m the con-
sidered a ← i mono-excitatiton label. We used two strategies to introduce our data into the
neural network: (1) The 1D model, where each sample j is described by an array of dimen-
sion 1 where all properties are introduced sequentially: Dj = (∆1 , µ21 , R1 , ..., ∆m , µ2m , Rm );
(2) The 2D model, where descriptor properties for each m mono-excitation is grouped
in then array, since all these properties are required to describe a particular excitation:
Dj = ((∆1 , µ21 , R1 ), ..., (∆m , µ2m , Rm )).
    The use of different properties, units and ranges of magnitude may affect the learning
process. It is always recommended to perform a data pre-processing in order to give the same
weight for all properties and hence to ease the learning process. In this work, we decided to
scale all the data between [0, 1] using the tool MinMaxScaler provided by the preprocessing
package of scikit-learn. 50 Since the range of transition dipole moments is always positive and
presents a high density distribution for values between 0 and 1, we transformed this property
to a logarithmic scale.
    Alongside with the pre-processing methods several NN models have been tested to find
which will best perform for predicting properties. Figure 2 represents the different ML
models tested in this work.

                    MLP-1D                          MLP-2D                      CNN-2D
                       ...                             ...                          ...



                       ...                             ...                          ...



                       ...                             ...                          ...
           Input Hidden Layers   Output     Input Hidden Layers Output   Input Hidden Layers Output


Figure 2: Simplified view of the topology builds on top of Keras 51 and Tensorflow . 52 From
left to right MLP-1D, where the input data is treated independently, MLP-2D and CNN-2D
where the input data is treated as a combination of descriptors in both cases. See text.



                                                       8
   We construct our models using Keras and TensorFlow 51,52 with the hyper-parameters
shown in Table 1 resulting from a Bayesian Optimizations against the accuracy values ob-
tained over the test set. Since the number of hyper-parameters is large, only two of them
have been optimized: 1) the number layers, and 2) the number of epochs. The activation
function, which transforms the values between neurons, has been selected empirically re-
sulting from the use of the eLU 53 and ReLU 54 functions. Both activation functions were
alternated starting with eLU. The full description of the models used in this work can be
found in the Supplementary Information.

Table 1: Relevant hyper-parameters used to build our models. The second and third columns
show the number of Epochs and Hidden Layers, respectively, as optimised for the model
shown in the first column. The fourth column specifies the type of activation function and
properties. For a complete list see Supplementary Information.


       Model Epochs N. Hidden Layers        Activation Function
      MLP-1D  1756         17        eLU/ReLU(negative slope = 0.01) 53,54
      MLP-2D  1419          4        eLU/ReLU(negative slope = 0.01) 53,54
      CNN-2D  1500          2                   eLU/ReLU



   By using this configuration, the training process with 10k molecules as a learning set and
the prediction of 1k molecules from the test set takes ∼ 1528 s for the slowest NN (CNN-2D
model) on a commercial laptop with an Intel® i7 and 12 Gb of RAM.
   Table 2 shows the required times for the training and predicting processes. It is important
here to remark that once the model is trained, the prediction of the spectroscopic properties
are almost instantaneously obtained. Comparing this performance with the arduous task of
solving the complex TDDFT equations shows the potential of using neural networks.
   The learning process is obviously biased by the learning data set. In order to validate the
input data distribution, the optimized model and its uncertainty, Musi et al. proposed to
systematically perform a stability test. 55 The learning data set is validated by repeating the
neural network construction process (training and predicting process) over 10 experiments,
by randomly selecting 10k learning molecules out of 15k PBE0 available calculations. We

                                              9
Table 2: Approximately Training and Predicting times in seconds (s) for each model using
10k molecules and 1k molecules respectively. Even if CNN-2D takes 1521 s to train, which
is the slowest one, the response when predicting the properties is almost instantaneous.


  Model Name Use log        Training Process (s)    Predicting Process (s)   Total Time (s)
   MLP-1D     Yes                   919                      <1                   919
   MLP-2D     Yes                   319                      <1                   319
   CNN-2D     Yes                  1521                      <1                   1522



used 1k of the remaining 3k molecules as control, which will remain unchanged across all
experiments.
   Figure 3 shows the mean average errors (MAE) for the first 10 excited states of 1k 8CONF
small molecules used in the control set. For each state the mean value of the error over the
10 experiments is represented and its standard deviation is depicted as a bar line.




Figure 3: Mean absolute error (MAE) on the prediction of the excited state energies Ω (top),
charge transfer character index ∆r (middle) and transition moments µ2 (down) for 10 low-
laying states averaged over the 10 repetitions of the same ML model. The MAE standard
deviation of those experiments is also represented by the bars amplitude.


   We can see that CNN-2D and MPL-1D models reach errors of the excitation energy
predictions that are close to the chemical accuracy (∼ 0.1 eV). Besides, they can also correctly
predict the charge-transfer character of the low-lying excited state. Notice that Figure 1
shows ∆r property as ranging from 0 to 4 Å. It means that a resulting error smaller being
than 0.50 Å clearly distinguishes between short and long range charge transfer characters.

                                              10
Regarding the transition moment prediction, we see that the models can just fairly predict
the first excitation probability.
    In the following section we discuss the spectroscopic properties obtained using the more
promising models and we will remark their strength and drawbacks.


2     Results and discussion
    As already described above, the main goal of this work is to find an adequate molecular-
electronic descriptor that enables us to obtain accurate spectroscopic properties using ma-
chine learning techniques. From the analysis of accuracy and stability (Figure 3), we see
that CNN-2D and MLP-2D produce the lowest error for predictions. Therefore, we selected
these models to perform a deeper analysis.
    In order to easily visualize the agreement of the models for predicting the optical response
of a molecule we must also look at the absorption spectra. Figure 4 shows some examples of
reconstruction for discrete and broadened absorption spectra (More examples can be found
in the Supplementary Information).

                  (a) CNN-2D                                     (b) MLP-2D




Figure 4: Discrete and broadened excitation spectra obtained with CNN-2D (a) and MLP-
2D (b) for some example molecules contained in the control group. On the X axis are
the calculated excited state energies Ω and on the Y axis appear their oscillator strengths
fI . Green curves represent reconstructed spectra from NN predictions, while the red ones
represent those from PBE0-CASIDA calculations.


                                               11
   The discrete spectra is represented as impulses positioned at the specific excitation en-
ergy of a given state. Their heights are proportional to the calculated oscillator strength.
The shown color of each impulse represents the index for charge transfer character according
the color scales of ∆r at left. It is well known that LDA functionals tend to underestimate
excitation energies between Kohn-Sham’s orbitals when they involve a charge transfer pro-
cess. This is avoided in TDDFT calculations because the consideration of a fraction of the
exact Hartree exchange potential for hybrid functionals, such as PBE0. If we look at the
spectra of C5H9NO, the first excited state energy and nature in Figure 1, that was obtained
with simpler LDA calculation results used for NN learning can be compared with the pre-
dicted results of Figure 4. A switch on the charge-transfer character of the first excited state
appears together with a blue shift of the energy in the prediction. It means that even being
our models fed with rough LDA calculated properties, the learning process appears to add
the effect of the exchange-correlation, being this one of the more time demanding part when
computing spectroscopic properties by TDDFT routines. It could be very significant to save
computational resources and time for excited state predictions of large molecules.
   Besides, the broadened spectra shown in Figure 4 have been reconstructed as a sum
of Gaussians centered at the excitation energy which area is proportional to the oscillator
strength. The broadening factor has been chosen to be 0.15 eV at the half width at the
half maximum (HWHM). We used the cross-correlation between the normalized spectra,
the curve shift and the curve area difference for comparison metrics between reference and
predicted broadened spectra, because, the relevant property in spectroscopy is usually the
relative intensity instead of its absolute value. Our models sometimes have difficulties to
distinguish between closely laying excitations and can produce a switch between states.
However, the broadening procedure enables us to mitigate this error by producing a good
estimation of the continuum absorption spectra.
   Figure 5 shows the distribution of the parameters used to evaluate the obtained broadened
spectra. Both models shows a very good distribution of the cross-correlation values having


                                              12
                  (a) CNN-2D                                      (b) MLP-2D




Figure 5: Distribution of the different metrics used to evaluate the prediction of the broad-
ened spectra: (A, red) cross-correlation, (B, green) area under the curve and (C, blue) curve
shift, for (a) CNN-2D (b) MLP-2D.


most than 93% situated above a value of 0.90. In addition, almost all tests produces an
area under the curve close to the 0 values, which indicates that the number of electrons
is conserved in the prediction. Regarding the shift of the predicted broadened spectra, we
observe that in spite of the fact the great majority presents just a slight shift, both models
tend to produce a small red-shift of the absorption spectra when comparing with the PBE0-
CASIDA results.
   Figure 6 shows the correlation graphics between the predicted values and the reference
for each of the spectroscopic properties analysed in this work. We can see that our models
produce a very good correlation of the excitation energies for all excited states. A better cor-
relation is observed for higher excitation energies, which can be attributed to a higher density
of states found in the database at such frequencies. Regarding the charge-transfer index,
we see that the CNN-2D model produces better correlation for the low-laying states while
it loose this correlation for higher states. It seems that both models hardly reproduce the
proper transition dipole moments, being the CNN-2D model slightly better for the low-lying
states. A possible source of error can be attributed to the diverse distribution of the values
that increases the complexity of the learning process and/or to intrinsic inconsistencies of


                                              13
                                     CNN-2D (a)




                                     MLP-2D (b)




Figure 6: Correlation graphics between predicted and calculated values for best models
(CNN-2D (a) and MLP-2D (b). From left to right are represented: excitation energies (Ω),
charge-transfer coefficients (∆r) and transition moments (µ2 ). The color of points correspond
to the state number as ordered from the lowest energy according the scale at right.


the theoretical calculations of transition dipole moments when Kohn-Sham’s virtual orbitals
are involved. Other tests performed by increasing the size of our learning set including up
to 15k molecules, suggests that enlarging the database can improve the correlation of the
∆r for higher excitations, but just produces an slight improvement on the transition dipole
moments.


3    Conclusions
    The accurate knowledge of the spectroscopic properties of molecules has been of great
interest since long ago for academical as well as industrial sectors. The high computational
cost of the quantum chemistry/physics techniques, mostly for large molecules, and the lack of
an extended experimental database, as well as the increase on the reliability of the machine
learning and artificial intelligence methods, are inviting researchers to apply those techniques
for predicting these physical properties. Nevertheless, the major difficulty usually relies on
finding the proper descriptors being able to correlate with properties of interest.

                                              14
   As mentioned above, the main objective of this work is to find adequate molecular-
electronic descriptors to be used with proper NN models to predict the theoretical absorption
spectra for a group of small organic molecules. We prove that the combination of certain
selected electronic properties (∆ia , Ria , µ2ia ) resulting from low cost ground state LDA
calculations appear as good descriptors for the prediction of such spectroscopic properties
at a higher level of theory (e.g. PBE0 functional). Besides, we demonstrate that a simple
optimised Convolutional Neural Network (CNN-2D) as well as a Multi Layer Perceptron
(MLP-2D) network can learn to supply the exchange correlation correction required for
predictions going from LDA to PBE0 levels of theory.
   Previous works were focused on the prediction of the first excited state, 1 or on the density
of states near to the LUMO 2 by using only geometrical or spacial descriptors. In this work,
we demonstrate the need of an electronic descriptor not only to extend the prediction of the
excitation energies at the chemical accuracy, but also to give information about their charge-
transfer character. Oscillator strength values proved to be the most challenging property for
our models. Although we demonstrate an enhancement on the prediction of the low-laying
excitation probabilities when the training set is augmented, the transition dipole moments
for high energy excitation remained poorly correlated. Different sources of error that can be
addressed for this problem are discussed.
   The natural next step is to provide even more fundamental properties as descriptors to
the Neural Network. However, in progress work reveals that the use of the same proper-
ties coming from unoptimized Linear Combination of Atomic Orbitals (LCAO) calculations,
typically used to begin a ground state calculation, requires a more complex network opti-
mization to overcome the big gap between a LCAO level of theory and that of PBE0 hybrid
functional calculations.
   All data from the calculations done in this work have been stored in the database of
the Novel Material Discovery (NOMAD) project. 56 , and can be downloaded: LDA from
https://dx.doi.org/10.17172/NOMAD/2021.10.18-2 and PBE0 from https://dx.doi.


                                              15
org/10.17172/NOMAD/2021.10.18-3.



Acknowledgement

This work was supported by the European Research Council (ERC-2015-AdG694097), the
Cluster of Excellence ’CUI: Advanced Imaging of Matter’ of the Deutsche Forschungsge-
meinschaft (DFG) - EXC 2056 - project ID 390715994, Grupos Consolidados (IT1249-19)
and the SFB925 "Light induced dynamics and control of correlated quantum systems”. We
kindly recognize the partial support of the project ID PN223LH010-002 "Inteligencia Artifi-
cial Aplicada. Espectroscopía y Bioactividad" of the Cuban Ministry of Science, Technology
and Environment as well as the overall support given to LAMC by the Universidad de La
Habana and the Donostia International Physics Center.



Supporting Information Available

Additional data and NN descriptions.



References

 (1) Ramakrishnan, R.; Hartmann, M.; Tapavicza, E.; von Lilienfeld, O. A. Electronic Spec-
     tra from TDDFT and Machine Learning in Chemical Space. The Journal of Chemical
     Physics 2015, 143, 084111.

 (2) Ghosh, K.; Stuke, A.; Todorović, M.; Jörgensen, P.; Schmidt, M.; Vehtari, A.; Rinke, P.
     Deep Learning Spectroscopy: Neural Networks for Molecular Excitation Spectra. Ad-
     vanced Science 2019, 6, 1801367.

 (3) Ruddigkeit, L.; van Deursen, R.; Blum, L. C.; Reymond, J.-L. Enumeration of 166




                                            16
     Billion Organic Small Molecules in the Chemical Universe Database GDB-17. Journal
     of Chemical Information and Modeling 2012, 52, 2864–2875.

 (4) Marques, M. A. L.; Maitra, N. T.; Nogueira, F. M. S.; Gross, E. K. U.; Rubio, A. Funda-
     mentals of Time-Dependent Density Functional Theory; Physics Editorial Department
     I, 2012.

 (5) Ullrich, C. Time-Dependent Density-Functional Theory: Concepts and Applications;
     Oxford University Press, 2012.

 (6) Szabo, A.; Ostlund, N. S. Modern Quantum Chemistry Introduction to Advanced Elec-
     tronic Structure Theory; Dover Publications, INC, 1996.

 (7) Rupp, M.; Tkatchenko, A.; Müller, K.-R.; von Lilienfeld, O. A. Fast and Accurate
     Modeling of Molecular Atomization Energies with Machine Learning. Phys. Rev. Lett.
     2012, 108, 058301.

 (8) Goldsmith, B. R.; Boley, M.; Vreeken, J.; Ghiringhelli, L. M.; Scheffler, M. Subgroup
     discovery manuscript supporting info. Lecture Notes in Artificial Intelligence 2017,

 (9) Ouyang, R.; Curtarolo, S.; Ahmetcik, E.; Scheffler, M.; Ghiringhelli, L. SISSO: a
     compressed-sensing method for systematically identifying efficient physical models of
     materials properties. Phys. Rev. Materials 2018, 2, 083802.

(10) Goldsmith, B. R.; Boley, M.; Vreeken, J.; Ghiringhelli, L. M.; Scheffler, M. Uncovering
     structure-property relationships of materials by subgroup discovery. New Journal of
     Physics 2017, 19 .

(11) Pilania, G.; Gubernatis, J.; Lookman, T.; et al., Multi-fidelity machine learning models
     for accurate bandgap predictions of solids. Computational Materials Science 2016, 129,
     156–163.




                                             17
(12) Schütt, K.; Tkatchenko, A.; Gastegger, M.; Müller, K.-R. Unifying machine learning
     and quantum chemistrywith a deep neural network for molecular wavefunctions. Nature
     Communications 2019, 10 .

(13) Faber, F. A.; Hutchison, L.; Huang, B.; Gilmer, J.; Schoenholz, S. S.; Vinyals, O.;
     Dahl, G. E.; Kearnes, S.; Riley, P. F.; von Lilienfeld, O. A. Prediction errors of molecular
     machine learning models lower than hybrid DFT error. Journal of Chemical Theory and
     Computation 2017, 13, 5255–5264.

(14) Ghiringhelli, L.; Vybiral, J.; V. Levchenko, S.; Draxl, C.; Scheffler, M. Big Data of
     Materials Science - Critical Role of the Descriptor. Physical Review Letters 2015, 114,
     105503.

(15) De, S.; Bartók, A. P.; Csányic, G.; Ceriotti, M. Comparing molecules and solids across
     structural and alchemical space. Phisycal Chemistry Chemical Physics 2016, 18, 13754–
     13769.

(16) Bartók, A. P.; Kondor, R.; Csányi, G. On representing chemical environments. Physical
     Review B 2013, 87, 184115.

(17) Barto, A. P.; Csányi, G. Gaussian Approximation Potentials: A Brief Tutorial Intro-
     duction. International Journal of Quantum Chemistry 2015, 1051–1057.

(18) Marín, R. M.; Aguirre, N. F.; Daza, E. E. Graph Theoretical Similarity Approach
     To Compare Molecular Electrostatic Potentials. Journal of Chemical Information and
     Modeling 2008, 48, 109–118.

(19) Guido, C. A.; Cortona, P.; Mennucci, B.; Adamo, C. On the Metric of Charge Transfer
     Molecular Excitations: A Simple Chemical Descriptor. Journal of Chemical Theory and
     Computation 2013, 9, 3118–3126, PMID: 26583991.




                                               18
(20) Sadeghi, A.; Ghasemi, S. A.; Schaefer, B.; Mohr, S.; Lill, M. A.; Goedecker, S. Metrics
     for measuring distances in configuration spaces. The Journal of Chemical Physics 2013,
     139, 184118.

(21) Dong, J.; DS, C.; HY, M.; Liu, S.; BC, D.; YH, Y.; NN, W.; AP, L.; WB, Z.; AF, C.
     ChemDes: An integrated web-based platform for molecular descriptor and fingerprint
     computation. J Cheminform 2015, 7, 60.

(22) Huang, B.; von Lilienfeld, O. A. Communication: Understanding molecular represen-
     tations in machine learning: The role of uniqueness and target similarity. The Journal
     of Chemical Physics 2016, 145, 161102.

(23) Collins, C. R.; Gordon, G. J.; von Lilienfeld, O. A.; Yaron, D. J. Constant size de-
     scriptors for accurate machine learning models of molecular properties. The Journal of
     Chemical Physics 2018, 148, 241718.

(24) Sifain, A. E.; Lubbers, N.; Nebgen, B. T.; Smith, J. S.; Lokhov, A. Y.; Isayev, O.;
     Roitberg, A. E.; Barros, K.; Tretiak, S. Discovering a Transferable Charge Assignment
     Model Using Machine Learning. The Journal of Physical Chemistry Letters 2018, 9,
     4495–4501.

(25) Himanen, L.; Jäger, M. O. J.; Eiaki V. Morooka,; Canova, F. F.; Ranawat, Y. S.;
     Gao, D. Z.; Rinke, P.; Foster, A. S. DScribe: Library of Descriptors for Machine Learn-
     ing in Materials Science. Computer Physics Communications 2020, 247, 106949.

(26) Hall, L. H.; Mohney, B.; Kier, L. B. The Electrotopological State: Structure Informa-
     tion at the Atomic Level for Molecular Graphs. Journal of Chemical Information and
     Computer Sciences 1991, 31, 76–82.

(27) Grisafi, A.; Wilkins, D. M.; Csányi, G.; Ceriotti, M. Symmetry-Adapted Machine Learn-
     ing for Tensorial Properties of Atomistic Systems. Physical Review Letters 2018, 120 .


                                            19
(28) Rupp, M.; Ramakrishnan, R.; von Lilienfeld, O. A. Machine Learning for Quantum Me-
     chanical Properties of Atoms in Molecules. The Journal of Physical Chemistry Letters
     2015, 6, 3309–3313.

(29) Huang, B.; Symonds, N. O.; von Lilienfeld, O. A. The fundamentals of quantum ma-
     chine learning. arXiv:1807.04259 2018,

(30) von Lilienfeld, O. A. Quantum Machine Learning in Chemical Compound Space. Com-
     putational Chemistry 2018, 57, 4164–4169.

(31) Artrith, N.; Morawietz, T.; Behler, J. High-dimensional neural-network potentials for
     multicomponent systems: Applications to zinc oxide. Physical Review B 2011, 83,
     153101.

(32) Artrith, N.; Urban, A.; Ceder, G. Efficient and accurate machine-learning interpolation
     of atomic energies in compositions with many species. Physical Review B 2017, 96,
     014114.

(33) Bartók, A. P.; De, S.; Poelking, C.; Bernstein, N.; Kermode, J. R.; Csányi, G.; Ceri-
     otti, M. Machine learning unifies the modeling of materials and molecules. Scientific
     Advance 2017, 3 .

(34) Behle, J. Atom-centered symmetry functions for constructing high-dimensional neural
     network potentials. JOURNAL OF CHEMICAL PHYSICS 2011, 134, 074106.

(35) Behler, J.; Parrinello, M. Generalized Neural-Network Representation of High-
     Dimensional Potential-Energy Surfaces. PHYSICAL REVIEW LETTERS 2007, 98,
     146401.

(36) Bianucci, A. M.; Alessio Micheli, A. S.; Starita, A. Machine Learning Force Fields:
     Construction, Validation, and Outlook. Applied Intelligence 2000, 12, 117–146.




                                            20
(37) Chandrasekaran, A.; Kamal, D.; Batra, R.; Kim, C.; Chen, L.; Ramprasad, R. Solving
     the electronic structure problem with machine learning. Computational Materials 2019,
     22 .

(38) Hughes, Z. E.; Thacker, J. C. R.; Wilson, A. L.; Popelier, P. L. A. Description of Po-
     tential Energy Surfaces of Molecules Using FFLUX Machine Learning Models. Journal
     of Chemical Theory and Computation 2019, 15, 116–126.

(39) Gastegger, M.; Behler, J.; Marquetand, P. Machine Learning Molecular Dynamics for
     the Simulation of Infrared Spectra. arXiv:1705.05907v1 2017,

(40) Huang, B.; Symonds, N. O.; von Lilienfeld, O. A. Quantum Machine Learning in Chem-
     istry and Materials; Springer International Publishing, 2018.

(41) Hu, D.; Xie, Y.; Li, X.; Li, L.; Lan, Z. The Inclusion of Machine Learning Kernel Ridge
     Regression Potential Energy Surfaces in On-the-Fly Nonadiabatic Molecular Dynamics
     Simulation. Journal of Physical Chemistry Letters 2018,

(42) Ramakrishnan, R.; Dral, P. O.; Rupp, M.; von Lilienfeld, O. A. Quantum chemistry
     structures and properties of 134 kilo molecules. Scientific Data 2014, 1, 140022.

(43) Huo, H.; von Matthias Rupp, Unified Representation of Molecules and Crystals for
     Machine Learning. arXiv:1704.06439v3 2018,

(44) Imbalzano, G.; Anelli, A.; Giofré, D.; Klees, S.; Behler, J.; Ceriotti, M. Automatic selec-
     tion of atomic fingerprints and reference configurations for machine-learning potentials.
     JOURNAL OF CHEMICAL PHYSICS 2018, 148, 241730.

(45) Jaeger, S.; Fulle, S.; Turk, S. Mol2vec: Unsupervised Machine Learning Approach with
     Chemical Intuition. J. Chem. Inf. Model 2018, 58, 27–35.

(46) Kennedy, M. C.; Hagan, A. H. Predicting the output from a complex computer code
     when fast approximations are avalible. Biometrika 2000, 87, 13.

                                              21
(47) Westermayr, J.; Marquetand, P. Deep Learning for UV Absorption Spectra with
     SchNarc:    First Steps Towards Transferability in Chemical Compound Space.
     arXiv:2007.07684v1 2020, 153 .

(48) Ramakrishnan, R.; Dral, P. O.; Rupp, M.; von Lilienfeld, O. A. Quantum chemistry
     structures and properties of 134 kilo molecules. Scientific Data 2014, 1, 140022.

(49) Casida, M. E. Time-Dependent Density Functional Response Theory for Molecules.
     ReseachGate 1995,

(50) Szymański, P.; Kajdanowicz, T. scikit-multilearn: A Python library for Multi-Label
     Classification. Journal of Machine Learning Research 2019, 20, 1–22.

(51) Chollet, F.; et al., Keras. https://keras.io, 2015.

(52) Abadi, M.; Agarwal, A.; Barham, P.; Brevdo, E.; Chen, Z.; Citro, C.; Corrado, G. S.;
     Davis, A.; Dean, J.; Devin, M.; Ghemawat, S.; Goodfellow, I.; Harp, A.; Irving, G.;
     Isard, M.; Jia, Y.; Jozefowicz, R.; Kaiser, L.; Kudlur, M.; Levenberg, J.; Mané, D.;
     Monga, R.; Moore, S.; Murray, D.; Olah, C.; Schuster, M.; Shlens, J.; Steiner, B.;
     Sutskever, I.; Talwar, K.; Tucker, P.; Vanhoucke, V.; Vasudevan, V.; Viégas, F.;
     Vinyals, O.; Warden, P.; Wattenberg, M.; Wicke, M.; Yu, Y.; Zheng, X. TensorFlow:
     Large-Scale Machine Learning on Heterogeneous Systems. https://www.tensorflow.org,
     2015; Software available from tensorflow.org.

(53) Clevert, D.-A.; Unterthiner, T.; Hochreiter, S. Fast and Accurate Deep Network Learn-
     ing by Exponential Linear Units (ELUs). ICLR 2016, arXiv:1511.07289v5.

(54) Nair, V.; Hinton, G. E. Rectified Linear Units Improve Restricted Boltzmann Machines.
     Proceedings of the 27 International Conference on Machine Learning 2010,

(55) Musil, F.; Willatt, M. J.; Langovoy, M. A.; Ceriotti, M. Fast and Accurate Uncertainty




                                            22
    Estimation in Chemical Machine Learning. Journal of Chemical Theory and Computa-
    tion 2019, 15, 906–915.

(56) Draxl, C.; Scheffler, M. NOMAD: The FAIR Concept for Big-Data-Driven Materials
    Science. arXiv:1805.05039v1 2018,




                                        23
Graphical TOC Entry




                      24
                                                            Supplementary Information: Electronic
                                                           Descriptor for a Supervised Spectroscopic




arXiv:2205.12074v2 [cond-mat.mtrl-sci] 18 Oct 2022
                                                                                         Prediction

                                                     Carlos Manuel de Armas Morejón,∗,† Luis Montero Cabrera,∗,† Angel Rubio,∗,‡ and

                                                                                   Joaquim Jornet-Somoza∗,¶,‡

                                                      †Laboratorio de Química Computacional y Teórica, Facultad de Química, Universidad de
                                                                                La Habana, 10400. La Habana, Cuba.
                                                     ‡Theory Department, Max Planck Institute for the Structure and Dynamics of Matter and
                                                     Center for Free-Electron Laser Science, Luruper Chaussee 149, 22761 Hamburg, Germany
                                                      ¶Nano-Bio Spectroscopy Group and ETSF Scientific Development Centre, Department of
                                                      Materials Physics, University of the Basque Country, CFM CSIC-UPV/EHU-MPC and
                                                                    DIPC, Tolosa Hiribidea 72, E-20018 Donostia-San Sebastián

                                                             E-mail: carlosdearmasm@gmail.com; lmc@fq.uh.cu; angel.rubio@mpsd.mpg.de;
                                                                                      j.jornet.somoza@gmail.com



                                                     0.1    Description of the Bayesian Optimization

                                                     The number of hidden layers and epochs for each topology to be determine by Bayesian
                                                     Optimization. For epochs we select the values 1, 100, 500, 1000, 1500 and for hidden layer
                                                     the values 1, 2, 5, 10, 20, 30. The combinations of this values form the search space for the
                                                     Bayesian Optimization. Figure 1 shows the hyper-surface resulting of the evaluation of the
                                                     models. The red spots are where the models gives the worst possible results and the blue


                                                                                                  1
areas are where the combination of parameter gives the best possibles results. Those blue
areas point to our selected combinations of hidden-layers and epochs. The metric used was
the Accuracy implemented by Keras.




                               (a) CNN-2D                               (b) MLP-1D




                                                   (c) MLP-2D

Figure 1: Accuracy vs (Hidden-Layers, Epochs) of our models for the Bayesian optimiza-
tion. Using LDA-GS as descriptor and PBE0-CASIDA as target property. In red those
combination where the models gives the worst resultes, in blue the best combination of
hyper-parameters.


   Table 1 shows the rest of hyper-parameter values selected to construct out models. The
model where constructed using Keras with TensorFlow, the names coincides with those
implemented in by the frameworks named before.

  Table 1: List of hyper-parameter for our models and how their values were determine.
      Model          Activation             Number of Neurons per Hidden-layer   Optimizer   Loss Function   Kernel size
     MLP-1D eLU/ReLU(negative slope = 0.01)                60                     Adams          MSE              -
     MLP-2D eLU/ReLU(negative slope = 0.01)                25                     Adams          MSE              -
     CNN-2D          eLU/ReLU                          60 (Filter)                Adams          MSE             20




                                                          2
0.2    Reconstruction of the discrete absorption spectra.

As an example of multiple molecules discrete absorption spectra, Figure 2 shows 20 molecules
for CNN-2D and MLP-2D models. In both cases the function log was used as a pre-possessing
method.




                   (a) CNN-2D                                (b) MLP-2D

Figure 2: Discrete absorption spectra reconstruction. The color scale shows the intensity of
the transition measured by the ∆r metric. Each image shows a molecule, were the upper
reconstruction is the prediction a the lower reconstruction is the reference. The descriptor
used was extracted from LDA-GS and the target properties from PBE0-CASIDA.


   For simplicity Figure 3 show the best, mean and worst spectra reconstruction.




                                             3
                 (a) CNN-2D                                     (b) MLP-2D




Figure 3: Discrete and broadened excitation spectra for the best, mean and worst examples:
(a) CNN-2D (b) MLP-2D. On the X axis are the excites states ω and on the Y axis the
oscillator strengths fI . Green curves represent reconstructed spectra from predictions, while
the red ones represent the reference reconstructed spectra from PBE0-CASIDA calculations.




                                              4
