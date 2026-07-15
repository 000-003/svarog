---
titre: plugin_architecture
categorie: genie-logiciel
source: plugin_architecture.pdf
taille: 3487 Ko
Pages:           21
convertis_le: 2026-07-15 03:07:19
---

Portrayal: Leveraging NLP and Visualization for Analyzing
                                                                Fictional Characters
                                                                       Md Naimul Hoque                                                                        Bhavya Ghai∗
                                                                    nhoque@umd.edu                                                                      bghai@cs.stonybrook.edu
                                                           University of Maryland, College Park                                                          Stony Brook University
                                                                 College Park, MD, USA                                                                   Stony Brook, NY, USA

                                                                             Kari Kraus                                                                     Niklas Elmqvist
                                                                    kkraus@umd.edu                                                                         elm@umd.edu
                                                           University of Maryland, College Park                                                 University of Maryland, College Park




arXiv:2308.04056v1 [cs.HC] 8 Aug 2023
                                                                 College Park, MD, USA                                                                College Park, MD, USA


                                                                                                                         b2
                                          a                                                                                                                                         c




                                         b
                                                                                                                      b1                                                            d

                                                                                                                                                                                    e




                                        Figure 1: Overview of Portrayal using the novel Persuasion by Jane Austen. (a) A control panel for selecting characters
                                        and their trait indicators (e.g., actions). (b) The central panel shows the trait indicators for each character across the chapters.
                                        In this example, we see three indicators (direct speech or discourse, sentiment, and emotion) in three separate views, aligned
                                        vertically. Each row in these views represents a character while each column represents a chapter. The views are synchronized.
                                        For example, on hovering over a cell (b1), the system highlights the character of interest in red (Anne Elliot) and other co-
                                        occurring characters of that chapter in orange. The selected character and chapter (chapter 21 in this case) also appear in the
                                        top (b2). The text editor moves to the corresponding text editor (c). When a user clicks on a cell (b1), the views update to a
                                        sentence wise visualization (d) where each cell represents a sentence of the selected chapter. On hovering over a tile in this view
                                        (d), the system highlights the selected sentence and the mentions of the character in the text editor (e).

                                        ∗ Bhavya Ghai is with Amazon now. He contributed to this work while he was with             ABSTRACT
                                        Stony Brook University.                                                                     Many creative writing tasks (e.g., fiction writing) require authors to
                                        Permission to make digital or hard copies of part or all of this work for personal or
                                                                                                                                    write complex narrative components (e.g., characterization, events,
                                        classroom use is granted without fee provided that copies are not made or distributed
                                        for profit or commercial advantage and that copies bear this notice and the full citation
                                        on the first page. Copyrights for third-party components of this work must be honored.      © 2023 Copyright held by the owner/author(s).
                                        For all other uses, contact the owner/author(s).                                            ACM ISBN 978-1-4503-9893-0/23/07.
                                        DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA                                              https://doi.org/10.1145/3563657.3596000
DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA                                                                                             Hoque et al.


dialogue) over the course of a long story. Similarly, literary schol-         or Samwise Gamgee metamorphizing from Frodo Baggins’s gar-
ars need to manually annotate and interpret texts to understand               dener and best friend into his stalwart champion and protector in
such abstract components. In this paper, we explore how Natural               J.R.R. Tolkien’s The Lord of the Rings (1954). Designing engaging
Language Processing (NLP) and interactive visualization can help              and dynamic characters is challenging for writers as they need to
writers and scholars in such scenarios. To this end, we present Por-          believably show the evolution of the character throughout the story.
trayal, an interactive visualization system for analyzing characters          While the process for developing characters varies from writer to
in a story. Portrayal extracts natural language indicators from a             writer, we believe an analytic tool at the time of editing or revising
text to capture the characterization process and then visualizes              a draft can help writers to identify discrepancies between intended
the indicators in an interactive interface. We evaluated the system           and written text, deciding what edits to make, and how to make
with 12 creative writers and scholars in a one-week-long qualitative          those desired edits. Such analytic support could also help literary
study. Our findings suggest Portrayal helped writers revise their             scholars, who manually annotate the text (i.e., close reading [6]) for
drafts and create dynamic characters and scenes. It helped scholars           understanding characters or for writing a character analysis essay.
analyze characters without the need for any manual annotation,                    We propose Portrayal, a web-based interactive system for
and design literary arguments with concrete evidence.                         analyzing characters in a story. The overarching goal of the tool
                                                                              is to surface character patterns and properties from a written text.
CCS CONCEPTS                                                                  We believe such a tool has the potential to support diverse creative
• Human-centered computing → Visualization systems and                        writing and analysis tasks. The two most relevant user groups and
tools.                                                                        tasks for such a tool are (1) writers, who want to create dynamic and
                                                                              engaging characters, and (2) scholars, who want to analyze, inter-
KEYWORDS                                                                      pret, and critique characters. To inform our research, we reviewed
                                                                              existing literature on narrative fiction, NLP, and visual analytics (§2
Creativity, characters, fiction, natural language processing, visual-
                                                                              and §3) and conducted a formative study (§4) with three creative
ization.
                                                                              writers, three literary scholars, and two participants who were both
ACM Reference Format:                                                         creative writers and literary scholars. The key features of Portrayal
Md Naimul Hoque, Bhavya Ghai, Kari Kraus, and Niklas Elmqvist. 2023.          include (1) a text editor where writers can upload their partial or full
Portrayal: Leveraging NLP and Visualization for Analyzing Fictional           draft while scholars can upload a text written by others (Figure 1c);
Characters. In Designing Interactive Systems Conference (DIS ’23), July 10–   (2) an analytic pipeline that can extract various trait indicators
14, 2023, Pittsburgh, PA, USA. ACM, New York, NY, USA, 21 pages. https:
                                                                              (e.g., actions, emotions, speech, and external appearance) of the
//doi.org/10.1145/3563657.3596000
                                                                              characters that capture their journey over the course of the story (a
                                                                              process referred to as characterization [59]); and (3) an interactive
1    INTRODUCTION                                                             visual interface for visualizing the trait indicators, where users can
Writing and understanding literature are two fundamentally human              investigate single or multiple indicators together (Figure 1).
activities, but today we have the potential to use natural language               To evaluate Portrayal, we conducted a user study involving four
processing (NLP) methods to help in both endeavors. For the writer,           creative writers, four literary scholars, and four participants who
recent tools go beyond mere spelling and grammatical support to               were both. Writers in our study used Portrayal to analyze one of
the use of Large Language Models (LLMs) to support human-AI                   their unpublished drafts independently for a week. In a debriefing
co-writing [11, 23, 45, 69]. In this paradigm, a writer asks the AI to        meeting at the end of the week, we asked them to describe any
generate a section of the story based on a prompt; the writer then            new insights or thoughts arising from using Portrayal. Literary
edits the generated story and provides further prompts. Scholars              scholars followed a similar protocol, except they were asked to
and critics, on the other hand, use language to understand soci-              analyze two stories among four well-known and representative
ety and the literature borne from it. For example, they use Voyant            stories. Our findings suggest that Portrayal helped writers (1) cre-
Tools [61] and Google Ngram Viewer [46] to automatically find                 ate dynamic characters that go through many emotional changes,
the most frequent words and phrases in a corpus. While existing               (2) create dynamic scenes where characters with opposite senti-
tools are useful to writers and scholars, it is still unknown how to          ments and emotions interact, (3) evaluate character arcs, and (4)
best apply NLP to more complex and abstract literary and narra-               find unintentional prioritizing of a group of characters with similar
tive components such as characterization, dialogue, and narrative             social identity (e.g., female characters). Literary scholars reported
structures, and how that can help writers and scholars.                       that Portrayal helped them find tangible evidence to support their
   To explore this design space, we present a study of how charac-            literary arguments as well as find the lack of evidence for an op-
ters, one of the central components to narrative fiction [59], can            posing argument. Further, the scholars noted that Portrayal could
be extracted from a text and represented visually in an interactive           help young scholars write literary essays in coursework and would
environment. Many writers base their stories on rich and complex              work as a probe to facilitate literary conversation and debate. In
characters that drive the plot, almost as if they have a life of their        summary, our contributions are as follows:
own. As a case in point, witness Walter White slowly transform-
ing from milquetoast chemistry teacher to insidious drug kingpin
in AMC’s Breaking Bad (2008); Edmond Dantès evolution from a                     (1) A formative study with eight creative writers and literary
naïve and an innocent young man to a calculating and vengeful                        scholars to identify requirements for understanding and de-
nobleman in The Count of Monte Cristo by Alexandre Dumas (1844);                     veloping characters using NLP and visualization;
Portrayal                                                                                                              DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA


    (2) The design and development of Portrayal, an interactive                         in Jane Austen’s Persuasion (1817), which reveals her confidence,
        system to automatically detect and visualize natural lan-                       maturity, and determination to make her own decisions that have
        guage indicators of character traits; and                                       only come with age:
    (3) A user study with 12 creative writers and literary scholars                            “You should not have suspected me now; the
        to report the application and potential of Portrayal.                                  case is so different, and my age is so
                                                                                               different. If I was wrong in yielding to
2    BACKGROUND: NARRATIVE FICTION AND                                                         persuasion once, remember that it was to
     CHARACTERS                                                                                persuasion exerted on the side of safety,
A narrative fiction is “the narration of a succession of fictional                             not of risk. When I yielded, I thought it
events” [59]. Such narratives are composed of several components                               was to duty, but no duty could be called in
(e.g., events, characters, time, causality, focalization, and narration                        aid here. In marrying a man indifferent to
style). This paper focuses on characters, an essential component                               me, all risk would have been incurred, and
of narrative fiction. According to Chatman [10], a character is a                              all duty violated.”
construct within an abstracted story that is described through a
                                                                                           External Appearance. External appearances such as eye color,
network of personality traits (e.g., Sarrasine is feminine, Othello is
                                                                                        hairstyle, and clothing can indicate a character’s personality. Con-
jealous, Roland Deschain is brave). However, these traits may or
                                                                                        sider the description of Mr. Wednesday from Neil Gaiman’s Ameri-
may not be present in the text directly; they are often displayed and
                                                                                        can Gods (2001):
exemplified through various indicators. The process of describing
the character traits by designing the indicators in the text is called                         His hair was reddish-grey; his beard, little
characterization.                                                                              more than stubble, was greyish-red. A craggy,
   Rimmon-Kenan [59] proposed two types of indicators to un-                                   square face with pale grey eyes. The suit
derstand characterization: (1) direct definition are indicators that                           looked expensive, and was the colour of
explicitly mention traits (e.g., “John is stressed.”); and (2) indirect                        melted vanilla ice-cream. [...] There was
definition are those that do not mention the traits explicitly but                             something strange with his eyes, Shadow thought.
rather indirectly refer to them through activity and examples (e.g.,                           One of them was darker than the other.
“John tapped his foot and looked at his watch.”). The latter, charac-
                                                                                           Environment. A character’s surrounding physical environment
terization through what the character says and does rather than the
                                                                                        (e.g., room, house, street) and the human environment (family, col-
writer directly stating these traits, is known as “show, don’t tell” and
                                                                                        leagues, and social class) can indicate traits. Consider the follow-
is an almost universal rule of thumb in fiction writing. Rimmon-
                                                                                        ing description of Mr. Phileas Fogg, Esq.’s daily haunts from Jules
Kenan [59] proposed four main methods for indirect definition:
                                                                                        Verne’s Around the World in Eighty Days (1872):
actions, speech, appearance, and environment.
                                                                                               He lived alone in his house in Saville Row,
   Actions. Habitual actions or one-time actions can imply a trait.                            whither none penetrated. A single domestic
One-time actions tend to evoke dynamic aspects of a character,                                 sufficed to serve him. He breakfasted and
often playing a pivotal role in a narrative. In contrast, habitual                             dined at the club, at hours mathematically
actions tend to evoke the static aspects of a character. For example,                          fixed, in the same room, at the same table,
Gandalf’s habitual actions in Tolkien’s The Lord of the Rings (1954)                           never taking his meals with other members,
include his occasional pipe smoking and wizardly brooding. Sam                                 much less bringing a guest with him; and went
Spade has a gruff and cynical demeanor1 in Dashiell Hammett’s                                  home at exactly midnight, only to retire at
Maltese Falcon (1930). As for one-time actions, consider the follow-                           once to bed. [...]
ing significant passage from Chapter 2 in Hunger Games (2008) by
                                                                                           Note that there is another category of indicator, analogy, which
Suzanne Collins that cements our view of Katniss Everdeen as both
                                                                                        does not introduce any new indicator but instead reinforces a pre-
