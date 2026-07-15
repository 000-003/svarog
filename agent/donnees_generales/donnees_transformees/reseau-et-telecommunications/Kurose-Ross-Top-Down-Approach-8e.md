---
titre: Kurose-Ross-Top-Down-Approach-8e
categorie: reseau-et-telecommunications
source: Kurose-Ross-Top-Down-Approach-8e.pdf
taille: 1483 Ko
Pages:           12
convertis_le: 2026-07-15 03:07:06
---

GLOBAL
                              EDITION



Computer Networking
    A Top-Down Approach
          EIGHTH EDITION

   James F. Kurose   Keith   W.Ross
                                            EIGHTH EDITION

 COMPUTER                                   GLOBAL EDITION



      NETWORKING
                        A Top-Down Approach




           JAMES F. KUROSE
           University   of Mossochusetts,    Amberst




           KEITH W. Ross
           wYU and WYU Shanghai




            TRG TA TGIN HE VEN
           0207
             02356
PPearson
Prelace
Welcome           to   the eighth edition of    Computer Networking: A Top-Down Approach.
Since the publication of the           first                      our book has been adopted
                                               edition 20 years ago,
                                                                                   into 14
for use   many hundreds of colleges and universities, translated
            at                                                            languages,

and used by many hundreds of thousands students and practitioners worldwide. We ve
                                                              the positive response
heard from many of these readers and have been overwhelmed by




What's New in the Eighth Edition?
We think one important reason for this success has been that our book continues to
offer a fresh and timely approach to computer networking instruction. We've
                                                                              made
         in this eighth edition, but we've also kept unchanged
                                                               what we believe (and
changes
the instructorsand students who have used our book have confirmed) to be the
                                                                                  most
                  of this book: its top-down approach, its focus on the Internet and a
important aspects
modem treatment of computer networking, its attention to both principles and prac-
tice,   and     accessible style and approach toward learning about computer network-
                 its



ing.    Nevertheless, the eighth edition has been revised and updated substantially.
        Readers of earlier editions of our book           that in moving from the sixth to
                                                       may
                                                   recall


the seventh edition,         we deepened   our coverage of the network    layer,   expanding   material

which had been                       in a single              a
                  previously covered             chapter into   new chapter focused
on the so-called "data plane" component  of the network  layer (Chapter 4) and a new

