---
titre: event_driven
categorie: genie-logiciel
source: event_driven.pdf
taille: 1782 Ko
Pages:           13
convertis_le: 2026-07-15 03:07:19
---

Longitudinal Multimodal Transformer
                                               Integrating Imaging and Latent Clinical
                                            Signatures From Routine EHRs for Pulmonary
                                                         Nodule Classification

                                             Thomas Z. Li1 , John M. Still1 , Kaiwen Xu1 , Ho Hin Lee1 , Leon Y. Cai1 ,




arXiv:2304.02836v5 [eess.IV] 29 Jun 2023
                                           Aravind R. Krishnan1 , Riqiang Gao2 , Mirza S. Khan3 , Sanja Antic4 , Michael
                                             Kammer4 , Kim L. Sandler4 , Fabien Maldonado4 , Bennett A. Landman1 ,
                                                                       Thomas A. Lasko1
                                                               1
                                                                 Vanderbilt University, Nashville, TN 37212, USA
                                               2
                                                   Digital Technology and Innovation, Siemens Healthineers, Princeton NJ 08540,
                                                                                      USA
                                                   3
                                                     Saint Luke’s Mid America Heart Institute, Kansas City, MO 64111, USA
                                                        4
                                                          Vanderbilt University Medical Center, Nashville, TN 37235, USA

                                               The accuracy of predictive models for solitary pulmonary nodule (SPN) di-
                                           agnosis can be greatly increased by incorporating repeat imaging and medical
                                           context, such as electronic health records (EHRs). However, clinically routine
                                           modalities such as imaging and diagnostic codes can be asynchronous and ir-
                                           regularly sampled over different time scales which are obstacles to longitudinal
                                           multimodal learning. In this work, we propose a transformer-based multimodal
                                           strategy to integrate repeat imaging with longitudinal clinical signatures from
                                           routinely collected EHRs for SPN classification. We perform unsupervised dis-
                                           entanglement of latent clinical signatures and leverage time-distance scaled self-
                                           attention to jointly learn from clinical signatures expressions and chest com-
                                           puted tomography (CT) scans. Our classifier is pretrained on 2,668 scans from
                                           a public dataset and 1,149 subjects with longitudinal chest CTs, billing codes,
                                           medications, and laboratory tests from EHRs of our home institution. Evalu-
                                           ation on 227 subjects with challenging SPNs revealed a significant AUC im-
                                           provement over a longitudinal multimodal baseline (0.824 vs 0.752 AUC), as
                                           well as improvements over a single cross-section multimodal scenario (0.809
                                           AUC) and a longitudinal imaging-only scenario (0.741 AUC). This work demon-
                                           strates significant advantages with a novel approach for co-learning longitudi-
                                           nal imaging and non-imaging phenotypes with transformers. Code available at
                                           https://github.com/MASILab/lmsignatures.

                                                     Abstract. Keywords: Multimodal Transformers, Latent Clinical Sig-
                                                     natures, Pulmonary Nodule Classification.


                                           1       Introduction
                                           The absence of highly accurate and noninvasive diagnostics for risk-stratifying
                                           benign vs malignant solitary pulmonary nodules (SPNs) leads to increased anxi-
                                           ety, costs, complications, and mortality [22, 26]. The use of noninvasive methods
2                                Authors Suppressed Due to Excessive Length

to discriminate malignant from benign SPNs is a high-priority public health ini-
tiative [8, 9]. Deep learning approaches have shown promise in classifying SPNs
from longitudinal chest computed tomography (CT) [1,5,12,21], but approaches
that only consider imaging are fundamentally limited. Multimodal models gener-
ally outperform single modality models in disease diagnosis and prediction [24],
and this is especially true in lung cancer which is heavily contextualized through
non-imaging risk factors [6, 23, 30]. Taken together, these findings suggest that
learning across both time and multiple modalities is important in biomedical
predictive modeling, especially SPN diagnosis. However, such an approach that
scales across longitudinal multimodal data from comprehensive representations
of the clinical routine has yet to be demonstrated [24].
    Related work. Directly learning from routinely collected electronic health