brave and loving of her sister Prim:
                                                                                        viously defined trait by analogy. An example would be stating that
       “Prim!” The strangled cry comes out of my                                        a character “is just like his brother.”
       throat, and my muscles begin to move again.                                         Our goal in this paper is to study how these indicators can be
       “Prim!” I don’t need to shove through the                                        extracted using NLP and visualized in an interactive environment.
       crowd. The other kids make way immediately
       allowing me a straight path to the stage.                                        3     RELATED WORK
       I reach her just as she is about to mount
                                                                                        In this section, we provide an overview of analytic and visualization
       the steps. With one sweep of my arm, I push
                                                                                        tools for creative writing and literary analysis.
       her behind me. “I volunteer!” I gasp. “I
       volunteer as tribute!”
                                                                                        3.1    Computational Support for Creative Writing
   Speech. Speech is an essential indicator for characterization. Con-                  Modern creative writers often use a range of computational tools.
sider the following direct speech by the lead character Anne Elliot                     The first kind is text editor-like writing software such as Microsoft
1 Hammett also calls him “a blonde satan,” which is perhaps a little more on the nose   Word or Google Docs. There are several professional and paid soft-
than what is common.                                                                    ware available to writers. For example, Scrivener [47] allows writers
DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA                                                                                        Hoque et al.


to organize a story in sections, add synopsis and notes to each sec-      characters. To do so, scholars need to manually identify the char-
tion, and easily merge or swap between sections. Granthika [24]           acter traits and patterns to write their interpretation (see this blog
is a similar sort of paid service where writers can outline a more        post 2 for a detail overview) of the characters. There are limited com-
detailed narrative world, including character descriptions, major         putational support for this task. One notable tool is eMargin [37],
events in a timeline, and causal constraints on the events. These         providing an interface where scholars can collaboratively annotate
tools primarily enhance organizational capabilities of writers with       a text. However, it does not provide any support to understand
limited feedback on the actual writing.                                   character traits or other narrative components. Our work aims to
    More recently, researchers have proposed several emerging writ-       help scholars analyze nuanced character traits without the need
ing support tools. A dominant trend is the use of LLMs. These tools       of extensive annotation of the text, a novel approach in the digital
can generate text based on a prompt, often helping writers explore        humanities domain.
alternate narrative worlds and creative angles [8, 11, 23, 45, 53, 69].
However, many open issues remain for LLMs based co-writing par-           3.3    Visualizing Text and Narrative Components
adigm such as the lack of capability to generate long coherent texts,     Visualization can reveal hidden patterns in a text [1]. This has fu-
generated text often being perceived as formulaic by writers, and         eled techniques to visualize and summarize a document or corpus.
lack of trust in the machine [53]. Another set of tools use NLP to        Word clouds, a truly community-driven (“vernacular”) form of text
extract patterns from the text that are otherwise difficult to notice.    visualization [67], are one of the most common text summarization
These tools typically focus on providing feedback while writers           technique and appear regularly on the web. Due to the wide appli-
revise their text. For example, Du et al. [15, 16] proposed a tool to     cations of word clouds, researchers have proposed methods to im-
help writers in their iterative revising process. Sterman et al. [64]     prove them [13, 28, 43]. Extending this line of work, TextFlow [12]
proposed an analytic model that allows writers to interact with the       and ThemeDelta [21] proposed two novel interactive visualizations
literary style of an article. DramatVis Personae [30] helps writers       for understanding evolving topics in a text corpus. FacetAtlas [9]
mitigate nuanced social biases in their writing. Dang et al. [14]         visualizes relation between different facets of a corpus. Text visual-
integrated automatic text summarization in a text editor to help          ization can also help specific applications. For example, Jigsaw [63]
writers revise analytical essays.                                         helps investigative journalists link various entities and documents.
    While existing tools are useful, we are not aware of any tools that   Poemage [52] helps literary scholars understand sonic properties
provide analytic feedback to writers for developing characters, or        in a poem. For a detailed overview of text visualization applications
any other narrative components. Writing fiction is a complex task,        for digital humanities, we refer readers to the survey conducted by
often requiring writers to manage several narrative components            Jänicke et al. [35].
such as characters, places, and events to design a engaging story.           In our context, there are four visualizations that are most rel-
We believe analytic support for these narrative components could          evant to our work (Figure 2). StoryLine [25, 48, 65] focuses on
help writers. To demonstrate our research proposal, we propose            grouping characters in a timeline to highlight plotlines in a narra-
an interactive system to represent characters, one of the central         tive. StoryCurves [40] helps scholars analyze non-linear narrative
component to fiction. Our work shows that such a system could help        structures, while StoryPrint [68] helps filmmakers organize movie
writers in their iterative writing process, identifying patterns and      scenes and the characters in it. DramatVis Personae (DVP) [30]
idiosyncrasies that they were unaware of during writing. Another          uses a timeline and a word zone to help writers identify social bi-
unique feature of our tool is the use of interactive visualization,       ases. While each of these works uses characters to represent texts
which enabled us to represent characters visually and help writers        visually, none of them help literary scholars and writers to analyze
use analytic support without the need for algorithmic expertise.          characters, their traits or characterization. We study how to concep-
                                                                          tualize characters using a computational model and visualize them
3.2     Computational Support for Literary                                in a flexible and interactive tool, a novel approach for creativity
                                                                          support tool design.
        Analysis and Digital Humanities
Literary analysis can be divided into two broad areas: close and          4     FORMATIVE STUDY
distant reading. Close reading [6] is the traditional method for ana-     We conducted semi-structured interviews with creative writers
lyzing a text. In this method, scholars carefully read and annotate       and scholars to understand their current workflow, process for
individual words and sentences (e.g., coloring, underlying words) to      developing or analyzing characters, and potential for computational
unravel syntax, semantics, and formal structure. It is an argumen-        support in this regard. Our university’s Institutional Review Board
tative process where scholars express their interpretation of a text      (IRB) approved the study.
with excerpts from the text supporting their arguments. Distant
reading, on the other hand, focuses on finding patterns and statis-       4.1    Participants
tics from a large corpus of texts without the need to extensively
                                                                          We recruited three literary scholars, three creative writers, and two
read the text. Scholars typically rely on programming and text ana-
                                                                          participants who were both literary scholars and creative writers
lytics tools for distant reading. Voyant Tools [61], Google Ngram
                                                                          (Table 1). We recruited participants by advertising in our univer-
Viewer [46], Hedonometer [57], and Wordle [67] are examples of
                                                                          sity’s Department of English, literary center, and on other relevant
tools that support distant reading.
                                                                          campus mailing lists. Our inclusion criteria for literary scholars
   While distant reading helps scaling up analysis to hundreds of
texts, scholars still rely on close reading for critically analyzing      2 https://www.wikihow.com/Write-a-Character-Analysis
Portrayal                                                                                                   DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA



            a                                                           b




            c                                                           d



Figure 2: Visualizations for narrative analysis (formative study). (a) DramatVis Personae (dvp) [30]; (b) StoryCurves [40];
(c) StoryPrint [68]; and (d) StoryLine [25, 48, 65]. The images are used with permission from the respective authors.

                Id   Gender     Age      Profession           Experience                                                    Yrs Exp
                P1   Female     18-24    Literary scholar     BA and MA in English Literature                                   7
                P2   Female     25-34    Literary scholar     Doctoral student focusing at European and African                 10
                                                              Literature (Anglophone and Francophone)
                P3   Male       25-34    Literary scholar     BA and MA in English Literature; Instructor                       12
                P4   Female     25-34    Creative writer      Novels (fiction/non-fiction), short stories, screenplays,         15
                                                              poems, blogs, critiques, and fanfiction
                P5   Female     45-54    Creative writer      Novels (fiction/non-fiction)                                      25
                P6   Male       25-34    Creative writer      Short stories, poems, and fiction                                 12
                P7   Male       35-44    Literary scholar     Doctoral student with interest in using text mining for           18
                                         & Creative writer    contemporary Persian literature; published novelist
                P8   Male       45-54    Literary scholar     MA in English and MFA in creative writing; Instructor             20
                                         & creative writer    at a writing institute; Short stories, fiction
Table 1: Participant demographics for the formative study. The participants can be divided into three main groups:
literary scholars (top), creative writers (middle), and participants who are both (bottom).



included academic training in literature, such as having a bachelor’s       three sets of participants—literary scholars (P1-P3), creative writers
or post-graduate degree in English literature and creative writing          (P4-P6), and participants who were both (P7-P8).
and/or having research experience with literary analysis. For cre-
ative writers, we required participants to have published stories in
their portfolios. Note that literary scholarship and creative writing       4.2    Procedure
are not mutually exclusive—a person can be both. Thus, we have              We conducted the interviews over Zoom. Each interview lasted
                                                                            around 1 hour and was divided into three parts. First, after gath-
                                                                            ering informed consent and a brief introductory discussion, we
DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA                                                                                          Hoque et al.


asked participants to share their current workflow for writing or           scholars reported the annotation task (identifying important words
analyzing. In the second part, we asked writers how they develop            and phrases) to be the most time-consuming and painstaking in
characters while we asked scholars to share how they analyze                close reading.
characters. Finally, we showed participants a few screenshots from
                                                                            4.4.2 How to Computationally Model Characters? During the brain-
current narrative visualization solutions (Figure 2). All of them
                                                                            storming phase of the interviews, several participants were at first
used characters as encoding in the representation, although none
                                                                            confused about how characters can be represented computationally
of them were specifically designed for characterization. To demon-
                                                                            and how that can help them. Screenshots of existing visualizations
strate how interactivity is operationalized in the existing solutions,
                                                                            (Figure 2) helped them understand our research proposal. Writers
we showed a short online demo of DramatVis Personae [30]. We
                                                                            speculated that such a tool for visualizing character traits could help
asked participants their opinion about the visualizations, focus-
                                                                            them identify both intentional and unintentional characterizations.
ing on how similar sort of tools can help them develop or analyze
                                                                            They thought such a tool would be most useful during revising
characters. This part was designed to direct participants toward
                                                                            when reorganizing their thoughts and trying to find a better line
our research focus and incite discussion about the design of our
                                                                            of delivery. Scholars noted that such a tool could work as a visual
future visualization tool. Participants brainstormed with the study
                                                                            index and help them analyze character traits more thoroughly. Par-
administrator and provided suggestions. At the end of the session,
                                                                            ticipants further provided requirements and suggestions for such a
we compensated each participant with a $20 gift card. We provide
                                                                            tool, which are discussed next.
the questionnaire for the interviews as a supplement.
                                                                            4.4.3 System Requirements. This section outlines the system re-
4.3     Analysis                                                            quirements identified from the interviews.
We created an anonymized transcript for each interview from the                Support Analysis for Presence, Actions, Speech, Direct Definition,
recorded audio. Two authors of this paper open-coded the tran-              and Sentiment Analysis. Participants found character presence, which
scripts independently. A code was generated by summarizing rel-             is common in all existing narrative visualizations, to be useful for
evant phrases or sentences from the transcripts with a short de-            understanding scenes and the overall structure of the story (P1-8)
scriptive text. Both coders then conducted a thematic analysis [7]          (Requirement 1/R1). Moreover, most participants mentioned that
to group related codes into themes. Coders met regularly to discuss         actions are essential to designing and understanding characters
disagreements and refine the codes and themes iteratively. The              (P2, P4-8). Participants remarked that this important indicator is
codes and themes were also regularly discussed with the entire              missing from the existing solutions (R2). P5 said:
research team.
                                                                                   “My characters tend to change their personality
                                                                                   and actions throughout a story. I am not sure
4.4     Findings                                                                   how you can show this, but if I can study
Our findings relate to the topics of narrative fiction, characters, their          the actions for my characters across a story,
traits, and visual representation. We discuss the findings below.                  that will help me develop them.” (P5)
We link the design requirements identified from the interviews
                                                                               Matching the theory of characterization (Section 2), we found
wherever applicable.
                                                                            that speech (P1-3, P5) ( R3) and direct definition (P3, P5, P8) (e.g.,
4.4.1 Understanding Workflow. We identified several common work-            adjectives and adverbs, R4) are important indicators. Finally, several
flows for both writers and scholars.                                        participants found sentiment analysis to be useful in the existing
                                                                            solutions (StoryPrint and StoryCurves in Figure 2b and 2c) (P2-
   Current Writing Workflow for Developing Characters. Writers re-          5, P7-8) (R5). It is helpful to understand the emotional state of a
ported that they predominantly develop stories by showing a jour-           character.
ney for the characters or by building an imaginary world through
the lens of the characters. Writers mentioned the importance of                Analyze Multiple Traits Together. A recurring theme in our inter-
characterization in this process: often the writing starts with think-      view is that characters are multifaceted or multi-dimensional, and
ing about what will be the physical appearance of the characters            different trait indicators need to be studied together to understand
(P4-7), what will be their emotional state (P5, P7-8), and how they         a character (P1-8) (R7). All participants found the existing visual-
will react to certain important events (P4-6). However, most writers        izations helpful. However, they identified two key limitations: (1)
in our study did not report any specific workflow for characteri-           the current list of indicators is insufficient for studying characters,
zation or developing the story for that matter. This was expected           and (2) current tools only allow the user to study one or at most
given the creative nature of the task.                                      two trait indicators together at any time.

   Current Scholarly Workflow for Analyzing Characters. All schol-             Show Change and Transformation. Change or transformation of
