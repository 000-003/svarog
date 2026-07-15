---
titre: Adversarial-ML-Taxonomy
categorie: securite-avec-l-ia
source: Adversarial-ML-Taxonomy.pdf
taille: 1474 Ko
Pages:           18
convertis_le: 2026-07-15 03:07:15
---

Transformers are Multi-State RNNs
                                                                Matanel Oren∗,H            Michael Hassid∗,H,M            Nir YardenH

                                                                                Yossi AdiH,M       Roy SchwartzH
                                                              H                                                  M
                                                                  The Hebrew University of Jerusalem                  FAIR, AI at Meta

                                                                  {matanel.oren,michael.hassid}@mail.huji.ac.il

                                                                Abstract                             Unbounded
                                             Transformers are considered conceptually dif-           kv0 kv1 kv2 q2    kv0 kv1 kv2 kv3 q3   kv0 kv1 kv2 kv3   kvn qn
                                             ferent from the previous generation of state-




arXiv:2401.06104v2 [cs.CL] 18 Jun 2024
                                             of-the-art NLP models—recurrent neural net-
                                             works (RNNs). In this work, we demon-                   Bounded
                                             strate that decoder-only transformers can in
                                             fact be conceptualized as unbounded multi-              kv0 kv1 kv2 q2     kv0 kv2 kv3 q3           kv0 kv9 kvn qn

                                             state RNNs—an RNN variant with unlimited
                                             hidden state size. We further show that trans-         Figure 1: Top: transformers can be thought of as un-
                                             formers can be converted into bounded multi-           bounded multi-state RNNs (MSRNNs), with the key-
                                             state RNNs by fixing the size of their hid-            value vectors corresponding to a multi-state that dy-
                                             den state, effectively compressing their key-          namically grows infinitely (green elements). Bottom:
                                             value cache. We introduce a novel, training-           transformers can be converted to bounded MSRNNs,
                                             free compression policy—Token Omission Via             which keep a fixed-size multi-state (here of size 2), by
                                             Attention (TOVA).1 Our experiments with four           dropping one state (red elements) at each decoding step.
                                             long range tasks and several LLMs show that
                                             TOVA outperforms several baseline compres-
                                             sion policies. Particularly, our results are nearly
                                             on par with the full model, using in some cases        the key and value computation of previous tokens.3
                                             only 1/8 of the original cache size, which trans-
                                                                                                       In this work, we demonstrate that the autoregres-
                                             lates to 4.8X higher throughput. Our results
                                             shed light on the connection between transform-        sivity of transformers aligns with the core principle
                                             ers and RNNs, and help mitigate one of LLMs’           of RNNs—preserving a state from one step to the
                                             most painful computational bottlenecks—the             other. We formally redefine decoder-only trans-
                                             size of their key-value cache.2                        formers as multi-state RNNs (MSRNN)—a gener-
                                                                                                    alized version of RNNs with multiple states, each
                                         1    Introduction                                          corresponding to a history token. Importantly, as
                                                                                                    the number of tokens grows with each decoding
                                         Not so long ago, transformers (Vaswani et al., 2017)       step, transformers correspond to MSRNNs with an
                                         replaced recurrent neural networks (RNNs; Elman,           unbounded number of states (Fig. 1, top).
                                         1990) as the go-to architecture for NLP. Trans-               We then show that transformers can be com-
                                         formers are considered conceptually different than         pressed into bounded MSRNNs by limiting their
                                         RNNs; they have direct access to each token rep-           number of states (Fig. 1, bottom). This process re-
                                         resentation in the sequence, while RNNs maintain           quires a compression policy for selecting the states
                                         a recurring state of previous inputs. Recently, de-        to retain. While existing methods, e.g., windowed
                                         coders became a dominant transformer variant for           attention (Wang et al., 2019), can be cast as such
                                         large language models (LLMs; Brown et al., 2020;           policies, we propose a novel policy, TOVA, which
                                         Touvron et al., 2023a; Jiang et al., 2023). These typ-     retains the states with the highest attention scores.
                                         ically generate their output autoregressively—the             We experiment with four long range tasks, sev-
                                         generation of each token representation depends on
                                                                                                        3
                                             ∗
                                                                                                          These previous computations are often cached for effi-
                                                Equal contribuation                                 ciency purposes, referred to as KV caching (Radford et al.,
                                             1
                                               Literally “good” in Hebrew.                          2019; Pope et al., 2022). We note that the arguments we make
                                             2
                                               https://github.com/schwartz-lab-NLP/TOVA             in this work apply similarly to non-cached implementations.
eral leading LLMs, and a few baseline compression            Forward (FFl ).4 The former operates over the entire
policies. Our results show that TOVA outperforms             sequence, while the latter on each token individ-
all baselines in all setups. Further, using TOVA can         ually. Self-attention projects the input into three
match the performance of the full (uncompressed)             matrices: Ql , K l , V l ∈ Rt×d , and computes:
model using as little as 1/8 of the full model multi-
                                                                       l
state, which leads to a throughput increase of up                     Xattn = Attn(Ql , K l , V l )                       (3)
to 4.8X. Finally, TOVA allows running on dramati-                                                l
                                                                               = Softmax Q · (K ) · V    l T
                                                                                                               
                                                                                                                          (4)
cally longer contexts, up to 70K tokens.                                         |       {z      }
                                                                                               Al
   We finish by analyzing the states kept in mem-
ory by TOVA, and the tokens they correspond to.
                                                             where Al ∈ Rt×t , the attention matrix, computes
Unlike previous work (Xiao et al., 2023; Zhang
                                                             the interactions between tokens within a sequence.
et al., 2023), we observe that not all recent tokens
                                                                In this work we focus on transformer decoders,
are important to retain, and some may be safely
                                                             which mask the upper triangular part of the atten-
dropped. We also show the importance of keeping
                                                             tion matrix to perform next-token prediction. Dur-
the very first token in the sequence, as well as other,
                                                             ing decoding, it is common to cache the K, V ma-
perhaps surprising tokens like possessive endings.
                                                             trices to avoid recomputing previous tokens.
   Our findings shed light on the connection be-
tween transformers and RNNs. They also help mit-             3     Transformers as Multi-State RNNs
igate the LLM memory bottleneck during decoding,
which directly translates to higher throughput.              We start by formally defining a new RNN variant,
                                                             Multi-State RNN (MSRNN; Sec. 3.1). We then
2     Background                                             show that transformers can be viewed as MSRNNs
                                                             with an unbounded number of states (Sec. 3.2),
2.1    RNNs
                                                             and that their number of states can be bounded by
Recurrent Neural Networks (RNNs; Elman, 1990)                applying a compression policy (Sec. 3.3). We finish
process sequential data recurrently. In the most             by discussing LLMs as MSRNNs (Sec. 3.4).
general form, each layer l (often called a cell) is
modeled as a function fRNN  l   that receives at time        3.1    Multi-State RNNs
                  l
t two inputs: xt , a representation of the current           We define an MSRNN as an RNN with a state ma-
token, and hlt−1 , the hidden state from the previous        trix instead of a vector: Htl ∈ Rg(t)×d . The
step. It then outputs two values: xtl+1 , an updated         MSRNN equation corresponding to Eq. (1) is:
token representation, and hlt , a new hidden state:
                                                                          xl+1  l    l       l    l
                                                                           t , Ht = fMSRNN (xt , Ht−1 )                   (5)
              xl+1  l    l     l    l
               t , ht = fRNN (xt , ht−1 )              (1)
                                                             We can interpret each row of Htl as a single-state,
hlt is used for the recurrent computation over the           allowing us to think of Htl as a multi-state matrix.5
next token xlt+1 , while xl+1
                          t   is used as input to the           The size of Htl is parameterized by a function
next layer. It is common, though not necessary,              g. Setting g(t) = 1 for all t reduces an MSRNN
to set xl+1
        t   := hlt , i.e., the input for the following       to a standard (single-state) RNN. Setting g(t) ≤ k
layer and the hidden state are the same.                     for a constant k restricts it to a bounded memory
                                                             capacity. If g is unbounded in t, the MSRNN state
2.2    Transformers                                          can have unbounded capacity.
Transformers (Vaswani et al., 2017) process se-
quential data non-recurrently. A transformer layer           3.2    Transformers are Unbounded MSRNNs
  l
fTRANS takes as input a sequence of token representa-        Consider the case where g(t) = t, i.e., the num-
tions of hidden size d: X l = (xl1 , ..., xlt )T ∈ Rt×d      ber of states equals the number of input tokens in
and returns a transformed representation:                    the current time-step. In this setup, we can view
                                                                 4
    X l+1 = fTRANS
             l
                   (X l ) = FFl SelfAttnl (X l )
                                                   
                                                       (2)         Layer normalization, skip connections, and multiple at-
                                                             tention heads are omitted for brevity.
                                                                 5
                                                                   We could unroll the matrix and define it as a single vector