records (EHRs) is challenging because observations within and between modali-
ties can be sparse and irregularly sampled. Previous studies overcome these chal-
lenges by aggregating over visits and binning time series within a Bidirectional
Encoder Representations from Transformers (BERT) architecture [2, 14, 20, 25],
limiting their scope to data collected on similar time scales, such as ICU mea-
surements, [11, 29], or leveraging graph guided transformers to handle asyn-
chrony [33]. Self-attention [31] has become the dominant technique for learn-
ing powerful representations of EHRs with trade-offs in interpretability and
quadratic scaling with the number of visits or bins, which can be inefficient
with data spanning multiple years. In contrast, others address the episodic na-
ture of EHRs by converting non-imaging variables to continuous longitudinal
curves that provide the instantaneous value of categorical variables as intensity
functions [17] or continuous variables as latent functions [16]. Operating with the
hypothesis that distinct disease mechanisms manifest independently of one an-
other in a probabilistic manner, one can learn a transformation that disentangles
latent sources, or clinical signatures, from these longitudinal curves. Clinical sig-
natures learned in this way are expert-interpretable and have been well-validated
to reflect known pathophysiology across many diseases [15, 18]. Given that sev-
eral clinical risk factors have been shown to independently contribute to lung
cancer risk, these signatures are well poised for this predictive task. Despite
the wealth of studies seeking to learn comprehensive representations of routine
EHRs, these techniques have not been combined with longitudinal imaging.
    Present work. In this work, we jointly learn from longitudinal medical
imaging, demographics, billing codes, medications, and lab values to classify
SPNs. We converted 9195 non-imaging event streams from the EHR to longi-
tudinal curves to impute cross-sections and synchronize across modalities. We
use Independent Component Analyses (ICA) to disentangle latent clinical signa-
tures from these curves, with the hypothesis that the disease mechanisms known
to be important for SPN classification can also be captured with probabilistic
independence. We leverage a transformer-based encoder to fuse features from
both longitudinal imaging and clinical signature expressions sampled at inter-
vals ranging from weeks to up to five years. Due to the importance of time
dynamics in SPN classification, we use the time interval between samples to
                                    Title Suppressed Due to Excessive Length                          3

                                                         positional embeddings   segment embeddings
         Unsupervised
                              ...                                                   Transformer




 Codes                                                                Linear
                                      ...

                        ICA
 Meds



                                                                      Conv
 Labs




Fig. 1: Left: Event streams for non-imaging variables are transformed into longitudinal
curves. ICA learns independent latent signatures, S, in an unsupervised manner on
a large non-imaging cohort. Right: Subject k’s expressions of the signatures, Ek′ , are
sampled at scan dates. Input embeddings are the sum of 1) token embedding derived
from signatures or imaging, 2) a fixed positional embedding indicating the token’s
position in the sequence, and 3) a learnable segment embedding indicating imaging
or non-imaging modality. The time interval between scans is used to compute a time-
distance scaled self-attention. This is a flexible approach that handles asynchronous
modalities, incompleteness over varying sequence lengths, and irregular time intervals.



scale self-attention with the intuition that recent observations are more impor-
tant to attend to than older observations. Compared with imaging-only and a
baseline that aggregates longitudinal data into bins, our approach allowed us to
incorporate additional modalities from routinely collected EHRs, which led to
improved SPN classification.


2        Methods

Latent clinical signatures via probabilistic independence. We obtained
event streams for billing codes, medications, and laboratory tests across the full
record of each subject in our EHR cohorts (up to 22 years). After removing vari-
ables with less than 1000 events and mapping billing codes to the SNOMED-
CT ontology [7], we arrived at 9195 unique variables. We transformed each
variable to a longitudinal curve at daily resolution, estimating the variable’s
instantaneous value for each day [18]. We used smooth interpolation for contin-
uous variables [4] or a continuous estimate of event density per time for event
data. Previous work used Gaussian process inference to compute both types
of curves [16, 17]. For this work we traded approximation for computational
efficiency. To encode a limited memory into the curve values, each curve was
smoothed using a rolling uniform mean of the past 365 days (Fig. 1, left).
     We use an ICA model to estimate a linear decomposition of the observed
curves from the EHR-Pulmonary cohort to independent latent sources, or clinical
signatures. Formally, we have dataset DEHR-Pulmonary = {Lk | k = 1, . . . , n} with
longitudinal curves denoted as Lk = {li |i = 1, . . . , 9195}. We randomly sample
4                                  Authors Suppressed Due to Excessive Length