ars reported close reading as their method for analyzing a story            character traits is important for a narrative (P4-7) (R8). Writers
and the characters within it. Scholars mentioned that they often            often try to depict a journey for the characters (i.e., character arc).
try to interpret the personality of characters (P1-2, P8), their ac-        Participants thought sentiment analysis and actions were good
tions (P1-3, P7), and language use (P3) from the text. This analysis        candidates for showing the character arc. P4 put it this way:
often results in an essay where they report their interpretation                   “We all know about the arc: a character
and provide portions of the text as evidence. Participants were not                starts as miserable and then transforms into
aware of any tools for helping them in this process. Additionally,                 something amazing. However, I try to avoid
Portrayal                                                                                               DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA


    Category          Id     Design Reqirement                                                Origin                         Participants
                      R1     Show presence of the characters                                  Formative study                P1-8
                      R2     Support analysis of actions                                      Formative study & theory       P2, P4-8
    Trait
                      R3     Support speech analysis                                          Formative study & theory       P1-3, P5
    requirements
                      R4     Support analysis for direct definition and external appearance   Formative study & theory       P3, P5, P8
                      R5     Support sentiment analysis                                       Formative study                P2-5, P7-8
                      R6     Show environments for the characters                             Theory                         —
                      R7     Support analysis of multiple traits                              Formative study & theory       P1-8
    System and        R8     Show change and transformation for the traits                    Formative Study                P4-7
    visualization     R9     Linking text and visualization                                   Formative Study                P1-8
    requirements      R10    Provide context and annotation for the visualization             Formative study                P2-3, P6
                      R11    Use linear timeline to represent the narrative                   Formative study                P1-2, P6-7
Table 2: Design reqirements. These requirements were identified from the formative study and characterization theory.



        this traditional arc. My arcs are difficult                        DG1 Supporting Analysis for the Trait Indicators. We iden-
        to conceptualize and often hard to visualize                           tified six trait indicators that our system should support:
        in mind. In such a scenario, it will be                                presence, actions, speech, direct definition, sentiment analy-
        interesting to see how the sentiment changes                           sis, and environments (R1-R6). Indicators such as presence
        for a character in the full story.” (P4)                               (R1) and sentiment (R5) were found useful by participants
                                                                               from the previous visualization solutions, whereas R2-R4
   Linking Text and Visualization. Participants suggested that to              were identified by both participants and characterization
interpret the visualizations and integrate them into their work, our           theory. Finally, we did not find environments (R6) to be a
future tool should closely link the actual text and visualizations             major theme in our study. Nonetheless, it is listed as an in-
(R9). This will help writers validate feedback on their writing while          dicator in characterization theory. Thus, we include it as a
scholars can use the links as annotations for close reading.                   requirement.
   Additionally, participants suggested adding contextual informa-         DG2 Multiple Views Display. To support R7, we need a design
tion about the fiction in the visualizations themselves for improving          where each indicator can be studied in isolation as well as
interpretability (P1-2, P6-7) (R10). For example, P1 said:                     with other indicators. Additionally, we anticipated that the
        I think summary texts over the visualization                           trait indicators we identified (R1-R6) might not be exhaus-
        could make them more intuitive. (P1)                                   tive. Thus, the design should be extensible to allow adding
   P7, who has both a literary and computational background, ap-               new indicators. We decided that the interface should follow
preciated that StoryCurves (Figure 2b) showed the location and                 a multiple view display [66], where each indicator will have
time of the scenes. However, they also mentioned that it might be              its own view, but they can be stacked together on top of
difficult to extract such meaningful information from fiction.                 each other for composite analysis. In the case of a newly
                                                                               discovered indicator, we can simply add a new view for that
   Linear Timelines are Intuitive and Easy to Read. Participants               indicator. For supporting R11, the views should align verti-
found the linear, left-to-right timelines (StoryCurves, DramatVis              cally to have the same timeline.
Personae, and StoryLine), to be more intuitive than the radial time-       DG3 Show Transformation and Change for Indicators. Change
line (Figure 2c) (R11). P2, P3, and P6 found similarities between              is important for a narrative. To support R8, our system
linear timelines and dispersion plot [34], a plot they use to under-           should be able to extract and visualize the indicators and their
stand where some search items appear in a corpus. To add to that               changes over time. Based on the formative study, change is
point, participants appreciated that StoryCurves (Figure 2b) visual-           most relevant to actions (R2) and sentiment (R5).
ized non-linear narrative, which could be very helpful in writing or       DG4 Linking Visualization and Text. To support close reading
analyzing experimental narrative structure. However, P7, who has               (R9) and analysis of the indicators (R1-R6), the visualiza-
a combined literature and computational background, suggested                  tion should be closely linked to the text. We will extend
that contrary to a movie script (domain of StoryCurves) that has a             interaction mechanism proposed in prior text visualization
pre-defined structure, extracting such a non-linear structure from             solutions [30, 40, 63] to support that.
fiction (our domain) would be difficult.                                   DG5 Add Contextual Information. We will add contextual in-
                                                                               formation as an overlay to the visualization to enhance the
5    DESIGN GUIDELINES                                                         semantics of the visualization (R10). We anticipate that con-
Based on our literature review (§2 and §3) and the formative in-               textual information can also convey environmental informa-
terviews (§4), we identified 11 design requirements for supporting             tion (R6) about the characters.
the design and evaluation of characterization in a visual interface
(Table 2). In response, we identified the following design guidelines:
DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA                                                                                     Hoque et al.




Figure 3: Annotation interface. This interface is used to annotate character mentions in a story. It allows assigning a name
to a detected co-reference cluster, labeling the cluster as a character or contextual information, and merging a cluster with a
previously detected cluster. For example, in the first row, two clusters from chapter 0 and 1 for the same character “Sir Walter
Elliott” are merged. The clusters are connected to the text (not shown), allowing the user to validate the clusters.


    Sentence         John laughs at me, of course, but one                  To address this challenge, we tested three popular co-reference
                     expects that in marriage.                           models: NeuralCoref [18], the AllenNLP coreference model [44],
                                                                         and the bookNLP co-reference model [3]. To evaluate the models,
                     John (ARG0); laughs (V); at me (ARG2);
    Proposition                                                          we split the books in our test dataset into chapters and then ran
                     of course (ARGM-DIS), but one (ARG0);
                                                                         the models in each chapter to detect the co-reference clusters. The
                     expects (V); that in marriage (ARG1).
                                                                         chapter-wise split provides a manageable way to validate the coref-
Table 3: Open information extraction for example sen-                    erence clusters. We then calculated Error rate, the average number
tence. Each proposition is an ordered list of arguments, sep-            of errors in the detected clusters for each model. An error occurs
arated by semicolons. Note the verbs (V) and agents (ARG0)               when a mention has been incorrectly assigned to a cluster. Overall,
in bold, highlighting the relation as ARG0 is performing V.              AllenNLP model had the lowest error rate, 1.5 (SD = 0.85). Neural-
                                                                         Coref and bookNLP had on average 5 (SD = 2.1) and 4.1 (SD = 1)
                                                                         errors, respectively. AllenNLP also detected on average 2 more clus-
                                                                         ters than the other two models. Thus, we decided to use AllenNLP
   We also note here a fundamental design guideline for the tool: it     for our system.
should not try to replace human judgment in literary analysis and           While AllenNLP is the most efficient among the three models, we
creative writing; rather, it should try to augment human abilities in    noticed some mistakes by the AllenNLP model. Such errors can lead
this endeavor. Thus, the tool should be built on a human-in-the-loop     to different traits being assigned to wrong characters. AllenNLP also
architecture.                                                            does not assign any name to a detected cluster. Considering these
                                                                         factors, we adopt a human-centered approach to detect and validate
6     THE PORTRAYAL SYSTEM                                               the characters in the full text. We used an interactive interface to
Portrayal is a web-based visual analytics system for visualizing char-   validate, name, and merge the clusters (Figure 3). Finally, note
acter traits in fiction. Here we describe the two core components:       that the coreference resolution already captures all mentions (i.e.,
(1) the NLP extraction pipeline; and (2) the visual interface.           presence) of each character, addressing R1.

6.1     Natural Language Processing Pipeline                             6.1.2 Action Detection. To detect the actions, we need to identify
We designed the NLP pipeline to mainly extract the indicators from       verb and character pairs where characters are agents, performing
the text (R1-R6). The pipeline builds upon existing models and           the actions specified by the verbs. Open Information Extraction
methods in NLP. We constructed a test dataset consisting of 10           (Open IE) [62] matches this requirement (R2). Table 3 shows an
sample books from Project Gutenberg to empirically evaluate the          example sentence and two propositions extracted by Open IE. We
models and take design decisions.                                        identify the agent (ARG0) and verb (V) pairs and search for the
                                                                         agent (ARG0) in coreference clusters for a possible match with a
6.1.1 Coreference Resolution. To support R1-R6 and DG1, we first         character. In the case of a positive match, we assign the verb to
need to detect all reference to the characters in the full text. For     that character. We manually annotated the actions for the lead
example, consider the following two sentences: Gary is a journalist.     characters in our test dataset and calculated the accuracy of this
He is a writer too. Here “he” refers to “Gary.” Identifying such co-     action detection method. It yielded a 95.7% accuracy.
references and clustering them correctly for a story is challenging as
book length coreference resolution is an open problem in NLP [27].       6.1.3 Speech Detection. To facilitate speech analysis, we extracted
However, this is critical for our case as extraction of traits such      all direct quotes using a rule-based approach. For each direct quote,
as actions and emotions will depend on correct identification of         we look for self-referring words such as “I”, “me”, and “mine” and
where the characters appear in the text.                                 match with the coreference clusters. In case of a match, we assign
Portrayal                                                                                                      DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA


the character as the speaker of the speech. For the speeches with no       𝐴𝑖𝑐 and 𝐴 (𝑖 −1)𝑐 as 𝑑𝑖𝑠𝑡 (𝐴𝑖𝑐 , 𝐴 (𝑖 −1)𝑐 ) = 𝑐𝑜𝑠𝑖𝑛𝑒 (𝑚𝑖𝑐 , 𝑚 (𝑖 −1)𝑐 ). The
such match, we look for the closest verb just preceding or following       range for this function is 0 to 1, where 0 means no change and 1
the direct quote in the same sentence. Here, we use part-of-speech         means the highest amount of change.
tagging to determine if a given word is a verb. Next, we find the
                                                                           6.1.8 Changes in Sentiment. Change is also important for senti-
corresponding subject for the closest verb using dependency pars-
                                                                           ment (R8). However, sentiment may fluctuate significantly on short
ing. Here, the subject can be a noun or a pronoun. In case of a
                                                                           text intervals (e.g., in a passage), making it difficult to see long-term
pronoun, we use coreference resolution to determine the corre-
                                                                           patterns. Since sentiment is a continuous variable (between -1 and
sponding noun. This noun is attributed as the speaker of the direct
                                                                           +1), we used moving average to smooth out short-term fluctuations
quote. To evaluate this method, we again manually annotated the
                                                                           and highlight longer-term trends and changes. We used 𝑛 = 5 as
direct speeches or discourses from the lead characters in the test
                                                                           window size for a full length story and 𝑛 = 3 for a short story.
dataset. This method yielded a 98% accuracy on our test dataset.
6.1.4 Direct Definition. Adjectives work as direct definition to           6.2     Visual Interface
characters (R4). To detect direct definitions, we first iterate through    The visual interface of Portrayal (Figure 1) is mainly divided into
all words and identify adjectives using part-of-speech tagging. Next,      three parts: (a) Control Panel, (b) Visualization Panel, and (c) Text
we try to identify the corresponding subject for each adjective. To do     Editor. We describe these parts below. We include a companion
that, we use dependency parsing and hop through different nodes            video of Portrayal in the supplement. We also include a few design
in the tree from the adjective to a noun/pronoun. This is achieved in      alternatives in the supplement that were explored in the earlier
two steps: (1) moving from the adjective to its parent node until we       stage of this research.
find a verb; and (2) moving from the verb to its subject. In case any         The top panel of Portrayal (Figure 1a) serves as a control panel. It
of these steps do succeed, i.e., we do not find a corresponding verb or    contains two dropdowns, one for selecting the trait indicators and
subject, we ignore that adjective and move on. In case the subject is      the other for selecting the characters to visualize. The “Show Traits”
a pronoun, we use coreference resolution to find its corresponding         button updates the visualizations in the central panel based on the
noun. This entire process is repeated for all adjectives to find a         dropdown selections. The optional “Show Context” checkbox lets
mapping between an adjective and its subject. Lastly, we aggregate         users choose whether they want to see the context of a textual
all adjectives corresponding to each character. This method was            passage or not. The visualization panel presents interactive visual
91.2% accurate on detecting adjectives for corresponding characters        representations of the trait indicators. We describe the design of
on our test dataset.                                                       this panel below.
6.1.5 Sentiment and Emotion Analysis. We used sentiment analysis           6.2.1 Card Design. To support DG2, we visualized each trait in-
model from Allen NLP (90% accuracy) to detect sentiment for each           dicator as a separate card, following the design of the popular UI
sentence (R5). It predicts sentiment score on a binary continuous          component with the same name.3 All card views follow the same de-
scale (-1 to +1).                                                          sign. In that way, a card works as a modular and homogeneous unit
   We also used two pre-trained models for emotion detection.              for our interface. For example, Figure 4 shows the basic components