chapter focused on the network layer's                                                That change
                                            "control plane"                       5).
                                                                         (Chapter
turned out to be prescient, as software-defined networking               (SDN), arguably the most
important  and exciting advancein networking in decades, has been rupidly adopted
in practice-so much so that it's already hard to imaginean introduction to modern

computer networking that doesn't cover SDN. SDN has also enabled new advances
in the practice of network management,which we also cover in modermized and deep-
er detail     in this   edition. And as we'll see in Chapter     7ofthis eighth edition, the separa-
tion of the data and control planes is now also deeply                 embedded in 4G/5G mobile
cellular network          architectures, as is an "all-IP" approach     to their core networks.    The
rapid adoption of 4G/5G networks
                                     and the mobile applications they enable are un-
doubtedly  the most significant changes we've seenin networking  since the publication

of our seventh edition. We've thus significantly updated and deepened our treatment
of this exciting area. Indeed, the ongoing wirelesS network revolution is so important
that we think it has become a critical part of an introductory networking              course
        In addition to these changes,          we've also updated many      sections throughout     the

book and added new material to reflect changes across the breadth                      of networking.
In some cases, we have also retired               material   from the previous     edition. As always.
10   PREFACE




               A Top-Down Approach
               Our book broke new ground 20 years ago by treating networking                 in a top-down

               manner   that is, by beginning at the application layer and working its way down
               toward the physical layer. The feedback we received from teachers and students alike
               have contirmed that this top-down approach has many advantages and does indeed
               work      pedagogically. First, it places emphasison the application layer (a "high
                      well
               growtharea
                               in networking).      Indeed,   many of the recent revolutions    in   computer
               networking-including
                                             the   Web, and media streaming have taken          place    at the
                                       An early emphasis on application-layer       issues differs from the
               application layer.
                                      in most other texts,   which have only a small amount of material on
               approaches taken
               network
                        applications, their requirements,        application-layer paradigms (eg..client-

               server and peer-to-peer), and application        programming interfaces. Second,our expe-
               rience as instructors (and that of many instructors who have used this
                                                                                             tex) has been
               that teaching networking
                                             applications near the beginning of the course     is   a powerful
               motivational   tool.   Students are thrilled to learm about how
                                                                             networking applications
               work-applications    such as e-mail, streaming video, and the Web, which most stu-
               dents use on a daily basis. Once a student
                                                            understands the applications, the student
               can then understand the network services needed to
                                                                      support these applications. The
               student can then, in turn, examine the varnious
                                                               ways in which such services might be
               provided and implementedin the lower layers.
                                                                Covering applications early thus pro-
               vides motivation for the remainder of the text
                    Third, a
                             top-down approach enables instructors to introduce network
                                                                                            applica
               tion
                    development at an early stage. Students not only see how
                                                                                   popular applica
               tions and
                         protocols work, but also learn how easy it is to create their own
                                                                                            network
               applications and application-layer protocols. With the
                                                                       top-down approach,students
               get early exposure to the notions of socket
                                                               programming. service models, and
               protocols-important   concepts that resurface in all subsequent
                                                                               layers. By providing
               SOcket
                       programming examples in Python, we highlight the central ideas without
               confusing students with complex code.                      in electrical
                                                         Undergraduates
               and computerscience will have no                                         engineering
                                                   difficulty folowing the Python code.



               An Internet Focus
               Although we dropped     the
                                            phrase "Featuring the Internet from the title of this
               with the fourth edition, this doesn't
                                                                                                    book
                                                      mean that      we
                                                                     dropped our focus on the Internet.
               Indeed, nothing could be further from the case!
                                                                 Instead, since the Internet has
               so pervasive, we felt that any                                                    become
                                                networking textbook must have a
               the Internet, and thus this                                          significant focuson
                                           phrase was somewhat unnecessary.         We
                                                                                     continue to use the
               Internet's architecture and
                                             protocols as primary vehicles for
                                                                                  studying fundamental
               computer networking concepts. Of course, we also include
                                                                                concepts and protocols
               from other network architectures. But the
                                                             spotlight is clearly on the Internet, a fact
               reflected in our organizing the b0ok around the
                                                                  Internet's
                                                                             five-layer architecture: the
               application, transport, network, link, and physical
                                                                     layers.
                                                                                                            PREFACE   11




      Another benefit of spotlighting the Internet is that most computer science and
electrical     engineering    students are eager to learn about the Internet and itS protocols.
                                                      and disruptive technology and
They know that the Internet has been a revolutionary
                                                                        relevance of
can see that it is protoundly changing our world. Given the enormous
the Internet, students are naturally curious about what is "under the hood."Thus,
                                                                                   it



is easy      for an instructor to get students excited about          basic principles when using the

Internet as the guiding focus.




Teaching Networking Principles
Two of the unique features of the book -its top-down approach and its focus on the
Internethave appeared in the titles of our book. If we could have squeezeda third
phrase into the subtitle, would have contained the word principles. The field of
                                    it


networking is now mature enough that a number of fundamentally    important issues
can be identified.      For example, in        the transport layer,   the fundamental     issues include

reliable communicationover an unreliable network layer, connection                       establishment/
teardown       and handshaking., congestion and flow control, and multiplexing. Three fun-
damentally   important network-layer issues are determining "good"paths between two
routers, interconnecting a large number of heterogeneous networks, and managing the

complexity of a modern network. In the link layer,
                                                    a fundamental problem is sharing a
multiple access channel. In networksecurity, techniques for providing                   confidentiality,.
authentication, and message integrity are all based on cryptographic                     fundamentals.
This text identifies         fundamental      networking     issues and studies
                                                                approachestoward
addressing these issues. The student leaning these principles will gain knowledge
with a long "shelf life"long after many of today's network standards and protocols
have become obsolete, the principles they embody will remain important and rel-
evant.    We believe that the combination            of using the Internet to get the student's foot in

the door and then emphasizing               fundamental    issues and solution approacheswill allow
the student to quickly understand             just about any networking     technology.




Student Resources

Student         resources     are        available   on    the   Companion      Website         (CW) at
www.pearsonglobaleditions.com.                   Resources include:


     Interactive learning            material.    The book's Website contains VideoNotes
     video presentations of important topics throughout the book done by the authors,
     as well as walkthroughsof solutions to problems similar to those at the end

     of the chapter. We've seeded the Website with VideoNotes and online prob
     lems for Chapters through 5. As in earlier editions, the Website contains
                                1
     the interactive animationsthat illustrate many key networkingconcepts. Pro-
     fessors can integrate these interactive features into their lectures or use them
     as mini labs.
12   PREFACE




                    Additional technical material. As we have added new material in each edition of
                    our book, we've had to remove coverage of some existing topics to keep the book

                                        length. Material that appeared in earlier editions of the text is still
                    at manageable

                    of interest.,   and thus can be found on the book's Website.

                    Programming assignments.              The Website also provides      a   number of detailed
                    programming assignments,             which include building a multithreaded    Web server,
                                                         with a   GUI interface, programming the senderand
                    building     an email client
                                            a reliable    data transport protocol,
                    receiver sides of                                                programming a distributed
                    routing algorithm,       and more.
                                    labs.   One's understanding        of   network protocols can be greatly
                     Wireshark
                    deepened by seeing them in                on. The Website provides numerous Wireshark
                                      that enable   students to actually observe      the sequenceof messages
                    assignments
                                                                  The Website includes separate Wire-
                    exchanged between two protocol entities.
                    shark          HTTP,               UDP,   IP, ICMP, Ethernet, ARP, WiFi,TLS and
                          labs on          DNS, TCP,
                    on tracing all protocols involved in satisfying a
                                                                      request to fetch a Web page. We'll
                    continue to add new labs over time.




               Pedagogical Features
               We have each been teaching computernetworking     for more than 30
                                                                                   years. Together,
               we bring more than 60 years of teaching experience to this text,
                                                                                during which time
               we have taught many thousands of students. We have also been active
                                                                                                    researchers
               in   computer networking during this time. (In fact,Jim and Keith first met each other
               as master's students in a
                                          computer networking course taught by Mischa Schwartz
               in 1979 at Columbia
                                     University.)           We
                                                       think all this
                                                                      gives us a good perspective on
               where networking has been and where it 1s            to
                                                             likely    go in the future. Nevertheless,
               we have resisted temptations to bias the material in this book toward our
                                                                                                    petown
               research projects.       We
                                     tigure you can visit our personal websites if you are interested
               in our research. Thus, this book is about modern
                                                                 computer networking-itis about
               contemporaryprotocols and technologies as well as the underlying
                                                                                  principles behind
               these protocols and technologies. We also believe that
                                                                      learning (and teaching!) about
               networking can be fun. A sense of humor, use of analogies, and real-world
               in this book will                                                           examples
                                 hopefully make this material more fun.
                                                                                              PREFACE   13




Supplements for Instructors
                                                                              this
We provide     a completesupplements package to aid instructors
                                                                 in teaching

                                                                           Center
course. This material can be accessed from Pearson's Instructor Resource
                                        Visit the Instructor Resource Center for
(http://www.pearsonglobaleditions.com.
information about accessing these instructor's supplements.


   PowerPoint slides. We provide PowerPoint slides for all eight chapters. The
   slides have been completely    updated with this eighth edition.
                                                                    The slides cover
   each chapter in detail. They use graphics and animations (rather than relying only
   on monotonous text bullets) to make the slides interesting and visually appealing.
   We provide the original PowerPointslides so you can customize them to best suit
                                                                          other
   your own teaching needs. Some of these slides have been contributed by
   instructors who have taught from our book.

   Homework      solutions.   We provide a solutions manual for the homework prob-
                                                                                As noted
                       programming assignments, and Wireshark
   lems   in   the   text,
                                                                        labs.

   earlier, we've introduced many new homework problems at each chapter's end.
   For additional interactive problems and solutions, an instructor (and students)
   can consult this books Companion Websiteat Pearson.




Chapter Dependencies
The first chapter of this   text presents a self-contained overview of computer net-

working. Introducing    many  key concepts and terminology, this chapter sets the stage
for the rest of the book.All of the other chapters directly depend on this first chapter.
After completing Chapter 1, we recommend instructors cover Chapters 2 through 6
in sequence, following our top-down philosophy. Each of these five chapters lever-

ages material from the preceding chapters. After completing the first six chapters,
the instructor has quite a bit of flexibility. There are no interdependencies among the
last two chapters, so they can    be taught in any order. However, the last two chapters

dependson the material in the first six chapters. Many instructors first teach the first
six chapters and then teach one of the last two chapters for "dessert."




One Final Note: We'd Love to Hear from You
We encourage students and instructors to e-mail us with any comments they might
have about our book.It's been wonderful for us to hear from so many instructors and
students from around the world about our first seven editions. We've incorporated

many of these suggestions into later editions of the book. We also encourage    instructors
14   PREFACE




               o send us new homework                          that would            complement the cur-
                                      problems (and solutions)
               rent   homework problems.    We'll post these on the instructor-oniy portion
                                                                                              ot the  Web
               Site. we also                         and students to create new interactive animations
                               encourage instructors
                                                                                        an animation that
               that illustrate the concepts and protocols in this book. If you have
                                                                                     us. If the animation
               you think would be appropriate for this text, please submit
                                                                               it to


                              notation and terminology) is appropriate, we'l be happy
                                                                                          to   nclude it on
               nciuding
               the text's    Website, with an appropriate reference
                                                                totheanimationsauthors
                      S0,as the saying goes, "Keep those cards and letters coming! Seriously, please
               do continue to send us interesting URLs, point out typos, disagree with any of our
               claims, and tell us what works and what doesn't work.Tell us                 should
                                                                             what you think
               or shouldn't be included in the next edition. Send your e-mail to kurose @ cs.umass
               .edu and keithwross    @nyu.edu.



               Acknowledgments
               Since we began writing this book in 1996, many people have given us invaluable
                   and have      influential in
                                                shaping our thoughts on how to best       and
               help           been                                                         organize

               teach a networking
                                   course.      We
                                                 want to say A BIG     THANKS      to everyone who has
               helped us from the earliest first drafts of this book, up to this eighth edition.    We
                                                                                                    are
               also very thankful to the thousands of readers from around the
                                                                                    world-students,
               faculty, practitioners-who  have sent us thoughts      and comments on earlier editions
               of the book and suggestions for future editions of the
                                                                      b0ok.   Special thanks go out to:

               Al Aho (ColumbiaUniversity)
               Hisham Al-Mubaid
                                      (University of Houston-Clear    Lake)
               Pratima      Akkunoor (Arizona   State University)
               Paul Amer (University of Delaware)
               ShamiulAzom (Arizona State University)
               Lichun Bao (University ofCalifornia at
                                                            Irvine)
               Paul Barford
                            (University of Wisconsin)
               Bobby Bhattacharjee (University of
                                                  Maryland)
               Steven Bellovin (Columbia
                                         University)
               Pravin    Bhagwat (Wibhu)
               Supratik Bhattacharyya (Amazon)
               Enst Biersack (Eurécom
                                            Institute)
               Shahid Bokhari (University of
                                             Engineering         & Technology,Lahore)
               Jean Bolot (Technicolor     Research)
               Daniel Brushteyn      (former University of
                                                           Pennsylvania   student)
               Ken Calvert (University of
                                         Kentucky)
               Evandro Cantu (Federal
                                      University of SantaCatarina)
               Jeff Case (SNMP Research
                                                International)
               Jeff Chaltas
                               (Sprint)
               Vinton Cerf (Google)
                                                                            PREFACE   15




Byung Kyu Choi (MichiganTechnological            University
Bram Cohen (BitTorrent, Inc.)
Constantine   Coutras (PaceUniversity)
John Daigle (University of Mississippi)
Edmundo A. de Souza e Silva (Federal University of Rio de Janeiro)
Philippe Decuetos (former Eurecom              student)
                                     Institute


Christophe    Diot (Google)

Prithula Dhunghel (Akamai)
Deborah Estrin (Cornell University)
Michalis Faloutsos (University of California at Riverside)
Wu-chi Feng (OregonGraduate Institute)
Sally Floyd   (ICIR,University of California at Berkeley)
Paul Francis (Max Planck      Institute)

David Fullager (Netflix)
Lixin Gao (University of Massachusetts)
JJ Garcia-Luna-Aceves  (University of California at SantaCruz)
Mario Gerla (University of California at Los Angeles)
                                                                      J27
David Goodman (NYU-Poly)
Yang Guo (Alcatel/Lucent Bell Labs)
Tim Griffin (CambridgeUniversity)
Max Hailperin (GustavusAdolphus College)
Bruce Harvey (Florida    A&M University, Florida State University)
Carl    Hauser (WashingtonState University)
Rachelle Heller (George Washington University)

Phillipp Hoschka (INRIA/W3C)
Wen Hsin (Park University)
Albert Huang    (formerUniversity of Pennsylvania          student)

Cheng Huang (Microsoft Research)
Esther A. Hughes (Virginia Commonwealth University)
Van Jacobson (Google)
Pinak Jain (formerNYU-Poly student)
Jobin James (University of California at Riverside)

Sugih Jamin (University of Michigan)
Shivkumar Kalyanaraman (IBM Research,            India)
Jussi Kangasharju   (University of Helsinki)
Sneha Kasera    (University   of Utah)
ParvizKermani (U.Massachusetts)
Hyojin Kim (formerUniversity of Pennsylvania student)
Leonard Kleinrock (University of California at Los Angeles)
David Kotz (DartmouthCollege)
Beshan Kulapala (Arizona State University)
Rakesh Kumar (Bloomberg)
                                       of South Florida)
Miguel A. Labrador(University
Simon Lam (University of Texas)
16   PREFACE




                Steve Lai (Ohio State University)

                Tom LaPorta (Penn State University)
                Tim-Berners Lee (World Wide Web Consortium)
                Arnaud Legout (INRIA)
                Lee Leitner (Drexel University)
                Brian Levine (University of Massachusetts)
                Chunchun Li (former NYU-Poly student)
                Yong Liu (NYU-Poly)
                William Liang (former University of Pennsylvania        student)
                Willis Mati (Texas    A&MUniversity)
                Nick McKeown (Stanford University)
                        McKinzie (Park University)
                Josh
                         Medhi (University of Missouri, KansasCity)
                Deep
                Bob Metcalfe (International Data Group)
               Vishal Misra (ColumbiaUniversity)
                SugoonAIS
                Jenhi    MoyarComcts0)
                Enich Nahum ([BM Research)
                Christos Papadopoulos (Colorado     Sate University)
                Guru Parulkar (Open Networking Foundation)
                                (Colorado State University)
                Craig Partridge
                Radia Perlman (Dell EMC)
                Jitendra Padhye (Microsoft Research)
                Vern Paxson (University of California at
                                                            Berkeley)
                Kevin Phillips (Sprint
                George Polyzos (AthensUniversity of Economics and Business)
                Sriram Rajagopalan     (Arizona State University)
                Ramachandran Ramjee (Microsoft Research))
                Ken Reek (Rochester Institute of
                                                 Technology)
                Martin    Reisslein (Arizona State
                                                   University)
                Jennifer Rexford    (Princeton University)
                Leon Reznik (Rochester Institute of
                                                    Technology)
                PabloRodrigez (Telefonica)
                Sumit Roy (University of Washington)
                Catherine    Rosenberg (University of Waterloo)
                Dan Rubenstein (ColumbiaUniversity)
                Avi Rubin (JohnsHopkins
                                              University)
                Douglas Salane (John Jay College)
                DespinaSaparilla (Cisco Systems)
                John Schanz (Comcast)
                Henning Schulzrinne (Columbia University)
                Mischa Schwartz(Columbia
                                             University)
                Ardash Sethi (University of
                                            Delaware)
                Harish Sethu (Drexel
                                     University)
                                                                                                   PREFACE   17




 K. Sam Shanmugan (University of Kansas)
 Prashant Shenoy (University of Massachusetts)
 Clay Shields (Georgetown University)
 SubinShrestra (University of Pennsylvania)
 Bojie Shu (former NYU-Poly student)
 Mihail L. Sichitiu (NC State University)
 Peter Steenkiste (Carnegie Mellon University)
 Tatsuya Suda (University of California at Irvine)
 Kin Sun Tam (State University of New York at Albany)
 Don Towsley (University of Massachusetts)
 David Turner (California State University, San Bernardino)
 Nitin Vaidya(Georgetown University)
 Michele Weigle (Clemson University)
 David Wetherall (Google)
 Ira   Winston (University of Pennsylvania)                      TRUYG TAM 1H3KG   TIN
                                                                                         THU HEN
 Di    Wu (Sun Yat-sen University)
 Shirley Wynn (former NYU-Poly student)
                                                                             02 07
Raj Yavatkar (Google)
Yechiam Yemini (Columbia University)
Dian Yu (former NYU-Shanghai student)
                                                                 02356
Ming Yu (State University of New York at Binghamton)
Ellen Zegura (Georgia     Institute of Technology)

Honggang Zhang (Suffolk University)
Hui Zhang (CarnegieMellon University)
Lixia Zhang (University of California at Los Angeles)

Meng Zhang (formerNYU-Poly student)
Shuchun Zhang (formerUniversity of Pennsylvania       student)

Xiaodong Zhang (Ohio State University)
ZhiLi Zhang (University of Minnesota)
Phil Zimmermann (independent consultant)

Mike Zink (University of Massachusetts)
Cliff C. Zou (University of Central Florida)


We also want to thank the entire Pearson team-in particular, Carole Snyder and
Tracy Johnson-who have done an absolutely outstanding job on this eighth edition
(and who have put up with two very finicky authors wh0 seem congenitally unable
to meet deadlines!). Thanks also to artists, Janet Theurer and Patrice Rossi Calkin,

for their work on the beautiful figures in earlier editions of our book, and to Manas

Roy and his team at SPi Global for their wonderful production work on this edition.
Finally, a most special thanks go to our previous editors at Addison-Wesley and
Pearson-Matt Goldstein, MichaelHirsch, and Susan Hartman.This book would no
be what it is (and may well not have been at all) without   their graceful   management,
constant   encouragement,nearly infinite patience. good humor, and perseverance.
                            Brief Contents

                                                   31
Chapter 1    Computer Networks and the Internet

                                                  111
Chapter 2 Application Layer


Chapter 3 Transport Layer                         211



Chapter 4 The Network Layer: Data Plane           333


Chapter 5 The Network Layer: Control Plane        407


Chapter 6 The Link Layer and LANs                 479


Chapter 7 Wireless and Mobile Networks            561



Chapter 8 Security in Computer Networks           637

            References                            121

            Index                                 761




                                                  19