li ∀i ∈ [1, 9195] at a three-year resolution and concatenate samples across all
subjects as xi ∈ Rm . For DEHR-Pulmonary , m was empirically found to be 630037.
We make a simplifying assumption that xi is a linear mixture of c latent sources,
s, with longitudinal expression levels e ∈ Rm :

                          xi = e1 si,1 + e2 si,2 + . . . + ec si,c                   (1)

The linear mixture is then X = SE with xi forming the rows of X, S ∈ R9195×c
denoting the independent latent sources and E ∈ Rc×m denoting the expres-
sion matrix. We set c = 2000 and estimated S in an unsupervised manner
using FastICA [13]. Given longitudinal curves for another cohort, for instance
DImage-EHR = {Xk′ | k = 1, . . . , n}, we obtain expressions of clinical signatures
for subject k via Ek′ = S −1 Xk′ (Fig. 1, left).
    Longitudinal multimodal transformer (TDSig). We represent our mul-
timodal datasets DImage-EHR and DImage-EHR-SPN = {(Ek , Gk ) | k = 1, . . . , n}
as a sequence of clinical expressions Ek = {ek,1 , . . . , ek,T } sampled at the same
dates as images Gk = {gk,1 , . . . , gk,T }, where T is the maximum sequence length.
We set T = 3 and added a fixed padding embedding to represent missing items in
the sequence. Embeddings that incorporate positional and segment information
are computed for each item in the sequence (Fig. 1, right). Token embeddings
for images are a convolutional embeddings of five concatenated 3D patches pro-
posed by a pretrained SPN detection model [21]. We use a 16-layer ResNet
[10] to compute this embedding. Likewise, token embeddings for clinical sig-
nature expressions are linear transformations to the same dimension as imag-
ing token embeddings. The sequence of embeddings are then passed through a
multi-headed Transformer. All embeddings except the nodule detection model
are co-optimized with the Transformer. We will refer to this approach as TDSig.
    Time-distance self-attention. Following [5,19,32], we intuit that if medi-
cal data is sampled as a cross-sectional manifestation of a continuously progress-
ing phenotype, we can use a temporal emphasis model (TEM) emphasize the
importance of recent observations over older ones. Additionally, self-attention is
masked for padded embeddings, allowing our approach to scale with varying se-
quence lengths across subjects. Formally, if subject k has a sequence of T images
at relative acquisition days t1 . . . tT , we construct a matrix R of relative times
with entries Ri,j = |tT –ti | where ti is the acquisition day of tokens êk,i and ĝk,i ,
or 0 if they are padded embeddings. We map the relative times in R to a [0,1]
value in R̂ using a TEM of the form:
                                                       1
                      R̂i,j = TEM(Ri,j ) =                                           (2)
                                               1 + exp(bRi,j − c)

This is a flipped sigmoid function that monotonically decreases with the relative
time from the most recent observation. Its slope of decline and decline offset are
governed by learnable non-negative parameters b and c respectively. A separate
TEM is instantiated for each attention head, with the rationale that separate
attention heads can learn to condition on time differently. The transformer en-
coder computes query, key, and value matrices as linear transformations of input
                                  Title Suppressed Due to Excessive Length       5


  Table 1: Breakdown of modalities, size, and longitudinality of each dataset.
                                 Modalities            Counts (cases/controls)
                         Demo Img Code Med Lab Subjects             Scans
        EHR-Pulmonary            -                     288,428        -
        NLST                            -     -    -   533/801   1066/1602
        Image-EHR                                      257/665    641/1624
        Image-EHR-SPN                                   58/169     76/405
           Demo: Demographics, Img: Chest CTs, Code: ICD billing codes,
           Med: Medications, Lab: Laboratory tests.


embedding H = {Ê ∥ Ĝ} at attention head p

                Qp = Hp WpQ          Kp = Hp WpK        Vp = Hp WpV

TEM-scaled self-attention is computed via element-wise multiplication of the
query-key product and R̂:
                                                     !
                              ReLU(Qp Kp⊤ + M ) ◦ R̂
                   softmax            √                Vp                (3)
                                        d

where M is the padding mask [31] and d is the dimension of the query and key
matrices. ReLU gating of the query-key product allows the TEM to adjust the
attention weights in an unsigned direction.
    Baselines We compared against a popular multimodal strategy that aggre-