The first model is Google’s T5 base model [56] fine tuned on a             of a card: the name of the indicator, information about the indicator,
emotion detection dataset [60]. It detects emotion on six categories:      control and filtering options for the indicator, a cancellation icon,
joy, sadness, love, anger, fear, and surprise. The second model is a       and the main visual representation.
RoBERTa base model [49] fine-tuned on the above emotion dataset.
Users have the choice of selecting any of the two models to use.           6.2.2 Timeline Representation. Motivated by the dispersion plot
                                                                           commonly used in the humanities [30, 34], we used an occurrence
6.1.6 Context and Environment Detection. To extract contextual             matrix to represent trait indicators that depend on time (R11, DG2).
and environmental information, we used both coreference resolu-            Figure 4 shows an example of occurrence matrix-based timeline.
tion and entity detection (R6, R10). We noticed that, aside from           By default, the horizontal axis represents chapters in the story. If
characters, coreference resolution can also detect entities such as        there are no chapters, the axis defaults to one chapter only. The
places and events with repeated mentions. Using the annotation             vertical axis represents the characters.
interface (Figure 3), we can label a cluster as a contextual tag (Fig-        We encode indicator values using a color scale. For example,
ure 3). We further ran Spacy’s entity recognition model to detect          in Figure 4 (top row), we encode the number of mentions for the
any missing places or time references. Finally, writers often add          characters in each chapter in the matrix cells with a linear color
small titles to the chapters that can work as contextual information.      scale (i.e., the brighter the color of a cell, the more are the mentions
We extract those using regular expression.                                 for the character in the specific chapter). Similarly, in Figure 4
6.1.7 Changes in Actions. While action is an important trait, our          (bottom row), we encode the number of direct speeches for the
formative study suggests writers and scholars also value changes in        characters. Figure 1 shows another example where three timelines—
actions over time (R8). To calculate change, we built upon Relative        one for each trait indicators direct discourse or speech, sentiment,
Norm Difference [22], a metric that can measure difference between         and emotion—are aligned vertically.
two sets of embedding vectors. Let 𝐴𝑖𝑐 be the set of actions for char-     6.2.3 Interacting with the Timelines. There are two ways to interact
acter 𝑐 from chapter 𝑖 and 𝐴 (𝑖 −1)𝑐 be the set of actions for character   with the timelines: (a) mouse hover and (b) mouse click. These
𝑐 from chapter 𝑖 − 1. Let 𝑚𝑖𝑐 and 𝑚 (𝑖 −1)𝑐 be the mean vectors for
all the words in 𝐴𝑖𝑐 and 𝐴 (𝑖 −1)𝑐 . We define the change between          3 https://www.nngroup.com/articles/cards-component/
DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA                                                                                             Hoque et al.


                  Name of the indicator
                     Information popup about the indicator
                           Options                                             Visualization                               Cancel




Figure 4: Card view. Each trait indicator is displayed in a card with homogeneous design. A card contains the name of the
indicator, information about the indicator, additional controls to revise the visualization, the visualization representing the
trait indicator, and an icon to cancel/remove card. With this design, multiple cards can be aligned vertically. Here, we visualize
two indicators in two cards: presence and changes in actions. The book displayed is Persuasion (1818) by Jane Austen.


interactions are designed to link the visualization with the text            6.2.4 Actions and Direct Definition. Four trait indicators (presence,
(DG4). On hovering over a cell, we show the character and chapter            direct discourse, sentiment, and emotion) in our interface use the
name in a popup. We also highlight the characters that co-occur              occurrence matrix representation. While we wanted to keep a ho-
with the selected character in the chapter. This mechanism extends           mogeneous design across all visualizations, some trait indicators
across multiple cards. For example, in Figure 4, we hover over a cell        were not suitable for visualizing in a timeline. More specifically,
for the character Mr. Elliot (shorthand Mr. E) in the presence card          actions and direct definitions are mainly words and do not have
(from Jane Austen’s Persuasion (1818)). We notice that there is no           a specific score attached to lay them out in a timeline. Therefore,
corresponding cell for Mr. Elliot in the direct discourse or speech          we visualize them in word zones [28]. Figure 6 shows a word zone
view. This suggests even though Mr. Elliot is highly mentioned in            for the character Zora from the story The Quest of the Silver Fleece
the chapter, he did not have any direct discourse.                           (1911) by W.E.B. Du Bois. To cluster the words into semantic groups,
   To investigate further, a user can click on the cell. In that case, the   we perform 𝑘-means clustering on the embedding of the words.
cards show the sentences of the chapter (Figure 5). Interestingly, we        Further, we identify the font weight for a word (𝑤) for a character
see that there is a lot of direct discourses for Anne Elliot (shorthand      (𝑐) as: 𝑤𝑒𝑖𝑔ℎ𝑡 (𝑤, 𝑐) = 𝑡 𝑓 (𝑤, 𝑐) ∗ (1/𝑑 𝑓 (𝑤)), where 𝑡 𝑓 (𝑤, 𝑐) is the
Anne E.) and Mrs. Smith (Mrs. S.), but none for Mr. Elliot. The              frequency of 𝑤 for 𝑐 and 𝑑 𝑓 (𝑤) is the frequency of 𝑤 in the whole
explanation lies with the fact that Anne Elliot and Mrs. Smith are           story. It is essentially a normalized version of tf-idf.
conversing about Mr. Elliot’s past affairs and intentions. Figure 5b             Actions are also visualized in the same way. However, based on
shows a long speech from Mrs. Smith where she talks about Mr.                DG3, we also wanted to visualize changes in the actions. Since this a
Elliot’s lust for money. Note the colored background for the “I” in          time-dependent indicator, we again use the matrix view to visualize
the first sentence which indicates the speaker and why our model             it. Figure 7 shows this representation for the story Persuasion. While
thinks Mrs. Smith is the speaker in this case.                               we retain a similar representation, the interaction behaviour is
                                                                             slightly different for this indicator. Because the number of actions
Portrayal                                                                                          DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA



                                                                                                b Selected Discourse
                         a     Sentence wise view for a selected chapter




Figure 5: Sentence view. (a) When a user clicks on a chapter in the default view, we update the cards by showing all the
sentences for that chapter. (b) A user can hover over a cell to see the particular sentence or discourse highlighted in the editor.


                             a Direct definition view
            Zora
                                                                                   b Selected word highlighted in the text




Figure 6: Direct definition view. (a) A user can hover over a character (on the left) to see a word zone representing sample
adjectives and external appearances of that character. In this example, we see direct definition for Zora, one of the lead
characters from the book The Quest of the Silver Fleece (1911) by W.E.B. Du Bois. (b) The user can hover over a word to highlight
the word in the text editor.


can be large for a chapter, we rank and summarize the actions in a   6.2.5 Contextual Information. We show the contexts in a separate
popup (Figure 7b).                                                   optional card (DG5). The contexts align with the chapters in the
                                                                     timeline. For example, Figure 7 shows the contexts on top of the
                                                                     changes in action card. We also highlight the contexts when a user
DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA                                                                                      Hoque et al.



                               a Changes in action view

                                                                                   b Actions highlighted in a popup




Figure 7: Changes in action view. (a) We encode the amount of changes for the actions from a chapter with respect to the
previous chapter. (b) On hovering over a cell, we show the actions for the selected character (Anne Elliot) from the selected
chapter (red) and previous chapter in a popup. The actions are sorted so that the most dissimilar pairs appear in the top.


interacts with the timelines. For space restriction and aligning the     7.2    Stories and Tasks
contexts with the cells, we can only show a limited number of            We anticipated that literary scholars would mostly be interested in
contexts. To avoid overlaps among them, we use dynamic program-          analyzing well-known stories from literature. While analyzing liter-
ming to find vertical positions of the texts whereas the horizontal      ature is a part of creative writing, we anticipated that writers would
positions are determined by the corresponding chapter.                   be most interested in analyzing their own stories. Thus, we wanted
                                                                         both groups of participants to analyze stories from literature using
6.3     Implementation Notes                                             our tool, while writers should also analyze their own stories. We
We used Python, JavaScript, and D3 [5] for managing back-end,            preloaded four stories in our system for the study. We consulted
front-end, and interactive visualization in Portrayal. We used Se-       a literary scholar, a professor of English at our university, and a
manticUI and Bootstrap for styling various visual objects. We used       co-author of this paper to select the stories. Our inclusion criteria
Spacy [29] and AllenNLP [20] for the NLP tasks. The text editor in       involved trying to balance three sometimes conflicting considera-
Portrayal uses QuillJS [55] for a rich text editing functionality. It    tions: works that are (1) likely to be well-known to literary scholars
is equipped with traditional formatting features such as selecting       and creative writers, (2) are representative of authors from diverse
fonts, font sizes, font weights, etc., enabling the user to also write   backgrounds, and (3) are publicly available in Project Gutenberg.
and modify content. The source code for Portrayal is available in        Based on these criteria, we chose the following stories:
the supplement.                                                             (1) Persuasion (1818) by Jane Austen, adapted into several movies,
                                                                                most recently in the 2022 eponymous Netflix one.
7     USER STUDY                                                            (2) The Yellow Wallpaper (1892) by Charlotte Perkins Gilman,
We evaluated Portrayal with a qualitative study involving literary              regarded as an important early work of American feminist
scholars, creative writers, and participants who were both. Our goal            literature.
with this study was to understand how Portrayal could help both             (3) The Quest of the Silver Fleece (1911) by W. E. B. Du Bois, a
audiences.                                                                      famous African-American sociologist, activist, and historian
                                                                                most known for his work against slavery and racism. Inter-
7.1     Participants                                                            estingly, Du Bois also pioneered visualization work in the
                                                                                early 1900 [36].
Similar to our formative study, we have three sets of participants—
                                                                            (4) Alice in Wonderland (1865) by Lewis Carroll, a well-known
literary scholars (P1-P4), creative writers (P5-P8), and participants
                                                                                children’s story.
who were both (P9-P12). We recruited our participants by advertis-
ing in the Department of English, creative writing program, and             For each of the stories, we designed a few multiple-choice ques-
other mailing lists in our university. Our inclusion criteria were       tions to aid in the evaluation and help participants get acquainted
similar to the formative study. Three participants (P2, P5, P9) par-     with the tool. We provide the full list of questions as supplementary
ticipated in our formative study; others were newly recruited. Par-      material. Here are a few example questions for the story Persuasion
ticipant details are provided in Table 4.                                below:
Portrayal                                                                                                   DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA


              Id     Gender       Age     Profession           Experience                                                    Yrs Exp
              P1     Male         25-34   Literary scholar     BA and MA in English Literature, PhD candidate in                 10
                                                               communication
              P2     Female       25-34   Literary scholar     Doctoral student focusing at European and African                 10
                                                               Literature (Anglophone and Francophone)
              P3     Female       18-24   Literary scholar     BA and MA in English                                               6
              P4     Male         25-34   Literary scholar     Doctoral student focusing on computation methods                   6
                                                               for understanding narrative structure
              P5     Female       25-34   Creative writer      Novels (fiction/non-fiction), short stories, screenplays,         15
                                                               poems, blogs, critiques, and fanfiction
              P6     Male         35-44   Creative writer      Novels (fiction/non-fiction); short stories                       20
              P7     Male         18-24   Creative writer      Prose, poetry, short films, comedy sketches, creative             10
                                                               essays; Creative writing minor;
              P8     Female       18-24   Creative writer      Novels (fiction/non-fiction), short stories; Creative              8
                                                               writing minor
              P9     Male         35-44   Literary scholar     Doctoral student with interest in using text mining for           18
                                          & creative writer    contemporary Persian literature; published novelist
              P10    Female       25-34   Literary scholar     MA in English and MFA in creative writing; short                  15
                                          & creative writer    stories, novels
              P11    Female       45-54   Literary scholar     BA and MA in English; creative writing minor; novels              20
                                          & creative writer
              P12    Male         18-24   Literary scholar     Doctoral student focusing on computation methods                   5
                                          & creative writer    for understanding narrative structure; published short
                                                               story writer