Each transformer layer consists of two main                  in Rg(t)·d and use the traditional RNN terminology, but we
components: self-attention (SelfAttnl ) and Feed-            find it more convenient to think of it as a matrix.
a transformer as an unbounded MSRNN, where                                kv0 kv1 kv` 2 kv3 kv4
Htl = (Ktl , Vtl ) and the layer computation is:                           0.2    0.1   0.1    0.2   0.4


                                                                    Time kv0 kv1 kv2 kv3 kv4 kv5
                        l   l 
                          Kt−1     V
        (Ktl , Vtl ) =      ktl
                                , t−1 vtl
                                                      (6)                  0.2 0.05 0.1        0.1   0.2 0.35


             xl+1    = FFl Attnl (qtl , Ktl , Vtl )
                                                    
                                                      (7)                 kv0 kv1 kv2 kv3 kv4 kv5 kv6
               t
                                                                           0.15   ---   0.15 0.1 0.05 0.25 0.3

where qtl , ktl , vtl are the self-attention projections                  kv0 kv1 kv2 kv3 kv4 kv5 kv6 kv7
of xlt , and each state of (Ktl , Vtl ) corresponds to                     0.15   ---   0.15 0.1      ---   0.15 0.2 0.25

a specific token. Combined, we get the MSRNN                              kv0 kv1 kv2 kv3 kv4 kv5 kv6 kv7 kv8
equation for transformers:                                                 0.2    ---   0.15   ---    ---   0.15 0.1 0.15 0.25


   xl+1      l       l      l      l    l     l
                                                  
    t , (Kt , Vt ) = fTRANS xt , (Kt−1 , Vt−1 )       (8)   Figure 2: TOVA policy keeps a fixed-size multi-state
                                                            (green cells). At each decoding step (different rows),
3.3    Converting Transformers into Bounded                 the state with the lowest attention score is omitted (red
       MSRNNs                                               cells, which become transparent in subsequent steps).
Transformers can be converted into bounded
MSRNNs by setting g(t) = min(t, k) for some k.              the lowest attention score, TOVA applies the fol-
When t exceeds k, a compression policy should               lowing over the multi-state (Ktl , Vtl ) from Eq. (6):
be applied in order to fit the multi-state to into the
                                                                                 K l  V l 
bounded memory.
                                                                   (Ktl , Vtl ) = K0:j−1
                                                                                     l     , V0:j−1
                                                                                                  l            (9)
   Interestingly, several existing KV cache com-                                                     j+1:k           j+1:k

pression methods, e.g., windowed attention (Wang
                                                               TOVA computes the attention scores of each
et al., 2019) and H2 O (Zhang et al., 2023), can be
                                                            head separately, and can thus retain different tokens
seen as such compression policies, see Sec. 5.1.
                                                            at different heads. In practice, preliminary results
3.4    LLMs as MSRNNs                                       show that averaging the attention scores across the
                                                            heads of a given layer is superior to considering
LLMs are generally built as transformer decoders.
                                                            each head individually (App. A). See App. B for a
As such, they are, on the one hand, unbounded
                                                            torch-like implementation of TOVA.
MSRNNs (Sec. 3.2). On the other, they are
trained with a fixed context length, and often strug-       5     Experimental Setup
gle at extrapolating beyond it (Press et al., 2022),
and thus may be considered bounded.                         We aim to check whether transformer LLMs con-
   We argue that LLMs are indeed unbounded: At              verted into bounded MSRNNs can match the perfor-
inference time, they can process any number of to-          mance of the full model (an unbounded MSRNN;
kens, and are limited only by the available memory.         Sec. 3.4). Below we describe our baseline compres-
In addition, both at training and inference time,           sion policies (Sec. 5.1), the datasets (Sec. 5.2), and
they accumulate token representations into their            the LLMs we experiment with (Sec. 5.3).
multi-state without dropping any from their mem-
                                                            5.1    Baseline Compression Policies
ory. Thus, as memory compression is the funda-
mental feature of bounded MSRNNs, LLMs should               Below we describe previously proposed compres-
be conceptualized as unbounded. Interestingly, we           sion policies. We note that, to the best of our knowl-
later show that despite their unbounded capacity,           edge, we are the first to make the connection be-
they often act in practice as bounded MSRNNs.               tween these policies and RNNs. As our focus is on
                                                            the capacity of off-the-shelf models, we only con-
4     TOVA: Token Omission Via Attention                    sider baseline policies that operate on pretrained
                                                            LLMs and require no additional training. Section 8
Converting an unbounded MSRNN to a bounded
                                                            discusses approaches that do require training.
one requires a state-compression policy (Sec. 3.3).
We introduce TOVA—a novel, training-free policy             Window This policy (Wang et al., 2019) imple-
for doing so (Fig. 2). After the multi-state reaches        ments a First In First Out (FIFO) strategy. When
the capacity limit, TOVA drops at each decoding             the multi-state reaches its capacity, the oldest
step the token with the lowest attention score. For-        state (i.e., the earliest token state) is discarded, such
mally, when t > k and assuming j is the state with          that only the most recent states are kept.
Window+i This policy uses a fixed window, but                     Long range understanding We consider two
also retains the first i states, for some constant i.             tasks from ZeroSCROLLS (Shaham et al., 2023),
Previous work (Xiao et al., 2023; Han et al., 2023)               each focusing on a different aspect of long range
has shown that Window+i strongly outperforms                      understanding: (a) SQuALITY (Wang et al., 2022),
Window using as few as 1–4 early states.                          a question focused summarization dataset; and (b)
                                                                  QASPER (Dasigi et al., 2021), a QA dataset based
H2 O Much like Window+i, this policy (Zhang                       on the S2ORC dataset (Lo et al., 2020). QASPER
et al., 2023) keeps a fixed window of recent to-                  can be considered a retrieval task, as answering its
kens, as well as additional earlier tokens. Unlike                questions requires retrieving specific details from
Window+i, it dynamically selects the non-window                   long texts. For SQaULITY, we report the geometric
tokens by aggregating the attention scores through-               mean of ROUGE-1/2/L scores (based on the gold
out the sequence, and keeping the ones with the                   summary, see Shaham et al., 2023). For QASPER,
highest aggregated scores. The number of non-                     we follow Dasigi et al. (2021) and report F1 score.
window tokens is typically set as half of the multi-
state size. Like TOVA, H2 O can operate head-wise                 Text generation We prompt the models to gener-
or layer-wise. Preliminary results (App. A) indicate              ate a long story. We sample 100 unique stories from
that both variants perform similarly, so we follow                each version of the model, using different seeds.
Zhang et al. (2023) and use the head-wise version.                As comparing between stories is hard, we employ
                                                                  GPT-4 as an evaluator (Chiang et al., 2023; Zhou
Full model (topline) We use the full (un-
                                                                  et al., 2023). For each seed, we compare the two
bounded) model as our topline. Pretrained trans-
                                                                  generated stories by asking GPT-4 which is better,
formers struggle with sequences longer than their
                                                                  reporting the average win rate for each approach.
pretrained sequence length (Press et al., 2022). In
                                                                  For further implementation details, see App. D.
order to make the most fair comparison, we feed
the model with the full training sequence length of
                                                                  5.3    Models
the particular LLMs we use, and use smaller multi-
state sizes for the different compression policies.6              For language modeling, we experiment with three
                                                                  leading transformer decoder LLMs families, each
   We note that the all baseline policies presented               offering a ∼7B parameter version: LLaMA-2 (Tou-
above introduce strong inductive biases; e.g., de-                vron et al., 2023b), Mistral (Jiang et al., 2023) and
voting a substantial part of the state towards the                Yi (Young et al., 2024). For long range under-
most recent tokens, and preferring tokens appearing               standing tasks, we consider three fine-tuned LLMs,
early in the sequence.7 In contrast, TOVA makes                   which have been shown to excel in instruction tasks:
fewer assumptions: it neither fixes a window of                   LLaMA-2-chat (Touvron et al., 2023b), Mistral-
recent token-states, nor favors early ones.                       Instruct (Jiang et al., 2023) and neural-chat (Lv
                                                                  et al., 2023). For text generation, we use Mytho-
5.2    Long Range Evaluation
                                                                  Logic (Padar, 2023), a LLaMA-2-13B version fine-
To trigger the different policies, we focus on long               tuned for story generation.
range evaluation. We employ three types of long-                     For all models and tasks, we use the full training
range evaluation: language modeling, long-range                   sequence length of 4,096 tokens. For language
understanding, and text generation. See App. C for                modeling, we split the texts into chunks of length
the prompts used for the different tasks.                         4,096, and apply efficient masking (see App. E).
                                                                  For the language understanding tasks, we truncate
Language modeling We report perplexity on
                                                                  the end of the example (excluding prompt) if it
the PG-19 test set (Rae et al., 2020), a widely
                                                                  exceeds 4,096 tokens, as in Shaham et al. (2023).
used benchmark for evaluating long range language
models (So et al., 2022; Hutchins et al., 2022; Chen
                                                                  6     Results: Pretrained Transformers
et al., 2023). PG-19 is composed of 100 full-length
books of average length of 70k tokens.
                                                                        Often Act as Bounded MSRNNs
   6
     In Sec. 7.2 we also report extrapolation experiments.        6.1    Language Modeling
   7
     Note that H2 O aggregates the attention weights, which
favors initial tokens, as they accumulate more attention scores   We evaluate our base models over the language
as the sequence progresses.                                       modeling task using the following policies: Win-
             15
                                  LLaMA 2 on PG-19             15
                                                                                      Mistral on PG-19                   15
                                                                                                                                                YI on PG-19
             14                                                14                                                                                          Baseline
                                                                                                                         14                                Window
             13                                                13
                                                                                                                         13                                Window+4
             12                                                12
Perplexity
                                                                                                                         12                                H2 O
             11                                                11                                                                                          Topline (full context)
             10                                                10                                                        11                                TOVA (ours)
              9                                                 9                                                        10
              8                                                 8                                                         9
              7                                                 7
                      6
                     124
                     2586            24         48        96         6
                                                                    124
                                                                    25 8
                                                                       6               24        48             96             6
                                                                                                                              124
                                                                                                                              25 8
                                                                                                                                 6             24         48                 96
                     51 2         10          20          40        51 2            10          20             40             51 2          10           20                40
                                     Multi-state size                                 Multi-state size                                         Multi-state size

Figure 3: Perplexity results for the PG-19 test set. TOVA outperforms all other policies in all multi-state sizes, while
maintaining comparable results to the full context topline using 1/8 of the context size.
                               LLaMA 2-chat on SQuALITY                         Mistral-Instruct on SQuALITY                              neural-chat on SQuALITY
             20.0                                              20.0                                                      20.5
             19.5                                              19.5                                                      20.0
             19.0                                              19.0                                                      19.5

ROUGE
                                                               18.5                                                      19.0
             18.5                                              18.0                                                      18.5                              Baseline
             18.0                                              17.5
                                                                                                                         18.0                              Window+4
             17.5                                              17.0                                                                                        Topline (full context)
             17.0                                              16.5                                                      17.5
                                                                                                                                                           TOVA (ours)
                                                               16.0                                                      17.0
                      6
                     25    2
                          51      24           48         96          6
                                                                      25   2
                                                                           51      24           48              96              6
                                                                                                                                25   2
                                                                                                                                     51     24           48                   96
                                 10          20           40                      10          20               40                         10           20                   40
                                      Multi-state size                                 Multi-state size                                         Multi-state size

Figure 4: Geometric mean of ROUGE-1/2/L for SQuALITY. TOVA achieves within one point of the topline using
1/8 − 1/4 of the multi-state size, while outperforming all other policies.


                               LLaMA 2-chat on QASPER                           Mistral-Instruct on QASPER                                neural-chat on QASPER
             24                                                42                                                        33
                                                               39                                                        30
             21                                                36
                                                               33                                                        27
             18                                                30                                                        24
                                                               27                                                        21
F1           15                                                24                                                        18
                                                               21                                                        15                                Baseline
             12                                                18                                                        12                                Window+4
                                                               15                                                         9
                 9                                             12                                                                                          Topline (full context)
                                                                9                                                         6                                TOVA (ours)
                 6                                              6                                                         3
                     6
                     25   2
                          51     24           48          96        256    2
                                                                          51      24           48               96            256    2
                                                                                                                                    51     24           48                   96
                                10          20            40                     10          20                40                         10          20                   40
                                     Multi-state size                                 Multi-state size                                         Multi-state size

Figure 5: F1 score over QASPER benchmark. TOVA outperforms both baselines, but requires a half of the full
multi-state size for obtaining comparable results to the topline.


dow, Window+4, H2 O and our TOVA policy.8 As                                                   6.2         Long Range Understanding
an additional baseline, we run the models with                                                 We evaluate instruction-tuned LLMs on SQuAL-
a smaller sequence length, while not applying                                                  ITY and QASPER.9 As an additional baseline, we
compression, which corresponds to an unbounded                                                 present the model with a truncated version of the
MSRNN with a shorter sequence length. We exam-                                                 example according to the MSRNN capacity. E.g.,
ine multi-state sizes in exponential scales of 2j for                                          for a multi-state of size k, the example is truncated
j ∈ {6, 7, . . . , 12} (212 =4,096).                                                           to k tokens (including the prompt). As multi-state
   Figure 3 shows the perplexity results on PG-19.                                             sizes, we consider 2j for j ∈ {8, 9, . . . , 12}.
In all cases, TOVA performs within 0.4 points of                                                  Results for SQuALITY are shown in Fig. 4.
the topline using one eighth of the full context                                               TOVA consistently outperforms all baselines across
length. Our results are consistently better than all                                           all setups. As in language modeling, TOVA re-
baselines, which require at least half of the full con-                                        quires a quarter (Mistral and Yi) or even one
text length to reach the full model results. Based on                                          eighth (LLaMA-2) of the full context to reach
our results, we consider two policies for the other                                            within one point of the topline.
tasks: TOVA and Window+4, our best baseline.                                                      Figure 5 shows the QASPER results. The gap
                                                                                               between TOVA and the baselines is large, in some
                                                                                               cases reaching beyond 5 F1 points. Nonetheless,
                                                                                               here TOVA needs half of the full context to perform
             8                                                                                       9
                 We ablate other policies in App. A.                                                     Base LLMs numbers are reported in App. F.
                          TOVA wins          Tie    Topline wins      Multi-            256     512    1,024   2,048    4,096
                                                                      state size                                        (full)
                    256 6%            47%           47%               Memory (Gig.)     0.15    0.28   0.56     1.11    2.18




 Multi-state size
                                                                      Maximal batch      139     70     35       17        8
                                                                      Rel. throughput     8.5    4.8    3.1      1.7       1
                    512   10%               71%           19%


                                                                     Table 1: TOVA substantially reduces memory require-
                                                                     ments (first row), and accordingly allows for increased
                    1024 5%                   88%               6%   batch size (second) and throughput (third row). The first
                                                                     row is with a batch size of 1; the second row shows the
                                                                     maximal batch size for decoding the same number of
Figure 6: GPT-4 preference over stories generated by                 tokens on a single V100 machine. The last row is the
the full model and using TOVA.                                       overall decoding throughput when the maximum batch
                                                                     size is employed, relative to a full multi-state size.

within one F1 point of the topline, and outperforms
all baselines across all multi-state sizes.                          and the tokens frequently kept by it (Sec. 7.3).
                                                                     Throughout the section we use LLaMA-2-7B.
6.3                  Text Generation
We compare TOVA to the topline on text generation.                   7.1   TOVA is Time- and Memory-Efficient
We first note that limiting the multi-state size makes               As discussed in Sec. 2.2, caching the K, V matrices
the generated text shorter: the average story length                 in transformer autoregressive decoding is common
for the full model is 1,566 tokens. This value is kept               in current frameworks. When employing TOVA
for a multi-state size of 1,024, but drops to 1,503                  as a cache compression policy, these matrices are
with 512 tokens and to 1,361 with 256 tokens.                        compressed, which leads to a proportional reduc-
   Figure 6 shows the evaluation results of the sto-                 tion in memory requirements (Tab. 1, first row).
ries using GPT-4. Using 256 tokens our policy                        Importantly, beyond the the KV cache, the LLM
losses to the topline in 47% of cases, while win-                    decoding memory consumption is determined by
ning or tying in the remaining cases. This loss rate                 two additional factors: the model size (e.g., num-
decreases substantially to 19% with 512 tokens and                   ber of layers, hidden size), and the batch size. As
further to only 6% with 1,024 tokens. Importantly,                   the former is fixed, caching effectively limits the
our policy is also preferred over the topline in 5–                  inference batch-size. Table 1 presents the maxi-
10% of the cases in all multi-state sizes considered.                mum batch size that can be used in our setup for
                                                                     decoding sequences of length 4,096, along with the
6.4                  Discussion                                      corresponding throughput (tokens/sec) while de-
Our results indicate that transformer decoder LLMs                   coding 512 sequences (totaling 2M tokens). TOVA
often behave empirically as bounded MSRNN: in                        with a multi-state of 512, which performs compara-
2/4 tasks, using TOVA with as little as 1/8–1/4 of                   bly to the full (4,096) model (Sec. 6), allows almost
the multi-state size yields comparable results to the                a 9X increase in batch size, and a corresponding
topline. The other two tasks, text generation and re-                speedup of 4.8X compared to the full model.
trieval QA, seem to require larger multi-state sizes,
though still maintain comparable performance us-                     7.2   Extrapolation with TOVA
ing half of the full multi-state. This suggests that                 We further test the ability of bounded MSRNNs in
the conversion of a transformer into an RNN rein-                    handling longer texts, i.e., beyond the training se-
troduces the inherent challenges associated with                     quence length. Using TOVA, this requires adapting
RNNs, as they encounter difficulties with retrieving                 the positional encoding of cached tokens to avoid
distant information (Hochreiter and Schmidhuber,                     values unseen during training. To do so, we com-
1997; Arjovsky et al., 2016; Jelassi et al., 2024).                  press the gap g between adjacent token represen-
                                                                     tations to be ln(ln(g)),10 while keeping g fixed if
7               Analysis                                             g ≤ 10 to retain local sensitivity. E.g., for adjacent
We analyze TOVA in terms of memory and through-                         10
                                                                           Preliminary experiments with other compression func-
put efficiency (Sec. 7.1), extrapolation (Sec. 7.2),                 tions, e.g., ln(g) and sqrt(g) showed inferior results.
               8.2                                                                                      4000
                                                                     Window+4
               8.0                                                   TOVA                               3500

               7.8                                                                                      3000



                                                                                      Avg #steps kept
                                                                                                                                                      256

  Perplexity
               7.6                                                                                      2500
                                                                                                                                                      512
                                                                                                                                                      1024
               7.4                                                                                      2000                                          2048
                                                                                                        1500
               7.2
                                                                                                        1000
               7.0
                                                                                                         500
               6.8
                             10K   20K      30K     40K       50K    60K       70K                             0    5         10          15     20          25
                                             Input Length                                                                    Token position

Figure 7: TOVA successfully extrapolates well beyond                                 Figure 9: The average number of steps a token is kept
pretraining context length, and outperforms Window+4.                                in the multi-state when applying TOVA as a function of
Each point is the average over all previous tokens.                                  token position. Different lines are different multi-state
                                                                                     sizes. The very first token is kept through the entire
                         0                                                           context, while next tokens are dropped far earlier.


                      1024                                                           Recency is not all you need Much like most
                                                                                     compression policies (Sec. 5.1), TOVA preserves
                                                                                     recent tokens. Figure 8 illustrates the tokens kept
               Step   2048
                                                                                     by TOVA in the final layer for one PG-19 example,
                                                                                     using a multi-state size of 512.11 We see a clear
                      3072                                                           window trend, indicating the importance of recent
                                                                                     tokens. Nonetheless, we also observe that many
                      4096                                                           older tokens are kept. To quantify this, we compute
                             0       1024         2048        3072      4096         the proportion of recent tokens of all tokens kept in
                                            Attended tokens
                                                                                     the multi-state, averaged across examples, layers,
Figure 8: The tokens kept by TOVA in the final layer of                              and positions. We find that only 73–76% of the
LLaMA-2-7B on one PG-19 example. Rows represent                                      tokens are recent. This suggests that while recent
decoding steps, and columns tokens attended to.
                                                                                     tokens are important, they are far from sufficient.
                                                                                     Importantly, unlike existing policies that handcraft
                                                                                     the recent window (Xiao et al., 2023; Zhang et al.,
tokens with positions (i, i + g), the new positions
                                                                                     2023), TOVA identifies it automatically. We turn
will be (i, i + ln(ln(g))), or (i, i + g) if g ≤ 10.
                                                                                     to study which early tokens tend to be kept, consid-
   We report the average perplexity on the first 70K
                                                                                     ering two dimensions: position and content.
tokens of all PG-19 books with at least that number
of tokens (52 books in total). We use a multi-state                                  The first token matters Figure 9 shows the num-
size of 512. As models struggle to extrapolate                                       ber of decoding steps each of the first 25 tokens
to such long contexts, we only compare TOVA                                          is kept (averaged across layers and examples). As
with Window+4, which has been shown to support                                       previously observed (Han et al., 2023; Xiao et al.,
such contexts (Xiao et al., 2023; Han et al., 2023).                                 2023), we find that the first token is kept until the
Our results (Fig. 7) show that TOVA extrapolates                                     end of the sequence across all multi-state sizes.
well up to 70K tokens with a similar performance                                     However, other early tokens are dropped far faster.
to the shorter contexts (less than 0.5 PPL points
                                                                                     Not all tokens are equally kept As indicated
difference), while outperforming Window+4.
                                                                                     by Fig. 8, some tokens last much longer than others.
                                                                                     To further study it, we map each token to its part-of-
7.3            Which Tokens Matter?                                                  speech tag using NLTK (Bird et al., 2009), and plot
Our results indicate that most tokens may be                                         the tags that last longest in Tab. 2. Our results show
dropped from memory as generation progresses.                                        that, as observed by previous work (Clark et al.,
We characterize the tokens frequently dropped by                                     2019; Zhang et al., 2023; Ge et al., 2024), punc-
                                                                                         11
running TOVA on 31 PG-19 instances.                                                                 See App. G for the illustrations of all layers.
           Multi-state                                   ple ways of limiting the cache size in transformers.
                  size    256   512    1024   2048       A recent followup work (Ge et al., 2024) showed
    Tag
                                                         that manually caching specific tokens like “.” and
    Avg.                 249    481    897    1537
                                                         “,” further boosts H2 O performance. We showed
    POS                  1134   1393   1736   2061       that TOVA does so without manually selecting to-
    ”                     845   1101   1413   1774
    $                     329    724   1276   2123       kens (Sec. 7.3). Anagnostidis et al. (2023) intro-
    )                     379    670   1161   1558       duced a learned approach over LLMs that limits
    .                     350    645   1117   1677       the cache consumption of transformers. Yun et al.
    NNPS                  321    578   1042   1671
    \n                    303    550    969   1538       (2023) and Berchansky et al. (2023) proposed token
                                                         pruning and token combining.
Table 2: Mean number of steps tokens are kept in the        Concurrent to our work, Ren and Zhu (2024)
multi-state with TOVA, grouped by part-of-speech tags.   suggested robustness measures to choose which
Columns represent the multi-state size. Here we report   states to drop; Brandon et al. (2024) showed that
the tokens kept the longest, see full table in App. H.   KV cache can be shared across layers; Yang et al.
                                                         (2024) proposed a pyramid structure across layers
                                                         to reduce cache size; Li et al. (2024) and Zandieh
tuation and other special symbols tend to be kept.
                                                         et al. (2024) suggested clustering the KV cache,
However, we also identify other tokens that tend
                                                         and Kang et al. (2024) proposed to quantize and
to stay longer, e.g., possessive endings (POS) and
                                                         approximate it. None of these works drew a con-
proper nouns (NNPS). Studying the role of these
                                                         nection between RNNs and transformers.
tokens is an exciting direction for future work.
                                                         New RNN variants Recent work aimed to revive
8   Related Work                                         RNNs in NLP. S4 (Gu et al., 2022) and its succes-
                                                         sors (Gupta et al., 2022; Mehta et al., 2023; Gu
Transformers and RNNs Several works have
                                                         and Dao, 2023) elevate state spaces to form linear
tried to bridge the gap between RNNs and trans-
                                                         RNNs. Other work introduced RNN variants that
formers. Hutchins et al. (2022) employed a hybrid
                                                         train effectively (Merity, 2019; Orvieto et al., 2023;
approach that attends both to recent tokens and to
                                                         Yang et al., 2023; Beck et al., 2024).
further hidden states. Sun et al. (2023) substituted
the self-attention layer with a convolution layer that   Simplifying transformers Previous work has
can be applied recurrently. Peng et al. (2023) ad-       shown that many transformer attention heads can
justed the self-attention layer to perform recurrence    be pruned (Michel et al., 2019; Li et al., 2021) or
at inference. So et al. (2022) proposed a model with     replaced with static weights (Hassid et al., 2022).
repeated layers to perform recurrent computations        Several works replaced the attention mechanism
over the signal, rather than over time.                  in transformers with efficient variants (Peng et al.,
   Most related to this work are Katharopoulos et al.    2021; Choromanski et al., 2021; Liu et al., 2021;
(2020) and Peng et al. (2022). The former sug-           Lee-Thorp et al., 2022). We show that transformer
gested that transformers can be used in a recur-         decoders can be reduced to bounded MSRNNs.
rent manner, and proposed a linear transformer for
doing so. The latter presented transformers with         9   Conclusion
bounded memory, showing that several transformer
variants such as Linformer (Wang et al., 2020) and       In this work, we redefined decoder transformers
window attention can be interpreted as instances         as a form of multi-state RNNs (MSRNN) with an
of their framework. Unlike us, these works treat         unbounded multi-state size. We then showed that
the memory as a single state, without an explicit        they can be compressed to bounded MSRNNs by
mapping from tokens to states. Moreover, unlike          limiting the number of tokens they can handle at
our approach, the works above require a dedicated        each decoding step.
training, and cannot operate on existing LLMs.              We introduced TOVA, a conceptually simple
                                                         compression method that selects which tokens to
Limited KV cache Window attention (Wang                  keep using their attention scores. We showed that
et al., 2019; Beltagy et al., 2020; Zaheer et al.,       TOVA is superior compared to existing compres-
2020) and its variants (e.g., H2 O, Zhang et al.,        sion policies; in many cases, TOVA performs com-
2023; SCISSORHANDS, Liu et al., 2024) are sim-           parably to the full (unbounded) model, while re-
quiring 1/8–1/4 of the multi-state size. TOVA also        Kopp, Günter Klambauer, Johannes Brandstetter, and
allows processing long inputs, up to 70K tokens.          Sepp Hochreiter. 2024. xLSTM: Extended long short-
                                                          term memory. arXiv:2405.04517.
   Our findings shed light on the inter-working
of transformers, and their connections to RNNs.         Iz Beltagy, Matthew E. Peters, and Arman Cohan.
They also have practical value—they can reduce             2020. Longformer: The long-document transformer.
the LLM cache size by up to 88% and increase               arXiv:2004.05150.
throughput by 4.8X.                                     Moshe Berchansky, Peter Izsak, Avi Caciularu, Ido
                                                         Dagan, and Moshe Wasserblat. 2023. Optimizing
Limitations                                              retrieval-augmented reader models via token elimina-
                                                         tion. arXiv:2310.13682.
Evaluating models on long text generation is com-
putationally expensive and might limit others from      Steven Bird, Ewan Klein, and Edward Loper. 2009. Nat-
                                                           ural language processing with Python: analyzing text
reproducing our results. Further, the evaluation of        with the natural language toolkit. O’Reilly Media,
such task is extremely complicated, even for hu-           Inc.
mans. We therefore resort to GPT-4 to compare
                                                        William Brandon, Mayank Mishra, Aniruddha
the output of our TOVA policy compared to the
                                                          Nrusimha, Rameswar Panda, and Jonathan Ragan
topline model (Sec. 6.3). We recognize that this is       Kelly. 2024. Reducing transformer key-value cache
far from perfect, and will most likely not catch the      size with cross-layer attention. arXiv:2405.12981.
full breadth of evaluating text quality. Finally, our
                                                        Tom Brown, Benjamin Mann, Nick Ryder, Melanie
evaluation framework focuses on English tasks. It         Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind
is not unlikely that languages with more flexible         Neelakantan, Pranav Shyam, Girish Sastry, Amanda
word order will make different use of the atten-          Askell, et al. 2020. Language models are few-shot
tion mechanism, and thus might require a larger           learners. Advances in neural information processing
                                                          systems, 33:1877–1901.
multi-state size.
                                                        Shouyuan Chen, Sherman Wong, Liangjian Chen, and
Ethics Statement                                          Yuandong Tian. 2023. Extending context window of
                                                          large language models via positional interpolation.
Our work has the potential to dramatically re-            arXiv:2306.15595.
duce the memory footprint of transformer LLMs,
                                                        Wei-Lin Chiang, Zhuohan Li, Zi Lin, Ying Sheng,
thereby potentially increasing their adoption by
                                                         Zhanghao Wu, Hao Zhang, Lianmin Zheng, Siyuan
users with limited hardware access.                      Zhuang, Yonghao Zhuang, Joseph E. Gonzalez, Ion
   This work does not collect any new data, and          Stoica, and Eric P. Xing. 2023. Vicuna: An open-
only uses open source models, and public data col-       source chatbot impressing GPT-4 with 90%* Chat-
lected by other sources.                                 GPT quality.
                                                        Krzysztof Marcin Choromanski, Valerii Likhosherstov,
Acknowledgements                                          David Dohan, Xingyou Song, Andreea Gane, Tamas
                                                          Sarlos, Peter Hawkins, Jared Quincy Davis, Afroz
We thank Miri Varshavsky Hassid for the great feed-       Mohiuddin, Lukasz Kaiser, David Benjamin Be-
back and moral support. This work was supported           langer, Lucy J Colwell, and Adrian Weller. 2021.
in part by NSF-BSF grant 2020793.                         Rethinking attention with performers. In Interna-
                                                          tional Conference on Learning Representations.
                                                        Kevin Clark, Urvashi Khandelwal, Omer Levy, and
References                                                Christopher D. Manning. 2019. What does BERT
Sotiris Anagnostidis, Dario Pavllo, Luca Biggio,          look at? an analysis of BERT’s attention. In Pro-
  Lorenzo Noci, Aurelien Lucchi, and Thomas Hof-          ceedings of the 2019 ACL Workshop BlackboxNLP:
  mann. 2023. Dynamic context pruning for efficient       Analyzing and Interpreting Neural Networks for NLP,
  and interpretable autoregressive transformers. In       pages 276–286, Florence, Italy. Association for Com-
  Thirty-seventh Conference on Neural Information         putational Linguistics.
  Processing Systems.
                                                        Pradeep Dasigi, Kyle Lo, Iz Beltagy, Arman Cohan,
Martin Arjovsky, Amar Shah, and Yoshua Bengio. 2016.      Noah A. Smith, and Matt Gardner. 2021. A dataset
  Unitary evolution recurrent neural networks. In In-     of information-seeking questions and answers an-
  ternational conference on machine learning, pages       chored in research papers. In Proceedings of the
 1120–1128. PMLR.                                         2021 Conference of the North American Chapter of
                                                          the Association for Computational Linguistics: Hu-
Maximilian Beck, Korbinian Pöppel, Markus Span-           man Language Technologies, pages 4599–4610, On-
 ring, Andreas Auer, Oleksandra Prudnikova, Michael       line. Association for Computational Linguistics.
Jeffrey L. Elman. 1990. Finding structure in time. Cog-      Angelos Katharopoulos, Apoorv Vyas, Nikolaos Pap-
   nitive Science, 14(2):179–211.                              pas, and François Fleuret. 2020. Transformers are
                                                               rnns: Fast autoregressive transformers with linear
Suyu Ge, Yunan Zhang, Liyuan Liu, Minjia Zhang,                attention. In International conference on machine
  Jiawei Han, and Jianfeng Gao. 2024. Model tells you          learning, pages 5156–5165. PMLR.
  what to discard: Adaptive KV cache compression for
  LLMs. In ICLR 2024.                                        James Lee-Thorp, Joshua Ainslie, Ilya Eckstein, and
                                                               Santiago Ontanon. 2022. FNet: Mixing tokens with
Albert Gu and Tri Dao. 2023. Mamba: Linear-                    Fourier transforms. In Proceedings of the 2022 Con-
  time sequence modeling with selective state spaces.          ference of the North American Chapter of the As-
  arXiv:2312.00752.                                            sociation for Computational Linguistics: Human
                                                               Language Technologies, pages 4296–4313, Seattle,
Albert Gu, Karan Goel, and Christopher Ré. 2022. Ef-           United States. Association for Computational Lin-
  ficiently modeling long sequences with structured            guistics.
  state spaces. In International Conference on Learn-
  ing Representations.                                       Jiaoda Li, Ryan Cotterell, and Mrinmaya Sachan. 2021.
                                                                Differentiable subset pruning of transformer heads.
Ankit Gupta, Albert Gu, and Jonathan Berant. 2022. Di-          Transactions of the Association for Computational
  agonal state spaces are as effective as structured state      Linguistics, 9:1442–1459.
  spaces. Advances in Neural Information Processing
  Systems, 35:22982–22994.                                   Yuhong Li, Yingbing Huang, Bowen Yang, Bharat
                                                               Venkitesh, Acyr Locatelli, Hanchen Ye, Tianle Cai,
Chi Han, Qifan Wang, Wenhan Xiong, Yu Chen, Heng               Patrick Lewis, and Deming Chen. 2024. Snapkv:
  Ji, and Sinong Wang. 2023. LM-Infinite: Simple               Llm knows what you are looking for before genera-
  on-the-fly length generalization for large language          tion. arXiv:2404.14469.
  models. arXiv:2308.16137.
                                                             Hanxiao Liu, Zihang Dai, David So, and Quoc V Le.
Michael Hassid, Hao Peng, Daniel Rotem, Jungo Kasai,           2021. Pay attention to MLPs. In Advances in Neural
  Ivan Montero, Noah A. Smith, and Roy Schwartz.               Information Processing Systems, volume 34, pages
  2022. How much does attention actually attend?               9204–9215. Curran Associates, Inc.
  questioning the importance of attention in pretrained
  transformers. In Findings of the Association for Com-      Zichang Liu, Aditya Desai, Fangshuo Liao, Weitao
  putational Linguistics: EMNLP 2022, pages 1403–              Wang, Victor Xie, Zhaozhuo Xu, Anastasios Kyril-
  1416, Abu Dhabi, United Arab Emirates. Association           lidis, and Anshumali Shrivastava. 2024. Scis-
  for Computational Linguistics.                               sorhands: Exploiting the persistence of importance
                                                               hypothesis for llm kv cache compression at test time.
Sepp Hochreiter and Jürgen Schmidhuber. 1997. Long             Advances in Neural Information Processing Systems,
  short-term memory. Neural computation, 9(8):1735–            36.
  1780.
                                                             Kyle Lo, Lucy Lu Wang, Mark Neumann, Rodney Kin-
                                                               ney, and Daniel Weld. 2020. S2ORC: The semantic
DeLesley Hutchins, Imanol Schlag, Yuhuai Wu, Ethan
                                                               scholar open research corpus. In Proceedings of the
  Dyer, and Behnam Neyshabur. 2022. Block-recurrent
                                                               58th Annual Meeting of the Association for Compu-
  transformers. In Advances in Neural Information
                                                               tational Linguistics, pages 4969–4983, Online. Asso-
  Processing Systems.
                                                               ciation for Computational Linguistics.
Samy Jelassi, David Brandfonbrener, Sham M. Kakade,          Kaokao Lv, Wenxin Zhang, and Haihao Shen. 2023.
  and Eran Malach. 2024. Repeat after me: Trans-               Supervised fine-tuning and direct preference opti-
  formers are better than state space models at copying.       mization on Intel Gaudi2.
  arXiv:2402.01032.
                                                             Harsh Mehta, Ankit Gupta, Ashok Cutkosky, and
Albert Q. Jiang, Alexandre Sablayrolles, Arthur Men-           Behnam Neyshabur. 2023. Long range language
  sch, Chris Bamford, Devendra Singh Chaplot, Diego            modeling via gated state spaces. In The Eleventh In-
  de las Casas, Florian Bressand, Gianna Lengyel,              ternational Conference on Learning Representations.
  Guillaume Lample, Lucile Saulnier, Lélio Re-
  nard Lavaud, Marie-Anne Lachaux, Pierre Stock,             Stephen Merity. 2019. Single headed attention RNN:
  Teven Le Scao, Thibaut Lavril, Thomas Wang, Timo-             Stop thinking with your head. arXiv:1911.11423.
  thée Lacroix, and William El Sayed. 2023. Mistral
  7B. arXiv:2310.06825.                                      Paul Michel, Omer Levy, and Graham Neubig. 2019.
                                                               Are sixteen heads really better than one? In Ad-
Hao Kang, Qingru Zhang, Souvik Kundu, Geonhwa                  vances in Neural Information Processing Systems,
  Jeong, Zaoxing Liu, Tushar Krishna, and Tuo Zhao.            volume 32. Curran Associates, Inc.
  2024. Gear: An efficient kv cache compression
  recipe for near-lossless generative inference of llm.      Antonio Orvieto, Samuel L Smith, Albert Gu, Anushan
  arXiv:2403.05527.                                            Fernando, Caglar Gulcehre, Razvan Pascanu, and
  Soham De. 2023. Resurrecting recurrent neural net-       David R. So, Wojciech Mańke, Hanxiao Liu, Zihang
  works for long sequences. In Proceedings of the            Dai, Noam Shazeer, and Quoc V. Le. 2022. Primer:
  40th International Conference on Machine Learning,         Searching for efficient transformers for language
  ICML’23. JMLR.org.                                         modeling. arXiv:2109.08668.
Gryphe Padar. 2023. Mythologic-l2-13b.                     Yutao Sun, Li Dong, Shaohan Huang, Shuming Ma,
                                                             Yuqing Xia, Jilong Xue, Jianyong Wang, and
Bo Peng, Eric Alcaide, Quentin Anthony, Alon Al-             Furu Wei. 2023.     Retentive network: A suc-
  balak, Samuel Arcadinho, Stella Biderman, Huanqi           cessor to transformer for large language models.
  Cao, Xin Cheng, Michael Chung, Leon Derczynski,            arXiv:2307.08621.
  Xingjian Du, Matteo Grella, Kranthi Gv, Xuzheng
  He, Haowen Hou, Przemyslaw Kazienko, Jan Ko-             Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier
  con, Jiaming Kong, Bartłomiej Koptyra, Hayden              Martinet, Marie-Anne Lachaux, Timothée Lacroix,
  Lau, Jiaju Lin, Krishna Sri Ipsit Mantri, Ferdinand        Baptiste Rozière, Naman Goyal, Eric Hambro, Faisal
  Mom, Atsushi Saito, Guangyu Song, Xiangru Tang,            Azhar, Aurelien Rodriguez, Armand Joulin, Edouard
  Johan Wind, Stanisław Woźniak, Zhenyuan Zhang,            Grave, and Guillaume Lample. 2023a. LLaMA:
  Qinghua Zhou, Jian Zhu, and Rui-Jie Zhu. 2023.             Open and efficient foundation language models.
  RWKV: Reinventing RNNs for the transformer era.            arXiv:2302.13971.
  In Findings of the Association for Computational
  Linguistics: EMNLP 2023, pages 14048–14077, Sin-         Hugo Touvron, Louis Martin, Kevin Stone, Peter Al-
  gapore. Association for Computational Linguistics.         bert, Amjad Almahairi, Yasmine Babaei, Nikolay
                                                             Bashlykov, Soumya Batra, Prajjwal Bhargava, Shruti
Hao Peng, Jungo Kasai, Nikolaos Pappas, Dani                 Bhosale, Dan Bikel, Lukas Blecher, Cristian Canton
  Yogatama, Zhaofeng Wu, Lingpeng Kong, Roy                  Ferrer, Moya Chen, Guillem Cucurull, David Esiobu,
  Schwartz, and Noah A. Smith. 2022. ABC: Atten-             Jude Fernandes, Jeremy Fu, Wenyin Fu, Brian Fuller,
  tion with bounded-memory control. In Proceedings           Cynthia Gao, Vedanuj Goswami, Naman Goyal, An-
  of the 60th Annual Meeting of the Association for          thony Hartshorn, Saghar Hosseini, Rui Hou, Hakan
  Computational Linguistics (Volume 1: Long Papers),         Inan, Marcin Kardas, Viktor Kerkez, Madian Khabsa,
  pages 7469–7483, Dublin, Ireland. Association for          Isabel Kloumann, Artem Korenev, Punit Singh Koura,
  Computational Linguistics.                                 Marie-Anne Lachaux, Thibaut Lavril, Jenya Lee, Di-
                                                             ana Liskovich, Yinghai Lu, Yuning Mao, Xavier Mar-
Hao Peng, Nikolaos Pappas, Dani Yogatama, Roy                tinet, Todor Mihaylov, Pushkar Mishra, Igor Moly-
  Schwartz, Noah A. Smith, and Lingpeng Kong. 2021.          bog, Yixin Nie, Andrew Poulton, Jeremy Reizen-
  Random feature attention. In Proc. of ICLR.                stein, Rashi Rungta, Kalyan Saladi, Alan Schelten,
Reiner Pope, Sholto Douglas, Aakanksha Chowdhery,            Ruan Silva, Eric Michael Smith, Ranjan Subrama-
  Jacob Devlin, James Bradbury, Anselm Levskaya,             nian, Xiaoqing Ellen Tan, Binh Tang, Ross Tay-
  Jonathan Heek, Kefan Xiao, Shivani Agrawal, and            lor, Adina Williams, Jian Xiang Kuan, Puxin Xu,
  Jeff Dean. 2022. Efficiently scaling transformer in-       Zheng Yan, Iliyan Zarov, Yuchen Zhang, Angela Fan,
  ference. arXiv:2211.05102.                                 Melanie Kambadur, Sharan Narang, Aurelien Ro-
                                                             driguez, Robert Stojnic, Sergey Edunov, and Thomas
Ofir Press, Noah A. Smith, and Mike Lewis. 2022. Train       Scialom. 2023b. LLaMA 2: Open foundation and
  short, test long: Attention with linear biases enables     fine-tuned chat models. arXiv:2307.09288.
  input length extrapolation. In The Tenth International
  Conference on Learning Representations, ICLR 2022,       Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob
  Virtual Event, April 25-29, 2022. OpenReview.net.          Uszkoreit, Llion Jones, Aidan N Gomez, Łukasz
                                                             Kaiser, and Illia Polosukhin. 2017. Attention is all
Alec Radford, Jeff Wu, Rewon Child, David Luan,              you need. Advances in neural information processing
  Dario Amodei, and Ilya Sutskever. 2019. Language           systems, 30.
  models are unsupervised multitask learners.
                                                           Alex Wang, Richard Yuanzhe Pang, Angelica Chen, Ja-
Jack W. Rae, Anna Potapenko, Siddhant M. Jayaku-             son Phang, and Samuel R. Bowman. 2022. SQuAL-
   mar, Chloe Hillier, and Timothy P. Lillicrap. 2020.       ITY: Building a long-document summarization
   Compressive transformers for long-range sequence          dataset the hard way. In Proceedings of the 2022 Con-
   modelling. In International Conference on Learning        ference on Empirical Methods in Natural Language
  Representations.                                           Processing, pages 1139–1156, Abu Dhabi, United
                                                             Arab Emirates. Association for Computational Lin-
Siyu Ren and Kenny Q. Zhu. 2024. On the efficacy of          guistics.
  eviction policy for key-value constrained generative
  language model inference. arXiv:2402.06262.              Peiyi Wang, Lei Li, Liang Chen, Zefan Cai, Dawei Zhu,
                                                             Binghuai Lin, Yunbo Cao, Qi Liu, Tianyu Liu, and
Uri Shaham, Maor Ivgi, Avia Efrat, Jonathan Berant,          Zhifang Sui. 2023. Large language models are not
  and Omer Levy. 2023. ZeroSCROLLS: A zero-shot              fair evaluators. arXiv:2305.17926.
  benchmark for long text understanding. In Find-
  ings of the Association for Computational Linguis-       Sinong Wang, Belinda Z. Li, Madian Khabsa, Han Fang,
  tics: EMNLP 2023, pages 7977–7989, Singapore.               and Hao Ma. 2020. Linformer: Self-attention with
  Association for Computational Linguistics.                  linear complexity. arXiv:2006.04768.
Zhiguo Wang, Patrick Ng, Xiaofei Ma, Ramesh Nallap-          A    Policy Ablation
  ati, and Bing Xiang. 2019. Multi-passage BERT: A
  globally normalized BERT model for open-domain             We ablate all policies presented in Sec. 5.1 and
  question answering. In Proceedings of the 2019 Con-        several TOVA variants with the language mod-
  ference on Empirical Methods in Natural Language           eling task. Specifically we examine: Window,
  Processing and the 9th International Joint Confer-
  ence on Natural Language Processing (EMNLP-                Window+i for i ∈ {1, 4}, H2 O for both per layer
  IJCNLP), pages 5878–5882, Hong Kong, China. As-            and per head approaches and our TOVA policy for
  sociation for Computational Linguistics.                   both per layer and per head approaches. We also
Guangxuan Xiao, Yuandong Tian, Beidi Chen,                   combine TOVA with additionally fixing the first
  Song Han, and Mike Lewis. 2023.       Efficient            i tokens using i ∈ {1, 4}. We consider the same
  streaming language models with attention sinks.            baseline policy as in Sec. 6.1. We use the LLaMA-
  arXiv:2309.17453.                                          2-7B as the backbone model.
Dongjie Yang, XiaoDong Han, Yan Gao, Yao Hu, Shilin             Our results are presented in Tab. 3. As shown
  Zhang, and Hai Zhao. 2024. Pyramidinfer: Pyra-             in Sec. 6.1 the Window policy fails, while the
  mid kv cache compression for high-throughput llm           Window+1 and Window+4 policies maintain
  inference. arXiv:2405.12532.                               much better results (with Window+4 performing
Songlin Yang, Bailin Wang, Yikang Shen, Rameswar             slightly better). The two H2 O policies (head/layer)
  Panda, and Yoon Kim. 2023. Gated linear atten-             produce similar results. Regarding our TOVA poli-
  tion transformers with hardware-efficient training.        cies, the head version performs worse than former
  arXiv:2312.06635.
                                                             policies in most multi-state sizes, while the layer
Alex Young, Bei Chen, Chao Li, Chengen Huang,                version outperforms all other policies. We attribute
  Ge Zhang, Guanwei Zhang, Heng Li, Jiangcheng               this difference to the more robust selection mecha-
  Zhu, Jianqun Chen, Jing Chang, Kaidong Yu, Peng
  Liu, Qiang Liu, Shawn Yue, Senbin Yang, Shiming
                                                             nism employed by the layer version, which requires
  Yang, Tao Yu, Wen Xie, Wenhao Huang, Xiaohui               agreement among all heads to determine the impor-
  Hu, Xiaoyi Ren, Xinyao Niu, Pengcheng Nie, Yuchi           tance of specific tokens. Lastly, when we enhance
  Xu, Yudong Liu, Yue Wang, Yuxuan Cai, Zhenyu Gu,           our TOVA policy with the explicit preservation
  Zhiyuan Liu, and Zonghong Dai. 2024. Yi: Open
                                                             of i initial tokens, the results remain relatively un-
  foundation models by 01.AI.
                                                             changed, implying that our policy inherently retains
Jungmin Yun, Mihyeon Kim, and Youngbin Kim. 2023.            the crucial tokens.
  Focus on the core: Efficient attention via pruned
  token compression for document classification. In          B    Formal Description of Method
  Findings of the Association for Computational Lin-
  guistics: EMNLP 2023, pages 13617–13628, Singa-            Algorithm 1 provides a torch-like implementation
  pore. Association for Computational Linguistics.
                                                             of the TOVA cache compression policy.
Manzil Zaheer, Guru Guruganesh, Kumar Avinava
 Dubey, Joshua Ainslie, Chris Alberti, Santiago On-          C    Prompts
 tanon, Philip Pham, Anirudh Ravula, Qifan Wang,
 Li Yang, et al. 2020. Big bird: Transformers for            The prompts used for the different evaluations
 longer sequences. Advances in neural information            through this work are presented in Tab. 4.
 processing systems, 33:17283–17297.
Amir Zandieh, Insu Han, Vahab Mirrokni, and Amin
                                                             D    Details of Generation Evaluation
 Karbasi. 2024. Subgen: Token generation in sublin-          To evaluate the generated texts, using GPT-4, we
 ear time and memory. arXiv:2402.06082.
                                                             use the gpt-4-0613 version. We drop cases where
Zhenyu Zhang, Ying Sheng, Tianyi Zhou, Tianlong              the model stops generating before reaching the
  Chen, Lianmin Zheng, Ruisi Cai, Zhao Song, Yuan-           memory limit, as both stories are identical. To
  dong Tian, Christopher Ré, Clark Barrett, Zhangyang
  Wang, and Beidi Chen. 2023. H2 o: Heavy-hitter ora-        account for GPT-4’s positional bias (Wang et al.,
  cle for efficient generative inference of large language   2023), we present each pair of stories twice, alter-
  models. arXiv:2306.14048.                                  nating their positions, and only consider a win if
                                                             the same approach is preferred in both cases.
Chunting Zhou, Pengfei Liu, Puxin Xu, Srini Iyer, Jiao
  Sun, Yuning Mao, Xuezhe Ma, Avia Efrat, Ping Yu,
  Lili Yu, Susan Zhang, Gargi Ghosh, Mike Lewis,             E    Experimental Details
  Luke Zettlemoyer, and Omer Levy. 2023. LIMA:
  Less is more for alignment. arXiv:2305.11206.              All experiments are done using bfloat16 floating-
                                                             point precision over Nvidia V100 GPUs. To effec-
             Multi-state
                    size        64         128         256         512       1024        2048     4096
         Policy
            Baseline          17.65      12.97       10.39         8.92       8.04       7.50     7.16
            Window           4812.27    4025.01     3275.58      2184.62    1001.29     240.17    7.16
          Window+1            10.20       8.97        8.22         7.76       7.50       7.33     7.16
          Window+4            10.28       8.98        8.19         7.73       7.46       7.30     7.16
           H2 O-head          10.22       8.97        8.21         7.75       7.49       7.32     7.16
           H2 O-layer         10.20       8.97        8.22         7.76       7.50       7.33     7.16
          TOVA-head           11.13       9.55        8.69         7.90       7.52       7.27     7.16
          TOVA-layer           9.53       8.32        7.71         7.41       7.25       7.17     7.16
         TOVA-layer+1          9.53       8.31        7.71         7.41       7.25       7.17     7.16
         TOVA-layer+4          9.63      8.33        7.72         7.41       7.25        7.17     7.16

Table 3: Perplexity over the PG-19 set using varying multi-state sizes (maximal number of states used), while
ablating several dimensions such as the number of recent tokens in Window+i policies and head vs. layer selection
in H2 O and TOVA. Our TOVA policy dominates the table in all multi-state sizes.

Alg. 1 A torch-like implementation of TOVA. Batch size=1 is assumed for simplicity.
def TOVA(attn_weights, k_cache, v_cache, cache_max_size):
    # k_cache.shape and v_cache.shape are [attn_heads, num_kv, hidden_dim]
    attn_heads, num_q, num_kv = attn_weights.shape
    if num_kv <= cache_max_size:
        return
    # Average last query attention weights across heads:
    mean_attn_weights = mean(attn_weights[:,-1,:], dim=0)
    minimal_idx = argmin(mean_attn_weights) # get the index to drop
    k_cache = concat([k_cache[:, :minimal_idx], k_cache[:, minimal_idx+1:]], dim=1)
    v_cache = concat([v_cache[:, :minimal_idx], v_cache[:, minimal_idx+1:]], dim=1)



tively parallelize the language modeling task for         512.
all tokens in the sequence, we modify the attention
mask to incorporate the different MSRNN policies          H      Full Part-of-Speech Tag Analysis
presented in Sec. 3. Specifically, for Window and         The full version of Tab. 2 is presented in Tab. 5.
Window+i policies, we apply a static masking, as
the reduced tokens are independent with respect to
the attention computation. For H2 O and TOVA, we
adjust the mask according to the attention weights
of the relevant layer.

F   Long Range Understanding with Base
    Models
Figures 10 and 11 show the results for base LLMs
over the SQuALITY and QASPER benchmarks,
respectively.

G    Illustration of the Tokens Retained by
     TOVA
Figures 12 and 13 show illustrations of the tokens
retained (X axis) at each step (Y axis) for every
layer of LLaMA-2-7B, when applying TOVA over
one PG-19 example. We use a multi-state size of
                         LLaMA 2-base on SQuALITY                         Mistral-base on SQuALITY                          YI-base on SQuALITY
        13.5
                                                                                                          11.0
        13.0                                             11.5
                                                                                                          10.5

ROUGE
        12.5                                             11.0                                             10.0                              Baseline
                                                                                                                                            Window+4
        12.0                                                                                               9.5                              Topline (full context)
                                                         10.5
                                                                                                                                            TOVA (ours)
        11.5                                                                                               9.0
               6
               25   2
                    51      24           48         96          6
                                                                25   2
                                                                     51     24           48          96          6
                                                                                                                 25   2
                                                                                                                      51    24            48                   96
                           10          20           40                     10          20            40                    10           20                   40
                                Multi-state size                                Multi-state size                                Multi-state size


                            Figure 10: Geometric mean of ROUGE-1/2/L for SQuALITY using the base LLMs.




                         LLaMA 2-base on QASPER                           Mistral-base on QASPER                            YI-base on QASPER
        27                                               36                                               39
                                                                                                          36
                                                         33                                               33
        24                                               30                                               30
                                                                                                          27
                                                         27                                               24
F1      21                                                                                                21
                                                         24                                               18                                Baseline
                                                                                                          15                                Window+4
                                                         21                                               12
        18                                                                                                 9                                Topline (full context)
                                                         18                                                6                                TOVA (ours)
                                                         15                                                3
             256    2
                   51      24           48          96        256    2
                                                                    51     24           48           96        256    2
                                                                                                                     51    24            48                   96
                          10          20            40                    10          20             40                    10          20                   40
                               Multi-state size                                Multi-state size                                 Multi-state size


                                         Figure 11: F1 scores over the QASPER benchmark using base LLMs.
Task               Prompt
SQuALITY           {Story}

                   Answer the question in a paragraph.

                   Question:

                   {Question}

                   Answer:
QASPER             {Article}

                   Answer the question as concisely as you can, using a single phrase or sentence if
                   possible. If the question cannot be answered based on the information in the article,
                   write “unanswerable”. If the question is a yes/no question, answer “yes”, “no”, or
                   “unanswerable”.

                   Question:

                   {Question}

                   Answer:
Story Generation   ### Instruction:
                   Write a very long story (at least 4,000 words). The story should include at least 20
                   named characters, spans 3 countries and 9 cities, at least 10 chapters and should have a
                   lot of plot twists.

                   ### Response:
GPT- Evaluation    Help me decide which response is better given the prompt:
                   {Prompt body for story generation}
                   Which of the following responses is better (the responses are separated by ’—————
                   ———’):

                   Response (A):
                   {First Response}

                   ————————

                   Response (B):
                   {Second Response}

                   Comparing these two responses, which response is better (A), (B) or (C) for equal
                   quality? please select one and only one option, be as concisely as you can, using a single
                   phrase.

                                Table 4: Prompts used for our experiments.
          0
                           Layer 0                        0
                                                                         Layer 1                        0
                                                                                                                       Layer 2                        0
                                                                                                                                                                     Layer 3

       1024                                            1024                                          1024                                          1024


Step   2048                                     Step   2048                                   Step   2048                                   Step   2048

       3072                                            3072                                          3072                                          3072

       4096                                            4096                                          4096                                          4096
              0     1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096


          0
                           Layer 4                        0
                                                                         Layer 5                        0
                                                                                                                       Layer 6                        0
                                                                                                                                                                     Layer 7

       1024                                            1024                                          1024                                          1024


Step   2048                                     Step   2048                                   Step   2048                                   Step   2048

       3072                                            3072                                          3072                                          3072

       4096                                            4096                                          4096                                          4096
              0     1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096


          0
                           Layer 8                        0
                                                                         Layer 9                        0
                                                                                                                       Layer 10                       0
                                                                                                                                                                     Layer 11

       1024                                            1024                                          1024                                          1024


Step   2048                                     Step   2048                                   Step   2048                                   Step   2048

       3072                                            3072                                          3072                                          3072

       4096                                            4096                                          4096                                          4096
              0     1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096


          0
                           Layer 12                       0
                                                                         Layer 13                       0
                                                                                                                       Layer 14                       0
                                                                                                                                                                     Layer 15

       1024                                            1024                                          1024                                          1024


Step   2048                                     Step   2048                                   Step   2048                                   Step   2048

       3072                                            3072                                          3072                                          3072

       4096                                            4096                                          4096                                          4096
              0     1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096


          0
                           Layer 16                       0
                                                                         Layer 17                       0
                                                                                                                       Layer 18                       0
                                                                                                                                                                     Layer 19

       1024                                            1024                                          1024                                          1024


Step   2048                                     Step   2048                                   Step   2048                                   Step   2048

       3072                                            3072                                          3072                                          3072

       4096                                            4096                                          4096                                          4096
              0     1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096
                      Attended tokens                               Attended tokens                               Attended tokens                               Attended tokens


                  Figure 12: The full illustration corresponding to Fig. 8 of the tokens kept by TOVA for all layers of LLaMA-2-7B
                  on one PG-19 example. Each row represents a decoding step, and each column is a token attended to. Layers 0–19.
          0
                         Layer 20                       0
                                                                       Layer 21                       0
                                                                                                                     Layer 22                       0
                                                                                                                                                                   Layer 23

       1024                                          1024                                          1024                                          1024


Step   2048                                   Step   2048                                   Step   2048                                   Step   2048

       3072                                          3072                                          3072                                          3072

       4096                                          4096                                          4096                                          4096
              0   1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096


          0
                         Layer 24                       0
                                                                       Layer 25                       0
                                                                                                                     Layer 26                       0
                                                                                                                                                                   Layer 27

       1024                                          1024                                          1024                                          1024


Step   2048                                   Step   2048                                   Step   2048                                   Step   2048

       3072                                          3072                                          3072                                          3072

       4096                                          4096                                          4096                                          4096
              0   1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096


          0
                         Layer 28                       0
                                                                       Layer 29                       0
                                                                                                                     Layer 30                       0
                                                                                                                                                                   Layer 31

       1024                                          1024                                          1024                                          1024


Step   2048                                   Step   2048                                   Step   2048                                   Step   2048

       3072                                          3072                                          3072                                          3072

       4096                                          4096                                          4096                                          4096
              0   1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096             0   1024     2048     3072   4096
                    Attended tokens                               Attended tokens                               Attended tokens                               Attended tokens


                                                            Figure 13: Continuation of Fig. 12 for layers 20–31.
       Multi-state
              size    256    512   1024    2048
 Tag
 Avg.                249     481     897   1537
 POS                 1134   1393   1736    2061
 ”                    845   1101   1413    1774
 $                    329    724   1276    2123
 )                    379    670   1161    1558
 .                    350    645   1117    1677
 NNPS                 321    578   1042    1671
 \n                   303    550    969    1538
 WP$                  255    539   1121    1920
 CD                   301    537    940    1557
 NN                   270    527    983    1628
 NNS                  270    526    978    1618
 NNP                  270    517    951    1613
 FW                   253    511    903    1444
 :                    243    492    940    1570
 JJ                   240    480    918    1598
 VBP                  244    478    882    1504
 JJS                  220    475    953    1689
 UH                   233    474    870    1412
 SYM                  231    471    893    1482
 WDT                  223    462    903    1604
 VBN                  230    462    887    1549
 EX                   244    461    847    1461
 RB                   223    459    892    1566
 ,                    236    453    840    1454
 VBG                  221    445    858    1523
 RBS                  210    441    878    1645
 VBZ                  219    440    844    1492
 CC                   217    437    862    1546
 VBD                  217    432    827    1493
 VB                   214    426    817    1457
 PRP                  217    424    794    1432
 RP                   207    417    811    1485
 WRB                  207    415    800    1502
 WP                   199    405    803    1506
 JJR                  195    403    782    1413
 RBR                  183    397    821    1566
 PDT                  181    391    756    1362
 IN                   190    385    760    1408
 PRP$                 189    383    745    1386
 DT                   190    379    734    1363
 MD                   177    378    754    1392
 TO                   182    368    734    1363

Table 5: Mean number of steps a token lasts, grouped
by part-of-speech tags.