gates event streams into a sequence of bins as opposed to our method of extract-
ing instantaneous cross-sectional representations. For each scan, we computed
a TF-IDF [27] weighted vector from all billing codes occurring up to one year
before the scan acquisition date. We passed this through a published Word2Vec-
based medical concept embedding [3] to compute a contextual representation
∈ R100 . This, along with the subject’s scans, formed a sequence that was used
as input to a model we call TDCode2vec. Our search for contextual embeddings
for medications and laboratory values did not yield any robust published models
that were compatible with our EHR’s nomenclature, so these were not included
in TDCode2vec. We also performed experiments using only image sequences as
input, which we call TDImage. Finally, we implemented single cross-sectional
versions of TDImage, TDCode2vec, and TDSig, CSImage, CSCode2vec, and
CSSig respectively, using the scan date closest to the lung malignancy diag-
nosis for cases or SPN date for controls. All baselines except CSImage, which
employed a multi-layer perceptron directly after the convolutional embedding,
used the same architecture and time-distance self-attention as TDSig. The trans-
former encoders in this study were standardized to 4 heads, 4 blocks, input token
size of 320, multi-layer perception size of 124, self-attention weights of size 64.
This work was supported by Pytorch 1.13.1, CUDA 11.7.
6                                Authors Suppressed Due to Excessive Length

3   Experimental Setup