Table 4: Participant demographics. Participants were recruited through our university’s English department, literary center,
and general mailing lists. All were required to have professional experience in literary scholarship and/or creative writing.



   (1) According to the “Presence” feature, which characters were          the tool, we provided them with a document that contained the
       present in the first chapter?                                       link to the tool, links to the questions for each story, and the tool’s
   (2) According to the “Sentiment” and “Emotion” feature, which           documentation. This document is provided in the supplement.
       character faced the most emotional changes in Chapter 23?              Deployment of the tool with participants (1 week). At this
   (3) According to the “changes in actions” feature, which chapter        stage, participants used the tool independently for a week without
       saw the highest changes in actions for Captain Wentworth?           any interference from the research team. We instructed participants
   The questions were designed to guide participants to explore            to use the tool for at least 1 hour on their own. Literary scholars
different features of the tool, not to test their comprehension of the     answered the questions for at least two preloaded stories, while
stories. Finally, we asked participants who were writers (P5-P12)          creative writers answered the questions for one preloaded story and
to provide us a draft of one of their unpublished stories. We then         then analyzed their own story. Finally, we encouraged participants
uploaded each story into the tool. Each writer only had access to          to follow their intuition and own work process. Participants were
their own story, not stories written by other participants. All study      requested to reach out to the research team if they had any problems
materials are available in our OSF repository and supplement.              with Portrayal; however, none did.
                                                                              Post-study interview and feedback meeting (30 minutes).
                                                                           Finally, we met the participants after one week and conducted semi-
7.3     Procedure
                                                                           structured interviews to understand their experience with Portrayal.
The study was conducted over Zoom and was divided into three               We include the semi-structured questionnaire in the supplement.
parts: (1) initial meeting with participants; (2) deployment of the        Participants also rated the tool on six subjective metrics on a Likert
tool with participants; and (3) post-study interview and feedback          scale ranging from 1 (strongly disagree) to 7 (strongly agree). At
meeting. Details on the parts follow.                                      the end of this session, each participant received a $40 gift card.
   Initial meeting with participants (30 minutes). This was an
introductory meeting between the participants and the study ad-
ministrator (the first author of this paper). After informed consent,       7.4    Analysis
the administrator introduced the tool to the participants with a live       Similar to the formative study, we created an anonymized transcript
tutorial on a training story. Participants then used the tool with          from the recorded audio for each interview. The first author of this
guidance from the administrator. We encouraged participants to              paper open-coded the transcripts. A code was generated by sum-
ask questions at this stage. Once participants felt comfortable with        marizing relevant phrases or sentences from the transcripts with a
DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA                                                                                            Hoque et al.




                                                                                                                          Cheryl
             a Sentiment capturing the character arc            b       Joy and Sadness as dominant
                                                                                                                     c    Lack of definition
                                                                        emotions                                          for a character
             Lead
           character                                                      Narrator
                                                                           Blake
                                                                            C1
          Supporting                                                        Jane
                                                                            C2
           character                                                      Soldier 1
                                                                             C3
                                                                          Soldier 2
                                                                          Soldier
                                                                             C4 3
                                                                            C5
                           d Lack of discourse for the lead
                             character
                                                                                            e Non-overlapping
                                                                                              characters
                                                                                                              timelines for



Figure 8: Examples of actionable insights found by writers using Portrayal. (a) P11 used the smooth option in sentiment
to see gradual change in sentiment for the lead character in their story. They were reassured to see it matched their intended arc
for the character (negative → neutral → negative). (b) P12 was surprised to see joy and sadness interleaving for two characters
in their story. They expected sadness to be the prominent emotion. (c) P10 found the character named Cheryl (pseudonym) to
be underdeveloped by looking at just two direct definition for that character. (d) P6 discovered that the lead character did not
have enough direct discourse as they would have liked compared to the supporting character. (e) P7 found that the characters
did not interact with each other to their liking in the story.


short descriptive text. The first author then conducted a thematic             at will. Another critical decision is whether or not we should ask
analysis [7] to group related codes into themes. A second author               writers to write a story using our tool. Writing a narrative fiction
independently validated the themes, looking for raw evidence in the            takes significant planning and effort, and is likely to be a very long
interview transcripts. Finally, the codes and themes were revised              and involved process. We would require long time commitments
through discussion with the full author team.                                  from several writers. We felt that this was impractical at this stage
                                                                               of the research project. Thus, we instead decided to ask writers to
7.5     Study Design Rationale                                                 analyze one of their work-in-progress drafts. This allowed us to
7.5.1 Rationale for Qualitative Study. We decided a qualitative                understand what feedback Portrayal can provide to writers during
study is best suited to evaluate Portrayal for three reasons. First,           revising, one of the critical stages of writing [16]. Additionally,
creative works such as fiction writing and analysis typically do               writers provided feedback on how they would use the tool during
not adhere to predefined structures and largely depend on artists’             writing from their personal experience.
styles and idiosyncrasies. Thus, there is no objective measurement
of efficiency for such tasks, which quantitative studies often try to          7.6    Results
measure. Secondly, we anticipated that writers and scholars will
                                                                               Here we present the findings from the interviews. The findings
not be comfortable if we put them into analytic tasks in a controlled
                                                                               relate to how Portrayal augmented creative writing and literary
environment for a limited time. Thus, we wanted participants to
                                                                               analysis as well as the usability and limitations of the tool.
use the tool in a familiar environment for an extended period, with
the freedom to adjust to the tool at their will. Finally, there are
currently no analytic tools that focus on characterization against             7.6.1 Augmenting Creative Writing with Portrayal. Writers in our
which Portrayal can be quantitatively compared. Although our                   study did not report using any analytical support before Portrayal.
work is built upon several prior works (Section 3.3), none of them             They primarily relied on critical reading, multiple rounds of edit-
were designed to understand characterization. A logical baseline is a          ing, and obtaining feedback from peers, friends, and publishers to
simple text editor without any analytic support. However, given that           revise their writing. With the first use of any analytical support,
our participants are professional writers and scholars, we believe             participants shared several insights they gathered from Portrayal,
they are already in a position to compare Portrayal with a simple              some reassuring, while others were surprising. Figure 8 presents
text editor.                                                                   some of these insights. We further present the themes that emerged
                                                                               from the post-study interviews below.
7.5.2 Rationale for Study Tasks. Aside from the guiding multiple                  Creating Dynamic Characters and Scenes. A critical chal-
choice questions (Section 7.2), we did not provide any explicit task           lenge for writers is to create dynamic characters and scenes that
list to the participants but instead encouraged them to follow their           engage readers. Participants thought the indicators supported by
intuition and own creative work process. This decision is again                our tool helped them in this regard (P5-12), validating our first
motivated by allowing participants to practice their artistic freedom          design goal (DG1). We also noted that the use of multiple views
Portrayal                                                                                                DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA


helped writers analyze multiple indicators together (DG2). For in-          Identifying unconscious bias. We noticed Portrayal helped
stance, P10 mentioned that sentiment and emotion are helpful for         writers expose their unconscious bias towards a group of characters
creating characters that go through many emotional changes.              with a similar social identity (P6-7, P9, P11). Writing a story, even a
       “I think sentiment and emotion are particularly                   short one, takes significant effort and often requires multiple rounds
       useful for characterization. A good rule for                      of revising. While reviewing a draft, Portrayal can be helpful to
       characterization that I follow is having                          reassure intended and unintended characterization for a group of
       multifaceted characters that can basically                        characters. Participants found the presence and discourse indicators
       show a variety of emotions and feelings. I                        to be most beneficial for that. We note that this finding is in line
       want to have dynamic characters which are at                      with the findings of DramatVis Personae [30]. For example, P9 and
       some point optimistic but at other point is                       P6 said:
       pessimistic, unless I want to have static                               “A creative writer gets an objective perspective
       characters. Using the tool, I can see parts                             on which characters they give more presence
       where I want to make changes to achieve that                            and dialogue to in a story. This could help
       goal.” (P10)                                                            writers address their own subconscious biases
                                                                               as they could see it laid out for them—what
  Sentiment and emotions are also helpful for creating scenes
                                                                               type of characters they give priority to and
where characters with opposite emotions interact. In P11’s opinion,
                                                                               what characters they let interact.” (P9)
such scenes create “tension” and make the story more “engaging”.
                                                                               “I want to see whether the female characters
       “One thing I try to follow, not that I achieve
                                                                               in my novel have had enough space for expression.
       that all the time, is to have characters with
                                                                               But when I am writing, I am not consciously
       different emotions interact. For example,
                                                                               thinking about all of this. I am just writing
       interactions between a joyful character and
                                                                               and writing and writing. And then, when
       a sad one may help create tensions in the
                                                                               I review what I have written, I can see
       story. The tool helped me validate that in
                                                                               whether my female characters have the right
       my story.” (P11)
                                                                               exposure.” (P6)
   Another set of participants found presence and direct speech
to be most helpful for creating dynamic characters and scenes. For       7.6.2 Augmenting Literary Scholarship with Portrayal. All scholars
example, P8 mentioned that the tool helped them validate Bakhtin’s       in our study reported close reading as the primary way to analyze
Polyphonic Theory.                                                       a literary work. Four scholars (P2, P4, P9, P12) reported having
                                                                         hands-on experience with text mining and NLP for distant read-
       “If you want to create a polyphonic novel,
                                                                         ing. However, none reported using any special purpose tool for
       several characters should have voices instead
                                                                         close reading or analyzing characters. We report how Portrayal aug-
       of just one. The alignment of timelines (in
                                                                         mented literary analysis below, based on the themes that emerged
       presence) is really helpful to see whether
                                                                         from the interviews.
       you have enough characters in the scenes
                                                                            Balancing Subjectivity and Objectivity. The indicators in
       and chapters. Discourse (speech) analysis
                                                                         Portrayal will help scholars to support their literary argument with
       enhances that by showing how you manage the
                                                                         concrete examples and avoid unconscious predilection toward an
       voices of the characters.” (P8)
                                                                         argument (P1-3, P9) (DG1). Scholars typically support their argu-
   Finally, actions and direct definitions are helpful for deter-        ment with a limited number of examples, which is susceptible to
mining whether a character has developed or not. For example,            missing out on examples that oppose their argument. For example,
Figure 8c shows one such example where the lack of direct defini-        P2 and P9 said:
tion helped P10 identify an underdeveloped character.
                                                                               “This tool will help scholars such as myself
   Capturing Character Arcs. Participants found that Portrayal
                                                                               balance our subjectivity with the objective
was able to capture character arcs (P5, P9, P12). A character arc is a
                                                                               information provided in the tool. If I did
transformation or inner journey of a character over the course of
                                                                               not have this tool, I am only analyzing maybe
the story. Changes in action and sentiment can partially capture it,
                                                                               three actions of a character. But, there
thus validating DG3. For example, P5 and P9 said:
                                                                               may be one hundred and eighty-seven actions
       “I think the change in action is one of the                             that do not support my argument, and I can
       most useful for sure. Just being able to                                unconsciously turn a blind eye to them. The
       see the way actions jump from chapter to                                tool removes this kind of blind subjectivity
       chapter is super interesting. It would be                               for a scholar and makes you look at the text
       really useful for thinking about a character                            of what the author put forward.” (P2)
       arc.” (P5)                                                              “It has been very challenging since the beginning
       “The smooth option in the sentiment view was                            for literary analysis that we say this character
       awesome. It perfectly captured the arc for                              is too pessimistic. But how do we support it?
       my lead character!” (P9)                                                We hugely rely on sampling. We say in these
DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA                                                                                        Hoque et al.


        three examples, he shows negative emotions.                              some controversial examples from the tool.”
        But here, you have more concrete evidence                                (P4)
        for the claims that you make.” (P9)                                  P4 further mentioned that such debates and conversation are
   On the flip side, participants suggested that it is possible that      generally constructive. However, it is possible that scholars who
scholars can get over-dependent on the tool and lose their subjective     use Portrayal might receive criticism, as the use of AI is a polarized
intuition (P1-2). However, participants suggested this is unlikely        topic in the scholarly community.
since scholars are trained to exercise their literary knowledge and          Writing Literary Essays with Portrayal. All scholars in our
will likely find a balance between subjectivity and objectivity.          study had already graduated from college. However, several partic-
   Bridging Close Reading with Computational Support. Por-                ipants (P1-4, P10, P12) reminisced about their college days during
trayal provides a bird’s eye view over a story (P3) and helps scholars    their studies when they had been writing literary and term final
drill down in a top-down approach for close reading (P1-P4, P10-          essays. These participants felt that the tool would be useful for that.
12). Close reading is an integral part of literary analysis. However,     For example, P1 said:
participants mentioned that it requires enormous effort and time                 “When I am trying to write an essay, what’s
to annotate text. The links between text and visualization reduce                usually the hardest thing to do is find like
workload for scholars (DG4). P10 and P12 said:                                   oh when did the character say this or did
                                                                                 that, or when did this character show up or
        “Most digital humanities tools (e.g., Voyant
                                                                                 find passages from the book and connect them.
        Tools) are designed for big data (distant
                                                                                 Being able to do this with the tool will
        reading) But this one helps with the close
                                                                                 honestly be life-changing for students.” (P1)
        readings because it breaks down every character,
        every chapter, and even every sentence. Moreover,                 7.6.3 Usability. All participants admired the visual design of the
        it starts with an overview of the chapters                        interface. Participants repeatedly used praises such as “cool”, “neat”,
        and helps me drill down the chapters of                           “not overwhelming”, “fluid”, “easy to use”, and “easy to get going” to
        interest. This was a completely new and                           describe the system’s usability. This overall positive experience was
        amazing experience for me.” (P10)                                 reflected in the post-study usability ratings provided by the partici-
        “The best feature is the micro level link                         pants (Figure 9). Across all system usability categories, there were
        between visualization and text. I think I                         no ratings less than 5 (Figure 9a). Similarly, participants rated most
        will be blind without it!” (P12)                                  trait indicators highly in terms of how useful they are (Figure 9b).
                                                                             One usability issue was the lack of a timeline for the word clouds
   Facilitating Literary Conversation and Debates. Participants           (direct definition and actions). For full length stories, P6 found word
thought subjective indicators such as sentiment and emotion that          clouds to be difficult to use for finding patterns. P6 suggested orga-
depend on the interpretation of the AI model are more suitable            nizing the words in a timeline for better interpretability. Another
for literary conversation and debates (P2-4, P9). During the study,       usability issue was the long list of actions in the “Changes in Ac-
several participants (P2-4, P9) organized the indicators into two         tions” view (Figure 7b). P1 found it difficult and time-consuming to
categories: (1) Objective indicators such as presence, speech, and        read through the list. P1’s negative experience was reflected on the
actions that are directly present in the text; and (2) Subjective         rating of 1 for this view (Figure 9b-second row). P9 found the color
indicators such as sentiment and emotion that depend on the AI            scheme in the Emotion view difficult to understand and wished for
model’s interpretation.                                                   a smooth option similar to the one we have for Sentiment.
   Participants suggested that the amount of agreement and dis-              Finally, participants reported that they frequently used pairs of
agreement with the subjective indicators will vary from scholar to        indicators using our multiple view design. However, use of three in-
scholar. This is in line with the current practices in literature where   dicators was rare, slightly diminishing the effectiveness of DG2. The
scholars can interpret the same text in different ways. This process      increased attention required to analyze three indicators together
makes these indicators a good candidate for literary conversation         have discouraged users in such scenarios.
and debates.
                                                                          7.6.4 Errors, Limitations, and Suggestions for the NLP Pipeline.
        “Even in literary classes, when we used to
                                                                          While the experience with the tool was mostly positive for the
        do analysis, we had debates over what is the
                                                                          participants, there were a few concerns and limitations outlined by
        sentiment here, what is the emotion this
                                                                          the participants. We discuss them below.
        character is experiencing. The tool could
                                                                             Lack of explanation for the AI models. Several participants
        be a jumping-off point where you could say
                                                                          inquired about the underlying models that were used in Portrayal
        like, why would the tool pick a negative
                                                                          (P2, P6-8, P12). During the study, we provided participants with a
        sentiment here? Let’s talk about keywords
                                                                          description of the models and links to the original models. However,
        here.” (P3)
                                                                          most of our models were based on deep learning, making them black
        “It is interesting to see how the AI is                           boxes with very little explanation of how they work internally. This
        inferring sentiment. I think this could be                        clearly created a lack of trust among some participants, especially
        a talking point for people who want to use                        for the subjective indicators (sentiment and emotion). We discuss
        technology to analyze stories. You can find                       ways to mitigate this concern in Section 8.
Portrayal                                                                                                                                                               DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA


                             1 (Strongly disagree)        2   3   4       5       6       7 (Strongly agree)                1 (Not at all useful)       2           3    4          5   6       7 (Very useful)

                    Helps critical/
                    Close reading                 4                   5                        3                         Context         2                      5                           5
                 I would use this                                                                              Changes in Actions    1 1                3                       4                   3
               system in the future
                                          2               4                           6
                                                                                                                          Actions        2          2                           6                       2
                      I found the
                                          2                   6                            4                             Emotion               3                        4                       4
                     system useful                                                                                                   1
                        Enjoyable     1               3                       8                                        Sentiment     1         3                            5                       3
                                                                                                                 Direct Definition   1 1 1                  2                   4                   3
               Easy to understand                 4               4                        4
                                                                                                                 Direct Discourse    1   3                              4                       4
                       Easy to use            3           2                       7                                     Presence     1              4                                   7

                                                  a System Usability                                                                                b Feature Usability

Figure 9: Usability ratings. (a) System usability ratings provided by participants on a scale from 1 (strongly disagree) to 7
(strongly agree). (b) Trait indicator usability ratings on a scale from 1 (no at all useful) to 7 (very useful). The numbers in the
bars indicate the number of participants voted for the particular rating.

 Support                                                                                                                  Trait Indicator
                                                                  Presence                         Discourse         Sentiment Emotion Action                                                    Direct Definition
 Evaluate engagement and dynamic nature                                       ✓                         ✓                    ✓                          ✓                           ✓                             ✓
 of characters*
 Evaluating scene and chapter structure                                       ✓                         ✓                    ✓
 Evaluate character arcs*                                                                                                    ✓                          ✓                           ✓
 Evaluate character prioritization and bias                                   ✓                         ✓                                                                           ✓                             ✓
 Indexing and annotating text                                                 ✓                         ✓                                                                           ✓                             ✓
 Finding and searching for patterns and ex-                                   ✓                         ✓                    ✓                                                      ✓                             ✓
 amples (close reading)
 Literary conversation and debates                                            ✓                         ✓                    ✓                          ✓                           ✓                             ✓
 Writing literary essays                                                      ✓                         ✓                    ✓                          ✓                           ✓                             ✓
Table 5: Use cases for the trait indicators. The first four rows show use cases identified for creative writing. The last four
rows show use cases identified for literary analysis. The ✓encodes which indicators are useful for a specific use case. The user
study informed the use cases. *Changes in sentiment and actions are useful for these use cases although they are not listed as
separate traits in the table.



   Errors in NLP Pipeline. Participants found a few errors with                                                 or multiple characters. Finally, P6 requested the ability to show con-
the co-reference resolution model. It was expected since these mod-                                             versations more clearly. We include all speech of the characters in
els are not perfect. However, participants suggested that it did not                                            the direct discourse view. However, we do not identify or show who
impact their experience negatively as they were surprised with the                                              is spoken to in the speech, only who is speaking. This information
accuracy of the co-reference model, especially in complex sentences.                                            can show how writers manage conversations more clearly.
Or, as P1 put it: “The tool could determine mentions that I
might have missed when close reading.” (P1)
   Additionally, participants found a few adjectives that were wrongly                                          8      DISCUSSION
determined as the direct definition of the characters. Due to some                                              In this section, we discuss the broader impact, limitations, and
ambiguous cases, our rule-based model could not discern and can                                                 future research directions of Portrayal below.
be resolved easily with additional rules.

7.6.5 Improvements. Participants requested a few new features in                                                8.1       Reflecting on the User Study
the tool. First, P9 noted that comparing trait indicators in a corpus                                           We believe Portrayal has shown to successfully augment creative
would be interesting for facilitating distant reading. Similarly, P2                                            writing and literary analysis. Table 5 summarizes the use cases
and P12 requested features that can compare two versions of the                                                 identified from the user study. It shows the diverse creative writing
same story to compare their revised version with the original one.                                              and analytic tasks that can be performed using Portrayal. Partic-
P11 suggested including “point of view” as a feature. For example,                                              ipants used the trait indicators for diverse use cases in various
writers often narrate the story from the point of view of a narrator                                            combinations.
DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA                                                                                        Hoque et al.


   Another interesting finding is the contrast among the use cases         black box models and allow users to choose a model of their choice.
for writers and scholars. Writers primarily focused on developing          Additionally, black box models can use a post-hoc explanation mod-
characters and scenes. Surprisingly, scholars went beyond charac-          ule such as LIME [58] or SHAP [50] to improve interpretability.
ter analysis and were able to integrate Portrayal in their broader         Both of these methods can measure feature importance (word im-
workflow (e.g., close reading, literary essays, character studies).        portance) for any black box model. We can visualize the feature
This indicates the generalizability of Portrayal and validates our         importance in bar charts [51], allowing users to understand the
decision to support both writers and scholars in the same tool.            black box models. Given the interactive visual nature of our tool, it
                                                                           will not be difficult to integrate such bar charts into our tool.
8.2     Design Implications for Future Creativity                              Human-in-the-loop Co-reference Resolution. Book-length
        Support Tools                                                      co-reference resolution was a major challenge for our work as it
                                                                           is still an unsolved problem in NLP [27]. Popular libraries such as
NLP as an Analytic Partner. Our success with Portrayal suggests
                                                                           bookNLP [3] use the imperfect co-reference models and provide
it has the potential to rekindle research on using NLP as an analytic
                                                                           disclaimers that the outcome will be error-prone. However, in our
assistant. This is in contrast with recent work on creative writing,
                                                                           case, correct co-reference resolution was crucial for capturing the
which tend to focus on generative applications [11, 45, 69]. This
                                                                           character traits. We adopted a human-centered approach where
trend is not surprising since generative applications are an exciting
                                                                           a user needs to validate and merge clusters detected in different
new frontier in which the machine acts as a co-writer and can
                                                                           chapters. This can be seen as a bottleneck for our system, hindering
improve creative writing. However, we believe NLP as an assistant—
                                                                           instantaneous feedback to the user; however, we believe it opens
when applied to reveal hidden patterns from stories rather than
                                                                           up several new research directions.
creating stories—still has powerful applications to offer. This work
                                                                               The first is to open up the annotation interface (Figure 3) to
showed one example of such applications. We believe that bridging
                                                                           users, allowing writers and scholars to annotate the stories them-
the two directions—NLP both for story generation and for analytic
                                                                           selves. In our study, we showed the participants a short demo of
assistance—is the right way to cement NLP’s importance in creative
                                                                           the Annotation Interface. Their feedback suggests that naming and
writing and literary analysis.
                                                                           merging the mentions is not a complicated process and could be an
    Implications for Visualization in Creativity Support. While
                                                                           excellent introspective exercise for writers and scholars. Another
providing computational lenses on text is common in creativity
                                                                           possible solution is to crowdsource the annotation task. The overall
support tools, they are often limited to one or two lenses [14, 30, 64].
                                                                           task can be divided into a micro-task of validating a single cluster
We believe the use of interactive visualization has enabled us to
                                                                           in a chapter, a common approach in crowdsourcing [41, 42]. The
couple several computational lenses (i.e., models) together in Por-
                                                                           micro-tasks can then be aggregated to obtain a fully annotated story.
trayal. Different models in Portrayal work as different computa-
                                                                           Such crowd support can be instantaneous, as previously shown by
tional lenses to look at the story. Each model provides a unique
                                                                           authoring tools with crowd support [4].
perspective to writers and scholars, and their combination is yet
                                                                               Interactive Error Correction. Most of our models are state-
another perspective. We believe our work can motivate researchers
                                                                           of-the-art and provide high accuracy; however they are not 100%
to use interactive visualization as a medium to represent complex
                                                                           accurate. Our study suggests writers and scholars will likely be able
narrative components in the future.
                                                                           to identify such errors with their domain knowledge. This opens
                                                                           up the opportunity to study how participants can interactively fix
8.3     Opportunities for Interactive Machine                              errors while using our tool. We also anticipate that such errors will
        Learning in Creativity Support Tools                               diminish as the models improve.
Integrating XAI into Creativity Support. A concern among
our participants was the lack of explanation of the AI models—
a well-known problem in machine learning. The entire field of              8.4    Future Work
explainable AI (XAI) is dedicated to addressing this problem. We           Scaling to Multiple Documents. Portrayal currently supports the
envision integrating interpretable models [2, 39] to mitigate this         analysis of a single document. We believe extending the analysis
concern. For example, aside from our current sentiment analysis            to multiple documents will lead to several novel applications. First,
model, we can integrate VADER [33], an interpretable model for             writers in our study requested version comparison so that they
sentiment analysis in our tool. It uses a dictionary of words, where       can easily see the impact of the edits. Support for such iterative
each word has a sentiment score between -4 to +4. The sentiment            revision has previously been shown to be useful [15]. Another
score of a sentence is calculated by summing up the sentiment              potential direction is supporting the analysis of a text corpus (i.e.,
score of each word and then normalizing it to the -1 to +1 range. By       distant reading). For example, we can answer questions such as
investigating the sentiment scores for individual words, a user can        what is the representation of females in stories written during 1900?
understand the reason behind the sentiment score of the sentence.          We believe the currently supported trait indicators will provide a
We could integrate such models into our tool without making any            more comprehensive view than existing bias detection methods
major changes.                                                             which often focus on one or two traits only [32].
    A critical consideration here is that interpretable models tend to        Extending Supported Trait Indicators. One limitation of Por-