Datasets. This study used an imaging-only cohort from the NLST [28] and
three multimodal cohorts from our home institution with IRB approval (Table
1). For the NLST cohort (https://cdas.cancer.gov/nlst/), we identified cases
who had a biopsy-confirmed diagnosis of lung malignancy and controls who had
a positive screening result for an SPN but no lung malignancy. We randomly
sampled from the control group to obtain a 4:6 case control ratio. Next, EHR-
Pulmonary was the unlabeled dataset used to learn clinical signatures in an
unsupervised manner. We searched all records in our EHR archives for patients
who had billing codes from a broad set of pulmonary conditions, intending to
capture pulmonary conditions beyond just malignancy. Additionally, Image-
EHR was a labeled dataset with paired imaging and EHRs. We searched our
institution’s imaging archive for patients with three chest CTs within five years.
In the EHR-Image cohort, malignant cases were labeled as those with a billing
code for lung malignancy and no cancer of any type prior. Importantly, this case
criteria includes metastasis from cancer in non-lung locations. Benign controls
were those who did not meet this criterion. Finally, Image-EHR-SPN was a
subset of Image-EHR with the inclusion criteria that subjects had a billing code
for an SPN and no cancer of any type prior to the SPN. We labeled malignant
cases as those with a lung malignancy billing code occurring within three years
after any scan and only used data collected before the lung malignancy code. All
data within the five-year period were used for controls. We removed all billing
codes relating to lung malignancy. A description of the billing codes used to
define SPN and lung cancer events are provided in Supplementary 1.2.
   Training and Validation All models were pretrained with the NLST co-
hort after which we froze the convolutional embedding layer. While this was the
only pretraining step for image-only models (CSImage and TDimage), the mul-
timodal models underwent another stage of pretraining using the Image-EHR
cohort with subjects from Image-EHR-SPN subtracted. In this stage, we ran-
domly selected one scan and the corresponding clinical signature expressions for
each subject and each training epoch. Models were trained until the running
mean over 100 global steps of the validation loss increased by more than 0.2.
For evaluation, we performed five-fold cross-validation with Image-EHR-SPN,
using up to three of the most recent scans in the longitudinal models. We report
the mean AUC and 95% confidence interval from 1000 bootstrapped samples,
sampling with replacement from the pooled predictions across all test folds. A
two-sided Wilcoxon signed-rank test was used to test if differences in mean AUC
between models were significant.
   Reclassification Analysis We performed a reclassification analysis of low,
medium, and high-risk tiers separated by thresholds of 0.05 and 0.65, which are
the cutoffs used to guide clinical management. Given a baseline comparison, our
approach reclassifies a subject correctly if it predicts a higher risk tier than the
baseline in cases, or a lower risk tier than the baseline in controls (Fig. 2).
reclass
                                                                                      Title Suppressed Due to Excessive Length                          7

                                                                   Controls                                                 Cases




          Predicted Cancer Probability




                                         TDCode2vec   TDSig   TDImage         TDSig     CSImage   TDSig   TDImage       TDSig       CSSig       TDSig


          Fig. 2: A comparison of median and interquartile range of predicted probabilities reveals
          that TDSig is more correctly confident than baselines. Blue and red indicate subjects
          that were correctly and incorrectly reclassified by TDSig respectively. When compared
          to these baselines, TDSig is more often reclassifying correctly than not.


          Table 2: Performance on SPN classification using different approaches and
          modalities.
                                                                                                   Modalities                        Pretrain
                                                         Mean AUC [95% CI]                  Img Demo Code Med Lab NLST Image-EHR
              CSImage      0.7392 [0.7367, 0.7416]                                                -       -         -   -                   -
              CSCode2vec   0.7422 [0.7398, 0.7447]                                                                  -   -
              CSSig        0.8097 [0.8075, 0.8120]
              TDImage      0.7406 [0.7381, 0.7432]                                                -       -         -   -                   -
              TDCode2vec 0.7524 [0.7499, 0.7550]                                                                    -   -
              TDSig      0.8238 [0.8216, 0.8260]*
                                         ∗: p < 0.01 against all other methods.


          4                                Results

          The significant improvement with TDSig over CSSig demonstrates the advantage
          of longitudinally in the context of combining images and clinical signatures (Ta-
          ble 2). There were large performance gaps between TDSig and TDCode2vec, as
          well as between CSSig and CSCode2vec, demonstrating the advantage of clinical
          signatures over a binned embedding strategy. Cross-sectional embedded billing
          codes did not significantly improve performance over images alone (CSCode2vec
          vs CSImage, p = 0.56), but adding clinical signatures did (CSSig vs CSImage,
          p < 0.01; TDSig vs TDImage, p < 0.01) and the greatest improvement in lon-
          gitudinal data over single cross sections occurred when clinical signatures were
          included.
              For control subjects, TDSig correctly/incorrectly reclassified 40/18 from TD-
          Code2vec, 54/8 from TDImage, 12/18 from CSSig, 104/7 from CSCode2vec, and
          125/5 from CSImage. For case subjects, TDSig correctly/incorrectly reclassified
          13/10 from TDCode2vec, 17/8 from TDImage, 12/2 from CSSig, 23/16 from
8                                         Authors Suppressed Due to Excessive Length

(a) Proposed ROIs   (b) Signature with highest expression                              (c) Model predictions

                                                            -   Neutrophils in fluid     TDSig (0.005)
                                                            -   Nucleated in fluid
                                                            -   Lymphocytes in fluid
                                                            -   Pleural effusion         CSSig (0.016)
                                                            -   Male
                                                            -   Female
                                                            -   Mononuclear in fluid      TDCode2vec (0.032)
    0 months                                                -   Infective pneumonia
                                                            -   Atelectasis            TDImage (0.401)
                                                            -   Disorder of lung
                                                            -   Macrophages in fluid
                                                            -   Cough
                                                                                       CSImage (0.439)
                         Lab                                -   Sepsis
                         Demographic                        -   Acute renal failure
                         Billing code                       -   Anemia
                         Medication                                                    CSCode2vec (0.557)
    3 months                                                -   Albuterol

                         -0.2   -0.1     0    0.1    0.2                                 Predicted Probability
                                Feature contribution

Fig. 3: This is a control subject who developed a lesion over 3 months (a), to which
the imaging-only approaches assigned a cancer probability of 0.4 (c). However, the
subject’s highest expressed clinical signature at the 3-month mark was a new pattern
of bacterial pneumonia (b), offering to the model a benign explanation of an image
that it would otherwise be less correctly confident in.



CSCode2vec, and 29/16 from CSImage (Fig. 2). Full reclassification matrices
are reported in Supplementary 6.1. On qualitative inspection of a control sub-
ject, clinical signatures likely added clarity to benign imaging findings that were
difficult for baseline approaches to classify (Figure 3).


5      Discussion and Conclusion

This work presents a novel transformer-based strategy for integrating longitu-
dinal imaging with interpretable clinical signatures learned from comprehensive
multimodal EHRs. We demonstrated large performance gains in SPN classifi-
cation compared with baselines, although calibration of our models is needed
to assess clinical utility. We evaluated on clinically-billed SPNs, meaning that
clinicians likely found these lesions difficult enough to conduct a clinical workup.
In this setting, we found that adding clinical context increased the performance
gap between longitudinal data and single cross-sections. Our clinical signatures
incorporated longitudinality and additional modalities to build a better repre-
sentation of clinical context than binned embeddings. We release our implemen-
tation at https://github.com/MASILab/lmsignatures.
    The lack of longitudinal multimodal datasets has long been a limiting factor
[24] in conducting studies such as ours. One of our contributions is demonstrating
training strategies in a small-dataset, incomplete-data regime. We were able to
overcome our small cohort size (Image-EHR-SPN) by leveraging unsupervised
learning on datasets without imaging (EHR-Pulmonary), pretraining on public
                                    Title Suppressed Due to Excessive Length          9

datasets without EHRs (NLST), and pretraining on paired multimodal data with
noisy labels (Image-EHR) within a flexible transformer architecture.
    Our approach of sampling cross-sections where clinical decisions are likely
to be made scales well with long, multi-year observation windows, which may
not be true for BERT-based embeddings [20, 25]. We did not compare against
these contextual embeddings because none have been publically released, but
integrating these with longitudinal imaging is an area of future investigation.


6   Acknowledgements
This research was funded by the NIH through R01CA253923-02 and in part by
NSF CAREER 1452485 and NSF 2040462. This research is also supported by
ViSE through T32EB021937-07 and the Vanderbilt Institute for Clinical and
Translational Research through UL1TR002243-06. We thank the National Can-
cer Institute for providing data collected through the NLST.


References
 1. Ardila, D., Kiraly, A.P., Bharadwaj, S., Choi, B., Reicher, J.J., Peng, L., Tse, D.,
    Etemadi, M., Ye, W., Corrado, G., et al.: End-to-end lung cancer screening with
    three-dimensional deep learning on low-dose chest computed tomography (May
    2019), https://www.nature.com/articles/s41591-019-0447-x
 2. Choi, E., Bahadori, M.T., Sun, J., Kulas, J., Schuetz, A., Stewart, W.: Retain: An
    interpretable predictive model for healthcare using reverse time attention mecha-
    nism. Advances in neural information processing systems 29 (2016)
 3. Finch, A., Crowell, A., Bhatia, M., Parameshwarappa, P., Chang, Y.C., Martinez,
    J., Horberg, M.: Exploiting hierarchy in medical concept embedding. JAMIA open
    4(1), ooab022 (2021)
 4. Fritsch, F.N., Butland, J.: A method for constructing local monotone piecewise
    cubic interpolants. SIAM journal on scientific and statistical computing 5(2), 300–
    304 (1984)
 5. Gao, R., Tang, Y., Xu, K., Huo, Y., Bao, S., Antic, S.L., Epstein, E.S., Deppen,
    S., Paulson, A.B., Sandler, K.L., Massion, P.P., Landman, B.A.: Time-distanced
    gates in long short-term memory networks. Med. Image Anal. 65(101785), 101785
    (Oct 2020)
 6. Gao, R., Tang, Y., Xu, K., Kammer, M.N., Antic, S.L., Deppen, S., Sandler, K.L.,
    Massion, P.P., Huo, Y., Landman, B.A.: Deep multi-path network integrating in-
    complete biomarker and chest ct data for evaluating lung cancer risk. In: Medical
    Imaging 2021: Image Processing. vol. 11596, pp. 387–393. SPIE (2021)
 7. Gaudet-Blavignac, C., Foufi, V., Bjelogrlic, M., Lovis, C.: Use of the Systematized
    Nomenclature of Medicine Clinical Terms (SNOMED CT) for Processing Free Text
    in Health Care: Systematic Scoping Review. J Med Internet Res 23(1), e24594 (Jan
    2021)
 8. Gómez-Sáez, N., González-Álvarez, I., Vilar, J., Hernández-Aguado, I., Domingo,
    M.L., Lorente, M.F., Pastor-Valero, M., Parker, L.A., Picazo, N., Calbo, J., Lum-
    breras, B.: Prevalence and variables associated with solitary pulmonary nodules
    in a routine clinic-based population: a cross-sectional study. Eur. Radiol. 24(9),
    2174–2182 (Sep 2014)
10                                Authors Suppressed Due to Excessive Length

 9. Gould, M.K., Tang, T., Liu, I.L.A., Lee, J., Zheng, C., Danforth, K.N., Kosco,
    A.E., Di Fiore, J.L., Suh, D.E.: Recent trends in the identification of incidental
    pulmonary nodules. Am. J. Respir. Crit. Care Med. 192(10), 1208–1214 (Nov 2015)
10. He, K., Zhang, X., Ren, S., Sun, J.: Deep residual learning for image recognition
    (2015)
11. Huang, K., Altosaar, J., Ranganath, R.: Clinicalbert: Modeling clinical notes and
    predicting hospital readmission. arXiv:1904.05342 (2019)
12. Huang, P., Lin, C.T., Li, Y., Tammemagi, M.C., Brock, M.V., Atkar-Khattra, S.,
    Xu, Y., Hu, P., Mayo, J.R., Schmidt, H., et al.: Prediction of lung cancer risk at
    follow-up screening with low-dose ct: a training and validation study of a deep
    learning method. The Lancet Digital Health 1(7), e353–e362 (2019)
13. Hyvarinen, A.: Fast and robust fixed-point algorithms for independent component
    analysis. IEEE transactions on Neural Networks 10(3), 626–634 (1999)
14. Labach, A., Pokhrel, A., Yi, S.E., Zuberi, S., Volkovs, M., Krishnan, R.G.: Ef-
    fective self-supervised transformers for sparse time series data (2023), https:
    //openreview.net/forum?id=HUCgU5EQluN
15. Lasko, T., Still, J., Li, T., Landman, B., Heideman, B., Kammer, M., Deppen,
    S., Grogan, E., Antic, S., Maldonado, F.: Ehr-driven machine-learning model to
    distinguish benign from malignant pulmonary nodules. (2023)
16. Lasko, T.: Nonstationary gaussian process regression for evaluating repeated clin-
    ical laboratory tests. In: Proceedings of the AAAI Conference on Artificial Intelli-
    gence. vol. 29 (2015)
17. Lasko, T.A.: Efficient inference of gaussian-process-modulated renewal processes
    with application to medical event data. In: Uncertainty in artificial intelligence:
    proceedings of the... conference. Conference on Uncertainty in Artificial Intelli-
    gence. vol. 2014, p. 469. NIH Public Access (2014)
18. Lasko, T.A., Mesa, D.A.: Computational phenotype discovery via probabilistic
    independence. arXiv preprint arXiv:1907.11051 (2019)
19. Li, T.Z., Xu, K., Gao, R., Tang, Y., Lasko, T.A., Maldonado, F., Sandler, K.,
    Landman, B.A.: Time-distance vision transformers in lung cancer diagnosis from
    longitudinal computed tomography. arXiv preprint arXiv:2209.01676 (2022)
20. Li, Y., Rao, S., Solares, J.R.A., Hassaine, A., Ramakrishnan, R., Canoy, D., Zhu,
    Y., Rahimi, K., Salimi-Khorshidi, G.: Behrt: transformer for electronic health
    records. Scientific reports 10(1), 1–12 (2020)
21. Liao, F., Liang, M., Li, Z., Hu, X., Song, S.: Evaluate the malignancy of pulmonary
    nodules using the 3-d deep leaky noisy-or network. IEEE transactions on neural
    networks and learning systems 30(11), 3484–3495 (2019)
22. Massion, P.P., Walker, R.C.: Indeterminate pulmonary nodules: risk for having or
    for developing lung cancer? Cancer Prev Res (Phila) 7(12), 1173–1178 (Dec 2014)
23. McWilliams, A., Tammemagi, M.C., Mayo, J.R., Roberts, H., Liu, G., Soghrati, K.,
    Yasufuku, K., Martel, S., Laberge, F., Gingras, M., et al.: Probability of cancer in
    pulmonary nodules detected on first screening ct. New England Journal of Medicine
    369(10), 910–919 (2013)
24. Mohsen, F., Ali, H., El Hajj, N., Shah, Z.: Artificial intelligence-based methods
    for fusion of electronic health records and imaging data. Scientific Reports 12(1),
    17981 (2022)
25. Rasmy, L., Xiang, Y., Xie, Z., Tao, C., Zhi, D.: Med-bert: pretrained contextu-
    alized embeddings on large-scale structured electronic health records for disease
    prediction. NPJ digital medicine 4(1), 86 (2021)
                                    Title Suppressed Due to Excessive Length         11

26. Rivera, M.P., Mehta, A.C., Wahidi, M.M.: Establishing the diagnosis of lung can-
    cer: Diagnosis and management of lung cancer, 3rd ed: American college of chest
    physicians evidence-based clinical practice guidelines. Chest 143(5 Suppl), e142S–
    e165S (May 2013)
27. Schütze, H., Manning, C.D., Raghavan, P.: Introduction to information retrieval,
    vol. 39. Cambridge University Press Cambridge (2008)
28. Team, N.L.S.T.R.: Reduced lung-cancer mortality with low-dose computed tomo-
    graphic screening. New England Journal of Medicine 365(5), 395–409 (2011)
29. Tipirneni, S., Reddy, C.K.: Self-supervised transformer for sparse and irregularly
    sampled multivariate clinical time-series. ACM Transactions on Knowledge Dis-
    covery from Data (TKDD) 16(6), 1–17 (2022)
30. Vanguri, R.S., Luo, J., Aukerman, A.T., Egger, J.V., Fong, C.J., Horvat, N.,
    Pagano, A., Araujo-Filho, J.d.A.B., Geneslaw, L., Rizvi, H., et al.: Multimodal
    integration of radiology, pathology and genomics for prediction of response to pd-
    (l) 1 blockade in patients with non-small cell lung cancer. Nature cancer 3(10),
    1151–1164 (2022)
31. Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A.N., Kaiser,
    L., Polosukhin, I.: Attention is all you need. Advances in neural information pro-
    cessing systems 30 (2017)
32. Wu, C., Wu, F., Huang, Y.: Da-transformer: Distance-aware transformer. arXiv
    preprint arXiv:2010.06925 (2020)
33. Zhang, X., Zeman, M., Tsiligkaridis, T., Zitnik, M.: Graph-guided network for ir-
    regularly sampled multivariate time series. arXiv preprint arXiv:2110.05357 (2021)
12                                                 Authors Suppressed Due to Excessive Length

Supplementary Material

1.1        Reclassification analysis



               Controls                                      Correct reclassification          Incorrect reclassification

                TDCode2vec               TDImage              CSSig              CSCode2vec                  CSImage
               Low Med. High     Low Med. High          Low Med. High           Low Med. High           Low Med. High

        High   2       1    2    2         1       2     1        2      2       0        5      0       0        5         0


TDSig   Med. 15        16   8    5         29      5    17       21      1       2       37      0       0       39         0

        Low    93      32   0    76        47      2    114      11      0      21       103     1       0       125        0

               Cases
               TDCode2vec                TDImage               CSSig              CSCode2vec               CSImage
               Low Med. High     Low Med. High          Low Med. High            Low Med. High           Low Med. High

        High    3      7    19       2      15     12    0        7      22          1    21      7          0    29            0


TDSig   Med.    3      5    5        0      12      1    5        7       1          1    12      0          0    13            0

        Low    11      3    2        9         6    1    15       1       0          0    15      1          0    16            0


Fig. 4: Confusion matrices for TDSig reclassification from baseline approaches, sepa-
rated by controls and cases.




1.2        Dataset criteria
                            Title Suppressed Due to Excessive Length     13




Table 3: Billing codes used to curate Image-EHR and Image-EHR-SPN
  Version Code Description
  Phenotype: Solitary Pulmonary Nodule
  ICD-9 793.11 Solitary pulmonary nodule
  ICD-10 R91.1   Solitary pulmonary nodule
  Phenotype: Lung cancer
  ICD-9 162†     Malignant neoplasm of trachea bronchus and lung
  ICD-9 197.0    Secondary malignant neoplasm of lung
  ICD-9 209.21 Malignant carcinoid tumor of the bronchus and lung
  ICD-9 176.4    Kaposi’s sarcoma, lung
  ICD-10 C34     Malignant neoplasm of bronchus and lung
  ICD-10 C7A.090 Malignant carcinoid tumor of the bronchus and lung
  ICD-10 C46.5∗ Kaposi’s sarcoma of lung
  ICD-10 C78.0∗ Secondary malignant neoplasm of lung
     †
      Includes all sub-categories under this code in the ICD hierarchy
     except 162.0 ”Malignant neoplasm of trachea”. ∗ Includes all sub-
     categories under this code in the ICD hierarchy.