be less accurate than their black box (deep learning) counterparts         trayal is that the supported trait indicators may not be exhaustive.
(i.e., the accuracy interpretability trade-off [31]). We believe the       However, our interface is modular and can easily be extended to
right way to move forward is to integrate both interpretable and           any number of traits. For example, we can enhance speech analysis
Portrayal                                                                                                                          DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA


by integrating indirect speeches [54], a third-person narration of                         [2] Julia Angwin, Jeff Larson, Surya Mattu, and Lauren Kirchner. 2016. Machine bias.
discourse, for the characters. Similarly, we can integrate social ties                         ProPublica, May 23 (2016), 2016.
                                                                                           [3] David Bamman, Olivia Lewke, and Anya Mansoor. 2020. An Annotated Dataset
between characters (e.g., parents, brothers) as a new indicator [17].                          of Coreference in English Literature. In Proceedings of the Language Resources and
   Extending Supported Narrative Components. While charac-                                     Evaluation Conference. European Language Resources Association, Luxemburg,
                                                                                               44–54. https://aclanthology.org/2020.lrec-1.6/
ters are one of the essential components of narrative fiction, it is not                   [4] Michael S. Bernstein, Greg Little, Robert C. Miller, Björn Hartmann, Mark S.
the only one. We believe the design of Portrayal can be extended                               Ackerman, David R. Karger, David Crowell, and Katrina Panovich. 2010. Soylent:
to analyze and refine other aspects such as narrative structure,                               a word processor with a crowd inside. In Proceedings of the ACM Symposium
                                                                                               on User Interface Software and Technology. ACM, New York, NY, USA, 313–322.
events, time, settings, etc. For example, one extension could be                               https://doi.org/10.1145/1866029.1866078
using a non-linear timeline like StoryCurves [40] in Portrayal. The                        [5] Michael Bostock, Vadim Ogievetsky, and Jeffrey Heer. 2011. D3 data-driven
main challenge here is detecting the non-linear timeline from an                               documents. IEEE Transactions on Visualization and Computer Graphics 17, 12
                                                                                               (2011), 2301–2309.
unstructured text. One possibility is using recurring places (e.g., a                      [6] Nancy Boyles. 2012. Closing in on close reading. Educational Leadership 70, 4
castle, or city) to identify the non-linear patterns. A time detection                         (2012), 89–99.
model [38] can also be helpful in identifying recurring times. In the                      [7] Virginia Braun and Victoria Clarke. 2006. Using thematic analysis in psychology.
                                                                                               Qualitative Research in Psychology 3, 2 (2006), 77–101. https://doi.org/10.1191/
future, we want to empirically evaluate these methods to find ways                             1478088706qp063oa
to capture non-linear structures.                                                          [8] Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Pra-
                                                                                               fulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell,
   Extending to Non-fiction. We believe Portrayal can analyze                                  Sandhini Agarwal, Ariel Herbert-Voss, Gretchen Krueger, Tom Henighan, Rewon
non-fictional characters too. While our system is designed based on                            Child, Aditya Ramesh, Daniel M. Ziegler, Jeffrey Wu, Clemens Winter, Christo-
narrative fiction, it can extract the trait indicators for any recurring                       pher Hesse, Mark Chen, Eric Sigler, Mateusz Litwin, Scott Gray, Benjamin Chess,
                                                                                               Jack Clark, Christopher Berner, Sam McCandlish, Alec Radford, Ilya Sutskever,
entity in the text. This can be helpful in other domains. For example,                         and Dario Amodei. 2020. Language Models are Few-Shot Learners. Advances in
there is a wide interest in analyzing political debates in journalism                          Neural Information Processing Systems 33 (2020), 1877–1901. https://proceedings.
and digital humanities [19, 26]. Tools such as Portrayal can help                              neurips.cc/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf
                                                                                           [9] Nan Cao, Jimeng Sun, Yu-Ru Lin, David Gotz, Shixia Liu, and Huamin Qu. 2010.
journalists and scholars find nuance patterns and idiosyncrasies                               FacetAtlas: Multifaceted Visualization for Rich Text Corpora. IEEE Trans. Vis.
among debate participants and help write analysis reports. Our                                 Comput. Graph. 16, 6 (2010), 1172–1181. https://doi.org/10.1109/TVCG.2010.154
                                                                                          [10] Seymour Benjamin Chatman. 1980. Story and Discourse: Narrative Structure in
future work will focus on understanding the usefulness of Portrayal                            Fiction and Film. Cornell University Press, Ithaca, NY, USA.
in analyzing such non-fictional texts.                                                    [11] John Joon Young Chung, Wooseok Kim, Kang Min Yoo, Hwaran Lee, Eytan
                                                                                               Adar, and Minsuk Chang. 2022. TaleBrush: Sketching Stories with Generative
                                                                                               Pretrained Language Models. In Proceedings of the ACM Conference on Human
9    CONCLUSION                                                                                Factors in Computing Systems. ACM, New York, NY, USA, 209:1–209:19. https:
We have presented Portrayal, a web-based visual analytics system                               //doi.org/10.1145/3491102.3501819
                                                                                          [12] Weiwei Cui, Shixia Liu, Li Tan, Conglei Shi, Yangqiu Song, Zekai Gao, Huamin
for visualizing language indicators of character traits in creative                            Qu, and Xin Tong. 2011. TextFlow: Towards Better Understanding of Evolving
fiction. The goal is that by so doing, the tool will enable two sepa-                          Topics in Text. IEEE Transactions on Visualization and Computer Graphics 17, 12
                                                                                               (2011), 2412–2421. https://doi.org/10.1109/TVCG.2011.239
rate audiences to better understand characterization in a story: the                      [13] Weiwei Cui, Yingcai Wu, Shixia Liu, Furu Wei, Michelle X. Zhou, and Huamin Qu.
creative writers who produce these stories and the literary schol-                             2010. Context-Preserving, Dynamic Word Cloud Visualization. IEEE Computer
ars and critics who study them. We began the Portrayal design                                  Graphics & Applications 30, 6 (2010), 42–53. https://doi.org/10.1109/MCG.2010.102
                                                                                          [14] Hai Dang, Karim Benharrak, Florian Lehmann, and Daniel Buschek. 2022. Beyond
process using an initial formative study collecting requirements                               Text Generation: Supporting Writers with Continuous Automatic Text Summaries.
from professionals representing both of our audiences. This leads                              In Proceedings of the ACM Symposium on User Interface Software and Technology.
to us formulating several requirements and corresponding design                                ACM, New York, NY, USA, 98:1–98:13. https://doi.org/10.1145/3526113.3545672
                                                                                          [15] Wanyu Du, Zae Myung Kim, Vipul Raheja, Dhruv Kumar, and Dongyeop Kang.
guidelines addressing them. We then used these findings to build                               2022. Read, Revise, Repeat: A System Demonstration for Human-in-the-loop
the Portrayal prototype implementation, including its visualiza-                               Iterative Text Revision. In Proceedings of the Workshop on Intelligent and Interactive
                                                                                               Writing Assistants. Association for Computational Linguistics, Stroudsburg, PA,
tions, interactions, and NLP components and pipeline. This yielded                             USA, 96–108. https://doi.org/10.18653/v1/2022.in2writing-1.14
a prototype that we used in a summative user study involving                              [16] Wanyu Du, Vipul Raheja, Dhruv Kumar, Zae Myung Kim, Melissa Lopez, and
12 representatives from both of our user audiences. Our findings                               Dongyeop Kang. 2022. Understanding Iterative Revision from Human-Written
                                                                                               Text. In Proceedings of the Annual Meeting of the Association for Computational
from this interview-based user study were generally positive and                               Linguistics. Association for Computational Linguistics, Stroudsburg, PA, USA,
favorable for Portrayal, suggesting both expected as well as some                              3573–3590. https://doi.org/10.18653/v1/2022.acl-long.250
unexpected uses of the tool for characterization, detecting bias,                         [17] David Elson, Nicholas Dames, and Kathleen McKeown. 2010. Extracting Social
                                                                                               Networks from Literary Fiction. In Proceedings of the Annual Meeting of the Asso-
understanding character arcs, etc. We thus close this paper with                               ciation for Computational Linguistics. Association for Computational Linguistics,
a call to arms for using AI, NLP, and visualization assistance to                              Stroudsburg, PA, USA, 138–147. https://aclanthology.org/P10-1015
                                                                                          [18] Hugging Face. 2021. NeuralCoref 4.0: Coreference Resolution in spaCy with
analyze and understand stories in the future.                                                  Neural Networks. https://github.com/huggingface/neuralcoref Accessed: 2022-
                                                                                               02-04.
ACKNOWLEDGMENTS                                                                           [19] FiveThirtyEight.com. 2020. What Went Down In The Third Democratic Debate.
                                                                                               https://fivethirtyeight.com/live-blog/abc-news-democratic-debate/ Accessed:
We thank the creative writers and scholars who participated in                                 2023-02-04.
our evaluation. We also thank the anonymous reviewers for their                           [20] Allen Institute for AI. 2017. AllenNLP. https://allenai.org/allennlp Accessed:
                                                                                               2023-02-04.
thoughtful feedback.                                                                      [21] Samah Gad, Waqas Javed, Sohaib Ghani, Niklas Elmqvist, E. Thomas Ewing,
                                                                                               Keith N. Hampton, and Naren Ramakrishnan. 2015. ThemeDelta: Dynamic
                                                                                               Segmentations over Temporal Topic Models. IEEE Transactions on Visualization
REFERENCES                                                                                     and Computer Graphics 21, 5 (2015), 672–685. https://doi.org/10.1109/TVCG.2014.
 [1] Aretha B. Alencar, Maria Cristina F. de Oliveira, and Fernando V. Paulovich. 2012.        2388208
     Seeing beyond reading: a survey on visual text analytics. Wiley Interdisciplinary
     Reviews: Data Mining and Knowledge Discovery 2, 6 (2012), 476–492.
DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA                                                                                                                       Hoque et al.


[22] Nikhil Garg, Londa Schiebinger, Dan Jurafsky, and James Zou. 2018. Word                    Work. ACM, New York, NY, USA, 1301–1318.
     embeddings quantify 100 years of gender and ethnic stereotypes. Proc. Natl. Acad.     [42] Aniket Kittur, Boris Smus, Susheel Khamkar, and Robert E. Kraut. 2011. Crowd-
     Sci. USA 115, 16 (2018), E3635–E3644. https://doi.org/10.1073/pnas.1720347115              Forge: crowdsourcing complex work. In Proceedings of the ACM Symposium
[23] Katy Ilonka Gero, Vivian Liu, and Lydia B. Chilton. 2022. Sparks: Inspiration for          on User Interface Software and Technology. ACM, New York, NY, USA, 43–52.
     Science Writing using Language Models. In Proceedings of the ACM Conference                https://doi.org/10.1145/2047196.2047202
     on Designing Interactive Systems. ACM, New York, NY, USA, 1002–1019. https:           [43] Bongshin Lee, Nathalie Henry Riche, Amy K. Karlson, and Sheelagh Carpendale.
     //doi.org/10.1145/3532106.3533533                                                          2010. SparkClouds: Visualizing Trends in Tag Clouds. IEEE Transactions on
[24] Granthika. 2021. Granthika Writing Tool. https://granthika.co Accessed:                    Visualization and Computer Graphics 16, 6 (2010), 1182–1189. https://doi.org/10.
     2022-02-04.                                                                                1109/TVCG.2010.194
[25] Martin Gronemann, Michael Jünger, Frauke Liers, and Francesco Mambelli.               [44] Kenton Lee, Luheng He, and L. Zettlemoyer. 2018. Higher-order Coreference
     2016. Crossing Minimization in Storyline Visualization. In Proceedings of the              Resolution with Coarse-to-fine Inference. In Proceedings of the Conference of the
     International Symposium on Graph Drawing and Network Visualization (Lecture                North American Chapter of the Association for Computational Linguistics: Human
     Notes in Computer Science, Vol. 9801). Springer, New York, NY, USA, 367–381.               Language Technologies. Association for Computational Linguistics, Stroudsburg,
     https://doi.org/10.1007/978-3-319-50106-2_29                                               PA, USA, 687–692. https://doi.org/10.18653/v1/N18-2108
[26] Shohreh Haddadan, Elena Cabrio, and Serena Villata. 2019. DISPUTool - A               [45] Mina Lee, Percy Liang, and Qian Yang. 2022. CoAuthor: Designing a Human-
     tool for the Argumentative Analysis of Political Debates. In Proceedings of the            AI collaborative writing dataset for exploring language model capabilities. In
     International Joint Conference on Artificial Intelligence. Curran Associates, Inc.,        Proceedings of the ACM Conference on Human Factors in Computing Systems. ACM,
     Red Hook, NY, USA, 6524–6526. https://doi.org/10.24963/ijcai.2019/944                      New York, NY, USA, 388:1–388:19. https://doi.org/10.1145/3491102.3502030
[27] Sooyoun Han, Sumin Seo, Minji Kang, Jongin Kim, Nayoung Choi, Min Song, and           [46] Erez Lieberman, Jean-Baptiste Michel, Joe Jackson, Tina Tang, and Martin A
     Jinho D Choi. 2021. FantasyCoref: Coreference Resolution on Fantasy Literature             Nowak. 2007. Quantifying the evolutionary dynamics of language. Nature 449,
     Through Omniscient Writer’s Point of View. In Proceedings of the Workshop on               7163 (2007), 713–716. https://doi.org/10.1038/nature06137
     Computational Models of Reference, Anaphora and Coreference. Association for          [47] Literature and Latte. 2021. Scrivener. https://www.literatureandlatte.com/
     Computational Linguistics, Stroudsburg, PA, USA, 24–35. https://doi.org/10.                scrivener/overview/ Accessed: 2022-02-04.
     18653/v1/2021.crac-1.3                                                                [48] Shixia Liu, Yingcai Wu, Enxun Wei, Mengchen Liu, and Yang Liu. 2013. StoryFlow:
[28] Marti A. Hearst, Emily Pedersen, Lekha Patil, Elsie Lee, Paul Laskowski, and               Tracking the Evolution of Stories. IEEE Transactions on Visualization and Com-
     Steven Franconeri. 2019. An evaluation of semantically grouped word cloud                  puter Graphics 19, 12 (2013), 2436–2445. https://doi.org/10.1109/TVCG.2013.196
     designs. IEEE Transactions on Visualization and Computer Graphics 26, 9 (2019),       [49] Yinhan Liu, Myle Ott, Naman Goyal, Jingfei Du, Mandar Joshi, Danqi Chen, Omer
     2748–2761. https://doi.org/10.1109/TVCG.2019.2904683                                       Levy, Mike Lewis, Luke Zettlemoyer, and Veselin Stoyanov. 2019. RoBERTa: A
[29] Matthew Honnibal, Ines Montani, Sofie Van Landeghem, and Adriane Boyd. 2020.               Robustly Optimized BERT Pretraining Approach. CoRR abs/1907.11692 (2019),
     spaCy: Industrial-strength Natural Language Processing in Python. Hugging Face.            13 pages. arXiv:1907.11692 http://arxiv.org/abs/1907.11692
     https://doi.org/10.5281/zenodo.1212303                                                [50] Scott M. Lundberg and Su-In Lee. 2017. A Unified Approach to Inter-
[30] Md Naimul Hoque, Bhavya Ghai, and Niklas Elmqvist. 2022. DramatVis Per-                    preting Model Predictions. In Proceedings of the Annual Conference on Ad-
     sonae: Visual Text Analytics for Identifying Social Biases in Creative Writing. In         vances in Neural Information Processing Systems. Curran Associates, Inc., Red
     Proceedings of the ACM Conference on Designing Interactive Systems. ACM, New               Hook, NY, USA, 4765–4774. https://proceedings.neurips.cc/paper/2017/hash/
     York, NY, USA, 1260–1276. https://doi.org/10.1145/3532106.3533526                          8a20a8621978632d76c43dfd28b67767-Abstract.html
[31] Md. Naimul Hoque and Klaus Mueller. 2022. Outcome-Explorer: A Causality               [51] Scott M. Lundberg, Bala Nair, Monica S. Vavilala, Mayumi Horibe, Michael J.
     Guided Interactive Visual Interface for Interpretable Algorithmic Decision Mak-            Eisses, Trevor Adams, David E. Liston, Daniel King-Wai Low, Shu-Fang Newman,
     ing. IEEE Transaction on Visualization and Computer Graphics 28, 12 (2022),                Jerry Kim, et al. 2018. Explainable machine-learning predictions for the preven-
     4728–4740. https://doi.org/10.1109/TVCG.2021.3102051                                       tion of hypoxaemia during surgery. Nature Biomedical Engineering 2, 10 (2018),
[32] Alexander Miserlis Hoyle, Lawrence Wolf-Sonkin, Hanna Wallach, Isabelle Au-                749–760. https://doi.org/10.1038/s41551-018-0304-0
     genstein, and Ryan Cotterell. 2019. Unsupervised Discovery of Gendered Lan-           [52] Nina McCurdy, Julie Lein, Katherine Coles, and Miriah D. Meyer. 2016. Poemage:
     guage through Latent-Variable Modeling. In Proceedings of the Annual Meeting of            Visualizing the Sonic Topology of a Poem. IEEE Transactions on Visualization and
     the Association for Computational Linguistics. Association for Computational Lin-          Computer Graphics 22, 1 (2016), 439–448. https://doi.org/10.1109/TVCG.2015.
     guistics, Stroudsburg, PA, USA, 1706–1716. https://doi.org/10.18653/v1/P19-1167            2467811
[33] Clayton J. Hutto and Eric Gilbert. 2014. VADER: A Parsimonious Rule-Based             [53] Piotr Mirowski, Kory W. Mathewson, Jaylen Pittman, and Richard Evans. 2022. Co-
     Model for Sentiment Analysis of Social Media Text. In Proceedings of the AAAI              Writing Screenplays and Theatre Scripts with Language Models: An Evaluation
     Conference on Weblogs and Social Media. AAAI Press, Washington, D.C., USA, 216–            by Industry Professionals. CoRR abs/2209.14958 (2022), 102 pages. https://doi.
     225. http://www.aaai.org/ocs/index.php/ICWSM/ICWSM14/paper/view/8109                       org/10.48550/arXiv.2209.14958 arXiv:2209.14958
[34] Arthur M Jacobs. 2018. The Gutenberg English poetry corpus: exemplary                 [54] Sean Papay and Sebastian Padó. 2019. Quotation Detection and Classification
     quantitative narrative analyses. Frontiers in Digital Humanities 5 (2018), 5.              with a Corpus-Agnostic Model. In Proceedings of the International Conference on
     https://doi.org/10.3389/fdigh.2018.00005                                                   Recent Advances in Natural Language Processing (RANLP 2019). Association for
[35] Stefan Jänicke, Greta Franzini, Muhammad Faisal Cheema, and Gerik Scheuer-                 Computational Linguistics, Stroudsburg, PA, USA, 888–894. https://doi.org/10.
     mann. 2015. On Close and Distant Reading in Digital Humanities: A Survey                   26615/978-954-452-056-4_103
     and Future Challenges. In State of the Art Reports of the Eurographics Confer-        [55] QuillJS. 2021. QuillJS: a Rich Text Editor. https://quilljs.com Accessed: 2022-02-
     ence on Visualization. Eurographics Association, Geneva, Switzerland, 83–103.              04.
     https://doi.org/10.2312/eurovisstar.20151113                                          [56] Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang,
[36] Alireza Karduni, Ryan Wesslen, Isaac Cho, and Wenwen Dou. 2020. Du Bois                    Michael Matena, Yanqi Zhou, Wei Li, and Peter J. Liu. 2020. Exploring the Limits
     Wrapped Bar Chart: Visualizing Categorical Data with Disproportionate Values.              of Transfer Learning with a Unified Text-to-Text Transformer. Journal of Machine
     In Proceedings of the ACM Conference on Human Factors in Computing Systems.                Learning Research 21 (2020), 140:1–140:67. http://jmlr.org/papers/v21/20-074.html
     ACM, New York, NY, USA, 1–12. https://doi.org/10.1145/3313831.3376365                 [57] Andrew J. Reagan, Lewis Mitchell, Dilan Kiley, Christopher M. Danforth, and
[37] Andrew Kehoe and Matt Gee. 2013. eMargin: A collaborative textual annotation               Peter Sheridan Dodds. 2016. The emotional arcs of stories are dominated by six
     tool. Ariadne 71. http://www.ariadne.ac.uk/issue/71/kehoe-gee/                             basic shapes. EPJ Data Science 5 (2016), 31:1–31:12. https://doi.org/10.1140/epjds/
[38] Allen Kim, Charuta Pethe, and Steve Skiena. 2020. What time is it? Temporal                s13688-016-0093-1
     Analysis of Novels. In Proceedings of the Conference on Empirical Methods in Natu-    [58] Marco Túlio Ribeiro, Sameer Singh, and Carlos Guestrin. 2016. "Why Should I
     ral Language Processing. Association for Computational Linguistics, Stroudsburg,           Trust You?": Explaining the Predictions of Any Classifier. In Proceedings of the
     PA, USA, 9076–9086. https://doi.org/10.18653/v1/2020.emnlp-main.730                        ACM Conference on Knowledge Discovery and Data Mining. ACM, New York, NY,
[39] Been Kim, Cynthia Rudin, and Julie A. Shah. 2014. The Bayesian Case Model: A               USA, 1135–1144. https://doi.org/10.1145/2939672.2939778
     Generative Approach for Case-Based Reasoning and Prototype Classification. In         [59] Shlomith Rimmon-Kenan. 2002. Narrative Fiction: Contemporary Poetics. Rout-
     Advances in Neural Information Processing Systems, Vol. 27. Curran Associates,             ledge, London, UK.
     Inc., Red Hook, NY, USA, 1952–1960. https://proceedings.neurips.cc/paper/2014/        [60] Elvis Saravia, Hsien-Chi Toby Liu, Yen-Hao Huang, Junlin Wu, and Yi-Shin Chen.
     hash/390e982518a50e280d8e2b535462ec1f-Abstract.html                                        2018. CARER: Contextualized Affect Representations for Emotion Recognition. In
[40] Nam Wook Kim, Benjamin Bach, Hyejin Im, Sasha Schriber, Markus H. Gross,                   Proceedings of the Conference on Empirical Methods in Natural Language Processing.
     and Hanspeter Pfister. 2018. Visualizing Nonlinear Narratives with Story Curves.           Association for Computational Linguistics, Stroudsburg, PA, USA, 3687–3697.
     IEEE Transactions on Visualization and Computer Graphics 24, 1 (2018), 595–604.            https://doi.org/10.18653/v1/d18-1404
     https://doi.org/10.1109/TVCG.2017.2744118                                             [61] Stéfan Sinclair and Geoffrey Rockwell. 2012. Voyant Tools. https://voyant-
[41] Aniket Kittur, Jeffrey V. Nickerson, Michael Bernstein, Elizabeth Gerber, Aaron            tools.org/ Accessed: 2022-02-04.
     Shaw, John Zimmerman, Matt Lease, and John Horton. 2013. The future of crowd          [62] Gabriel Stanovsky, Julian Michael, Luke Zettlemoyer, and Ido Dagan. 2018. Su-
     work. In Proceedings of the ACM Conference on Computer-Supported Cooperative               pervised Open Information Extraction. In Proceedings of the Conference of the
Portrayal                                                                                                                      DIS ’23, July 10–14, 2023, Pittsburgh, PA, USA


     North American Chapter of the Association for Computational Linguistics: Human     [66] Edward R. Tufte. 1983. The Visual Display of Quantitative Information. Graphics
     Language Technologies. Association for Computational Linguistics, Stroudsburg,          Press, Cheshire, MA, USA.
     PA, USA, 885–895. https://doi.org/10.18653/v1/N18-1081                             [67] Fernanda B. Viégas, Martin Wattenberg, and Jonathan Feinberg. 2009. Participa-
[63] John T. Stasko, Carsten Görg, Zhicheng Liu, and Kanupriya Singhal. 2007. Jigsaw:        tory Visualization with Wordle. IEEE Transactions on Visualization and Computer
     Supporting Investigative Analysis through Interactive Visualization. In Proceed-        Graphics 15, 6 (2009), 1137–1144. https://doi.org/10.1109/TVCG.2009.171
     ings of the IEEE Symposium on Visual Analytics Science and Technology. IEEE,       [68] Katie Watson, Samuel S. Sohn, Sasha Schriber, Markus Gross, Carlos Manuel
     Piscataway, NJ, USA, 131–138. https://doi.org/10.1109/VAST.2007.4389006                 Muñiz, and Mubbasir Kapadia. 2019. StoryPrint: An interactive visualization of
[64] Sarah Sterman, Evey Huang, Vivian Liu, and Eric Paulos. 2020. Interacting               stories. In Proceedings of the ACM Conference on Intelligent User Interfaces. ACM,
     with Literary Style through Computational Tools. In Proceedings of the ACM              New York, NY, USA, 303–311. https://doi.org/10.1145/3301275.3302302
     Conference on Human Factors in Computing Systems. ACM, New York, NY, USA,          [69] Ann Yuan, Andy Coenen, Emily Reif, and Daphne Ippolito. 2022. Wordcraft: Story
     1–12. https://doi.org/10.1145/3313831.3376730                                           Writing With Large Language Models. In Proceedings of the ACM Conference on
[65] Yuzuru Tanahashi and Kwan-Liu Ma. 2012. Design Considerations for Optimiz-              Intelligent User Interfaces. ACM, New York, NY, USA, 841–852. https://doi.org/
     ing Storyline Visualizations. IEEE Transactions on Visualization and Computer           10.1145/3490099.3511105
     Graphics 18, 12 (2012), 2679–2688. https://doi.org/10.1109/TVCG.2012.212
