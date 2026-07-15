---
titre: Analyse-Conception-LLM-Charoy
categorie: architecture-logicielle
source: Analyse-Conception-LLM-Charoy.pdf
taille: 3101 Ko
Pages:           535
convertis_le: 2026-07-15 03:07:08
---

Analyse et Conception logicielle
L’apport des grands modèles de langage

             François Charoy

               24 mai 2025
ii
Préface

     Ce livre est né suite à la constatation de l’usage de plus en plus fréquent
par les étudiant.e.s des LLM pour toutes sortes de tâches dans les cours que
je donne à TELECOM Nancy. En particulier, j’assure depuis 20 ans un cours
d’analyse et conception ou je tente d’enseigner quelques principes de ces
phases importantes du processus de développement qui déterminent en
grande partie le succès d’un projet logiciel. Depuis deux ans, je constate qu’à
des degrés divers, les étudiant.e.s font appel aux LLM pour les aider de fa-
çon plus ou moins maîtrisée à réaliser les projets que nous leur demandons.
J’ai moi même commencé à expérimenter de différentes façons ces outils
pour explorer leurs capacités. Dans ce domaine de l’analyse, je dois avouer
que j’ai été souvent assez bluffé, en particulier lorsqu’il s’agit d’analyser des
problèmes simples ce qui correspond à ce qu’on peut demander à des étu-
diants. Il fait peu de doutes que ces systèmes font déjà et feront de plus en
plus partie de la boite à outils des ingénieur.e.s du logiciel, pas uniquement
pour produire du code.
     J’ai donc pris l’initiative dans une période de temps un peu plus libre de
reprendre mon cours pour y inclure l’usage des LLM comme outil d’assis-
tance. Pour ce faire, je me suis basé sur le cours existant et bien sur diffé-
rents LLM disponibles. De fil en aiguille, le projet à pris de l’ampleur et le
résultat est ce livre et le site compagnon que j’ai rédigé de façon conjointe
avec différents LLM, principalement ChatGPT 4o, Claude 2.7, Gemini 2.0 et
Mistral LeChat. Le livre fait également largement référence aux livres que
j’utilise depuis longtemps pour mes cours, le Larman [13], le GOF [9], le
Pressman[24]. Le but est de s’assurer que les futures étudiant.e.s maîtrise-
rons toujours les principes de base de l’analyse et de la conception qui per-


                                       iii
iv
mettent de garantir le développement de logiciels de qualité tout en étant
capable d’intégrer intelligemment l’usage des LLM dans leur pratique.
    La rapidité du développement des LLM et leur capacités toujours plus
importantes laissent penser que rapidement les résultats de plus en plus
sophistiqués pourront être produits sans effort. J’ai cependant noté en pro-
duisant ce livre que dès que les systèmes se complexifient, dès qu’on essaie
d’entrer dans les détails, les résultats perdent en précision et en cohérence.
Les LLM perdent le fil et on sent qu’ils ne sont pas adapté pour prendre en
compte des relations et de dépendances entre différents composants. Ils ne
sont pas toujours bien adapté pour comprendre les subtilités des besoins. Il
n’empêche qu’ils sont très efficace pour déblayer le terrain et qu’ils devront
encore pour quelques temps être accompagnés par des utilisateur.ice.s maî-
trisant les concepts du développement.
    Ce livre n’aurait pas vu le jour sans l’aide de mes collègues, Martine, Bri-
gitte et Gérald qui ont participé au cours d’analyse et conception depuis 20
ans à TELECOM Nancy et avec qui nous avons fait progresser notre connais-
sance du domaine et nos pratiques d’enseignement d’une matière qui n’est
pas si facile à faire appréhender aux étudiant.e.es. Je remercie également
toutes ces générations d’étudiant.e.s qui ont supporté nos errements et ont
participé avec plus ou moins de succès et d’enthousiasme à ces enseigne-
ments. J’espère qu’il en est resté quelque chose à certain.e.s.
    Un complément du cours est disponible à cette adresse :
    https://gibson-pages.telecomnancy.univ-lorraine.fr/francois.
charoy/complement/
Table des matières

1 Génie Logiciel et LLM                                                     1
  1.1 Définition et Importance du Génie Logiciel . . . . . . . . . .        2
  1.2 Historique et Évolution du Génie Logiciel . . . . . . . . . . .       3
      1.2.1 Introduction . . . . . . . . . . . . . . . . . . . . . . .      3
      1.2.2 Les Débuts de l’Informatique et les Premiers Logiciels
              (1950-1960) . . . . . . . . . . . . . . . . . . . . . . .      3
      1.2.3 La Crise du Logiciel et la Formalisation du Génie Lo-
              giciel (1960-1970) . . . . . . . . . . . . . . . . . . . .     4
      1.2.4 L’Ère des Méthodologies Structurées (1970-1990) . . .            5
      1.2.5 L’Avènement des Méthodes Agiles et DevOps (2000 -
              Aujourd’hui) . . . . . . . . . . . . . . . . . . . . . . .     5
      1.2.6 Frise Chronologique de l’Évolution du Génie Logiciel             6
  1.3 Les Processus de Développement Logiciel . . . . . . . . . . .          7
      1.3.1 Introduction . . . . . . . . . . . . . . . . . . . . . . .       7
      1.3.2 Le Modèle en Cascade . . . . . . . . . . . . . . . . . .         7
      1.3.3 Avantages et Inconvénients du Modèle en Cascade . .              8
      1.3.4 Les Modèles Itératifs . . . . . . . . . . . . . . . . . . .     10
  1.4 Les Méthodes Agiles . . . . . . . . . . . . . . . . . . . . . . .     15
      1.4.1 Introduction . . . . . . . . . . . . . . . . . . . . . . .      15
      1.4.2 Le Manifeste Agile et ses Principes Fondamentaux . .            16
      1.4.3 Les Principales Méthodes Agiles . . . . . . . . . . . .         17
      1.4.4 Avantages et inconvénients des Méthodes Agiles . . .            18
      1.4.5 Synthèse des Avantages et Inconvénients . . . . . . .           20
      1.4.6 Comparaison entre Approche Agile et Approche Tra-
              ditionnelle . . . . . . . . . . . . . . . . . . . . . . . .   20


                                      v
vi                                                        TABLE DES MATIÈRES
           1.4.7 Quand Adopter une Méthode Agile ? . . . . . . . . . .           20
           1.4.8 Conclusion . . . . . . . . . . . . . . . . . . . . . . . .      20
     1.5   L’Automatisation dans le Développement Logiciel . . . . . .           21
           1.5.1 Introduction . . . . . . . . . . . . . . . . . . . . . . .      21
           1.5.2 Les Principaux Domaines d’Automatisation . . . . . .            21
           1.5.3 Avantages et inconvénients de l’Automatisation . . .            22
           1.5.4 Comparaison entre Développement Manuel et Auto-
                  matisé . . . . . . . . . . . . . . . . . . . . . . . . . .     23
           1.5.5 Conclusion . . . . . . . . . . . . . . . . . . . . . . . .      24
     1.6   L’Impact de l’Intelligence Artificielle . . . . . . . . . . . . . .   24
           1.6.1 Introduction . . . . . . . . . . . . . . . . . . . . . . .      24
           1.6.2 L’IA et les LLM pour l’Ingénierie des Exigences . . . .         25
           1.6.3 L’IA et les LLM pour la Conception Logicielle . . . . .         25
           1.6.4 Défis et Limitations des LLM dans le Développement
                  Logiciel . . . . . . . . . . . . . . . . . . . . . . . . . .   26
           1.6.5 Conclusion . . . . . . . . . . . . . . . . . . . . . . . .      27
     1.7   Objectifs et Structure du Livre . . . . . . . . . . . . . . . . . .   27

2 Analyse des Besoins Assistées par IA                                   29
  2.1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
  2.2 Fondamentaux de l’Analyse des Besoins . . . . . . . . . . . . 32
       2.2.1 Définition de l’analyse des besoins . . . . . . . . . . . 32
       2.2.2 Les types d’exigences . . . . . . . . . . . . . . . . . . 33
  2.3 Processus Traditionnel de l’Analyse des Besoins . . . . . . . . 37
       2.3.1 Identification des parties prenantes . . . . . . . . . . 37
       2.3.2 Techniques de Collecte des Exigences . . . . . . . . . 38
       2.3.3 Analyse des Systèmes Existants . . . . . . . . . . . . . 51
       2.3.4 Exploitation de la Documentation Existante pour l’Ana-
              lyse des Exigences . . . . . . . . . . . . . . . . . . . . 54
       2.3.5 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 56
  2.4 La documentation des Exigences . . . . . . . . . . . . . . . . 57
       2.4.1 Production de la documentation des exigences . . . . 59
       2.4.2 La spécification fonctionnelle détaillée . . . . . . . . 60
       2.4.3 Validation Technique avec Feature Detection et Polyfills 68
       2.4.4 Vérification des Logs et Corrections . . . . . . . . . . 69
TABLE DES MATIÈRES                                                          vii
         2.4.5  Récapitulatif des besoins non fonctionnels . . . . . . 69
         2.4.6  Besoins liés au domaine . . . . . . . . . . . . . . . . . 71
         2.4.7  Construction de la Partie Interfaces et Ergonomie dans
                une Spécification Détaillée . . . . . . . . . . . . . . . 75
         2.4.8 Cas d’Utilisation . . . . . . . . . . . . . . . . . . . . . 79
         2.4.9 Critères d’Acceptation . . . . . . . . . . . . . . . . . . 82
         2.4.10 Critères Fonctionnels . . . . . . . . . . . . . . . . . . 83
         2.4.11 Critères Non Fonctionnels . . . . . . . . . . . . . . . 83
         2.4.12 Critères d’Expérience Utilisateur (UX) . . . . . . . . . 84
         2.4.13 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 84
   2.5   Les User Stories : Définition, Utilisation et Exemples . . . . . 85
         2.5.1 Transformation des User Stories en Tâches et Actions
                de Développement . . . . . . . . . . . . . . . . . . . 89
         2.5.2 User Story : Signalement d’une Absence par un Pompier 93
         2.5.3 Vérification et Validation des Exigences . . . . . . . . 96
         2.5.4 Méthodes et Techniques de Vérification et Validation 99
   2.6   Apport des LLM dans l’analyse des besoins . . . . . . . . . . 103
         2.6.1 Analyse des documents et extraction automatique des
                exigences . . . . . . . . . . . . . . . . . . . . . . . . . 103
         2.6.2 Génération automatique de user stories . . . . . . . . 103
         2.6.3 Reformulation et clarification des exigences . . . . . 105
         2.6.4 Génération de diagrammes UML à partir d’une des-
                cription textuelle . . . . . . . . . . . . . . . . . . . . 106
         2.6.5 Production d’un cahier des charges avec un LLM . . . 108
         2.6.6 Exemple de cahier des charges généré par un LLM . . 108
         2.6.7 Réécriture de besoins . . . . . . . . . . . . . . . . . . 108
   2.7   Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . 113

3 Conception logicielle avec des LLM                                     121
  3.1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . 121
  3.2 Les principes de la conception . . . . . . . . . . . . . . . . . 122
  3.3 Principes fondamentaux de la conception logicielle . . . . . 122
      3.3.1 Abstraction et décomposition . . . . . . . . . . . . . 122
      3.3.2 Modularité et encapsulation . . . . . . . . . . . . . . 124
      3.3.3 Cohésion et couplage . . . . . . . . . . . . . . . . . . 124
viii                                                       TABLE DES MATIÈRES
             3.3.4 Séparation des responsabilités . . . . . . . . . . . . . 126
       3.4   Les principes SOLID en programmation orientée objet . . . . 128
             3.4.1 Principe de Responsabilité Unique (Single Responsi-
                     bility Principle - SRP) . . . . . . . . . . . . . . . . . . 128
             3.4.2 Principe Ouvert/Fermé (Open/Closed Principle - OCP)129
             3.4.3 Principe de Substitution de Liskov (Liskov Substitu-
                     tion Principle - LSP) . . . . . . . . . . . . . . . . . . . 130
             3.4.4 Principe de Ségrégation des Interfaces (Interface Se-
                     gregation Principle - ISP) . . . . . . . . . . . . . . . . 133
             3.4.5 Principe d’inversion des dépendances (Dependency
                     Invertion Principle - DIP) . . . . . . . . . . . . . . . . 135
             3.4.6 Synthèse des principes SOLID et discussion sur l’ap-
                     port des LLM . . . . . . . . . . . . . . . . . . . . . . . 138
             3.4.7 Exemples d’utilisation de LLM . . . . . . . . . . . . . 141
       3.5   Les méthodes de conception . . . . . . . . . . . . . . . . . . 148
             3.5.1 Introduction à la conception logicielle . . . . . . . . . 148
             3.5.2 Du modèle d’analyse au modèle de conception . . . . 150

4 Les principes GRASP : Attribution des responsabilités aux classes163
  4.1 Le principe créateur . . . . . . . . . . . . . . . . . . . . . . . 164
  4.2 Le principe d’Expert en Information . . . . . . . . . . . . . . 169
  4.3 Le principe de Contrôleur . . . . . . . . . . . . . . . . . . . . 172
  4.4 Le principe de faible couplage . . . . . . . . . . . . . . . . . 177
  4.5 Le principe de haute cohésion . . . . . . . . . . . . . . . . . 181
  4.6 Le principe de polymorphisme . . . . . . . . . . . . . . . . . 186
  4.7 Le principe de Fabrication pure . . . . . . . . . . . . . . . . . 191
  4.8 Le principe d’Indirection . . . . . . . . . . . . . . . . . . . . 195
  4.9 Le principe de protection contre les variations . . . . . . . . 201
  4.10 Conclusion sur GRASP . . . . . . . . . . . . . . . . . . . . . . 205
  4.11 De GRASP à la conception . . . . . . . . . . . . . . . . . . . . 206
  4.12 Apports des LLM . . . . . . . . . . . . . . . . . . . . . . . . . 208
  4.13 Synthèse et discussion . . . . . . . . . . . . . . . . . . . . . . 210

5 Les patrons de conception                                              213
  5.1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . 213
       5.1.1 Les principaux patterns . . . . . . . . . . . . . . . . . 215
TABLE DES MATIÈRES                                                            ix
  5.2   Le pattern Factory Method . . . . . . . . . . . . . . . . . . . 218
        5.2.1 Problème posé et justification . . . . . . . . . . . . . 218
        5.2.2 Avantages du Factory Method . . . . . . . . . . . . . 221
        5.2.3 Factory Method et les principes GRASP . . . . . . . . 222
        5.2.4 Rôle des LLM dans l’identification et l’application du
                Factory Method . . . . . . . . . . . . . . . . . . . . . 222
        5.2.5 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 223
  5.3   Le pattern Abstract Factory . . . . . . . . . . . . . . . . . . . 223
        5.3.1 Problème posé et justification du Abstract Factory . . 223
        5.3.2 Avantages du Abstract Factory . . . . . . . . . . . . . 225
        5.3.3 Abstract Factory et les principes GRASP . . . . . . . . 226
        5.3.4 Comment les LLM peuvent aider à appliquer l’Abs-
                tract Factory ? . . . . . . . . . . . . . . . . . . . . . . 226
        5.3.5 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 226
  5.4   Le pattern Builder . . . . . . . . . . . . . . . . . . . . . . . . 227
        5.4.1 Problème posé et justification du Builder . . . . . . . 227
        5.4.2 Implémentation du Builder . . . . . . . . . . . . . . . 229
        5.4.3 Avantages du Builder . . . . . . . . . . . . . . . . . . 230
        5.4.4 Le pattern Builder et les principes GRASP . . . . . . . 231
        5.4.5 Comment l’IA et les LLM peuvent aider à appliquer
                le Builder ? . . . . . . . . . . . . . . . . . . . . . . . . 231
        5.4.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 236
  5.5   Le pattern Prototype . . . . . . . . . . . . . . . . . . . . . . . 236
        5.5.1 Problème posé et justification du Prototype . . . . . . 237
        5.5.2 Implémentation du Prototype . . . . . . . . . . . . . 238
        5.5.3 Prototype et clonage profond vs clonage superficiel . 240
        5.5.4 Avantages du Prototype . . . . . . . . . . . . . . . . . 241
        5.5.5 Problèmes et controverses du Prototype . . . . . . . . 241
        5.5.6 Prototype et principes GRASP . . . . . . . . . . . . . 242
        5.5.7 Comment les LLM peuvent aider à appliquer le pat-
                tern Prototype ? . . . . . . . . . . . . . . . . . . . . . 242
        5.5.8 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 246
  5.6   Le pattern Singleton . . . . . . . . . . . . . . . . . . . . . . . 247
        5.6.1 Problème posé et justification du Singleton . . . . . . 247
        5.6.2 Implémentation du Singleton . . . . . . . . . . . . . 247
x                                                       TABLE DES MATIÈRES
         5.6.3   Problèmes du Singleton et pourquoi il est controversé 248
         5.6.4   Singleton et principes GRASP . . . . . . . . . . . . . . 249
         5.6.5   Rôle des LLM pour identifier et éviter les abus du Sin-
                 gleton . . . . . . . . . . . . . . . . . . . . . . . . . . . 249
         5.6.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . 251
    5.7 Le pattern Adapter . . . . . . . . . . . . . . . . . . . . . . . . 251
         5.7.1 Problème posé et justification du Adapter . . . . . . . 252
         5.7.2 Implémentation du Adapter . . . . . . . . . . . . . . 253
         5.7.3 Avantages du patron Adapter . . . . . . . . . . . . . . 255
         5.7.4 Problèmes et controverses du patron Adapter . . . . . 256
         5.7.5 Adapter et principes GRASP . . . . . . . . . . . . . . 257
         5.7.6 Comment les LLM peuvent aider à appliquer l’Adapter ?257
         5.7.7 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 261
    5.8 Le pattern Facade . . . . . . . . . . . . . . . . . . . . . . . . 261
         5.8.1 Problème posé et justification du Facade . . . . . . . 261
         5.8.2 Implémentation du pattern Facade . . . . . . . . . . 262
         5.8.3 Avantages du pattern Facade . . . . . . . . . . . . . . 264
         5.8.4 Problèmes et controverses du Facade . . . . . . . . . 264
         5.8.5 Facade et principes GRASP . . . . . . . . . . . . . . . 265
         5.8.6 Comment les LLM peuvent aider à appliquer le Facade ?265
         5.8.7 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 271
    5.9 Le Pattern Decorator . . . . . . . . . . . . . . . . . . . . . . . 271
         5.9.1 Problème posé et justification du Decorator . . . . . 271
         5.9.2 Implémentation du Decorator . . . . . . . . . . . . . 272
         5.9.3 Avantages du Decorator . . . . . . . . . . . . . . . . . 276
         5.9.4 Problèmes et controverses du Decorator . . . . . . . 276
         5.9.5 Decorator et principes GRASP . . . . . . . . . . . . . 277
         5.9.6 Comment les LLM peuvent aider à appliquer le De-
                 corator ? . . . . . . . . . . . . . . . . . . . . . . . . . 278
         5.9.7 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 281
    5.10 Le pattern Observer . . . . . . . . . . . . . . . . . . . . . . . 281
         5.10.1 Problème posé et justification du Observer . . . . . . 282
         5.10.2 Implémentation du pattern Observer . . . . . . . . . 283
         5.10.3 Avantages du pattern Observer . . . . . . . . . . . . . 286
         5.10.4 Problèmes et controverses du Observer . . . . . . . . 286
TABLE DES MATIÈRES                                                           xi
       5.10.5 Observer et principes GRASP . . . . . . . . . . . . . . 287
       5.10.6 Comment les LLM peuvent aider à appliquer l’Obser-
               ver ? . . . . . . . . . . . . . . . . . . . . . . . . . . . . 288
       5.10.7 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 288
  5.11 Une variation du pattern Observer asynchrone . . . . . . . . 288
       5.11.1 Problème posé et justification de l’Observer asynchrone289
       5.11.2 Implémentation de l’Observer asynchrone . . . . . . 289
       5.11.3 Avantages du Observer asynchrone . . . . . . . . . . 293
       5.11.4 Problèmes et controverses du Observer asynchrone . 293
       5.11.5 Comment les LLM peuvent aider avec l’Observer asyn-
               chrone ? . . . . . . . . . . . . . . . . . . . . . . . . . . 294
       5.11.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 294
  5.12 Le pattern Strategy . . . . . . . . . . . . . . . . . . . . . . . . 295
       5.12.1 Problème posé et justification du Strategy . . . . . . . 295
       5.12.2 Implémentation du Strategy . . . . . . . . . . . . . . 296
       5.12.3 Avantages du pattern Strategy . . . . . . . . . . . . . 298
       5.12.4 Problèmes et controverses du Strategy . . . . . . . . . 299
       5.12.5 Strategy et les principes GRASP . . . . . . . . . . . . . 299
       5.12.6 Comment les LLM peuvent aider à appliquer le pat-
               tern Strategy ? . . . . . . . . . . . . . . . . . . . . . . 300
       5.12.7 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 304
  5.13 Le pattern State . . . . . . . . . . . . . . . . . . . . . . . . . 304
       5.13.1 Problème posé et justification du State . . . . . . . . 305
       5.13.2 Implémentation du pattern State . . . . . . . . . . . 306
       5.13.3 Avantages du pattern State . . . . . . . . . . . . . . . 309
       5.13.4 Problèmes et controverses du State . . . . . . . . . . 309
       5.13.5 State et principes GRASP . . . . . . . . . . . . . . . . 310
       5.13.6 Comment les LLM peuvent aider à appliquer le pat-
               tern State ? . . . . . . . . . . . . . . . . . . . . . . . . 310
       5.13.7 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 315
  5.14 Le pattern Command . . . . . . . . . . . . . . . . . . . . . . 315
       5.14.1 Problème posé et justification du Command . . . . . 316
       5.14.2 Implémentation du pattern Command . . . . . . . . 317
       5.14.3 Avantages du pattern Command . . . . . . . . . . . . 322
       5.14.4 Problèmes et controverses du pattern Command . . . 322
xii                                                       TABLE DES MATIÈRES
           5.14.5 Pattern Command et principes GRASP . . . . . . . . 322
           5.14.6 Variante du pattern Command . . . . . . . . . . . . . 322
           5.14.7 Comment les LLM peuvent aider avec le pattern Com-
                   mand ? . . . . . . . . . . . . . . . . . . . . . . . . . . 325
           5.14.8 Génération automatique de commandes et d’un In-
                   voker . . . . . . . . . . . . . . . . . . . . . . . . . . . 325
           5.14.9 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 331
      5.15 Le pattern Chain of Responsibility . . . . . . . . . . . . . . . 332
           5.15.1 Problème posé et justification du Chain of Responsi-
                   bility . . . . . . . . . . . . . . . . . . . . . . . . . . . 332
           5.15.2 Implémentation du Chain of Responsibility . . . . . . 333
           5.15.3 Avantages du Chain of Responsibility . . . . . . . . . 336
           5.15.4 Problèmes et controverses du Chain of Responsibility 336
           5.15.5 Comment les LLM peuvent aider avec Chain of Res-
                   ponsibility ? . . . . . . . . . . . . . . . . . . . . . . . 337
           5.15.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 337
      5.16 Le pattern Mediator . . . . . . . . . . . . . . . . . . . . . . . 338
           5.16.1 Problème posé et justification du Mediator . . . . . . 338
           5.16.2 Implémentation du pattern Mediator . . . . . . . . . 339
           5.16.3 Avantages du pattern Mediator . . . . . . . . . . . . . 342
           5.16.4 Problèmes et controverses du pattern Mediator . . . . 342
           5.16.5 Comment les LLM peuvent aider avec le pattern Me-
                   diator ? . . . . . . . . . . . . . . . . . . . . . . . . . . 342
           5.16.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 353
      5.17 Le pattern Memento . . . . . . . . . . . . . . . . . . . . . . . 354
           5.17.1 Problème posé et justification du Memento . . . . . . 354
           5.17.2 Implémentation du Memento . . . . . . . . . . . . . 354
           5.17.3 Avantages du Memento . . . . . . . . . . . . . . . . . 357
           5.17.4 Problèmes et controverses du Memento . . . . . . . . 358
           5.17.5 Comment les LLM peuvent aider avec Memento ? . . 358
           5.17.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 362
      5.18 Le pattern Visitor . . . . . . . . . . . . . . . . . . . . . . . . . 362
           5.18.1 Problème posé et justification du Visitor . . . . . . . 363
           5.18.2 Implémentation du pattern Visitor . . . . . . . . . . . 363
           5.18.3 Avantages du pattern Visitor . . . . . . . . . . . . . . 367
TABLE DES MATIÈRES                                                          xiii
       5.18.4 Problèmes et controverses du Visitor . . . . . . . . . 368
       5.18.5 Comment les LLM peuvent aider avec Visitor ? . . . . 368
       5.18.6 Génération automatique d’un système basé sur Visitor 368
       5.18.7 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 368
  5.19 Le pattern Interpreter . . . . . . . . . . . . . . . . . . . . . . 369
       5.19.1 Problème posé et justification du Interpreter . . . . . 369
       5.19.2 Implémentation du pattern Interpreter . . . . . . . . 370
       5.19.3 Avantages du pattern Interpreter . . . . . . . . . . . . 372
       5.19.4 Problèmes et controverses du pattern Interpreter . . . 372
       5.19.5 Comment les LLM peuvent aider avec le pattern In-
               terpreter ? . . . . . . . . . . . . . . . . . . . . . . . . . 373
       5.19.6 Variantes du pattern Interpreter . . . . . . . . . . . . 373
       5.19.7 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 374
  5.20 Le pattern Flyweight . . . . . . . . . . . . . . . . . . . . . . . 374
       5.20.1 Problème posé et justification du Flyweight . . . . . . 374
       5.20.2 Implémentation du pattern Flyweight . . . . . . . . . 375
       5.20.3 Avantages du pattern Flyweight . . . . . . . . . . . . 378
       5.20.4 Problèmes et controverses du Flyweight . . . . . . . . 378
       5.20.5 Comment les LLM peuvent aider avec Flyweight ? . . 378
       5.20.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 382
  5.21 Le pattern Proxy . . . . . . . . . . . . . . . . . . . . . . . . . 382
       5.21.1 Problème posé et justification du Proxy . . . . . . . . 383
       5.21.2 Implémentation du pattern Proxy . . . . . . . . . . . 384
       5.21.3 Avantages du pattern Proxy . . . . . . . . . . . . . . . 386
       5.21.4 Problèmes et controverses du pattern Proxy . . . . . . 387
       5.21.5 Comment les LLM peuvent aider avec Proxy ? . . . . . 387
       5.21.6 Variantes du pattern Proxy . . . . . . . . . . . . . . . 387
       5.21.7 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 388
  5.22 Le pattern Bridge . . . . . . . . . . . . . . . . . . . . . . . . . 388
       5.22.1 Problème posé et justification du Bridge . . . . . . . 388
       5.22.2 Implémentation du pattern Bridge . . . . . . . . . . . 389
       5.22.3 Problèmes et controverses du pattern Bridge . . . . . 393
       5.22.4 Comment les LLM peuvent aider avec le pattern Bridge ?393
       5.22.5 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 397
  5.23 Le pattern Composite . . . . . . . . . . . . . . . . . . . . . . 397
xiv                                                       TABLE DES MATIÈRES
           5.23.1 Problème posé et justification du Composite . . . . . 398
           5.23.2 Implémentation du Composite . . . . . . . . . . . . . 398
           5.23.3 Avantages du pattern Composite . . . . . . . . . . . . 401
           5.23.4 Problèmes et controverses du pattern Composite . . . 402
           5.23.5 Comment les LLM peuvent aider avec Composite ? . . 402
           5.23.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 405
      5.24 Le pattern Template Method . . . . . . . . . . . . . . . . . . 405
           5.24.1 Problème posé et justification du Template Method . 406
           5.24.2 Implémentation du Template Method . . . . . . . . . 407
           5.24.3 Avantages du pattern Template Method . . . . . . . . 410
           5.24.4 Problèmes et controverses du pattern Template Me-
                   thod . . . . . . . . . . . . . . . . . . . . . . . . . . . 410
           5.24.5 Comment les LLM peuvent aider avec pattern Tem-
                   plate Method ? . . . . . . . . . . . . . . . . . . . . . . 410
           5.24.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 415
      5.25 Conclusion Générale sur les Design Patterns . . . . . . . . . 415
           5.25.1 L’importance des Design Patterns dans la conception
                   logicielle . . . . . . . . . . . . . . . . . . . . . . . . . 416
           5.25.2 Les limites et pièges des Design Patterns . . . . . . . 416
           5.25.3 L’apport des LLM dans l’usage des Design Patterns . . 417

6 Conclusion Générale : L’Analyse et la Conception Logicielle à l’Ère
  des LLM                                                              421
  6.1 L’Essence de l’Analyse et de la Conception Logicielle . . . . . 422
       6.1.1 L’Analyse comme Pilier Fondamental . . . . . . . . . 422
       6.1.2 La Conception comme Garantie d’Évolutivité . . . . . 422
  6.2 L’Impact des LLM sur l’Analyse et la Conception . . . . . . . 423
       6.2.1 Une Assistance Précieuse dans la Modélisation et la
             Documentation . . . . . . . . . . . . . . . . . . . . . 423
       6.2.2 L’Optimisation de la Conception et la Détection des
             Anomalies . . . . . . . . . . . . . . . . . . . . . . . . 423
       6.2.3 Les Limites des LLM dans la Conception . . . . . . . 424
  6.3 Vers une Approche Hybride : L’Ingénieur Augmenté . . . . . 424
       6.3.1 L’Humain au Coeur de la Conception . . . . . . . . . 424
TABLE DES MATIÈRES                                                         xv
         6.3.2 Une Synergie entre Intelligence Artificielle et Concep-
               tion Logicielle . . . . . . . . . . . . . . . . . . . . . . 425
   6.4   Une Nouvelle Ère pour l’Ingénierie Logicielle . . . . . . . . . 425

A Exemple d’analyse                                                      427
  A.1 Exemple d’une séquence d’interview complète . . . . . . . . 427
      A.1.1 Contexte du projet . . . . . . . . . . . . . . . . . . . . 427
      A.1.2 Préparation de l’interview . . . . . . . . . . . . . . . 427
      A.1.3 Guide d’entretien . . . . . . . . . . . . . . . . . . . . 428
      A.1.4 Déroulement de l’entretien (transcription fictive) . . 429
      A.1.5 Exploitation des résultats . . . . . . . . . . . . . . . . 430
      A.1.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 430
  A.2 Exemple d’interview complète . . . . . . . . . . . . . . . . . 431
      A.2.1 Contexte du projet . . . . . . . . . . . . . . . . . . . . 431
      A.2.2 Préparation de l’interview . . . . . . . . . . . . . . . 431
      A.2.3 Guide d’entretien . . . . . . . . . . . . . . . . . . . . 431
      A.2.4 Déroulement de l’entretien (transcription fictive) . . 432
      A.2.5 Synthèse des exigences recueillies . . . . . . . . . . . 434
      A.2.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 434
      A.2.7 Interview avec un pompier Gestion des plannings en
             caserne . . . . . . . . . . . . . . . . . . . . . . . . . . 434
      A.2.8 Synthèse des résultats de l’interview . . . . . . . . . . 437
      A.2.9 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 438
  A.3 Exemple de Questionnaire . . . . . . . . . . . . . . . . . . . 438
      A.3.1 Informations générales . . . . . . . . . . . . . . . . . 439
      A.3.2 Expérience avec les outils actuels . . . . . . . . . . . 439
      A.3.3 Besoins et attentes pour un nouvel outil . . . . . . . . 440
      A.3.4 Contraintes et validation . . . . . . . . . . . . . . . . 441
      A.3.5 Analyse des réponses . . . . . . . . . . . . . . . . . . 442
      A.3.6 Résumé des tendances observées . . . . . . . . . . . 444
      A.3.7 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . 444

B Exemples de cahier des charges générés                                 445
  B.1 Claude Sonnet 2.7 . . . . . . . . . . . . . . . . . . . . . . . . 445
  B.2 Gemini 2.0 Flash . . . . . . . . . . . . . . . . . . . . . . . . . 452
  B.3 ChatGPT 4o . . . . . . . . . . . . . . . . . . . . . . . . . . . . 455
xvi                                                TABLE DES MATIÈRES
C Rappels sur UML                                                      461
  C.1 Origine et importance d’UML . . . . . . . . . . . . . . . . . . 461
  C.2 Présentation des diagrammes UML . . . . . . . . . . . . . . 461
      C.2.1 Diagrammes structurels . . . . . . . . . . . . . . . . . 461
      C.2.2 Diagrammes comportementaux . . . . . . . . . . . . 462
  C.3 Les diagrammes de classes . . . . . . . . . . . . . . . . . . . 462
      C.3.1 Notations des classes . . . . . . . . . . . . . . . . . . 463
      C.3.2 Types de relations . . . . . . . . . . . . . . . . . . . . 463
      C.3.3 Exemples avec PlantUML . . . . . . . . . . . . . . . . 463
      C.3.4 Exemple : Diagramme de cas d’utilisation . . . . . . . 466

D Exemple GRASP                                                       467

E Le pattern Interpreter généré                                       475

F Reponse au prompt sur le Visitor                                    483

G Le pattern proxy généré                                             493

H Template Method                                                     505
Chapitre 1

Génie Logiciel et LLM

Introduction
    Le développement logiciel est aujourd’hui au coeur de toutes les indus-
tries. Des systèmes embarqués aux applications mobiles, en passant par le
cloud computing et l’intelligence artificielle, les logiciels jouent un rôle es-
sentiel dans notre quotidien. Derrière chaque programme robuste et effi-
cace se cache une discipline fondamentale : le génie logiciel.
    Le génie logiciel est bien plus que de la simple programmation. Il s’agit
d’une approche systématique et rigoureuse visant à concevoir, développer,
tester et maintenir des systèmes logiciels complexes. Face à l’augmentation
de la taille et de la complexité des logiciels modernes, des méthodologies et
des outils ont été développés pour garantir la qualité, la fiabilité et la main-
tenabilité des logiciels. Ces principes sont aujourd’hui appliqués à des do-
maines aussi variés que la finance, la santé, l’aérospatiale et les réseaux so-
ciaux.
    Cependant, malgré les progrès réalisés en ingénierie logicielle, plusieurs
défis persistent :
  — une complexité croissante des logiciels, rendant leur conception et
    maintenance difficiles,
  — un coût élevé du développement, notamment en raison du temps consa-
    cré à la correction des erreurs et à l’amélioration de la qualité.


                                       1
2                                      CHAPITRE 1. GÉNIE LOGICIEL ET LLM
    — un pénurie de développeurs expérimentés, accentuée par la demande
      croissante de solutions logicielles,
    — la nécessité d’une documentation et d’une communication efficaces
      entre les parties prenantes d’un projet.
     C’est dans ce contexte que l’intelligence artificielle, et plus particuliè-
rement les modèles de langage de grande taille (Large Language Models,
LLM), commencent à transformer la manière dont les logiciels sont conçus
et développés. Des outils comme GitHub Copilot 1 , ChatGPT 2 , Claude 3 ou
Mistral 4 permettent aux développeurs de générer du code, d’expliquer des
algorithmes, d’écrire des tests et même de proposer des architectures logi-
cielles.
     Cette évolution soulève une question fondamentale : Les LLM peuvent-
ils réellement révolutionner l’ingénierie logicielle, ou ne sont-ils qu’un simple
assistant aux capacités limitées ?
     À travers ce livre, nous analyserons comment ces modèles d’IA peuvent
être intégrés à différentes phases du développement logiciel, tout en explo-
rant leurs avantages et leurs limites. La capacité des LLM à générer du code
étant largement étudiée par ailleurs, nous nous concentrerons sur les phases
initiales du processus de développement, l’analyse et la conception.
     Ce premier chapitre rappelle lui les bases du génie logiciel en explorant :
    1. Sa définition et son importance dans l’industrie.
    2. Son évolution historique et les grandes méthodologies utilisées.
    3. Les principes fondamentaux qui guident la conception et le dévelop-
       pement logiciel.
    4. L’impact des LLM sur ces pratiques traditionnelles.


1.1      Définition et Importance du Génie Logiciel
   Le génie logiciel (software engineering) est une discipline qui applique
des principes d’ingénierie au développement et à la maintenance des logi-
    1. https://github.com/features/copilot
    2. https://openai.com/chatgpt/overview/
    3. https://claude.ai/new
    4. https://mistral.ai/fr
1.2. HISTORIQUE ET ÉVOLUTION DU GÉNIE LOGICIEL                                   3
ciels. Selon la définition de l’IEEE :
        ń Le génie logiciel est l’application d’une approche systématique,
        disciplinée et quantifiable au développement, à l’exploitation et
        à la maintenance des logiciels. ż [11].
     Contrairement à la simple programmation, le génie logiciel vise à garan-
tir la fiabilité, la maintenabilité et l’évolutivité des systèmes logiciels. Le gé-
nie logiciel a pour objectif de faire passer le développement logiciel d’un
artisanat à une industrie. C’est ce qui est reflété par son histoire de plus de
60 ans.


1.2      Historique et Évolution du Génie Logiciel
1.2.1     Introduction
    Le génie logiciel est une discipline qui vise à appliquer des principes
scientifiques, techniques et organisationnels au développement de logiciels.
Son objectif est de garantir la création de logiciels de haute qualité, fiables,
maintenables et évolutifs, tout en maîtrisant les coûts et les délais. L’histoire
du génie logiciel est marquée par plusieurs évolutions majeures, des débuts
informatiques des années 1950 jusqu’à l’ère actuelle de l’intelligence arti-
ficielle et de l’automatisation. Cette évolution a été motivée par des défis
croissants en termes de gestion de la complexité logicielle et de respect des
contraintes industrielles.

1.2.2     Les Débuts de l’Informatique et les Premiers Logiciels (1950-
          1960)
    Dans les années 1950 et 1960, les logiciels étaient principalement déve-
loppés par des ingénieurs et des scientifiques pour répondre à des besoins
spécifiques, souvent liés au calcul scientifique et militaire. Il n’existait pas
encore de méthodologie formelle pour structurer le développement logiciel.
    Chaque programme était conçu de manière artisanale et directement
adapté au matériel sur lequel il devait être exécuté. Les langages de pro-
grammation de l’époque, tels que Fortran et COBOL, étaient rudimentaires
et nécessitaient une programmation en assembleur dans de nombreux cas.
4                                     CHAPITRE 1. GÉNIE LOGICIEL ET LLM
     Cependant, cette approche présentait des limites évidentes :
    — le manque de réutilisabilité : chaque programme était conçu indépen-
      damment, sans possibilité de mutualisation du code.
    — l’absence de gestion de projet : aucun cadre méthodologique ne per-
      mettait de structurer les grandes équipes de développement.
    — des difficultés de maintenance : les modifications du code étaient com-
      plexes et sources d’erreurs importantes.
   Ces problèmes ont progressivement conduit à la nécessité de définir une
approche plus rigoureuse pour la gestion des projets logiciels.


1.2.3    La Crise du Logiciel et la Formalisation du Génie Logiciel
         (1960-1970)
   Dans les années 1960, avec l’augmentation de la puissance des ordina-
teurs et la multiplication des projets logiciels, l’industrie a commencé à être
confrontée à une véritable crise du logiciel. Cette crise s’est manifestée par :
    — Des projets largement en retard et hors budget.
    — Une qualité insuffisante des logiciels, entraînant des bugs critiques en
      production.
    — Une absence de méthodologies adaptées aux grands projets.
    Un exemple emblématique de cette crise est le projet IBM OS/360 5 , qui
a mobilisé plusieurs centaines de développeurs et accumulé d’importants
retards, entraînant des coûts exorbitants.
    Face à cette situation, la communauté scientifique et industrielle a pris
conscience de la nécessité d’une approche plus méthodique pour le déve-
loppement logiciel. En 1968, la conférence de l’OTAN[19] sur l’ingénierie du
logiciel a marqué un tournant : le terme Software Engineering (Génie Logi-
ciel) y a été officiellement introduit, soulignant la nécessité d’une discipline
structurée pour encadrer le développement des logiciels.

    5. https://www.ibm.com/history/system-360
1.2. HISTORIQUE ET ÉVOLUTION DU GÉNIE LOGICIEL                              5
1.2.4   L’Ère des Méthodologies Structurées (1970-1990)
   Pour répondre aux défis posés par la crise du logiciel, plusieurs métho-
dologies ont vu le jour afin d’organiser et de structurer le développement.

Le Modèle en Cascade (années 1970) L’une des premières méthodolo-
gies formelles fut le modèle en cascade (Waterfall), introduit par Winston
Royce[25] en 1970. Ce modèle linéaire suit une séquence rigide de phases :
   1. Analyse des besoins
   2. Conception
   3. Implémentation
   4. Tests
   5. Déploiement
   6. Maintenance
   Cette approche a apporté une certaine rigueur et une structuration du
développement, mais elle a également montré ses limites, notamment son
manque de flexibilité face aux changements de besoins.

Les Modèles Itératifs et le Modèle en Spirale (années 1980) Dans les an-
nées 1980, le modèle en spirale, proposé par Barry Boehm en 1986, a intro-
duit une approche plus souple, combinant des cycles itératifs et une gestion
des risques progressive. Il s’agissait d’un compromis entre la rigidité du mo-
dèle en cascade et la nécessité d’une adaptation progressive du logiciel aux
attentes des utilisateurs.

1.2.5   L’Avènement des Méthodes Agiles et DevOps (2000 - Aujour-
        d’hui)
    Dans les années 2000, face à l’évolution rapide des technologies et à l’exi-
gence de réactivité accrue des entreprises, les méthodes Agiles ont émergé
comme une alternative aux approches traditionnelles. La méthodologie Scrum 6
a ainsi vu le jour, favorisant des cycles de développement courts et itératifs,
avec une implication continue des utilisateurs.
  6. https://www.scrum.org/
6                                    CHAPITRE 1. GÉNIE LOGICIEL ET LLM
L’Ère de DevOps et de l’Automatisation Depuis les années 2010, les pra-
tiques DevOps ont révolutionné le cycle de vie du développement logiciel
en intégrant :

    — L’automatisation des tests et des déploiements (CI/CD).

    — Une collaboration renforcée entre développeurs et équipes opération-
      nelles.

    — Une amélioration continue et une surveillance proactive des applica-
      tions.



L’Intelligence Artificielle et l’Avenir du Génie Logiciel Avec l’essor de l’in-
telligence artificielle et des modèles de langage de grande taille (Large Lan-
guage Models, LLM ), de nouveaux outils comme GitHub Copilot assistent
désormais les développeurs en générant automatiquement du code, opti-
misant ainsi la productivité. Ces outils peuvent également être utilisés dans
toutes les phases du développement de logiciel.



1.2.6       Frise Chronologique de l’Évolution du Génie Logiciel


                                                   Méthodes DevOps
                                                     Agiles     et IA
                                                 (Scrum, 2001) (2020s)
    1950s        1960s       1970s       1990s        2000s        2020s



Premiers        Crise du    Modèle Modèle en
langages        logiciel   en cascade spirale
(Fortran,        (1968)      (1970)   (1986)
COBOL)
1.3. LES PROCESSUS DE DÉVELOPPEMENT LOGICIEL                                 7
1.3     Les Processus de Développement Logiciel
1.3.1   Introduction
    Le développement logiciel est un processus complexe qui nécessite une
approche structurée afin de garantir la qualité, la maintenabilité et l’effica-
cité du produit final. Un processus de développement logiciel définit l’en-
semble des étapes à suivre, les rôles des différents acteurs et les artefacts
produits tout au long du cycle de vie du logiciel.
    Plusieurs modèles de processus ont été proposés au fil du temps, chacun
ayant ses avantages et ses limites en fonction du contexte du projet. Nous
allons explorer les principaux modèles utilisés dans l’industrie, en mettant
en avant leurs caractéristiques et leurs domaines d’application.

1.3.2   Le Modèle en Cascade
   Le modèle en cascade (Waterfall) est l’un des premiers modèles formels
de développement logiciel, proposé par Winston Royce[25] en 1970. Il est
basé sur une approche séquentielle, où chaque phase doit être complétée
avant de passer à la suivante.

Phases du modèle en cascade
   La figure 1.1 montre l’enchaînement de ces différentes phases
   1. Analyse des besoins : recueil et formalisation des exigences du client.
   2. Conception : élaboration de l’architecture et des spécifications tech-
      niques.
   3. Implémentation : développement du code source selon les spécifica-
      tions.
   4. Tests : vérification et validation du logiciel avant sa mise en produc-
      tion.
   5. Déploiement : installation et livraison du produit fini aux utilisateurs.
   6. Maintenance : corrections de bugs et évolutions du logiciel après son
      déploiement.
8                                   CHAPITRE 1. GÉNIE LOGICIEL ET LLM




              FIGURE 1.1 – Diagramme du modèle en cascade


1.3.3   Avantages et Inconvénients du Modèle en Cascade

     Le modèle en cascade repose sur une approche séquentielle où chaque
phase doit être terminée avant de passer à la suivante. Cette structuration
rigide présente plusieurs avantages et inconvénients en fonction du type
de projet et des contraintes associées.
     Le modèle en cascade se distingue par sa simplicité de compréhension
et d’application, chaque phase étant clairement définie pour offrir une vi-
sion claire du projet et une gestion rigoureuse des étapes, ce qui le rend
particulièrement adapté aux équipes débutantes ou aux projets exigeant un
cadre strict. L’une des caractéristiques essentielles de ce modèle est l’im-
position d’une documentation détaillée à chaque phase, couvrant les exi-
gences, la conception et les tests, une approche cruciale pour les projets
où la traçabilité et la conformité aux normes sont primordiales, notamment
dans des secteurs tels que le médical et l’aéronautique. La nature séquen-
tielle du modèle en cascade facilite une gestion précise des ressources, des
coûts et des délais, le rendant idéal pour les projets dont les exigences sont
bien établies dès le départ et où les risques de changement sont minimes.
1.3. LES PROCESSUS DE DÉVELOPPEMENT LOGICIEL                                    9
Enfin, pour les projets de taille modeste avec des exigences stables, le mo-
dèle en cascade assure une exécution linéaire et efficace, évitant ainsi les
complications associées aux méthodologies plus flexibles et dynamiques.
     Le modèle en cascade souffre d’un manque de flexibilité notable, ren-
dant difficile la modification des exigences ou des conceptions une fois une
phase achevée, ce qui peut poser des problèmes lorsque les besoins du client
évoluent au cours du projet. De plus, les erreurs sont souvent détectées tar-
divement, lors des tests en fin de cycle, entraînant des révisions coûteuses
et des retards importants, surtout si les défauts concernent la conception ou
les spécifications. Ce modèle présente également un risque d’inadéquation
avec les besoins réels des utilisateurs, car l’absence de validation progressive
peut conduire à un produit final qui ne répond pas aux attentes initiales, sur-
tout si les besoins n’étaient pas clairement définis dès le début. Enfin, les dé-
lais de livraison sont généralement plus longs qu’avec les approches agiles,
car il faut attendre la fin du processus pour obtenir un logiciel opérationnel,
ce qui peut être un désavantage dans des environnements compétitifs où la
rapidité de mise sur le marché est cruciale.

Synthèse des Avantages et Inconvénients

  Avantages                           Inconvénients
  Modèle structuré et facile à        Manque de flexibilité : difficile de
  comprendre.                         modifier les exigences après coup.
  Documentation détaillée assu-       Les erreurs sont détectées tardive-
  rant une bonne traçabilité.         ment, ce qui augmente les coûts de
                                      correction.
  Planification claire des délais     Risque élevé que le produit final ne
  et des ressources.                  réponde pas aux besoins réels des
                                      utilisateurs.
  Convient aux projets bien défi-     Longs délais de livraison : un logiciel
  nis avec peu de changements.        fonctionnel n’est disponible qu’à la
                                      fin du cycle.

       TABLE 1.1 – Avantages et inconvénients du modèle en cascade
10                                  CHAPITRE 1. GÉNIE LOGICIEL ET LLM
Quand Utiliser le Modèle en Cascade ?

    Le modèle en cascade est particulièrement adapté aux projets qui ré-
pondent aux critères suivants :
    Le modèle en cascade se révèle particulièrement pertinent pour les pro-
jets où les exigences sont définies avec précision dès le début et demeurent
stables tout au long du processus, minimisant ainsi les risques de change-
ments en cours de route. Il convient aux projets de taille réduite à moyenne,
où la structure est clairement établie, facilitant une gestion linéaire et sé-
quentielle. De plus, ce modèle est idéal lorsque le développement exige une
documentation rigoureuse et une traçabilité sans faille, assurant ainsi une
conformité aux normes établies. Enfin, il s’adapte parfaitement aux projets
dont les délais et les budgets sont strictement définis et nécessitent un res-
pect rigoureux, sans possibilité d’ajustements majeurs.


Conclusion

     Le modèle en cascade reste une approche robuste pour les projets pré-
cis, bien définis et nécessitant une documentation complète. Cependant,
son manque de flexibilité et la détection tardive des erreurs le rendent moins
adapté aux projets dynamiques et évolutifs. Pour ces derniers, des approches
agiles et itératives sont souvent privilégiées.


1.3.4   Les Modèles Itératifs

    Contrairement au modèle en cascade, qui impose une progression li-
néaire et séquentielle des phases du développement logiciel, les modèles
itératifs permettent une approche progressive et cyclique. Ces modèles sont
conçus pour offrir une plus grande flexibilité en autorisant des améliora-
tions et des ajustements successifs au fur et à mesure du développement.
    L’idée principale des modèles itératifs est de diviser le développement en
plusieurs cycles (itérations), où chaque itération produit une version fonc-
tionnelle et améliorée du logiciel. Cela permet d’intégrer des retours des par-
ties prenantes et d’adapter le produit en fonction de l’évolution des besoins.
1.3. LES PROCESSUS DE DÉVELOPPEMENT LOGICIEL                               11
Principe des Modèles Itératifs

    Le modèle itératif se caractérise par un développement structuré en cycles
courts et successifs, appelés itérations, permettant une progression graduelle
vers le produit final. À l’issue de chaque itération, une version partiellement
fonctionnelle du logiciel est livrée, offrant ainsi des points de contrôle ré-
guliers et la possibilité de recueillir des retours. Les exigences ne sont pas
figées et peuvent être affinées et ajustées au fil des cycles, permettant une
adaptation continue aux besoins changeants. Cette approche favorise une
détection plus précoce des erreurs et des incohérences, réduisant ainsi les
risques de retards et de coûts supplémentaires en fin de projet. Enfin, une
collaboration étroite avec les utilisateurs est encouragée tout au long du dé-
veloppement, assurant une meilleure adéquation entre le produit final et les
attentes du client.


Exemples de Modèles Itératifs

   Parmi les modèles itératifs les plus connus, on retrouve :


Le Modèle Incrémental Le modèle incrémental consiste à développer le
logiciel en plusieurs incréments, où chaque incrément apporte des nou-
velles fonctionnalités jusqu’à obtenir un produit complet. Il est souvent
utilisé dans les projets nécessitant une mise en production progressive.


Le Modèle en Spirale (Barry Boehm, 1986) Le modèle en spirale[2] est
une combinaison du modèle en cascade et des méthodes itératives. Il intro-
duit un processus cyclique où chaque itération inclut :
  — L’analyse des risques.
  — La planification.
  — Le développement d’un prototype.
  — L’évaluation et la prise de décision pour poursuivre ou modifier le cycle.
    Ce modèle est particulièrement adapté aux projets complexes et à haut
risque, nécessitant une gestion fine des évolutions.
12                                    CHAPITRE 1. GÉNIE LOGICIEL ET LLM
Le Modèle en Spirale
Principe du Modèle en Spirale Le modèle en spirale est une approche ité-
rative du développement logiciel qui intègre la gestion des risques à chaque
cycle. Il combine des éléments des modèles itératif et en cascade, offrant
ainsi une flexibilité tout en maintenant une structure rigoureuse.
    Ce modèle est particulièrement adapté aux projets complexes et critiques,
où les exigences peuvent évoluer et où la gestion des risques est essentielle.
    Contrairement aux modèles séquentiels, le modèle en spirale repose sur
une succession de cycles évolutifs, où chaque itération suit quatre phases
principales (cf figure 1.2).
     1. Identification des objectifs et des exigences Chaque cycle commence
        par une analyse des besoins, des contraintes et des objectifs du projet.
     2. Analyse et gestion des risques Une analyse approfondie des risques
        potentiels est effectuée. Si un risque est jugé trop élevé, des solutions
        d’atténuation sont mises en place avant d’aller plus loin.
     3. Développement et test de prototypes Une première version (ou un
        prototype) du système est développée et testée. Ce processus est ré-
        pété à chaque itération pour améliorer progressivement le produit.
     4. Évaluation et validation À la fin de chaque cycle, les parties prenantes
        valident les progrès réalisés avant de passer à l’itération suivante.


Avantages et inconvénients des Modèles Itératifs
    Les modèles itératifs se distinguent par une détection précoce des er-
reurs, grâce à une validation continue du logiciel, contrairement au modèle
en cascade où les tests interviennent tardivement, réduisant ainsi les coûts
de correction. Ils offrent également une flexibilité et une adaptabilité remar-
quables, permettant de modifier ou d’affiner les exigences à chaque cycle,
ce qui est crucial pour les projets évolutifs. La collaboration avec les par-
ties prenantes est renforcée par des livraisons fréquentes de versions fonc-
tionnelles, facilitant les retours continus et assurant une meilleure adéqua-
tion du produit aux attentes. L’amélioration continue de la qualité est éga-
lement un avantage clé, chaque itération intégrant des phases de test et de
1.3. LES PROCESSUS DE DÉVELOPPEMENT LOGICIEL                               13




                FIGURE 1.2 – Schéma du modèle en spirale


validation pour un perfectionnement progressif du logiciel avant la livrai-
son finale. Cependant, cette approche n’est pas sans inconvénients. La com-
plexité de gestion est accrue, nécessitant une planification rigoureuse et un
suivi régulier des évolutions, ce qui peut s’avérer plus ardu qu’avec un mo-
dèle linéaire. Les ressources et coûts peuvent être plus élevés en raison de
la production de plusieurs versions successives, exigeant une implication
constante des équipes de développement et des parties prenantes. Enfin,
l’estimation des délais et des coûts est rendue plus difficile par l’évolution
potentielle des exigences à chaque itération, ce qui complique la prévision
précise du temps et des ressources nécessaires à la finalisation du projet.


Synthèse des Avantages et Inconvénients

Quand Utiliser un Modèle Itératif ?

    Les modèles itératifs se révèlent particulièrement efficaces pour les pro-
jets qui présentent des exigences susceptibles d’évoluer et nécessitant des
ajustements réguliers tout au long du développement. Ils sont également
14                                   CHAPITRE 1. GÉNIE LOGICIEL ET LLM
  Avantages                          Inconvénients
  Détection précoce des erreurs      Gestion plus complexe des cycles et
  et corrections plus rapides.       des changements d’exigences.
  Plus grande flexibilité et adap-   Nécessite une implication constante
  tation aux changements.            des parties prenantes.
  Livraison fréquente de ver-        Coûts potentiellement plus élevés
  sions fonctionnelles per-          dus aux itérations successives.
  mettant des ajustements
  progressifs.
  Amélioration continue de la        Plus difficile d’estimer précisément
  qualité à chaque cycle.            les délais et budgets.

       TABLE 1.2 – Avantages et inconvénients des modèles itératifs


adaptés aux situations où une forte implication des utilisateurs et des par-
ties prenantes est cruciale, permettant une collaboration continue et des re-
tours fréquents. La détection rapide des erreurs et l’implémentation d’amé-
liorations progressives sont d’autres atouts des modèles itératifs, les rendant
idéaux pour les projets complexes ou à haut risque, où une approche par
prototypes successifs est nécessaire pour minimiser les incertitudes et ga-
rantir un produit final de qualité.

Conclusion
    Les modèles itératifs offrent une approche flexible et évolutive, parti-
culièrement adaptée aux projets nécessitant des ajustements progressifs et
une collaboration étroite avec les utilisateurs. Toutefois, leur gestion plus
complexe et le coût supplémentaire des itérations doivent être pris en compte
lors du choix de la méthodologie à adopter.

Synthèse des Avantages et Inconvénients
Le Modèle en Spirale est-il Encore Pertinent Aujourd’hui ?
  Bien que les modèles Agiles et DevOps aient largement supplanté les
modèles traditionnels dans le développement logiciel moderne, le modèle
1.4. LES MÉTHODES AGILES                                                  15
  Avantages                          Inconvénients
  Excellente gestion des risques     Processus coûteux en temps et en
  à chaque itération.                ressources.
  Grande flexibilité pour intégrer   Nécessite des compétences avancées
  des changements en cours de        en gestion des risques.
  projet.
  Validation progressive du pro-     Moins adapté aux petits projets à
  duit grâce aux prototypes suc-     budget limité.
  cessifs.
  Convient aux systèmes cri-         Complexité de gestion accrue par
  tiques nécessitant une fiabilité   rapport aux autres modèles.
  élevée.

        TABLE 1.3 – Avantages et inconvénients du modèle en spirale


en spirale reste pertinent pour des contextes spécifiques :
  — dans l’aérospatiale, le médical et la défense, où la gestion des risques
    est primordiale.
  — pour les systèmes critiques, où un échec du logiciel peut avoir de graves
    conséquences.
  — dans des projets de recherche et développement avancés, nécessitant
    des itérations et une analyse approfondie avant d’aboutir à un produit
    final.
   Cependant, dans le développement logiciel standard, des approches agiles
comme Scrum sont souvent préférées car elles offrent une réactivité plus ra-
pide aux besoins du marché.


1.4     Les Méthodes Agiles
1.4.1   Introduction
    Dans un monde où les besoins des utilisateurs évoluent rapidement et
où les logiciels doivent être livrés de manière continue, les méthodes agiles
16                                     CHAPITRE 1. GÉNIE LOGICIEL ET LLM
ont émergé comme une alternative aux approches classiques du développe-
ment logiciel, telles que le modèle en cascade. Ces méthodes mettent l’ac-
cent sur l’adaptabilité, la collaboration et la livraison incrémentale de fonc-
tionnalités.
    Le mouvement agile a officiellement vu le jour en 2001 avec la publica-
tion du Manifeste Agile, un document rédigé par un groupe de développeurs
souhaitant améliorer l’efficacité et la réactivité des projets logiciels. Depuis,
les méthodes agiles sont devenues un standard industriel, adoptées par de
nombreuses entreprises pour leurs avantages en termes de flexibilité et de
satisfaction des utilisateurs.

1.4.2      Le Manifeste Agile et ses Principes Fondamentaux
      Le Manifeste Agile 7 repose sur quatre valeurs fondamentales :
     — Les individus et les interactions plus que les processus et les outils.
     — Un logiciel fonctionnel plus qu’une documentation exhaustive.
     — La collaboration avec le client plus que la négociation contractuelle.
     — L’adaptation au changement plus que le suivi d’un plan.
      Ces valeurs sont complétées par douze principes, parmi lesquels :
     — La priorité est de satisfaire le client en livrant rapidement des logiciels
       de valeur.
     — Accueillir favorablement les changements d’exigences, même tard dans
       le projet.
     — Livrer fréquemment des versions fonctionnelles du logiciel, avec un
       cycle court.
     — Assurer une collaboration continue entre les parties prenantes.
     — Construire des projets autour de personnes motivées et leur faire confiance.
     — Privilégier la communication directe plutôt que la documentation ex-
       cessive.
     — Mesurer la progression principalement par la livraison d’un logiciel
       opérationnel.
     7. https://agilemanifesto.org/
1.4. LES MÉTHODES AGILES                                                    17
1.4.3   Les Principales Méthodes Agiles
   Plusieurs frameworks et méthodologies ont été développés pour mettre
en uvre ces principes. Parmi les plus connus, on retrouve :

Scrum : Une Méthodologie Agile Structurée
    Scrum est l’une des méthodologies agiles les plus utilisées. Elle repose
sur des cycles de développement appelés sprints, généralement de 2 à 4 se-
maines, au cours desquels des fonctionnalités précises sont développées et
livrées.
    La méthode définit un certain nombre de rôle qui contribuent au dérou-
lement du projet.
  — Scrum Master : Responsable de l’application des principes agiles et de
    la facilitation du travail de l’équipe.
  — Product Owner : Porteur de la vision du produit, il définit et priorise
    les exigences sous forme de User Stories.
  — Équipe de Développement : Développe et teste les fonctionnalités dé-
    finies pour chaque sprint.
    Le projet se déroulent en exécutant un ensemble de cérémonies codi-
fiées ui garantissent sa progression :
  — Sprint Planning : Réunion où l’équipe sélectionne les tâches à réaliser
    pour le sprint.
  — Daily Stand-up : Réunion quotidienne de 15 minutes pour synchroni-
    ser l’équipe.
  — Sprint Review : Présentation des travaux réalisés à la fin du sprint.
  — Sprint Retrospective : Analyse de ce qui a bien ou mal fonctionné afin
    d’améliorer le processus.

Extreme Programming (XP) : Une Agilité Technique
     Extreme Programming (XP) est une autre approche agile axée sur la qua-
lité du code et l’efficacité du développement. Elle repose sur des pratiques
plus que sur un modèle d’organisation, telles que :
18                                   CHAPITRE 1. GÉNIE LOGICIEL ET LLM
     — Le développement itératif avec des cycles très courts.

     — Le Test-Driven Development (TDD), où les tests sont écrits avant le
       code à tester.

     — La programmation en binôme (pair programming ) qui permet d’as-
       surer une revue continue du code

     — L’intégration et le déploiement continus.




1.4.4     Avantages et inconvénients des Méthodes Agiles

     Les méthodes agiles se distinguent par une série d’avantages significa-
tifs, à commencer par une flexibilité et une adaptabilité permettant d’in-
tégrer des changements à tout moment, garantissant ainsi une meilleure
adéquation du produit aux besoins du client. Elles favorisent également une
amélioration de la communication et de la collaboration, grâce à une forte
implication des parties prenantes, réduisant ainsi les risques d’incompré-
hension. La livraison fréquente de fonctionnalités, via des cycles courts, as-
sure une réactivité et une satisfaction client accrues. De plus, l’amélioration
continue est au cur de ces méthodes, les rétrospectives et retours fréquents
permettant à l’équipe d’apprendre et d’optimiser son efficacité de manière
constante.
    Cependant, les méthodes agiles présentent aussi des inconvénients. Leur
application peut s’avérer difficile dans les grands projets, où la complexité de
la coordination augmente, nécessitant des approches spécifiques comme
SAFe ou LeSS. L’accent mis sur l’implémentation rapide peut parfois entraî-
ner un manque de documentation détaillée, ce qui peut poser problème
dans les projets soumis à des réglementations strictes. Enfin, ces méthodes
exigent un engagement constant de toutes les parties prenantes, ce qui peut
s’avérer difficile à maintenir dans certaines organisations.
1.4. LES MÉTHODES AGILES                                                    19




 Avantages                                  Inconvénients
 Grande flexibilité et adaptation aux       Peut être difficile à mettre en uvre
 changements.                               dans de grands projets.
 Meilleure collaboration et communi-        Moins de documentation, ce qui
 cation entre les parties prenantes.        peut poser problème pour la main-
                                            tenance.
 Livraison fréquente de versions fonc-      Exige une implication continue des
 tionnelles.                                équipes et des clients.
 Amélioration continue grâce aux re-        Risque de dérive du périmètre du
 tours utilisateurs.                        projet (scope creep).

       TABLE 1.4 – Avantages et inconvénients des méthodes agiles




 Méthodes Agiles                            Méthodes Traditionnelles
 Approche itérative avec livraisons         Approche séquentielle avec une
 fréquentes.                                seule livraison finale.
 Flexibilité élevée pour gérer les chan-    Changement difficile une fois les exi-
 gements.                                   gences définies.
 Collaboration       continue       entre   Travail cloisonné avec validation fi-
 l’équipe et les parties prenantes.         nale en fin de projet.
 Détection précoce des erreurs et cor-      Erreurs détectées tardivement, coût
 rections rapides.                          élevé des corrections.
 Forte implication des clients et utili-    Les clients interviennent principale-
 sateurs.                                   ment en début et en fin de projet.

   TABLE 1.5 – Comparaison entre les méthodes agiles et traditionnelles
20                                  CHAPITRE 1. GÉNIE LOGICIEL ET LLM
1.4.5   Synthèse des Avantages et Inconvénients

1.4.6   Comparaison entre Approche Agile et Approche Tradition-
        nelle

1.4.7   Quand Adopter une Méthode Agile ?

    L’adoption d’une approche agile se révèle particulièrement bénéfique
dans des contextes où les exigences du projet sont susceptibles d’évoluer
au fil du temps, nécessitant une flexibilité pour s’adapter aux changements.
Elle est également adaptée aux entreprises qui doivent livrer rapidement
des fonctionnalités exploitables, permettant ainsi de répondre aux besoins
urgents du marché. Une forte interaction avec les clients est un autre fac-
teur favorisant l’agilité, car elle permet d’ajuster le produit en fonction des
retours et des besoins exprimés. Enfin, les projets nécessitant une amélio-
ration continue et des mises à jour fréquentes trouvent dans les méthodes
agiles un cadre idéal pour évoluer et s’adapter en permanence.
    Cependant, il est important de noter qu’une approche traditionnelle peut
s’avérer plus appropriée pour des projets dont les exigences sont clairement
définies dès le départ et où les changements doivent être limités, offrant
ainsi une stabilité et une prévisibilité accrues.



1.4.8   Conclusion

    Les méthodes agiles offrent une opportunité unique de réduire les risques,
d’accélérer le développement et d’améliorer la satisfaction client. Cepen-
dant, leur mise en uvre doit être soigneusement planifiée, en prenant en
compte la culture d’entreprise, la taille du projet et le niveau d’implication
des parties prenantes.
    L’avenir du développement logiciel semble s’orienter vers une généra-
lisation des pratiques agiles, intégrant de plus en plus les principes de De-
vOps, d’IA et d’automatisation pour une gestion toujours plus efficace et ré-
active des projets.
1.5. L’AUTOMATISATION DANS LE DÉVELOPPEMENT LOGICIEL                       21
1.5     L’Automatisation dans le Développement Logiciel
1.5.1   Introduction
     DevOps est une approche transformative dans le domaine du dévelop-
pement logiciel, caractérisée par sa volonté de fusionner les mondes tra-
ditionnellement séparés du développement (Dev) et des opérations (Ops).
Cette philosophie repose sur une collaboration étroite, une communication
fluide et une automatisation poussée des processus, visant à raccourcir le
cycle de vie du développement logiciel et à garantir une livraison continue
et fiable de logiciels de qualité.
     Avec l’essor des pratiques agiles et du DevOps, l’automatisation est de-
venue un élément essentiel du développement logiciel moderne. Elle per-
met de réduire les erreurs humaines, accélérer les processus et garantir une
meilleure qualité des livrables.
     L’automatisation intervient dans plusieurs aspects du cycle de dévelop-
pement, notamment :
  — L’intégration et le déploiement continus (CI/CD).
  — La gestion des tests automatisés.
  — L’infrastructure en tant que code (Infrastructure as Code, IaC).
  — La surveillance et la maintenance des systèmes en production.
   L’adoption de ces pratiques permet aux équipes de se concentrer sur la
création de valeur, tout en optimisant la gestion des ressources.

1.5.2   Les Principaux Domaines d’Automatisation
   L’automatisation joue un rôle crucial dans le développement logiciel mo-
derne, touchant diverses étapes du cycle de vie. Voici les principaux domaines
où elle est mise en uvre :

Intégration et Déploiement Continus (CI/CD) Le CI/CD, abréviation de
Continuous Integration/Continuous Deployment, représente une pierre an-
gulaire de l’automatisation. Il s’appuie sur des outils performants pour auto-
matiser la construction, les tests et le déploiement des applications. L’Inté-
gration Continue (CI) garantit que chaque modification de code est automa-
22                                   CHAPITRE 1. GÉNIE LOGICIEL ET LLM
tiquement testée et intégrée au projet, tandis que le Déploiement Continu
(CD) assure le déploiement automatique des mises à jour validées en pro-
duction ou en environnement de test. Parmi les outils populaires, on trouve
Jenkins, GitHub Actions, GitLab CI/CD et Travis CI pour l’automatisation des
builds et des tests, ainsi que Docker et Kubernetes pour l’orchestration des
conteneurs.

Tests Automatisés L’automatisation des tests est essentielle pour garantir
la qualité et la stabilité des logiciels. Divers types de tests automatisés sont
utilisés, tels que les tests unitaires (JUnit pour Java, PyTest pour Python),
les tests d’intégration, les tests de performance (JMeter, Gatling) et les tests
fonctionnels (Selenium pour les tests UI).

Infrastructure en tant que Code (IaC) L’Infrastructure as Code (IaC) per-
met d’automatiser la gestion et la configuration des serveurs à l’aide de scripts
et de fichiers de configuration. Cette approche offre de nombreux avantages,
notamment un déploiement rapide et reproductible, une réduction des er-
reurs humaines et une meilleure scalabilité et flexibilité. Parmi les outils
populaires, on trouve Terraform pour la gestion déclarative de l’infrastruc-
ture, Ansible, Puppet et Chef pour l’automatisation des configurations, ainsi
qu’AWS CloudFormation pour le déploiement d’infrastructure cloud.

Surveillance et Maintenance Automatisées L’automatisation permet éga-
lement de superviser les systèmes en production et d’anticiper les problèmes
grâce à des outils de monitoring et d’alerte. Les outils de surveillance tels
que Prometheus et Grafana permettent de monitorer les performances et
d’afficher les métriques, tandis que la stack ELK (Elasticsearch, Logstash,
Kibana) assure une gestion centralisée des logs. New Relic et Datadog sont
également des outils essentiels pour la supervision des applications et des
infrastructures cloud.

1.5.3   Avantages et inconvénients de l’Automatisation
   L’automatisation dans le domaine du développement logiciel apporte
de nombreux avantages, mais également des défis significatifs. Elle réduit
1.5. L’AUTOMATISATION DANS LE DÉVELOPPEMENT LOGICIEL                        23
considérablement les erreurs humaines en remplaçant les interventions ma-
nuelles par des processus scriptés, ce qui assure une meilleure fiabilité des
systèmes. L’accélération des déploiements est un autre atout majeur, grâce
aux pipelines CI/CD qui automatisent le processus de développement à la
production, permettant ainsi des mises en ligne plus rapides et une meilleure
réactivité aux besoins du marché. Les tests automatisés contribuent à l’amé-
lioration de la qualité du logiciel en détectant les bugs dès les premières
étapes du développement, ce qui réduit les risques en production. De plus,
l’automatisation permet une optimisation des ressources, libérant les équipes
des tâches répétitives pour qu’elles se concentrent sur des activités à plus
forte valeur ajoutée.
    Cependant, l’automatisation n’est pas sans contraintes. Le coût et la com-
plexité de mise en place peuvent être élevés, car elle nécessite des outils spé-
cialisés et une expertise technique pointue. La maintenance des scripts et
des pipelines est également un défi, car ils doivent être régulièrement mis
à jour pour s’adapter aux évolutions technologiques et aux besoins métiers.
Enfin, l’adoption de l’automatisation implique une courbe d’apprentissage
pour les équipes, qui doivent se familiariser avec les nouveaux outils et les
nouvelles pratiques, ce qui peut entraîner une phase d’adaptation et des ra-
lentissements temporaires.


1.5.4   Comparaison entre Développement Manuel et Automatisé
   Le tableau 1.6 synthétise une comparaison entre les avantages d’une ap-
proche manuelle par rapport à une approche automatisée du développe-
ment de logiciel.
   L’automatisation est particulièrement bénéfique lorsque :
  — Le projet implique des déploiements fréquents et réguliers.
  — Il est nécessaire de garantir une qualité de code élevée avec des tests
    fréquents.
  — L’équipe souhaite réduire les tâches répétitives pour se concentrer sur
    le développement de nouvelles fonctionnalités.
  — Le projet nécessite une scalabilité importante (ex : cloud computing,
    microservices).
24                                   CHAPITRE 1. GÉNIE LOGICIEL ET LLM
 Développement Manuel                      Développement Automatisé
 Déploiements réalisés manuelle-           Déploiements automatiques via pi-
 ment par les équipes.                     pelines CI/CD.
 Risque élevé d’erreurs humaines.          Réduction des erreurs grâce à l’auto-
                                           matisation.
 Tests réalisés manuellement ou en fin     Tests automatisés intégrés dès les
 de projet.                                premières phases.
 Processus plus long et nécessitant        Exécution rapide des tâches répéti-
 plus d’efforts.                           tives et chronophages.

 TABLE 1.6 – Comparaison entre le développement manuel et automatisé


1.5.5   Conclusion
    L’automatisation est aujourd’hui une nécessité incontournable pour amé-
liorer la qualité, la rapidité et l’efficacité des développements logiciels. Qu’il
s’agisse de CI/CD, de tests automatisés, de gestion d’infrastructure ou de
monitoring, l’automatisation permet aux équipes de travailler plus effica-
cement et de réduire les risques liés aux erreurs humaines. Cependant, sa
mise en place doit être progressive et adaptée aux besoins spécifiques de
chaque projet.
    L’avenir du développement logiciel semble s’orienter vers une intégra-
tion accrue de l’intelligence artificielle, permettant d’optimiser encore da-
vantage la productivité et la qualité des logiciels.


1.6     L’Impact de l’Intelligence Artificielle et des LLM
        sur le Développement Logiciel
1.6.1   Introduction
    L’intelligence artificielle (IA) et les modèles de langage à grande échelle
(Large Language Models - LLM ), tels que GPT-4, GitHub Copilot, Gemini,
Claude ou Mistral, transforment en profondeur le développement logiciel.
Ces technologies permettent d’automatiser plusieurs aspects du cycle de vie
logiciel, notamment l’ingénierie des exigences, la conception logicielle, la
1.6. L’IMPACT DE L’INTELLIGENCE ARTIFICIELLE                                25
génération de code et l’assurance qualité [28].
    Grâce aux avancées en traitement du langage naturel (Natural Language
Processing - NLP), les LLM facilitent l’interaction entre les ingénieurs et les
systèmes logiciels, réduisant ainsi le temps nécessaire pour formaliser des
exigences ou produire du code. Toutefois, leur adoption massive soulève des
défis, notamment en termes de fiabilité, de biais et de dépendance aux outils
d’automatisation [26].

1.6.2   L’IA et les LLM pour l’Ingénierie des Exigences
     L’ingénierie des exigences est une phase clé du développement logiciel,
où les besoins des parties prenantes sont recueillis, analysés et transformés
en spécifications formelles. L’IA et les LLM ont le potentiel de révolutionner
cette discipline en facilitant plusieurs aspects du processus [17].
     Les modèles de langage peuvent être utilisés pour extraire automatique-
ment des exigences à partir de sources textuelles variées, telles que des do-
cuments techniques, des comptes-rendus de réunion ou des échanges d’e-
mails. Des études ont montré que les LLM peuvent analyser des documents
et proposer une première version structurée des exigences, réduisant ainsi
le travail manuel des analystes [30].
     Par ailleurs, les LLM peuvent contribuer à la formalisation des exigences
en convertissant des descriptions informelles en exigences standardisées
respectant les normes IEEE 830 ou ISO/IEC 29148. Certains outils basés sur
l’IA permettent même de générer des modèles UML (diagrammes de cas
d’utilisation, diagrammes de classes) directement à partir d’une description
textuelle, facilitant ainsi la communication entre les parties prenantes [14].

1.6.3   L’IA et les LLM pour la Conception Logicielle
    La conception logicielle repose sur la définition de l’architecture du lo-
giciel, des interactions entre les modules et des principes de structuration
du code. L’IA et les LLM jouent un rôle de plus en plus important dans cette
phase.
    Une première opportunité offerte par les LLM est la génération auto-
matique de modèles d’architecture. En analysant les exigences d’un projet,
un modèle d’IA peut proposer une architecture adaptée en suggérant des
26                                  CHAPITRE 1. GÉNIE LOGICIEL ET LLM
patterns de conception reconnus, comme MVC (Model-View-Controller) ou
l’architecture en microservices.
    Les modèles de langage peuvent également être utilisés pour optimiser
des architectures existantes en recommandant des refactorisations ou en
détectant des incohérences dans la conception. Des outils comme ChatGPT
et Claude peuvent, par exemple, proposer des corrections sur des architec-
tures mal conçues en identifiant des violations de principes SOLID ou DRY
(Don’t Repeat Yourself ).




1.6.4   Défis et Limitations des LLM dans le Développement Logi-
        ciel

    Malgré leurs avantages, l’utilisation des LLM dans le développement lo-
giciel présente plusieurs limites qu’il est essentiel de considérer avant leur
adoption à grande échelle.
     Tout d’abord, un problème majeur est celui de la fiabilité et de la qua-
lité du code généré. Des études ont montré que, bien que les LLM puissent
produire du code fonctionnel, celui-ci n’est pas toujours optimal en termes
de performance, de sécurité ou de maintenabilité. Une validation humaine
reste donc essentielle pour éviter l’introduction de vulnérabilités.
    Ensuite, les modèles de langage sont susceptibles d’intégrer des biais liés
aux données d’entraînement. Par exemple, une IA ayant été formée sur des
bases de code ouvertes peut reproduire des mauvaises pratiques ou propo-
ser des solutions non conformes aux exigences spécifiques d’un projet. On
peut noter également la difficulté des LLM à prendre en compte des évo-
lutions des versions des librairies utilisées pour le développement et leurs
dépendances, ce qui peut être source de nombreuses erreurs.
    Enfin, la généralisation de ces outils pose la question de la dépendance
aux systèmes d’automatisation. Si les développeurs se reposent trop sur les
suggestions de l’IA, cela pourrait à terme réduire leur capacité d’innovation
et leur compréhension fine des concepts fondamentaux du génie logiciel
[28].
1.7. OBJECTIFS ET STRUCTURE DU LIVRE                                      27
1.6.5   Conclusion
     L’IA et les modèles de langage transforment progressivement le déve-
loppement logiciel, notamment en facilitant la gestion des exigences et la
conception des architectures. Ces outils permettent d’accélérer certaines tâches,
de réduire les efforts manuels et d’améliorer la qualité du code produit. Ce-
pendant, leur adoption doit être accompagnée d’une évaluation rigoureuse
de leur fiabilité et de leur pertinence.
     À l’avenir, il est probable que les LLM s’intègrent encore davantage dans
les environnements de développement intégrés (IDE) et les outils de gestion
de projet, rendant le processus de développement plus interactif et assisté.
Cependant, il sera crucial de trouver un équilibre entre l’automatisation et
l’expertise humaine, afin de garantir que ces technologies restent des assis-
tants et non des substituts aux ingénieurs logiciels.


1.7     Objectifs et Structure du Livre
    Ce livre a pour but de montrer comment intégrer les LLM dans les phases
d’analyse et de conception d’un logiciel. Il reprend les différents éléments
classiques de ces deux phases, revient sur leurs aspects fondamentaux et
montre comment les LLM peuvent être employés pour produire, améliorer
ou valider le résultat de ces phases.
   1. Analyse des besoins et modélisation assistée par IA
   2. Conception logicielle avec les LLM
   3. Les principes de GRASP
   4. Les patrons de conception
   5. L’architecture logicielle
   6. Les perspectives
    En suivant ces chapitres, le lecteur découvrira comment les LLM peuvent
améliorer la productivité des ingénieurs logiciels tout en comprenant leurs
limites.
    Ce livre et ses exemples ont été conçus en partie grâce à des LLM exis-
tants et en particulier ChatGPT 4o. Les résultats des exemples de prompts
28                                  CHAPITRE 1. GÉNIE LOGICIEL ET LLM
sont la plupart du temps des résultats complets ou des extraits fourni sans
modification comme résultat des prompts proposés. Pour ces exemples nous
avons utilisé Claude 3.7 8 , Gemini 2.0 9 , Mistral LeChat 10 . Les LLM n’étant
pas déterministes, il est difficile de reproduire les résultats exactement en
utilisant plusieurs fois le même prompt. Il est probable que dans un futur
proche ces LLM permettent de fournir des propositions plus sophistiquées.
Celles proposées aujourd’hui sont déjà de très bonne qualité et cohérentes
la plupart du temps.




  8. https://claude.ai/new
  9. https://gemini.google.com/
 10. https://chat.mistral.ai/chat
Chapitre 2

Analyse des Besoins Assistées
par IA

2.1    Introduction
    Le succès d’un projet logiciel repose en grande partie sur une compré-
hension claire et précise des besoins des utilisateurs et des parties prenantes.
Une mauvaise définition des exigences peut entraîner des dépassements de
budget, des délais prolongés et un produit final qui ne répond pas aux at-
tentes.
    Des études montrent qu’une part significative des projets logiciels échoue
ou rencontre des difficultés en raison d’une analyse des besoins incomplète
ou mal réalisée [10, 27]. Selon le Project Management Institute (PMI), la
mauvaise gestion des exigences est l’une des principales causes d’échec des
projets [22]. Parmi les exemples classiques, on peut citer le programme NP-
fIT[5] au début des années 2000. Il visait à révolutionner le système de santé
britannique en introduisant un dossier patient informatisé national et en
connectant tous les hôpitaux et les médecins généralistes. Ce projet ambi-
tieux a rapidement rencontré des difficultés majeures :
    Le projet s’est enlisé dans une complexité excessive, caractérisée par des
objectifs flous et des exigences en constante évolution, ce qui a rendu sa
gestion extrêmement difficile. De plus, une gestion défaillante des fournis-
seurs a contribué à l’échec, le NHS ayant conclu des contrats avec des en-


                                      29
30                                       CHAPITRE 2. ANALYSE DES BESOINS
treprises incapables de fournir les solutions promises. Un autre facteur dé-
terminant a été le manque d’implication des professionnels de la santé ; les
médecins et les infirmières, acteurs clés de l’utilisation du système, ont été
insuffisamment consultés, ce qui a engendré un manque d’adhésion et de
soutien au projet. Enfin, une sous-estimation significative des coûts et des
délais a eu des conséquences désastreuses, le budget initial ayant été large-
ment dépassé et le projet accusant des années de retard. Des milliards de
livres sterling ont été gaspillés. Aucun système national fonctionnel n’a été
déployé. Des retards importants dans la modernisation du système de santé.
     Le système de gestion de la rémunération Louvois, mis en place par le
ministère de la Défense français, a également connu des problèmes ma-
jeurs. Le logiciel mis en place était truffé d’erreurs, ce qui a provoqué des re-
tards de paiement considérables, des erreurs de calcul préjudiciables et des
paiements indus. Par conséquent, de nombreux militaires se sont retrou-
vés dans des situations financières précaires, accumulant des dettes et pei-
nant à joindre les deux bouts. La complexité excessive du système a exacerbé
ces problèmes, rendant son utilisation difficile et augmentant le risque d’er-
reurs.
     Ces exemples sont célèbres parce qu’ils ont couté très cher mais il y a
chaque année des dizaines de projets plus petits qui échouent ou dont les
coûts s’envolent à cause de problèmes d’analyse.
     L’analyse des besoins est donc une étape fondamentale du génie logiciel.
Elle consiste à identifier, formaliser et valider les attentes des parties pre-
nantes afin de concevoir un produit aligné avec leurs objectifs. Cette phase
précède la conception et le développement et permet de réduire les risques
liés aux malentendus et aux changements tardifs dans le projet.
     Traditionnellement, l’analyse des besoins repose sur des méthodes éprou-
vées :
     — des interviews et des réunions avec les parties prenantes.
     — des questionnaires pour collecter des informations précises.
     — l’écriture de user stories et cas d’utilisation pour illustrer les attentes
       des utilisateurs.
     — la mise en forme de cahiers des charges et diagrammes UML pour for-
       maliser les exigences.
2.1. INTRODUCTION                                                             31
   Cependant, malgré ces approches méthodiques, plusieurs défis persistent :
  — le manque de clarté et d’uniformité : Les exigences sont souvent ex-
    primées en langage naturel, ce qui peut entraîner des ambiguïtés.
  — l’évolution rapide des besoins : Dans un environnement agile, les exi-
    gences changent fréquemment, rendant la documentation obsolète.
  — la difficulté à extraire des exigences implicites : Certaines attentes ne
    sont pas toujours exprimées clairement par les parties prenantes.
  — la charge de travail élevée : La collecte et la documentation des exi-
    gences nécessitent un effort important en termes de temps et de res-
    sources.
     C’est ici que l’intelligence artificielle, et plus particulièrement les mo-
dèles de langage de grande taille (LLM Large Language Models), apporte
une transformation majeure. Ces modèles, tels que ChatGPT, Gemini ou
Claude, sont capables de traiter et générer du langage naturel avec une pré-
cision impressionnante.
     Les LLM offrent un potentiel considérable pour assister les ingénieurs
logiciels dans diverses tâches, notamment en générant automatiquement
des *user stories* et des scénarios d’usage, ce qui permet de gagner du temps
et d’assurer une couverture exhaustive des besoins. Ils peuvent également
reformuler et clarifier les exigences, réduisant ainsi les ambiguïtés et faci-
litant la compréhension mutuelle entre les parties prenantes. De plus, les
LLM sont capables de produire des diagrammes UML à partir de descrip-
tions textuelles, ce qui simplifie la modélisation et la visualisation des sys-
tèmes. Enfin, ils peuvent générer des cahiers des charges semi-automatisés,
facilitant ainsi la documentation et assurant une cohérence dans les exi-
gences.
     L’objectif de ce chapitre est d’explorer comment l’intelligence artificielle
peut être utilisée pour améliorer l’analyse des besoins en ingénierie logi-
cielle. Nous rappellerons dans un premier temps les principes fondamen-
taux de cette phase, avant d’étudier comment les LLM peuvent automatiser
et fiabiliser certaines tâches critiques.
     Le chapitre commencera par un rappelle des fondamentaux de l’analyse
ainsi que ses méthodes, puis présentera comment organiser un document
de spécification.
32                                      CHAPITRE 2. ANALYSE DES BESOINS
    À travers ce chapitre, nous découvrirons égalemet comment l’intelligence
artificielle et plus précisément les LLM peut transformer cette phase cru-
ciale du génie logiciel, en optimisant la collecte et la formalisation des be-
soins tout en réduisant les erreurs humaines.


2.2      Fondamentaux de l’Analyse des Besoins
2.2.1     Définition de l’analyse des besoins
    L’analyse des besoins est le processus qui consiste à identifier, formaliser
et valider les attentes des parties prenantes concernant un système logiciel.
Elle permet de s’assurer que le logiciel développé correspond aux objectifs
et contraintes du projet [27]. Selon Wiegers et Beatty [29] :
        ń Une exigence est une capacité nécessaire ou une condition à la-
        quelle un système doit répondre pour satisfaire un besoin ou une
        contrainte d’un utilisateur, d’un client ou d’une norme. ż
   Cette citation est importante. Elle reprend les principaux éléments im-
portants pour indiquer ce qu’est une exigence (ou un besoin)
     — ńUne exigence est une capacité nécessaireż Cela signifie qu’une exi-
       gence n’est pas une simple option ou un souhait, mais une nécessité
       absolue pour que le système fonctionne comme prévu. Une exigence
       définit ce que le système doit faire ou comment il doit être conçu.
     — ńou une condition à laquelle un système doit répondreż Certaines exi-
       gences ne définissent pas une fonctionnalité, mais une contrainte im-
       posée au système (ex. performance, sécurité, compatibilité). Par exemple,
       ńle système doit être conforme au RGPDż est une exigence non fonc-
       tionnelle.
     — ńpour satisfaire un besoin ou une contrainteż Une exigence découle
       soit : d’un besoin utilisateur (ex. ńl’application doit permettre aux re-
       cruteurs de filtrer les candidatures") ou d’une contrainte (ex. ńle temps
       de réponse du moteur de recherche doit être inférieur à 2 secondesż).
     — ńd’un utilisateur, d’un client ou d’une normeż Les exigences ne viennent
       pas toujours des utilisateurs finaux. Elles peuvent être définies par un
       utilisateur : ńLe candidat doit pouvoir suivre l’état de sa candidatureż,
2.2. FONDAMENTAUX DE L’ANALYSE DES BESOINS                                 33
        une norme réglementaire : ńLes données des utilisateurs doivent être
        chiffrées conformément à ISO 27001ż.
    Cette définition rappelle que les exigences ne sont pas que des souhaits,
mais des obligations pour que le système réponde aux attentes. Elle dis-
tingue besoins fonctionnels et contraintes. Pour finir, elle montre que les exi-
gences viennent de différentes sources (utilisateurs, clients, normes). Cette
citation résume bien le rôle fondamental des exigences en ingénierie des
exigences et dans la rédaction des cahiers des charges en développement
logiciel.
    L’absence d’une analyse approfondie des besoins peut engendrer des
conséquences préjudiciables pour un projet. En premier lieu, elle conduit
fréquemment à des dépassements de budget et de délais ; en effet, selon
l’étude CHAOS de Standish Group datant de 1995, 35% des projets dépassent
leur budget en raison de modifications tardives des exigences [10]. Deuxiè-
mement, un produit développé sans une analyse rigoureuse des besoins risque
de ne pas être conforme aux attentes des utilisateurs, qui peuvent ainsi re-
jeter un logiciel ne répondant pas à leurs besoins réels. Troisièmement, il
est crucial de souligner l’impact financier de cette négligence : corriger des
erreurs de conception après le développement s’avère extrêmement oné-
reux, pouvant coûter jusqu’à 100 fois plus cher que de prévenir ces erreurs
en amont, comme l’a démontré Boehm dans son ouvrage Software Enginee-
ring Economics publié en 1981[3].

2.2.2     Les types d’exigences
    L’analyse des besoins repose sur trois grandes catégories d’exigences, les
exigences fonctionnelles, les exigences non fonctionnelles et les exigences
liées au domaine.

Exigences fonctionnelles
    Une exigence fonctionnelle décrit ce que le système doit faire pour ré-
pondre aux besoins des utilisateurs. Elle définit des fonctionnalités ou des
services que le système doit fournir, sans imposer une solution technique
spécifique.
34                                            CHAPITRE 2. ANALYSE DES BESOINS
 Exemple : Système de gestion de tâches
       — L’utilisateur doit pouvoir créer une tâche avec un titre et une description.
       — L’utilisateur doit pouvoir assigner une tâche à un autre utilisateur.
       — L’application doit permettre d’ajouter une échéance à chaque tâche.


 Exemple : Site de commerce en ligne
       — Le client doit pouvoir ajouter des articles à son panier.
       — Le système doit envoyer un e-mail de confirmation après un achat.
       — Le client doit pouvoir suivre sa commande en temps réel.



Exigences non fonctionnelles
    Une exigence non fonctionnelle ne décrit pas ce que le système doit faire
(fonctionnalité), mais comment il doit le faire en respectant certaines contraintes
de performance, sécurité, fiabilité, accessibilité, etc.

 Exemple : Performance et scalabilité
       — Le site web doit répondre en moins de 500 ms pour 95% des requêtes.
       — Le système doit pouvoir gérer 10 000 utilisateurs simultanément.


 Exemple : Sécurité et conformité
       — Toutes les connexions utilisateur doivent être sécurisées par HTTPS.
       — L’application doit être conforme au RGPD pour la gestion des données person-
         nelles.

      Il y a plusieurs types de besoins non fonctionnels. Ils sont listés ci-dessous :
     — Performance : temps de réponse, capacité de traitement, consomma-
       tion de ressources
     — Sécurité : protection des données, authentification, conformité régle-
       mentaire
     — Disponibilité : fiabilité, taux de disponibilité, gestion des pannes
     — Ergonomie et UX : facilité d’utilisation, accessibilité, design
2.2. FONDAMENTAUX DE L’ANALYSE DES BESOINS                                              35
  — Scalabilité : capacité du système à gérer l’augmentation de charge
  — Compatibilité : fonctionnement sur différents navigateurs, systèmes
    ou appareils
  — Maintenabilité : facilité d’évolution et de correction du code
  — Portabilité : déploiement sur différentes plateformes (Cloud, mobile,
    OS)

Exigences de domaine

    Les besoins liés au domaine sont les exigences métier spécifiques à un
secteur, qui définissent les fonctionnalités indispensables pour assurer la
conformité et l’efficacité du système dans son contexte professionnel.

 Exemple : Exemple 1 : Logiciel bancaire
    — L’application doit respecter la réglementation PCI-DSS pour la gestion des paie-
      ments par carte bancaire.
    — Une double authentification doit être requise pour les transactions de plus de
      1000.


 Exemple : Exemple 2 : Application médicale
    — Le logiciel doit être certifié ISO 13485 pour la gestion des dossiers médicaux.
    — Les données des patients doivent être stockées sur des serveurs situés en Union
      Européenne.


   Les exigences liées au domaines peuvent prendre d’autres formes

Les contraintes physiques Ces contraintes concernent les limites maté-
rielles et environnementales dans lesquelles le système doit fonctionner. Par
exemple :
  — Dimensions et poids : Un dispositif médical portable ne doit pas dé-
    passer 200 g pour être confortable à porter.
  — Température et conditions environnementales : Un capteur embar-
    qué dans un véhicule doit fonctionner entre -40řC et +85řC.
36                                         CHAPITRE 2. ANALYSE DES BESOINS
     — Consommation énergétique : Un capteur IoT doit fonctionner en basse
       consommation (<1W) pour maximiser l’autonomie de la batterie.
     — Durabilité et résistance : Un boîtier électronique doit résister à des
       chocs de 50G et à l’humidité.
      Il peut y avoir également des contraintes de temps
     — Temps de réponse critique : Un airbag doit se déployer en moins de 10
       millisecondes après un impact détecté.
     — Jitter minimal : Un système de contrôle industriel doit garantir une va-
       riation de latence inférieure à 5 ms pour assurer une régulation stable.
     — Priorité des tâches : Dans un OS temps réel, une tâche critique (ex.
       freinage automatique) doit toujours être exécutée avant une tâche se-
       condaire (ex. mise à jour du tableau de bord).
     —
    D’autres contraintes peuvent venir de normes, de réglementations ou de
lois :
     — Protection des données : Un logiciel de gestion RH doit être conforme
       au RGPD 1 et permettre aux utilisateurs de supprimer leurs données
       sur demande.
     — Sécurité des dispositifs médicaux : Un scanner médical doit respecter
       la norme ISO 13485 2 pour garantir un usage sans danger.
     — Normes industrielles : Un système embarqué dans un avion doit être
       certifié DO-178C 3 pour le développement de logiciels critiques.
    Les besoins liés au domaine ne se limitent donc pas aux fonctionnali-
tés métier, mais englobent des contraintes diverses qui impactent directe-
ment la conception et le développement du système. Ils n’émanent pas du
client ou du demandeur de l’application mais du contexte, de l’environne-
ment de son exécution qui peut même varier selon sa localisation. Un bon
cahier des charges doit intégrer ces contraintes dès le début pour éviter des
erreurs coûteuses en phase de développement.
     1. https://www.cnil.fr/fr/reglement-europeen-protection-donnees
     2. https://www.iso.org/fr/standard/59752.html
     3. https://www.do178.org/do178_introduction.html
2.3. PROCESSUS TRADITIONNEL DE L’ANALYSE DES BESOINS                         37
2.3     Processus Traditionnel de l’Analyse des Besoins
   Une analyse des besoins bien menée repose sur des méthodes éprouvées
permettant de collecter, formaliser et valider les exigences des parties pre-
nantes. On parle parfois d’élicitation des besoins. Il faut tout d’abord bien
identifier quelles sont ces parties prenantes du projet.

2.3.1   Identification des parties prenantes
    Les parties prenantes (stakeholders) sont toutes les personnes ou groupes
ayant un intérêt direct ou indirect dans le projet logiciel. Elles jouent un rôle
essentiel dans l’analyse des besoins, car elles influencent les décisions de
conception et sont impactées par le produit final.
    Dans un projet logiciel, plusieurs catégories de parties prenantes peuvent
être identifiées [29, 27] :
  — Les utilisateurs finaux : Ce sont ceux qui utiliseront le logiciel au quoti-
    dien. Ils peuvent être des employés, des clients ou des citoyens, selon
    le contexte du projet. Leur implication est essentielle pour s’assurer
    que l’outil répond réellement à leurs besoins.
  — Les commanditaires (clients ou sponsors) : Il s’agit des personnes ou
    organisations qui financent ou commandent le projet. Leurs attentes
    sont souvent stratégiques et budgétaires, et ils peuvent imposer des
    contraintes sur les délais, les coûts et les fonctionnalités prioritaires.
    Ce sont eux qu’il faut satisfaire en priorité.
  — Les chefs de projet : Ils assurent la coordination et la gestion du projet.
    Ils doivent veiller à ce que l’analyse des besoins soit bien menée pour
    éviter les dérives de périmètre et garantir le respect des objectifs fixés.
  — Les développeurs et architectes logiciels : Ce sont les ingénieurs res-
    ponsables de la conception et de l’implémentation du logiciel. Ils ont
    besoin d’exigences claires et bien structurées pour choisir les techno-
    logies adaptées et construire une architecture efficace.
  — Les testeurs et ingénieurs qualité : Ils s’assurent que le logiciel répond
    aux exigences spécifiées et fonctionne correctement avant sa mise en
    production. Leur travail est crucial pour garantir la fiabilité du produit
    final.
38                                      CHAPITRE 2. ANALYSE DES BESOINS
     — Les équipes de support et de maintenance : Une fois le logiciel dé-
       ployé, ces équipes assurent son bon fonctionnement, corrigent les éven-
       tuels bugs et appliquent les mises à jour nécessaires.
     — Les régulateurs et experts en conformité : Certains logiciels doivent
       respecter des réglementations spécifiques, comme le RGPD en Eu-
       rope ou HIPAA pour les systèmes de santé aux États-Unis. Ces parties
       prenantes veillent à ce que le système respecte les normes légales et
       éthiques en vigueur.
    Chaque partie prenante a une perspective unique sur le projet, avec des
attentes parfois divergentes. Il est donc essentiel d’identifier ces acteurs dès
le début et de structurer l’analyse des besoins de manière à concilier leurs
intérêts. Une mauvaise prise en compte des parties prenantes peut entraîner
des conflits d’exigences, des révisions tardives du projet et, dans le pire des
cas, un échec du produit final.
    Une fois les parties prenantes identifiées, il faut collecter les exigences.

2.3.2     Techniques de Collecte des Exigences
    Avant de formaliser les exigences sous forme de cahier des charges ou
de diagrammes UML, il est essentiel de les recueillir. Plusieurs méthodes
existent, chacune adaptée à un contexte spécifique [29, 23].

Interviews avec les parties prenantes
    La technique la plus classique consiste à interviewer les parties prenantes.
L’interview consiste à poser des questions directement aux parties prenantes
afin de comprendre leurs besoins, leurs attentes et leurs contraintes. Cette
technique est particulièrement efficace pour les projets complexes où une
compréhension approfondie est nécessaire.

Types d’interviews       Les interviews peuvent être classées en trois grandes
catégories [29] :
     — les interviews structurées : Une liste de questions prédéfinies est uti-
       lisée pour guider l’entretien. Ce type d’interview est utile lorsque l’on
       doit comparer les réponses entre plusieurs participants.
2.3. PROCESSUS TRADITIONNEL DE L’ANALYSE DES BESOINS                      39
  — les interviews semi-structurées : Un ensemble de questions de base
    est préparé, mais l’intervieweur peut approfondir certains points en
    fonction des réponses du participant.
  — les interviews non structurées : L’entretien suit une discussion libre où
    l’interviewé expose ses besoins et ses idées sans contrainte formelle.
    Cela peut révéler des exigences implicites.
   Une interview bien menée suit généralement ces étapes :
  1. la préparation : c’est une phase souvent négligée. Elle doit permettre
       — de définir les objectifs de l’interview (Que veut-on apprendre ?).
       — d’identifier les parties prenantes à interviewer (Qui a les connais-
         sances nécessaires ?).
       — de rédiger une liste de questions adaptées au rôle de l’interviewé.
  2. la conduite de l’interview :
       — on commence par des questions générales pour mettre l’inter-
         viewé à l’aise.
       — puis on peut poser des questions ouvertes pour encourager des
         réponses détaillées (Quels sont les principaux défis que vous ren-
         contrez ?).
       — il ne faut pas hésiter à reformuler et résumer les réponses pour
         valider la compréhension.
  3. l’analyse des résultats :
       — il faut synthétiser les informations recueillies sous forme d’exi-
         gences claires.
       — il faut chercher à identifier les points communs et les divergences
         entre les différentes interviews.
       — il faut surtout assurer la cohérence des exigences avec les objec-
         tifs du projet.
   Supposons que nous développions un logiciel de gestion hospitalière.
Une interview avec un médecin pourrait inclure les questions suivantes :
40                                          CHAPITRE 2. ANALYSE DES BESOINS
 Exemple :
     — Quels sont les problèmes que vous rencontrez avec le système actuel ?
     — Quelles fonctionnalités vous feraient gagner du temps au quotidien ?
     — Comment gérez-vous actuellement les dossiers patients et quelles améliorations
       souhaiteriez-vous ?
     — Y a-t-il des contraintes réglementaires spécifiques à respecter ?


    Les interviews offrent plusieurs bénéfices clés. Tout d’abord, elles per-
mettent de recueillir des informations riches et précises. Contrairement à
d’autres méthodes, telles que les questionnaires, qui limitent souvent les ré-
ponses à des options prédéfinies, les interviews permettent aux interviewés
d’exprimer pleinement leurs idées et leurs besoins. Cette approche est par-
ticulièrement précieuse lorsqu’un projet implique des domaines complexes
où chaque détail peut influencer la conception du logiciel.
    Un autre avantage majeur est la possibilité d’adapter les questions en
temps réel. Lorsqu’un point intéressant est soulevé par l’interviewé, l’ana-
lyste peut approfondir le sujet immédiatement, ce qui favorise une meilleure
compréhension des enjeux. Cette flexibilité permet d’identifier des exigences
qui n’auraient peut-être pas émergé dans un questionnaire statique.
    Les interviews jouent également un rôle crucial dans l’établissement d’une
relation de confiance entre les parties prenantes et l’équipe de développe-
ment. En impliquant directement les utilisateurs finaux dans le processus
de définition des exigences, on favorise leur engagement dans le projet et
on réduit les risques de rejet du produit final.
    Enfin, elles permettent d’obtenir des retours qualitatifs sur les systèmes
existants. Un utilisateur expérimenté peut non seulement expliquer les fonc-
tionnalités nécessaires, mais aussi pointer du doigt les défauts d’une solu-
tion actuelle et proposer des pistes d’amélioration.
    Les limites des interviews sont également connus. L’un des principaux
inconvénients est leur coût en temps et en ressources. Conduire une série
d’entretiens individuels peut être chronophage, surtout si plusieurs parties
prenantes doivent être interrogées. De plus, l’analyse des réponses et leur
structuration en exigences claires nécessitent un travail supplémentaire.
    Une autre difficulté réside dans le risque de subjectivité. Les interviewés
peuvent exprimer des préférences personnelles qui ne reflètent pas néces-
2.3. PROCESSUS TRADITIONNEL DE L’ANALYSE DES BESOINS                         41
sairement les besoins réels du projet. Il est donc essentiel de recouper les
informations obtenues avec d’autres sources, comme des observations ter-
rain ou l’analyse de la documentation existante.
    Par ailleurs, certaines réponses peuvent être ambiguës ou incomplètes.
Un utilisateur peut avoir du mal à formuler ses besoins en termes techniques,
ce qui complique la formalisation des exigences. Dans ce cas, l’utilisation
d’exemples concrets ou de démonstrations peut aider à clarifier les attentes.
    Enfin, les interviews peuvent révéler des divergences entre différentes
parties prenantes. Un responsable métier et un utilisateur final peuvent avoir
des visions opposées sur une fonctionnalité, ce qui nécessite un arbitrage
lors de l’analyse des besoins.
    Des exemples plus complets de la procédure d’entretien se trouvent en
annexe A.1.


Apport des LLM pour assister à la gestion des interviews L’intelligence
artificielle, et plus précisément les modèles de langage comme ChatGPT, se
positionne comme un outil complémentaire efficace dans la conduite d’in-
terviews. Un de ses apports significatifs réside dans sa capacité à générer
des guides d’interview, proposant rapidement une liste de questions adap-
tées à un domaine spécifique, ce qui optimise la phase de préparation des
entretiens et assure une couverture exhaustive des sujets essentiels. Après
les entretiens, ces modèles peuvent prendre en charge la synthèse automa-
tique des réponses, en analysant les notes et les transcriptions pour dégager
les tendances principales et identifier les points clés, facilitant ainsi l’ana-
lyse des résultats et la prise de décision. Par ailleurs, pendant les entretiens
ou lors de l’examen des réponses, l’IA peut détecter les réponses floues ou
contradictoires, suggérer des questions de clarification, et ainsi affiner la
précision et la fiabilité des informations recueillies.
    Bien que les LLM ne remplacent pas les entretiens humains, ils peuvent
aider à structurer les questions et à accélérer l’analyse des résultats.


Interview avec un pompier Gestion des plannings en caserne

   Nous présentons ici un exemple d’entretien dans le cadre de l’analyse
d’un système de gestion des plannings d’une caserne de pompiers.
42                                           CHAPITRE 2. ANALYSE DES BESOINS
Contexte de l’interview L’objectif de cet entretien est de recueillir les be-
soins d’un pompier concernant la gestion des plannings en caserne. Actuel-
lement, les plannings sont gérés via un tableur Excel et un tableau blanc
dans la salle de repos, ce qui entraîne des erreurs, des oublis et un manque
de visibilité.
     Déroulement de l’entretien (généré par ChatGPT)

 Exemple :
 A:     Bonjour Commandant, merci de me recevoir. J’aimerais en savoir plus sur
        votre gestion des plannings, histoire qu’on puisse vous proposer quelque
        chose qui vous facilite vraiment la tâche.
 C:     Bonjour ! Ah oui, ce serait pas du luxe, parce qu’actuellement c’est le ba-
        zar. On a un tableau Excel qui fait le job, mais dès qu’il y a un changement
        de dernière minute, c’est la galère.
 A:     Comment ça se passe concrètement quand il y a un changement ?
 C:     Ben, imagine, un pompier tombe malade Il m’appelle, et là je dois trouver
        un remplaçant. Donc je prends mon téléphone, je checke dans mon ta-
        bleau qui est dispo, j’appelle, j’attends une réponse, et souvent ça prend
        du temps. Résultat, parfois on se retrouve en sous-effectif à un moment
        critique.
 A:     Donc idéalement, l’application devrait gérer ce genre d’imprévu toute
        seule, proposer automatiquement un remplaçant ?
 C:     Oui, exactement ! Si elle pouvait faire ça, franchement, on gagnerait un
        temps fou.
 A:     Et au niveau des horaires, comment ça fonctionne ?
 C:     On est sur un système de gardes de 24 heures. Un pompier travaille 24
        heures d’affilée, puis il a 48 heures de repos. C’est notre base, mais après,
        y’a des variations. On a aussi des équipes spécialisées, comme les plon-
        geurs, l’équipe GRIMP Ceux-là doivent être toujours disponibles en cas
        d’alerte.
 A:     Donc si je comprends bien, l’application devrait automatiser la planifica-
        tion des gardes en respectant ces cycles et en s’assurant qu’il y ait toujours
        des spécialistes de chaque catégorie ?
 C:     Oui, et qu’elle prévienne si on fait une erreur. Par exemple, si par accident
        je mets un pompier deux jours de suite, ou si j’oublie de mettre un plon-
        geur dans l’équipe de garde, ce serait bien que l’application me le signale.
 A:     On revient aux absences : aujourd’hui, un pompier vous appelle directe-
        ment ?
 C:     Oui, ou il m’envoie un message. Mais parfois, c’est au dernier moment, et
        ça complique tout.
2.3. PROCESSUS TRADITIONNEL DE L’ANALYSE DES BESOINS                                  43

 A:   Donc, si l’application permettait aux pompiers de déclarer leur absence
      en ligne, ça simplifierait la gestion ?
 C:   Oui, à condition que ça prévienne directement le chef de garde. Et encore
      mieux, si l’appli pouvait proposer automatiquement un remplaçant en
      fonction des disponibilités et du quota d’heures, ce serait parfait.
 A:   Ça éviterait les allers-retours, en gros.
 C:   C’est ça ! Parce que quand tu dois appeler trois ou quatre personnes avant
      de trouver quelqu’un, ça devient vite infernal.
 A:   Aujourd’hui, comment les pompiers sont-ils informés de leurs plan-
      nings ?
 C:   On affiche ça sur un tableau à la caserne, et on envoie parfois des SMS.
      Mais honnêtement, y’en a toujours un qui dit qu’il n’a pas vu ou qu’il a
      oublié
 A:   Donc des notifications automatiques sur leur téléphone ou par e-mail, ce
      serait utile ?
 C:   Oh oui, et pas juste pour le planning, mais aussi pour les changements
      de dernière minute. Si un gars est remplacé, il faut que tout le monde le
      sache, pas juste lui.
 A:   Donc une sorte de messagerie interne aussi ?
 C:   Oui, mais un truc simple. On n’a pas besoin d’un réseau social, juste un
      moyen clair et rapide pour communiquer entre nous.
 A:   Qui doit pouvoir modifier quoi dans l’application ?
 C:   Bonne question. Chaque pompier doit voir son propre planning, mais il
      ne doit pas pouvoir changer ses gardes lui-même. Il peut juste faire une
      demande d’échange qui sera validée par le chef de garde.
 A:   Et le chef de garde, lui, peut modifier le planning ?
 C:   Oui, mais pas n’importe comment. Il peut juste valider ou refuser les de-
      mandes de changement, pas modifier les gardes principales. Ça, c’est le
      rôle du commandement.
 A:   Donc on a trois niveaux d’accès :
      Pompiers → Consultation de leur planning, demande de changement.
      Chefs de garde → Validation des demandes, gestion des remplacements.
      Commandement → Modification globale des plannings.
 C:   Exactement.
 A:   Y’a-t-il des règles à respecter en termes de temps de travail ?
 C:   Ah oui, on a des limites très strictes. Un pompier ne peut pas dépasser 48
      heures de travail par semaine, et il doit avoir 11 heures de repos minimum
      entre deux services.
 A:   Donc l’application doit empêcher la création d’un planning non
      conforme ?
 C:   Oui, elle doit refuser une modification qui dépasse ces limites. Ça éviterait
      bien des erreurs.
44                                              CHAPITRE 2. ANALYSE DES BESOINS

  A:       Avant qu’on termine, y a-t-il d’autres éléments que vous auriez aimé men-
           tionner ?
  C:       Hmm Oui, j’y pense ! Est-ce que l’application pourrait générer automati-
           quement des rapports sur les heures travaillées par pompier, pour qu’on
           puisse les envoyer à l’administration sans tout recalculer à la main ?
  A:       Bonne idée ! Un tableau de bord qui récapitule les heures effectuées par
           pompier, avec export au format PDF ou Excel, ça pourrait simplifier votre
           suivi.
  C:       Exactement. Et aussi, si l’application pouvait prévoir les besoins en ef-
           fectifs pour les gros événements (ex. feux d’artifice du 14 juillet), ça nous
           aiderait beaucoup en amont.
  A:       Très bon point ! On peut ajouter une gestion des événements exception-
           nels, avec une estimation automatique du personnel nécessaire.
  C:       Ah ben là, on aurait vraiment un outil complet !


    Si cet entretien avait été enregistré, une transcription pourrait être rapi-
dement obtenue avec un outil comme Whisper 4 L’analyse de cet entretien
a été réalisé en quelques secondes par Google Gemini.

       Prompt :

       [Demande d’analyse] Est-ce que tu peux faire l’analyse de cet entretien et en ex-
       traire des besoins



       Resultat :
       Gemini
          — Gestion des imprévus :
              — Le Commandant a besoin d’une solution pour gérer rapidement et
                  efficacement les absences de dernière minute.
              — Besoin : L’application doit permettre aux pompiers de déclarer leurs
                  absences en ligne et proposer automatiquement un remplaçant en
                  fonction des disponibilités et des qualifications.
          — Planification des gardes :
              — Le Commandant doit gérer des cycles de garde complexes (24h de tra-
                  vail, 48h de repos) et s’assurer de la présence d’équipes spécialisées
                  (plongeurs, GRIMP).


     4. https://openai.com/index/whisper/
2.3. PROCESSUS TRADITIONNEL DE L’ANALYSE DES BESOINS                                   45

           — Besoin : L’application doit automatiser la planification des gardes en
             respectant ces cycles et en garantissant la disponibilité des spécia-
             listes.
     — Validation et contrôle :
           — Le Commandant souhaite éviter les erreurs de planification (ex : un
             pompier deux jours de suite, absence de plongeur).
           — Besoin : L’application doit intégrer des mécanismes de validation
             pour prévenir les erreurs et les non-conformités aux règles de temps
             de travail.
     — Communication :
           — Actuellement, l’information sur les plannings et les changements est
             transmise par affichage et SMS, ce qui n’est pas fiable.
           — Besoin : L’application doit permettre la diffusion de notifications au-
             tomatiques (e-mail, notifications sur smartphone) pour informer les
             pompiers du planning et de ses modifications.
     — Gestion des rôles et des accès :
           — Le Commandant a besoin d’un système qui respecte la hiérarchie et
             les responsabilités de chacun.
           — Besoin : L’application doit gérer différents niveaux d’accès :
                — Pompiers : consultation du planning, demande de changement.
                — Chefs de garde : validation des demandes, gestion des rempla-
                  cements.
                — Commandement : modification globale du planning.
     — Respect des règles de temps de travail :
           — Le Commandant doit respecter des limites strictes en termes de
             temps de travail (48h max par semaine, 11h de repos minimum).
           — Besoin : L’application doit empêcher la création de plannings non
             conformes à ces règles.
     — Génération de rapports :
           — Le Commandant doit fournir des rapports sur les heures travaillées à
             l’administration.
           — Besoin : L’application doit générer automatiquement des rapports
             sur les heures effectuées par pompier, exportables en PDF ou Excel.
     — Gestion des événements exceptionnels :
           — Le Commandant doit prévoir les besoins en effectifs pour les événe-
             ments importants.
46                                            CHAPITRE 2. ANALYSE DES BESOINS

               — Besoin : L’application doit permettre la gestion des événements ex-
                 ceptionnels, avec une estimation automatique du personnel néces-
                 saire.
     En résumé, l’application doit être :
        — Flexible et réactive : pour gérer les imprévus et les changements de der-
          nière minute.
        — Automatisée : pour faciliter la planification et la gestion des gardes.
        — Fiable : pour éviter les erreurs et garantir le respect des règles.
        — Communicante : pour informer efficacement les pompiers.
        — Ergonomique : pour être facile à utiliser par tous.
        — Conforme aux réglementations : en matière de temps de travail et de sé-
          curité des données.


    Cette analyse réalisée de façon automatique permet de mettre en évi-
dence les principaux enjeux de l’application à développer et de mettre en
forme les besoins. Il faudra tout de même relire l’ensemble des entretiens
pour vérifier que les besoins sont bien issus de l’entretien et qu’ils reflètent
ce qui a été demandé. Les risques d’hallucination existent comme les risques
d’oublis ou de mauvaises interprétations.
    Il faut noter que cette étape peut poser des problèmes de confidentialité,
les données de l’entretien étant transmises à Google ou à d’autres LLM. Cette
autre tentative a été réalisée avec un service local en utilisant un modèle
disponible, llama3.1:8b

     Resultat :
     llama3.1:8b L’analyse de cet entretien permet d’extraire les besoins suivants pour
     la création d’une application de gestion des plannings pour les pompiers :
         1. Automatisation de la planification : L’application devrait être capable de
            gérer les changements de dernière minute, proposer automatiquement un
            remplaçant en fonction des disponibilités et du quota d’heures.
         2. Gestion des horaires : L’application doit respecter les cycles de travail (24
            heures de travail + 48 heures de repos) et assurer qu’il y a toujours des spé-
            cialistes de chaque catégorie dans l’équipe de garde.
         3. Prévention d’erreurs : L’application devrait prévenir si un pompier est mis
            deux jours de suite ou si un plongeur n’est pas présent dans l’équipe de
2.3. PROCESSUS TRADITIONNEL DE L’ANALYSE DES BESOINS                                      47

          garde.
       4. Déclaration des absences en ligne : Les pompiers doivent pouvoir déclarer
          leur absence en ligne pour simplifier la gestion et permettre aux chefs de
          garde de recevoir les notifications directement.
       5. Notifications automatiques : Des notifications automatiques doivent être
          envoyées sur les téléphones ou par e-mail pour les changements de dernière
          minute et les modifications des plannings.
       6. Messagerie interne : Une messagerie interne devrait être mise en place pour
          communiquer entre les pompiers, avec la possibilité d’envoyer des mes-
          sages aux chefs de garde ou au commandement.
       7. Contrôle des accès : Il doit y avoir trois niveaux d’accès :
             — Pompiers : Consultation de leur planning et demande de change-
               ment.
             — Chefs de garde : Validation des demandes, gestion des remplace-
               ments.
             — Commandement : Modification globale des plannings.
       8. Règles sur le temps de travail : L’application doit empêcher la création d’un
          planning non conforme aux limites de temps de travail (48 heures de travail
          par semaine et 11 heures de repos minimum entre deux services).
       9. Génération de rapports : L’application devrait générer automatiquement
          des rapports sur les heures travaillées par pompier pour envoyer à l’admi-
          nistration sans avoir à recalculer manuellement.
      10. Prévision des besoins en effectifs : Une gestion des événements exception-
          nels avec estimation automatique du personnel nécessaire pourrait aider
          dans la préparation.


    Cette analyse a été réalisé sur des serveurs s’exécutant localement en
respectant la confidentialité de l’entretien. Elle n’est pas aussi précise mais
contient les éléments les plus importants de l’entretien.


Les Questionnaires pour la Collecte des Exigences

    Un questionnaire est un ensemble de questions écrites conçu pour re-
cueillir des informations auprès d’un large éventail de répondants. En in-
génierie logicielle, il permet d’obtenir une vue d’ensemble des besoins, at-
tentes et contraintes des parties prenantes, en particulier lorsque le nombre
d’interviewés est trop important pour mener des entretiens individuels [29].
48                                     CHAPITRE 2. ANALYSE DES BESOINS
   L’objectif principal d’un questionnaire est de standardiser la collecte de
données en permettant aux participants d’exprimer leurs besoins et leurs
préférences de manière structurée et quantifiable. Il est particulièrement
adapté aux situations suivantes :
     — Lorsque les parties prenantes sont nombreuses et dispersées géogra-
       phiquement.
     — Pour obtenir des tendances générales sur les attentes des utilisateurs.
     — Lorsqu’un entretien individuel est difficile à organiser.
     — Pour compléter les interviews en validant certaines hypothèses auprès
       d’un plus large public.
Les questionnaires permettent de collecter un grand volume de données
en peu de temps. Ils permettent la collecte d’informations structurées, fa-
cilitant l’analyse statistique. Ils peuvent être anonymes et réduisent ainsi
le biais des réponses. Ils sont considérés parfois comme moins coûteux et
chronophage que les entretiens individuels. En revanche, les réponses sont
moins détaillées et le taux de réponses peut être faible. Il faut également faire
attention au biais de formulation si les questions sont mal posées.
     Un bon questionnaire doit suivre une structure claire et logique. L’intro-
duction doit expliquer :
     — Le but du questionnaire (ex. : "Nous développons une application pour
       améliorer la gestion des plannings des pompiers et nous aimerions re-
       cueillir votre avis.").
     — La durée estimée pour répondre (ex. : "Cela prendra environ 5 minutes.").
     — L’assurance que les réponses seront confidentielles.
   Des questions doivent permettre de récolter des informations sur les
participants. Ces questions permettent de segmenter les réponses selon leur
profil :
     — "Depuis combien de temps travaillez-vous comme pompier ?" (Réponse
       à choix : <1 an, 1-5 ans, 5-10 ans, +10 ans).
     — "À quelle fréquence consultez-vous votre planning ?" (Tous les jours,
       Quelques fois par semaine, Rarement).
2.3. PROCESSUS TRADITIONNEL DE L’ANALYSE DES BESOINS                       49
    On peut ensuite les interroger sur les outils qu’ils utilisent, dans notre
cas, leur façon de gérer leur planning. Il est important d’essayer d’avoir une
connaissance précise des pratiques courantes des futurs utilisateurs.
  — "Quels outils utilisez-vous actuellement pour consulter votre planning ?"
    (Tableau papier, Excel, Application mobile, Autre).
  — "Avez-vous déjà rencontré des erreurs dans votre planning ?" (Oui, Non).
  — "Si oui, quel type d’erreur ?" (Réponse ouverte).
    Ensuite on pourra les interroger sur la nouvelle application à développer
en essayant d’identifier les fonctionnalités dont ils ont le plus besoin.
  — "Quelles fonctionnalités aimeriez-vous voir dans un nouveau système
    de gestion des plannings ?" (Accès mobile, Notifications automatiques,
    Gestion des remplacements, Historique des modifications).
  — "Quelle importance accordez-vous à la facilité d’utilisation ?" (Échelle
    de 1 à 5).
    Il est important de finir par des questions ouvertes permettant aux par-
ticipants de compléter le questionnaire par leur propre réflexion. Ces ques-
tions pourront être analysées selon une méthode qualitative ou à l’aide d’un
LLM qui pourra en faire la synthèse.
  — "Avez-vous des suggestions ou remarques supplémentaires ?" (Réponse
    ouverte).
  — "Seriez-vous intéressé pour tester un prototype du nouvel outil ?" (Oui,
    Non).
   Les modèles de langage (LLM) comme ChatGPT peuvent être utilisés
pour :
  — Générer automatiquement des questions adaptées au contexte du pro-
    jet.
  — Optimiser la formulation des questions pour éviter les biais.
  — Analyser les réponses et en dégager des tendances principales.
   On peut directement tenter de générer un questionnaire :
50                                           CHAPITRE 2. ANALYSE DES BESOINS
     Prompt :

     Génère un questionnaire pour analyser les besoins des pompiers concernant un
     logiciel de gestion des plannings.


     Il est possible également de demander à un LLM d’analyser les réponses.

     Prompt :

     Analyse les réponses suivantes et identifie les tendances majeures : [copie des ré-
     ponses].


    L’annexe A.3 fournit un exemple de questionnaire et d’analyse des résul-
tats qui peut être réalisée à partir des réponses à ce questionnaire. Les deux
ont été générés par un LLM.
    Un LLM peut également aider à corriger des questions qui pourraient
être biaisée

     Prompt :

     analyse les biais de cette question et propose une alternative : Pensez-vous que
     notre nouvelle application mobile ultra-performante de gestion de plannings amé-
     liorerait considérablement votre quotidien ?


     Resultat :
     Gemini 2.0 : Cette question contient plusieurs biais qui influencent la réponse du
     participant :
        — Biais de formulation positive : L’expression "ultra-performante" induit
          que l’application est déjà excellente, ce qui influence inconsciemment la
          perception du répondant.
        — Biais d’attente : L’affirmation "améliorerait considérablement votre quoti-
          dien" suppose un bénéfice important, empêchant une réponse totalement
          neutre.
        — Manque de neutralité dans les options de réponse : La question oriente
          les participants vers une réponse positive, réduisant la possibilité d’une cri-
          tique ou d’une nuance.
2.3. PROCESSUS TRADITIONNEL DE L’ANALYSE DES BESOINS                                    51

    Version corrigée pour éviter le biais
    "Dans quelle mesure pensez-vous qu’une application numérique de gestion des plan-
    nings pourrait améliorer votre organisation quotidienne ?"
    Cette version est plus appropriée car :
        — Elle utilise un langage neutre sans supposer d’efficacité préalable.
        — Elle laisse plus de liberté au participant pour exprimer un avis nuancé.
        — Elle propose des réponses équilibrées couvrant toutes les possibilités :
                              Note Évaluation
                                1     Pas du tout utile
                                2     Peu utile
                                3     Moyennement utile
                                4     Très utile
                                5     Indispensable
                  Conseils pour éviter les biais dans un questionnaire
        — Utiliser un langage neutre et objectif (éviter les superlatifs).
        — Éviter les questions suggestives qui influencent la réponse.
        — Proposer des réponses équilibrées couvrant toutes les possibilités.
        — Poser des questions ouvertes en complément pour recueillir des avis non
          biaisés.


     Les questionnaires sont une méthode précieuse pour obtenir une vue
d’ensemble des besoins des utilisateurs. Bien conçus, ils permettent de quan-
tifier les attentes et d’identifier les tendances générales qui orienteront la
conception du logiciel. Toutefois, leur efficacité repose sur une rédaction
soignée et une bonne analyse des réponses.


2.3.3    Analyse des Systèmes Existants
    L’analyse des systèmes existants consiste à examiner les solutions actuel-
lement utilisées par les utilisateurs pour identifier ce qui fonctionne bien, ce
qui pose problème et ce qui peut être amélioré ou automatisé.
    L’objectif est d’éviter de réinventer la roue et de capitaliser sur l’expé-
rience utilisateur en identifiant ce qui est réellement nécessaire. Cette dé-
marche permet également de réduire les risques liés à l’acceptabilité du nou-
veau système.
    Les bénéfices de cette analyse incluent [27] :
52                                    CHAPITRE 2. ANALYSE DES BESOINS
   — l’identification des fonctionnalités essentielles : Permet de savoir quelles
        sont les fonctionnalités les plus utilisées et donc prioritaires. Le nou-
        veau système devra avoir au moins le même niveau de fonctionnalités.
   — La détection des points faibles : Permet d’éviter de reproduire les er-
        reurs du système actuel.
   — La compréhension des habitudes des utilisateurs : Un nouvel outil sera
        mieux accepté s’il respecte les usages et les pratiques déjà ancrées.
   — La facilitation de la migration : En analysant le système existant, on
        peut planifier une transition plus fluide.
     Il existe plusieurs approches pour analyser un système en place. L’ob-
servation directe où l’analyste assiste en temps réel aux interactions des uti-
lisateurs avec le système actuel. Elle permet d’identifier les habitudes de
travail, les détours et les limitations non exprimées. Par exemple on peut
observer comment les pompiers consultent leur planning sur un tableau
blanc et notent manuellement leurs absences. L’étude de la documentation
existante permet de comprendre les fonctionnalités disponibles. Il faut éga-
lement vérifier si la documentation reflète bien l’usage réel. On peut par
exemple étudier les manuels d’un logiciel de planning utilisé par d’autres
casernes.
     On peut également conduire des entretiens avec les utilisateurs pour
recueillir leur avis sur les forces et faiblesses du système et confirmer be-
soins d’amélioration exprimés. On peut par exemple demander aux pom-
piers quels sont les principaux problèmes rencontrés avec le système de ges-
tion actuel.
     L’analyse des tickets de support et incidents est également une bonne
façon pour détecter les problèmes fréquemment rencontrés par les utilisa-
teurs. Par exemple, une analyse des rapports d’incident peut révéler des er-
reurs récurrentes dans l’affectation des astreintes.
     L’analyse des systèmes existants peut être grandement facilitée par l’uti-
lisation de divers outils spécialisés. En premier lieu, les diagrammes UML,
tels que les diagrammes de cas d’utilisation ou de séquence, se révèlent par-
ticulièrement utiles pour cartographier les fonctionnalités du système et com-
prendre ses interactions. Deuxièmement, les outils d’enregistrement des in-
teractions, comme les keyloggers ou les logs système, permettent de détec-
ter les actions courantes et les habitudes d’utilisation des utilisateurs. Enfin,
2.3. PROCESSUS TRADITIONNEL DE L’ANALYSE DES BESOINS                                    53
l’analyse de données via des outils d’intelligence métier (BI) offre une pers-
pective précieuse sur l’usage réel des fonctionnalités, permettant de mieux
comprendre les tendances et les comportements des utilisateurs.

Étude de cas : Analyse d’un système de gestion des plannings en caserne
(générée par ChatGPT)

    Nous appliquons ici l’analyse des systèmes existants à un logiciel de ges-
tion des plannings utilisé dans une caserne de pompiers.

 Exemple :
 1. Contexte du système analysé Le système en place repose sur une combinaison de :
     — Un tableau blanc physique pour l’affichage du planning hebdomadaire.
     — Un fichier Excel partagé pour gérer les astreintes.
     — Un groupe WhatsApp utilisé pour signaler des changements de dernière minute.
 2. Méthodologie d’analyse Nous avons combiné plusieurs méthodes :
     — Observation : Analyse de l’utilisation du tableau blanc et des fichiers Excel.
     — Entretiens : Recueil des avis des pompiers et officiers responsables des plan-
       nings.
     — Analyse des erreurs : Identification des problèmes récurrents dans l’attribution
       des astreintes.
 3. Résultats de l’analyse
     — Forces du système actuel :
           — Facilité d’accès immédiate au tableau blanc.
           — Utilisation simple et rapide pour les pompiers habitués au format papier.
     — Limitations et problèmes identifiés :
           — Erreurs fréquentes : Des pompiers ne sont pas informés des mises à jour
             du planning.
           — Manque d’accessibilité : Impossible de consulter son planning à distance.
           — Affectations non optimisées : Difficulté à équilibrer les équipes en fonc-
             tion des compétences.
           — Gestion manuelle des absences : Aucun mécanisme automatisé pour si-
             gnaler une absence et trouver un remplaçant.
     — Opportunités d’amélioration :
           — Mise en place d’un système centralisé accessible à distance.
54                                            CHAPITRE 2. ANALYSE DES BESOINS

            — Notifications automatiques en cas de modification du planning.
            — Gestion dynamique des absences avec remplacement automatisé.
            — Interface simple inspirée du tableau blanc existant pour une adoption
              plus rapide.
  L’analyse du système actuel a révélé des points forts, mais aussi plusieurs problèmes
  critiques nuisant à l’efficacité de la gestion des plannings. Ces observations serviront de
  base pour définir les exigences du nouveau logiciel et garantir une adoption réussie par
  les utilisateurs.



2.3.4     Exploitation de la Documentation Existante pour l’Analyse
          des Exigences
     L’exploitation de la documentation existante est une méthode essentielle
pour analyser les systèmes en place au sein d’une organisation. Elle consiste
à examiner les documents disponibles afin de comprendre en profondeur
les fonctionnalités et les contraintes du système actuel, d’identifier les be-
soins des utilisateurs tels qu’ils ont été exprimés dans des rapports ou spéci-
fications antérieurs, de détecter les problèmes récurrents et les limitations
qui ont été documentées, et d’accélérer la formalisation des exigences en
s’appuyant sur des informations déjà collectées. L’avantage principal de cette
approche est qu’elle offre des données factuelles et objectives, réduisant la
dépendance aux seuls retours des utilisateurs, qui peuvent être sujets à des
biais ou à des informations incomplètes.
     Divers types de documents peuvent être exploités en fonction des be-
soins du projet. Parmi eux, les spécifications fonctionnelles et les cahiers des
charges définissent les exigences officielles des systèmes précédents, tandis
que les guides utilisateurs et les manuels techniques permettent de com-
prendre comment le système est censé être utilisé. Les rapports d’incidents
et les tickets de support révèlent les problèmes fréquemment rencontrés par
les utilisateurs, tandis que les procédures internes décrivent les processus
métier et les règles à respecter. Les logs et les historiques d’utilisation in-
diquent quelles fonctionnalités sont réellement utilisées et de quelle ma-
nière, et les retours d’audits et les revues de performance mettent en avant
les points forts et les faiblesses du système en place.
     Pour extraire des exigences utiles à partir des documents existants, plu-
2.3. PROCESSUS TRADITIONNEL DE L’ANALYSE DES BESOINS                                    55
sieurs méthodes peuvent être employées :
    Chaque document est lu en détail et résumé sous forme de fiches syn-
thétiques mentionnant :
  — les exigences déjà formalisées.
  — les problèmes relevés et les limitations connues.
  — les recommandations ou évolutions proposées.
   Les tickets de support et les rapports d’incidents peuvent être examinés
pour identifier :
  — les problèmes les plus fréquents.
  — les fonctionnalités posant le plus de difficultés aux utilisateurs.
  — les solutions demandées ou les améliorations proposées.
    Une analyse comparative est réalisée entre ce qui est documenté et ce
qui est réellement pratiqué par les utilisateurs.
    Les LLM peuvent évidemment être utilisés pour extraire automatique-
ment les exigences mentionnées dans les documents ou identifier des ten-
dances récurrentes dans les rapports d’incidents. Cela peut être particuliè-
rement efficace en particulier dans les cas où la quantité d’informations à
analyser est très importante.
    Voici un exemple fictif d’analyse de document.
   Prompt :

   Analyse le document suivant et identifie les exigences fonctionnelles et non fonc-
   tionnelles [Copie du document ici]


   Resultat :
   ans le cadre de notre projet de refonte du système de gestion des plannings des
   pompiers, nous avons analysé plusieurs documents internes pour mieux com-
   prendre les enjeux.
   Documents analysés :
      — Manuel utilisateur du planning actuel (format Excel partagé).
      — Rapports d’incidents des 12 derniers mois.
      — Procédures officielles de gestion des astreintes et remplacements.
56                                           CHAPITRE 2. ANALYSE DES BESOINS

         — Retours d’audits sur l’efficacité du système actuel.
      Synthèse des résultats :
         — Forces du système actuel :
               — Facilité de mise à jour rapide par un responsable.
               — Accès universel via un fichier partagé.
         — Limitations et problèmes identifiés :
               — Erreurs de saisie fréquentes (absence de validation automatique).
               — Mises à jour non synchronisées, causant des conflits d’affectation.
               — Difficulté d’accès à distance : Nécessité d’être connecté au réseau
                 interne.
               — Manque d’alertes automatiques en cas de changement.
         — Recommandations et opportunités d’amélioration :
               — Développement d’un système centralisé et accessible en ligne.
               — Automatisation des alertes et notifications pour éviter les conflits.
               — Mise en place d’une validation automatique pour réduire les erreurs
                 humaines.
               — Intégration avec le système d’alerte d’intervention pour gérer les
                 disponibilités en temps réel.


   L’analyse des documents existants permet d’identifier des problèmes ré-
currents et d’orienter la définition des exigences du nouveau système. Cette
méthode, combinée aux interviews et aux questionnaires, offre une vision
complète des besoins réels des utilisateurs.


2.3.5      Conclusion
    L’analyse des besoins est une étape cruciale dans tout projet de dévelop-
pement logiciel, car elle permet de comprendre, structurer et formaliser les
attentes des utilisateurs et des parties prenantes. Les méthodes classiques
utilisées pour cette analyse offrent des approches complémentaires qui ga-
rantissent une collecte d’informations pertinente et exploitable.
    Parmi ces méthodes, nous avons exploré :
     — les entretiens : Ils permettent d’obtenir des retours directs des utilisa-
       teurs et de comprendre leurs contraintes et attentes spécifiques.
2.4. LA DOCUMENTATION DES EXIGENCES                                        57
  — les observations des outils existants : Elles offrent une vision réaliste
    des processus existants et des difficultés rencontrées.
  — les questionnaires et sondages : Ils permettent d’obtenir des données
    quantitatives et qualitatives auprès d’un grand nombre d’utilisateurs.
  — l’analyse documentaire : L’examen des processus et des outils existants
    aide à identifier les points à améliorer et les exigences réglementaires
    à respecter.
    L’efficacité de l’analyse repose sur un équilibre entre ces différentes mé-
thodes, adaptées au contexte du projet et aux profils des parties prenantes.
Une bonne analyse des besoins permet d’éviter les erreurs coûteuses en phase
de développement et d’assurer que la solution finale réponde réellement aux
attentes des utilisateurs. En combinant rigueur méthodologique et écoute
active, on maximise les chances de concevoir un système fonctionnel, effi-
cace et adapté aux contraintes du domaine.
    Dans d’autres situations, en particulier lorsqu’on édite un logiciel, on
pourra utiliser d’autres techniques comme des brainstorming, des focus group
ou l’analyse d’avis sur des forums et de la concurrence pour décider des
fonctions à développer et de la "roadmap" du produit en développement.
    En attendant, lorsque les besoins ont été identifiés, il faut les mettre en
forme dans un document de spécification.


2.4    La documentation des Exigences
    La documentation des exigences constitue un processus essentiel pour
formaliser, organiser et structurer les besoins d’un projet, offrant une mul-
titude d’avantages cruciaux. Une documentation bien réalisée garantit une
compréhension commune entre toutes les parties prenantes, éliminant les
malentendus et favorisant une vision partagée du projet. Elle prévient les
ambiguïtés et les interprétations incorrectes, assurant que les besoins sont
compris de manière uniforme. De plus, elle sert de référence contractuelle
solide entre l’équipe de projet et les clients, définissant clairement les li-
vrables et les attentes. La traçabilité des exigences tout au long du cycle de
développement est assurée, permettant de suivre les modifications et de ga-
rantir que toutes les exigences sont prises en compte. Enfin, la validation
58                                     CHAPITRE 2. ANALYSE DES BESOINS
et la vérification des exigences sont grandement facilitées, permettant de
s’assurer que le produit final répond aux besoins initiaux. Il existe plusieurs
manières de formaliser les exigences, en fonction du type de projet et des
besoins des parties prenantes.
    Ce peut être sous la forme d’un cahier des charges fonctionnels. C’est un
document détaillant les besoins du client et les fonctionnalités attendues. Il
décrit ce que doit faire le système, sans entrer dans les aspects techniques.
Il peut avoir la forme suivante
     1. Contexte du projet
     2. Objectifs et périmètre
     3. Acteurs et parties prenantes
     4. Fonctionnalités attendues
     5. Contraintes et règles métier
     6. Critères d’acceptation
    On peut le trouver également sous la forme de Spécifications fonction-
nelles détaillées (SFD) Elles décrivent en écrit en détail les fonctionnalités
du système sous forme de cas d’utilisation. Elles peuvent inclure des dia-
grammes UML pour modéliser les interactions et fournir des exemples de
scénarios d’utilisation.
    Dans une approche agile on trouvera les exigences décrites sous forme
de user stories. Le format utilisé dans les méthodes agiles pour exprimer les
besoins est un langage simple, par exemple :
       "En tant que pompier, je veux consulter mon planning sur mon
       mobile afin de savoir quelles sont mes astreintes."
    Elles sont souvent complétées par des critères d’acceptation pour définir
les conditions de validation.
    Il est également possible de produire des documents d’analyse en grâce
à des diagrammes UML. Les diagrammes de cas d’utilisation permettent
de décrire comment les utilisateurs interagissent avec le système. Les dia-
grammes de classes décrivent la structure des données ou le modèle concep-
tuel de l’application. Des diagrammes de séquence permettent d’illustrer
l’ordre des interactions. En général, des diagrammes UML sont plutôt uti-
lisés en complément de documents en langage naturel.
2.4. LA DOCUMENTATION DES EXIGENCES                                          59
    Nous allons maintenant regarder ce que doit contenir la documentation
qui contiendra l’ensemble des exigences.


2.4.1   Production de la documentation des exigences
     Lors de la rédaction d’une documentation des exigences, il est essen-
tiel de s’assurer que chaque exigence possède certaines propriétés afin de
garantir sa clarté, sa cohérence et sa facilité de mise en uvre. Voici les pro-
priétés clés des exigences :
1. Clarté et non-ambiguïté :
      — L’exigence doit être formulée de manière précise et sans ambiguïté,
          afin d’éviter toute interprétation erronée.
      — Le langage utilisé doit être simple et compréhensible par toutes les
          parties prenantes.
2. Complétude :
      — L’exigence doit décrire toutes les conditions et les fonctionnalités
          nécessaires pour atteindre l’objectif souhaité.
      — Elle doit inclure tous les détails pertinents, tels que les données, les
          interfaces et les contraintes.
3. Cohérence :
      — L’ensemble des exigences doit être cohérent et ne pas contenir de
          contradictions.
      — Les exigences doivent être compatibles entre elles et avec les autres
          documents du projet.
4. Atomicité :
      — Chaque exigence doit représenter une seule unité de fonctionnalité
          ou de qualité.
      — Elle ne doit pas être décomposée en plusieurs exigences plus petites
          pour faciliter la traceabilité et les tests.
5. Traçabilité :
      — Chaque exigence doit être identifiable de manière unique et pou-
          voir être suivie tout au long du cycle de vie du projet.
      — La traçabilité permet de vérifier que toutes les exigences sont prises
          en compte lors de la conception, du développement et des tests.
6. Vérifiabilité et testabilité :
60                                    CHAPITRE 2. ANALYSE DES BESOINS
      — L’exigence doit être formulée de manière à pouvoir être vérifiée et
          testée.
      — Il doit être possible de déterminer si l’exigence est satisfaite ou non.
7. Réalisabilité :
      — L’exigence doit être techniquement réalisable dans les contraintes
          du projet.
      — Il est important de s’assurer que les ressources et les technologies
          nécessaires sont disponibles.
8. Nécessité :
      — Chaque exigence doit être justifiée et apporter une valeur ajoutée
          au projet.
      — Il est important d’éviter les exigences superflues ou inutiles.
9. Priorisation :
      — Les exigences doivent être priorisées en fonction de leur importance
          et de leur impact sur le projet.
      — La priorisation permet de gérer les contraintes de temps et de res-
          sources.
     En respectant ces propriétés, on s’assure que les exigences sont bien dé-
finies et qu’elles contribuent à la réussite du projet. Les besoins identifiés
à l’étape précédente vont pouvoir être mis en forme à destination des dif-
férentes partie prenantes du projet, en particulier des commanditaires et
également des développeurs pour qui se sera le document de référence.


2.4.2   La spécification fonctionnelle détaillée
     Une spécification fonctionnelle détaillée (SFD) est un document clé dans
le développement d’un logiciel. Il sert de référence commune entre les équipes
métier, les développeurs, les testeurs et les autres parties prenantes du pro-
jet. Son objectif principal est de décrire en détail ce que doit faire le sys-
tème, sans imposer de solution technique, afin d’assurer une compréhen-
sion claire et partagée des exigences.
     Une SFD joue plusieurs rôles essentiels dans un projet : Elle clarifie les
exigences. Elle traduit les besoins métiers en exigences précises et compré-
hensibles, éliminant les ambiguïtés qui pourraient ralentir ou compromettre
le développement. Elle garantit que toutes les parties prenantes (clients, uti-
2.4. LA DOCUMENTATION DES EXIGENCES                                                     61
lisateurs, développeurs, testeurs) ont une vision commune du produit à conce-
voir. Elle délimite ce que le système fera et ce qu’il ne fera pas, permettant
d’éviter les dérives fonctionnelles (scope creep).
     Elle facilite le développement. Les développeurs s’appuient sur la SFD
pour savoir quoi coder, sans devoir interpréter des besoins flous ou incom-
plets. Elle va permettre une validation et des tests efficaces. Elle définit ainsi
des critères d’acceptation permettant de tester objectivement si le logiciel
répond aux exigences définies. Elle pourra servir de base à la documentation
Elle peut être utilisée pour rédiger des guides utilisateurs ou des supports de
formation.
     En annexe ?? se trouve un modèle pour l’écriture d’une spécification dé-
taillée. Elle est inspirée du modèle défini par IEEE[12].

Besoins fonctionnels
     Nous présentons ci-dessous plusieurs exemples de besoins fonctionnels
détaillés appliqués au système de gestion des plannings en caserne.
     Ce premier besoin est un besoin simple décrivant une fonctionnalité
pour les pompiers. Dans ce modèle, des préconditions sont précisées pour
son exécution. C’est souvent là qu’on trouve les conditions d’accès à la fonc-
tion. Ensuite, la description comprend une description de la fonction dans
des conditions normales, puis le comportement attendu dans des situations
anormales. Il contient aussi les critères qui permettront de valider la mise en
oeuvre du besoin à la fin du projet.
     On pourra noter que les besoins sont numérotés pour faciliter la tracea-
bilité de leur mise en oeuvre.

  Exemple :
  SFD-001 : Consultation du planning
  Nom de la fonctionnalité : Consultation du planning des pompiers
  Description : Permet aux pompiers de consulter leur planning en ligne via une interface
  web et mobile.
  Acteurs concernés : Pompier, Responsable de garde
  Préconditions :
     — L’utilisateur doit être authentifié.
     — Le planning doit avoir été défini au préalable par le responsable de garde.
62                                             CHAPITRE 2. ANALYSE DES BESOINS

 Scénario principal :
     1. L’utilisateur accède à l’application et se connecte.
     2. Il navigue vers l’onglet "Planning".
     3. Il visualise son planning pour la semaine en cours.
     4. Il peut basculer sur les semaines suivantes ou précédentes.
 Exceptions et erreurs :
     — Si le serveur est indisponible, un message d’erreur est affiché.
     — Si l’utilisateur n’a pas de planning défini, un message "Aucun planning dispo-
       nible" s’affiche.
 Critères d’acceptation :
     — L’utilisateur peut voir son planning sans erreur.
     — Les informations affichées sont exactes et mises à jour.
     — La navigation entre les semaines fonctionne correctement.


    Ce deuxième exemple concerne la gestion des notifications. Il peut arri-
ver que ce besoin ne soit qu’une conséquence d’un besoin plus général.

 Exemple :
 SFD-002 : Notification en cas de modification du planning
 ID de la spécification : SFD-002
 Nom de la fonctionnalité : Notification des modifications du planning
 Description : Envoie automatiquement une notification à un pompier lorsqu’un chan-
 gement est effectué sur son planning.
 Acteurs concernés : Pompier, Responsable de garde
 Préconditions :
    — Le pompier a activé les notifications dans ses paramètres.
     — Une modification du planning a été réalisée par le responsable.
 Scénario principal :
     1. Le responsable de garde modifie le planning d’un pompier.
     2. Une notification est automatiquement envoyée au pompier concerné.
     3. Le pompier reçoit une alerte sur son téléphone et/ou par e-mail.
     4. Il consulte les modifications via l’application.
 Exceptions et erreurs :
     — Si le pompier n’a pas activé les notifications, aucune alerte n’est envoyée.
2.4. LA DOCUMENTATION DES EXIGENCES                                                        63

    — En cas de problème réseau, la notification est mise en file d’attente et envoyée
      dès que possible.
 Critères d’acceptation :
    — Une notification est envoyée dès qu’une modification est effectuée.
    — Le pompier peut consulter les changements en un clic.
    — L’alerte est claire et compréhensible.


    Chaque besoin doit être décrit de la façon la plus précise possible. Cela
permettra au développeur de savoir précisément comment développer chaque
fonctionnalité. Cela servira aussi de référence pour la validation du produit
à la réception et pour la réalisation de tests.

 Exemple :
 SFD-003 : Signalement d’une absence et demande de remplace-
 ment
 ID de la spécification : SFD-003
 Nom de la fonctionnalité : Signalement d’une absence et proposition de remplaçant
 Description : Permet à un pompier d’indiquer qu’il est indisponible et de proposer un
 collègue pour le remplacer.
 Acteurs concernés : Pompier, Responsable de garde
 Préconditions :
     — Le pompier doit être authentifié.
    — Le pompier doit avoir une astreinte planifiée.
 Scénario principal :
     1. L’utilisateur accède à l’application et sélectionne une date où il est indisponible.
     2. Il choisit un collègue disponible dans la liste proposée.
     3. Une demande de remplacement est envoyée au responsable de garde.
     4. Le responsable valide ou rejette la demande.
     5. Si la demande est validée, le planning est automatiquement mis à jour.
 Exceptions et erreurs :
    — Si aucun remplaçant n’est disponible, l’utilisateur reçoit une alerte.
    — Si le responsable rejette la demande, le pompier en est informé et doit trouver
      une autre solution.
 Critères d’acceptation :
    — Le pompier peut soumettre une demande en moins de 3 clics.
64                                          CHAPITRE 2. ANALYSE DES BESOINS

     — Le responsable reçoit une alerte dès qu’une demande est soumise.
     — Le planning est automatiquement mis à jour après validation.



Besoins non fonctionnels détaillés

     Comme nous l’avons vu précédemment, un besoin non fonctionnel dé-
crit une contrainte ou une caractéristique qualitative du système. Contraire-
ment aux besoins fonctionnels, il ne concerne pas directement les fonction-
nalités du logiciel mais définit les performances, la sécurité, la compatibilité
ou l’ergonomie.
     Les besoins non fonctionnels doivent être précis, mesurables et véri-
fiables afin de garantir leur bonne mise en uvre et validation. Ci-dessous,
nous présentons un exemple détaillé. Les trois exemples suivant concerne
chacun une dimension différente. On peut voir qu’ils fournissent tous des
éléments mesurables ou au moins vérifiables.

  Exemple :
  BNF-001 : Performance du chargement des pages
  Identifiant : BNF-001
  Besoin : Performance du système
  Catégorie : Performance
  Description : L’application doit garantir un temps de réponse optimisé pour assurer
  une bonne expérience utilisateur.
  Critères de satisfaction :
     — La page d’accueil doit s’afficher en moins de 2 secondes après l’authentification,
       sous une charge de 1000 utilisateurs simultanés.
     — Toute autre page doit se charger en moins de 1,5 seconde dans 95% des cas.
     — La requête la plus longue ne doit pas excéder 3 secondes.
  Méthode de validation :
     — Mesure des performances avec l’outil Google Lighthouse.
     — Exécution de tests de charge avec JMeter sur l’environnement de préproduction.
  Plan d’action en cas d’échec :
     — Mise en cache des pages les plus lourdes.
     — Optimisation des requêtes SQL et activation du CDN.
2.4. LA DOCUMENTATION DES EXIGENCES                                                       65
 Exemple :
 Besoin BNF-002 : Sécurité des Données
 Identifiant : BNF-002
 Besoin : Sécurité des données
 Catégorie : Sécurité
 Description : Protection des données utilisateur contre toute attaque ou fuite d’infor-
 mation.
 Critères de satisfaction :
     — Les mots de passe doivent être stockés sous forme de hachage avec bcrypt.
     — Toute communication entre le client et le serveur doit être chiffrée en TLS 1.3.
     — Après 5 tentatives de connexion échouées, le compte doit être verrouillé pen-
       dant 10 minutes.




 Exemple :
 Besoin BNF-003 : Compatibilité Multiplateforme
 Identifiant : BNF-003
 Besoin : Compatibilité multiplateforme
 Catégorie : Compatibilité
 Description : Assurer que l’application fonctionne sur les principales plateformes et
 respecte les standards d’accessibilité.
 Critères de satisfaction :
     — L’application doit être compatible avec Chrome (dernier + 2 versions), Firefox,
       Edge et Safari.
     — L’interface utilisateur doit être responsive et fonctionner sur des écrans de
       1024x768 pixels ou plus.
     — Un mode "Accessibilité" conforme aux normes WCAG 2.1 niveau AA doit être
       disponible.




    Les besoins non fonctionnels jouent un rôle essentiel dans la concep-
tion d’un système de qualité. Une bonne formulation repose sur des critères
précis et mesurables, permettant leur validation à travers des tests concrets.
L’utilisation d’outils d’automatisation comme les LLM peut aider à détecter
les exigences ambiguës et à proposer des reformulations adaptées. Il peut
également aider à proposer des méthodes de validation.
66                                            CHAPITRE 2. ANALYSE DES BESOINS
     Prompt :

     comment valider qu’une application est bien compatible multiplateforme


     La réponse de ChatGPT est particulièrement complète

     Resultat :
     Chatgpt4o


     Validation de la Compatibilité Multiplateforme
     Introduction
     La compatibilité multiplateforme garantit qu’une application fonctionne correc-
     tement sur différents navigateurs, systèmes d’exploitation, tailles d’écran et ap-
     pareils. Pour valider cette compatibilité, il est nécessaire d’utiliser une approche
     combinant tests manuels, tests automatisés et outils spécialisés.


     Définition des Critères de Compatibilité
     Avant d’entamer les tests, il est essentiel de définir les plateformes supportées,
     comme indiqué dans le tableau suivant.
      Catégorie                           Critères de Compatibilité
      Navigateurs                       Chrome (dernier + 2 versions), Firefox, Edge, Safari
      Systèmes d’exploitation           Windows, macOS, Linux, iOS, Android
      Tailles d’écran                   Desktop (>1024x768), Tablette, Mobile
      Technologies                      HTML5, CSS3, WebAssembly, WebGL


     Validation via des Tests Fonctionnels Multiplateformes
     Tests Manuels
     Les tests manuels permettent de détecter les problèmes visuels et interactifs en
     naviguant sur l’application avec différentes configurations.
        — Vérification des menus, boutons et animations.
        — Test des entrées utilisateur : clavier, souris, écran tactile.
        — Analyse de l’affichage des polices, couleurs, marges et dimensions.
2.4. LA DOCUMENTATION DES EXIGENCES                                                67

   Outils recommandés :
      — BrowserStack, Sauce Labs : Test sur différents OS et navigateurs.
      — Chrome DevTools : Vérification de l’affichage et des performances.


   Tests Automatisés avec Selenium et WebDriver
   Les tests automatisés permettent de valider systématiquement la compatibilité
   sur plusieurs plateformes.
   Exemple de script Selenium en Python :

   Listing 2.1 – Test Selenium pour vérifier l’affichage sur plusieurs na-
   vigateurs.
   from selenium import webdriver

   browsers = {
       " chrome " : webdriver . Chrome () ,
       " firefox " : webdriver . Firefox ()
   }

   for name , driver in browsers . items () :
       driver . get ( " https :// mon - application . com " )
       assert " Bienvenue " in driver . title , f " Test
          echoue sur { name } "
       driver . quit ()

   Outils recommandés :
      — Selenium WebDriver : Tests sur plusieurs navigateurs.
      — Playwright : Alternative plus rapide et robuste.


   Tests Responsives avec Lighthouse et DevTools
   Un test responsive valide l’adaptation de l’UI sur différents écrans.
   Étapes pour tester avec Chrome DevTools :
       1. Ouvrir l’application dans Chrome.
       2. Activer le mode "Responsive Design" (Ctrl + Shift + M).
       3. Simuler différents appareils (iPhone, iPad, Android).
   Validation avec Google Lighthouse :
68                                          CHAPITRE 2. ANALYSE DES BESOINS

     Listing 2.2 – Exécution de Lighthouse pour tester la performance et
     la compatibilité.
     lighthouse https :// mon - application . com -- preset =
        desktop
     Outils recommandés :
        — Google Lighthouse : Audit de performance et compatibilité.
        — Chrome DevTools : Simulation de différents appareils.

     Tests d’Accessibilité (WCAG 2.1, ARIA)
     Les standards WCAG 2.1 garantissent que l’application est utilisable par les per-
     sonnes en situation de handicap.
     Outils recommandés :
        — axe DevTools : Détection automatique des erreurs d’accessibilité.
        — Wave : Analyse des contrastes et labels manquants.


     2.4.3    Validation Technique avec Feature Detection et Po-
              lyfills
     Tous les navigateurs n’interprètent pas les technologies web de la même manière.
     Il est essentiel de :
        — Détecter les fonctionnalités supportées avant de les utiliser.
        — Utiliser des polyfills pour assurer la compatibilité avec les anciens naviga-
          teurs.
     Exemple : Vérification du support de WebP avant de charger une image :

         Listing 2.3 – Détection du support WebP dans le navigateur.
     if ( document . createElement ( " canvas " ) . toDataURL ( "
        image / webp " ) . indexOf ( " data : image / webp " ) === 0)
          {
          console . log ( " WebP supporte ! " ) ;
     } else {
          console . log ( " WebP non supporte , chargement d ’
             une image JPG ... " ) ;
     }
     Bibliothèques utiles :
2.4. LA DOCUMENTATION DES EXIGENCES                                                           69

        — Modernizr : Détecte les fonctionnalités HTML5 et CSS3 supportées.
        — Babel : Convertit du JavaScript moderne en versions compatibles.


   2.4.4      Vérification des Logs et Corrections
   Enfin, il est crucial d’analyser les erreurs de compatibilité détectées lors des tests :
        — Analyser la console JavaScript (F12 Console).
        — Consulter les logs des tests automatisés.
        — Ajuster les styles CSS et scripts JS pour garantir un comportement homo-
          gène.
   Outils recommandés :
        — Google Analytics, Hotjar : Observer le comportement des utilisateurs.
        — BugSnag, Sentry : Collecter les erreurs en production.


   Conclusion
   La validation de la compatibilité multiplateforme repose sur une approche combi-
   nant :
        — Tests manuels pour repérer les incohérences visuelles et UX.
        — Tests automatisés avec Selenium pour valider les interactions.
        — Tests responsives pour garantir une adaptation optimale sur mobile et ta-
          blette.
        — Outils de détection et de correction pour assurer une expérience homo-
          gène.
   L’utilisation de ces techniques permet d’optimiser la qualité et la robustesse de l’ap-
   plication sur toutes les plateformes.



2.4.5    Récapitulatif des besoins non fonctionnels
Performance et Scalabilité Temps de réponse, charge maximale, optimi-
sation des ressources. Exemple : "Le serveur doit traiter jusqu’à 10 000 re-
quêtes simultanées avec une latence inférieure à 200 ms."


Sécurité et Conformité Gestion des accès, protection des données, chif-
frement, conformité réglementaire (RGPD, ISO 27001). Exemple : "Toutes
70                                  CHAPITRE 2. ANALYSE DES BESOINS
les communications doivent être chiffrées en TLS 1.3 et les mots de passe
stockés avec bcrypt (coût > 12)."


Disponibilité et Fiabilité Taux de disponibilité (SLA), tolérance aux pannes,
gestion des sauvegardes. Exemple : "L’application doit être disponible 99.95%
du temps sur un mois glissant."


Expérience Utilisateur (UX) et Accessibilité Temps de chargement, er-
gonomie, conformité aux normes WCAG 2.1. Exemple : "Le site doit respec-
ter les critères d’accessibilité WCAG 2.1 niveau AA."


Compatibilité et Interopérabilité Fonctionnement sur différents naviga-
teurs, OS et systèmes tiers. Exemple : "L’application doit être compatible
avec les versions N-2 des principaux navigateurs."


Maintenabilité et Extensibilité Facilité d’évolution du code, modularité,
documentation technique. Exemple : "Chaque module doit avoir une cou-
verture de tests unitaires d’au moins 85%."


Auditabilité et Traçabilité Journalisation des actions, logs d’audit, suivi
des accès et modifications. Exemple : "Toutes les modifications des permis-
sions utilisateur doivent être enregistrées dans les logs d’audit."


Règles Métier et Contraintes Organisationnelles Processus internes, ar-
chivage des données, conformité aux normes métiers. Exemple : "Les docu-
ments comptables doivent être archivés pendant 10 ans conformément à la
réglementation fiscale."


Consommation Énergétique et Empreinte Écologique Optimisation des
ressources pour réduire l’impact environnemental. Exemple : "Le site doit
minimiser son empreinte énergétique en réduisant les requêtes inutiles et
en optimisant les ressources serveur."
2.4. LA DOCUMENTATION DES EXIGENCES                                      71
2.4.6   Besoins liés au domaine
    Les besoins liés au domaine sont des exigences spécifiques qui découlent
des contraintes et des standards propres à un secteur d’activité donné. Ces
exigences influencent fortement la conception et le fonctionnement du lo-
giciel, notamment en ce qui concerne la conformité réglementaire, les pro-
cessus métier et les pratiques industrielles.
    Par exemple :
  — Dans le domaine bancaire, la conformité aux normes PCI-DSS pour
    la sécurité des paiements est essentielle.
  — Dans le secteur médical, les applications doivent respecter les régle-
    mentations HIPAA ou RGPD pour la protection des données patients.
  — Dans l’aéronautique, les logiciels critiques doivent être conformes à la
    norme DO-178C pour assurer la fiabilité des systèmes embarqués.


Types de Besoins Liés au Domaine

   Les besoins liés au domaine peuvent être classés en plusieurs catégories,
comme présenté ci-dessous :


Réglementation et Conformité Respect des lois, normes et régulations
spécifiques au secteur. Exemples : RGPD, ISO 27001, HIPAA, PCI-DSS.


Contraintes Métier Processus opérationnels définis par l’industrie. Exemples :
Workflow hospitalier, normes comptables IFRS.


Interopérabilité Capacité à échanger des données avec d’autres systèmes
spécifiques au domaine. Exemples : DICOM en radiologie, HL7 en santé.


Performance et Fiabilité Exigences spécifiques aux systèmes critiques.
Exemples : Tolérance aux pannes dans l’aviation, disponibilité 99.999% en
télécommunications.
72                                    CHAPITRE 2. ANALYSE DES BESOINS
Sécurité Spécifique au Domaine Contraintes de sécurité adaptées au sec-
teur. Exemples : Chiffrement des transactions bancaires, gestion des accès
en défens


Méthodes de Collecte des Besoins Domaine-Spécifiques

Analyse Documentaire L’analyse des réglementations, des normes et des
directives spécifiques à un domaine constitue une étape essentielle dans la
définition des exigences d’un projet. Une compréhension approfondie de
ces éléments permet d’assurer la conformité aux obligations légales, d’ali-
gner les processus métier avec les standards en vigueur et d’anticiper les
évolutions du secteur.
    Pour mener cette analyse, plusieurs sources d’information sont mobili-
sées. Tout d’abord, les documents légaux et normatifs constituent une réfé-
rence incontournable. Il s’agit notamment des lois, des règlements et des
certifications obligatoires qui définissent les cadres réglementaires appli-
cables. Par exemple, dans le domaine de la protection des données, le RGPD
impose des règles strictes en matière de gestion des informations person-
nelles.
    Ensuite, les guides de bonnes pratiques publiés par des organismes spé-
cialisés offrent des recommandations basées sur l’expertise et l’expérience
de professionnels du secteur. Ces guides fournissent des méthodologies éprou-
vées et des solutions aux problématiques courantes. À titre d’exemple, dans
le domaine de la cybersécurité, l’OWASP (Open Web Application Security
Project) publie régulièrement des rapports identifiant les principales vulné-
rabilités des applications web et les meilleures pratiques pour les atténuer.
    Enfin, les études de marché et les retours d’expérience constituent une
autre source d’information précieuse. Elles permettent de mieux appréhen-
der les tendances du secteur, d’identifier les attentes des utilisateurs et d’an-
ticiper les évolutions technologiques. L’analyse des pratiques des concur-
rents et des retours des clients contribue également à affiner les exigences
et à garantir l’adéquation du produit aux besoins du marché.
    Ainsi, une analyse rigoureuse de ces différentes sources garantit une dé-
finition des besoins précise et conforme aux exigences du domaine, tout en
assurant une meilleure anticipation des risques et opportunités liés au pro-
2.4. LA DOCUMENTATION DES EXIGENCES                                         73
jet.


Interviews avec les Experts Métier L’implication des parties prenantes
métier dans l’analyse des besoins est un élément fondamental pour garan-
tir que les exigences définies reflètent fidèlement les réalités opérationnelles
et les contraintes spécifiques du domaine concerné. Ces parties prenantes,
comprenant des experts métier, des utilisateurs finaux et des régulateurs,
apportent une connaissance approfondie du secteur et des processus en
place. Leur participation permet d’identifier avec précision les attentes, les
difficultés rencontrées et les améliorations potentielles à apporter aux sys-
tèmes existants.
     Différentes techniques peuvent être employées pour recueillir ces connais-
sances de manière efficace. Les interviews semi-structurées constituent une
méthode privilégiée pour approfondir certains aspects des besoins métier.
En combinant des questions ouvertes et des sujets prédéfinis, elles offrent
un cadre flexible permettant d’explorer les contraintes spécifiques du sec-
teur tout en laissant aux interlocuteurs la possibilité de préciser leurs at-
tentes et préoccupations.
     Les ateliers de co-conception, quant à eux, sont particulièrement utiles
pour identifier et prioriser les besoins critiques en rassemblant différents ac-
teurs autour d’une réflexion collective. Ces sessions interactives favorisent
l’émergence d’idées et permettent d’aligner les visions des différentes par-
ties prenantes sur des solutions communes, tout en facilitant l’adhésion au
projet.
     Enfin, l’observation sur le terrain constitue une approche précieuse pour
comprendre les workflows métier dans leur contexte réel. En analysant di-
rectement les pratiques des utilisateurs, il devient possible de repérer les in-
efficacités, les tâches répétitives ou les points de friction qui ne seraient pas
toujours exprimés lors des entretiens ou des ateliers. Cette immersion au
sein des processus opérationnels permet ainsi d’identifier des opportunités
d’amélioration concrètes et adaptées aux besoins des utilisateurs.
     L’intégration de ces différentes techniques dans l’analyse des besoins ga-
rantit une meilleure compréhension des exigences métier et contribue à la
conception de solutions adaptées, alignées avec les attentes des utilisateurs
et les contraintes du secteur.
74                                          CHAPITRE 2. ANALYSE DES BESOINS
Présentation des Besoins Liés au Domaine

    Pour assurer une traçabilité et une compréhension claire des besoins
spécifiques à un domaine, chaque exigence doit être documentée de ma-
nière structurée en respectant par exemple le format suivant :

  Exemple :
     — Identifiant : BNF-DOM-001 (exemple : besoin spécifique au domaine).
     — Catégorie : Réglementation, sécurité, interopérabilité, etc.
     — Description : Explication détaillée du besoin spécifique.
     — Source : Normes légales, retours utilisateurs, interviews d’experts.
     — Critères de validation : Méthodes de test ou d’audit permettant de vérifier le
       respect du besoin.



Exemple d’Exigence Domaine-Spécifique

   Voici un exemple d’exigence spécifique au domaine bancaire, structuré
pour garantir une traçabilité et une validation efficace :

  Exemple :
     — Identifiant : BNF-DOM-BANK-001
     — Catégorie : Sécurité et Conformité
     — Description : Toutes les transactions bancaires doivent être conformes à la
       norme PCI-DSS et utiliser un chiffrement AES-256.
     — Source : Norme PCI-DSS, directives de la Banque Centrale Européenne.
     — Critères de validation : Audit annuel de conformité, tests de pénétration régu-
       liers.



Conclusion

     Les besoins liés au domaine jouent un rôle fondamental dans le dévelop-
pement logiciel, car ils garantissent que l’application respecte les contraintes
et les spécificités inhérentes à son secteur d’application. Qu’il s’agisse d’exi-
gences réglementaires, de normes de sécurité ou de contraintes métier, leur
2.4. LA DOCUMENTATION DES EXIGENCES                                          75
prise en compte dès les premières phases du projet permet d’assurer la confor-
mité, la fiabilité et l’adoption optimale du logiciel par les utilisateurs finaux.
     Pour documenter efficacement ces besoins, une approche méthodique
est nécessaire. Tout d’abord, une collecte rigoureuse des exigences doit être
réalisée auprès des parties prenantes et en s’appuyant sur les normes appli-
cables. Cette collecte implique des échanges approfondis avec les experts
métier, l’analyse des réglementations en vigueur et l’étude des systèmes exis-
tants afin d’identifier avec précision les attentes et les contraintes spéci-
fiques.
     Ensuite, une structuration claire des exigences est essentielle pour ga-
rantir leur traçabilité et leur compréhension. Chaque besoin doit être do-
cumenté avec des critères de validation précis, permettant de s’assurer que
le logiciel répond effectivement aux attentes du secteur. L’utilisation de for-
mats standardisés, comme les fiches de spécifications ou les matrices de tra-
çabilité, facilite l’organisation et le suivi des exigences tout au long du cycle
de développement.
     Enfin, une mise à jour continue des besoins est indispensable pour s’adap-
ter aux évolutions réglementaires et technologiques. Les domaines soumis
à des régulations strictes, tels que la finance, la santé ou la cybersécurité,
connaissent des évolutions fréquentes qui nécessitent une veille constante.
Mettre en place un processus d’actualisation des exigences permet de garan-
tir que le logiciel demeure conforme aux normes en vigueur et qu’il intègre
les dernières avancées technologiques du secteur.
     Ainsi, une gestion rigoureuse des besoins liés au domaine permet non
seulement d’assurer la conformité du logiciel, mais aussi d’optimiser sa per-
tinence et sa pérennité dans un environnement en constante évolution. La
prise en compte de ces besoins dès les premières phases du projet réduit les
risques et améliore la qualité finale du logiciel.


2.4.7   Construction de la Partie Interfaces et Ergonomie dans une
        Spécification Détaillée
    La section Interfaces et Ergonomie d’une spécification détaillée définit
l’apparence et le comportement des interfaces utilisateur. Elle vise à garantir
une interaction fluide et intuitive, en tenant compte des principes d’ergono-
76                                     CHAPITRE 2. ANALYSE DES BESOINS
mie, d’accessibilité et d’optimisation de l’expérience utilisateur (UX).

   La conception des interfaces utilisateur est une étape clé du développe-
ment logiciel, garantissant une interaction fluide et intuitive entre l’utilisa-
teur et le système. Un travail rigoureux sur cette dimension permet d’opti-
miser l’expérience utilisateur, de faciliter l’accessibilité et d’assurer une co-
hérence fonctionnelle et visuelle à travers toutes les plateformes.

    L’objectif principal de cette phase est tout d’abord de décrire les inter-
faces graphiques et leurs composants. Chaque élément visuel, qu’il s’agisse
de menus, de boutons, de champs de saisie ou de tableaux, doit être clai-
rement spécifié afin de garantir une compréhension homogène entre les
concepteurs, les développeurs et les testeurs.

     Un autre aspect fondamental concerne la définition des règles d’ergo-
nomie et d’accessibilité. Il est essentiel que l’interface respecte les normes
en vigueur, notamment les standards WCAG 2.1 pour l’accessibilité aux per-
sonnes en situation de handicap, ainsi que les bonnes pratiques d’ARIA (Ac-
cessible Rich Internet Applications) qui permettent une meilleure compati-
bilité avec les technologies d’assistance.

    Par ailleurs, cette phase vise également à préciser les interactions et le
comportement des utilisateurs. Il est important d’anticiper la manière dont
les utilisateurs interagiront avec les différentes fonctionnalités, en définis-
sant par exemple les animations, les messages d’erreur, les transitions entre
écrans et les retours visuels après une action.

    Enfin, un autre objectif essentiel est d’assurer une cohérence visuelle et
fonctionnelle sur toutes les plateformes. L’interface doit être pensée de ma-
nière à garantir une expérience homogène, que ce soit sur un ordinateur de
bureau, une tablette ou un smartphone. Le respect des principes de respon-
sive design et l’adoption de styles et composants réutilisables contribuent à
une meilleure uniformité et facilitent la maintenance du système.

   Ainsi, en structurant précisément la conception des interfaces, en inté-
grant les règles d’ergonomie et en assurant une navigation intuitive, il est
possible de maximiser l’expérience utilisateur et de garantir un usage opti-
mal du logiciel sur l’ensemble des dispositifs.
2.4. LA DOCUMENTATION DES EXIGENCES                                         77
Éléments Structurants d’une Interface Utilisateur

Structure Générale des Écrans Il est recommandé de structurer cette sec-
tion en listant les principaux écrans du système. Un tableau récapitulatif
peut être utilisé pour synthétiser les interfaces :
    L’application comprend plusieurs interfaces principales, chacune ayant
un rôle spécifique dans l’expérience utilisateur et la navigation au sein du
système :
  — Page d’accueil : Contient le menu principal, les accès rapides et les
    notifications utilisateur.
  — Formulaire de connexion : Permet l’authentification via identifiant/-
    mot de passe ou connexion OAuth.
  — Tableau de bord : Présente les statistiques et accès aux fonctionnalités
    clés.
  — Profil utilisateur : Permet la modification des informations person-
    nelles et paramètres.
  — Éditeur de contenu : Interface de création et modification des docu-
    ments.

Composants de l’Interface      Chaque interface peut être détaillée à travers
ses composants clés :
  — Navigation : Menu principal, barre latérale, boutons de retour.
  — Formulaires : Champs de saisie, validation des données, messages
    d’erreur.
  — Affichage des informations : Listes, tableaux, cartes, graphiques.
  — Actions utilisateur : Boutons d’envoi, actions contextuelles, interac-
    tions drag-and-drop.

Normes d’Ergonomie et d’Accessibilité

Principes Généraux d’Ergonomie L’ergonomie d’une interface utilisateur
joue un rôle crucial dans l’expérience et l’efficacité de l’interaction avec le
78                                     CHAPITRE 2. ANALYSE DES BESOINS
système. Une interface bien conçue doit permettre aux utilisateurs d’accom-
plir leurs tâches de manière intuitive, rapide et agréable, en réduisant au
maximum les efforts cognitifs nécessaires pour comprendre et manipuler
l’application.
     Pour garantir une ergonomie optimale, plusieurs principes fondamen-
taux doivent être respectés. Tout d’abord, la cohérence de l’interface est es-
sentielle. L’utilisation uniforme des couleurs, des polices et des icônes per-
met aux utilisateurs de repérer facilement les éléments interactifs et de na-
viguer sans confusion. Une conception visuelle homogène contribue égale-
ment à renforcer la familiarité et à réduire le temps d’apprentissage.
     Ensuite, la lisibilité des informations affichées est primordiale. Un con-
traste suffisant entre le texte et l’arrière-plan est nécessaire pour améliorer
la compréhension et éviter la fatigue visuelle. De plus, la taille des polices
doit être adaptée à une lecture confortable, avec une valeur minimale de 14
pixels pour assurer une visibilité correcte sur différents écrans.
     Un autre élément clé est le retour utilisateur. Chaque action effectuée
doit générer une réponse visuelle ou auditive immédiate, indiquant que l’ap-
plication a bien pris en compte l’interaction. Par exemple, un bouton sou-
mis doit afficher un état de chargement pour informer l’utilisateur que sa
requête est en cours de traitement.
     Enfin, la minimisation de la charge cognitive est essentielle pour simpli-
fier l’expérience utilisateur. Une interface doit être conçue de manière épu-
rée et fonctionnelle, en évitant les éléments superflus qui pourraient dis-
traire ou ralentir la prise de décision. Une bonne pratique consiste à limiter
le nombre d’éléments interactifs à un maximum de 7 par écran, conformé-
ment aux recommandations en matière de charge cognitive et de perception
visuelle.


Accessibilité (Normes WCAG 2.1) L’accessibilité est un aspect fondamen-
tal de la conception des interfaces, visant à garantir que tous les utilisateurs,
y compris ceux en situation de handicap, puissent utiliser l’application sans
difficulté. Pour répondre aux normes internationales en vigueur, notamment
la norme WCAG 2.1 (Web Content Accessibility Guidelines), plusieurs critères
doivent être respectés.
     L’un des premiers aspects à prendre en compte est la navigation au cla-
2.4. LA DOCUMENTATION DES EXIGENCES                                          79
vier. Tous les éléments interactifs de l’interface doivent être accessibles sans
l’utilisation d’une souris, permettant aux utilisateurs d’interagir avec l’appli-
cation uniquement via le clavier. Cette pratique est indispensable pour les
personnes à mobilité réduite et pour l’utilisation avec des dispositifs d’as-
sistance tels que les lecteurs d’écran.
     Par ailleurs, la compatibilité avec les lecteurs d’écran est un critère es-
sentiel. Pour assurer une navigation fluide aux utilisateurs malvoyants, chaque
élément interactif doit être correctement balisé avec des attributs spécifiques
comme aria-label pour les boutons et alt pour les images. Ces attributs
permettent aux technologies d’assistance de décrire efficacement les com-
posants de l’interface.
     Enfin, le respect d’un contraste suffisant entre le texte et l’arrière-plan
est une exigence incontournable. Un ratio de contraste d’au moins 4.5:1 doit
être maintenu pour garantir une bonne lisibilité du texte, notamment pour
les utilisateurs atteints de déficiences visuelles telles que le daltonisme. L’ap-
plication de ces standards assure une accessibilité accrue et une expérience
utilisateur équitable pour tous.
     Ainsi, l’intégration de principes ergonomiques et d’accessibilité dès la
phase de conception garantit une interface fonctionnelle, inclusive et effi-
cace, adaptée aux besoins d’une large diversité d’utilisateurs.

Description des Interactions et Comportements
2.4.8   Cas d’Utilisation
    Chaque interface utilisateur peut être accompagnée de scénarios d’in-
teraction détaillés permettant d’anticiper les réponses du système face aux
actions des utilisateurs. Ces scénarios jouent un rôle clé dans l’expérience
utilisateur (UX) en garantissant que le système réagit de manière intuitive
et informative aux différentes manipulations.
  — Saisie d’un identifiant incorrect : Lorsque l’utilisateur entre un iden-
    tifiant incorrect lors de l’authentification, le système doit immédiate-
    ment afficher un message d’erreur en rouge sous le champ de saisie.
    Ce message doit être clair et explicite, indiquant par exemple : « Iden-
    tifiant ou mot de passe incorrect. Veuillez réessayer. ». L’objectif est de
    fournir un retour visuel instantané pour éviter toute confusion.
80                                       CHAPITRE 2. ANALYSE DES BESOINS
     — Clic sur un bouton désactivé : Si l’utilisateur tente de cliquer sur un
       bouton qui est désactivé, le système doit afficher un tooltip (infobulle)
       expliquant la raison de cette désactivation. Par exemple, si un formu-
       laire est incomplet et empêche la validation, le message pourrait in-
       diquer : « Veuillez remplir tous les champs obligatoires avant de sou-
       mettre le formulaire. ». Cette fonctionnalité permet d’orienter l’utili-
       sateur sans générer de frustration.
     — Défilement jusqu’à la fin d’une liste : Lorsque l’utilisateur atteint la fin
       d’une liste affichée à l’écran, le système doit automatiquement char-
       ger les éléments suivants via un mécanisme de lazy loading (charge-
       ment progressif). Cette technique optimise la performance en limi-
       tant la quantité de données chargées initialement, tout en offrant une
       navigation fluide et sans interruption. Une indication visuelle, telle
       qu’un spinner (icône de chargement), peut être ajoutée pour informer
       l’utilisateur que du contenu supplémentaire est en cours de charge-
       ment.
    L’intégration de ces comportements garantit une meilleure ergonomie
et améliore l’expérience utilisateur en assurant des interactions claires, fluides
et prévisibles.

Prototypes et Wireframes Les interfaces peuvent être illustrées à l’aide de
wireframes ou maquettes. L’utilisation d’outils comme Figma, Adobe XD,
ou Balsamiq permet de créer des modèles interactifs validés avec les utili-
sateurs. La figure 2.1 est un exemple d’écran qui peut être ajouté à un cahier
des charges. L’intérêt de faire des écrans c’est qu’ils permettent une discus-
sion avec avec les parties prenantes sur la réalisation, les fonctionnalités et
l’apparence de l’application. Il faut également bien faire attention à ce que
les maquettes des écrans soient cohérentes avec les besoins fonctionnels ex-
primés.

Conclusion
    Une conception efficace des interfaces utilisateur repose sur une ap-
proche méthodique qui garantit une expérience optimale pour l’utilisateur.
Elle requiert, en premier lieu, une description détaillée des écrans et de leurs
2.4. LA DOCUMENTATION DES EXIGENCES                          81




          FIGURE 2.1 – Agenda simplifié réalisé avec Figma
82                                         CHAPITRE 2. ANALYSE DES BESOINS
composants, permettant ainsi de définir précisément l’agencement et les
éléments constitutifs de chaque interface. En second lieu, l’application ri-
goureuse des règles d’ergonomie et d’accessibilité, conformes aux standards
établis, est indispensable pour assurer une utilisation aisée et inclusive. En-
fin, une documentation claire des interactions et des comportements du
système permet de comprendre et d’anticiper les actions de l’utilisateur. Cette
approche globale assure une expérience utilisateur efficace, accessible et en
parfaite adéquation avec les attentes du projet.


2.4.9    Critères d’Acceptation

     Les critères d’acceptation établissent les conditions minimales qu’une
exigence doit remplir pour être validée, servant ainsi de référence pour les
équipes de développement et de test dans la vérification de la conformité
des livrables. Rédigés en amont, ces critères assurent une définition pré-
cise des conditions de validation, éliminant toute ambiguïté entre les parties
prenantes telles que la Maîtrise d’Ouvrage (MOA), la Maîtrise d’uvre (MOE)
et l’Assurance Qualité (QA). Ils garantissent que l’implémentation répond
aux attentes métier et techniques, tout en servant de base solide pour les
tests fonctionnels et automatisés. Ils peuvent être associés aux besoins comme
on l’a vu précédemment ou rédigés séparéments.
     Chaque critère d’acceptation doit être documenté de manière claire et
systématique. Un format standardisé peut inclure les éléments suivants :

  Exemple :
     — Identifiant : CA-XXX (ex : numéro unique du critère)
     — Exigence associée : Référence à l’exigence concernée
     — Description : Condition de validation claire et objective
     — Scénarios de test : Scénarios concrets pour valider l’acceptation
     — Résultat attendu : Comportement attendu du système
     — Type de validation : Manuel / Automatisé


   Il existe plusieurs types de critères d’acceptation selon la nature de l’exi-
gence :
2.4. LA DOCUMENTATION DES EXIGENCES                                                         83
2.4.10    Critères Fonctionnels
    Ils définissent les comportements attendus du système en réponse aux
actions des utilisateurs.

 Exemple :
 Exemple : Critère d’acceptation pour une authentification utilisateur
     — Identifiant : CA-001
     — Exigence associée : L’utilisateur doit pouvoir s’authentifier avec ses identifiants.
     — Description : Un utilisateur valide doit pouvoir se connecter avec un identifiant
       et un mot de passe corrects.
     — Scénarios de test :
           — Cas normal : L’utilisateur saisit des identifiants corrects et est redirigé vers
             le tableau de bord.
           — Cas d’échec : L’utilisateur entre un mot de passe erroné et voit un message
             d’erreur.
     — Résultat attendu : Connexion réussie ou affichage du message d’erreur appro-
       prié.
     — Type de validation : Test manuel et automatisé via Selenium.



2.4.11    Critères Non Fonctionnels
   Ils définissent les conditions de performance, de sécurité, d’accessibilité
ou de compatibilité.

 Exemple :
 Exemple : Critère d’acceptation pour la performance d’un site web
     — Identifiant : CA-005
     — Exigence associée : Le site doit se charger rapidement.
     — Description : La page d’accueil doit s’afficher en moins de 2 secondes.
     — Scénarios de test :
           — Effectuer un test de vitesse avec Google Lighthouse.
           — Vérifier le temps de chargement avec une connexion 4G standard.
     — Résultat attendu : Temps de chargement < 2 secondes.
     — Type de validation : Test automatisé avec Google Lighthouse.
84                                         CHAPITRE 2. ANALYSE DES BESOINS
2.4.12     Critères d’Expérience Utilisateur (UX)
    Ils garantissent que l’interface et l’interaction sont conformes aux at-
tentes des utilisateurs.

  Exemple :
  Exemple : Critère d’acceptation pour un bouton d’action
     — Identifiant : CA-010
     — Exigence associée : L’utilisateur doit facilement identifier le bouton de valida-
       tion.
     — Description : Le bouton "Valider" doit être visible et différenciable des autres
       boutons.
     — Scénarios de test :
           — Vérifier la taille et la couleur du bouton.
           — Observer si au moins 95% des utilisateurs le trouvent en moins de 5 se-
             condes.
     — Résultat attendu : Une identification rapide du bouton par les utilisateurs.
     — Type de validation : Test utilisateur et évaluation heuristique.


     Les critères d’acceptation jouent un rôle primordial dans l’assurance qua-
lité d’un projet, servant de fondation pour garantir que les livrables répondent
aux attentes et exigences définies. Leur formalisation permet d’établir des
attentes claires et vérifiables, assurant ainsi que toutes les parties prenantes
partagent une compréhension commune des objectifs. Ils garantissent la
conformité fonctionnelle et technique des livrables, s’assurant que le pro-
duit fini est à la fois opérationnel et technologiquement valide. De plus, ils
facilitent grandement l’automatisation des tests et la validation des exigences,
permettant une vérification efficace et rigoureuse de la qualité. Une rédac-
tion soignée des critères d’acceptation est donc essentielle, car elle améliore
significativement la communication entre les équipes impliquées et contri-
bue de manière déterminante à la réussite globale du projet.

2.4.13     Conclusion
   En conclusion, le document de spécification se révèle être un pilier fon-
damental de tout projet informatique, transcendant son rôle de simple re-
2.5. LES USER STORIES : DÉFINITION, UTILISATION ET EXEMPLES                   85
cueil d’exigences pour devenir un véritable vecteur de communication et
de collaboration. Sa dimension exhaustive, couvrant les aspects fonction-
nels, non fonctionnels et techniques, assure une vision globale et partagée
du produit à réaliser.
     La précision des exigences, leur atomicité et leur traçabilité garantissent
que chaque élément est compris et mis en uvre conformément aux attentes,
minimisant ainsi les risques d’erreurs et de dérives. Les critères d’accepta-
tion, en définissant les conditions de validation, assurent une qualité opti-
male des livrables et facilitent les tests et la vérification de la conformité.
     L’analyse approfondie des besoins, qu’elle soit réalisée par des interviews,
l’étude de systèmes existants ou l’exploitation de la documentation, permet
de recueillir des informations factuelles et objectives, évitant ainsi les écueils
liés aux suppositions et aux retours partiels des utilisateurs.
     L’utilisation d’outils de modélisation et de gestion des exigences, tels que
les diagrammes UML ou les logiciels de gestion des exigences, facilite la for-
malisation et la structuration des besoins, assurant une documentation claire
et cohérente.
     En définitive, un document de spécification bien élaboré est un inves-
tissement stratégique qui permet de :
     Réduire les coûts et les délais en évitant les retouches tardives et les er-
reurs de conception. Améliorer la qualité du produit en garantissant qu’il ré-
pond aux besoins réels des utilisateurs. Faciliter la communication et la col-
laboration entre les équipes et les parties prenantes. Minimiser les risques
d’échec du projet en assurant une compréhension commune des objectifs
et des exigences. Ainsi, la rigueur et la précision apportées à la rédaction du
document de spécification sont des facteurs clés de succès pour tout projet
informatique, contribuant à sa réalisation dans les meilleures conditions et
à la satisfaction des utilisateurs.


2.5    Les User Stories : Définition, Utilisation et Exemples
    Les User Stories sont une méthode de documentation des exigences is-
sue des méthodologies Agile, notamment Scrum et Extreme Programming
(XP). Elles permettent de capturer un besoin clair et précis en langage na-
turel. Elle peuvent favoriser la communication entre les parties prenantes.
86                                          CHAPITRE 2. ANALYSE DES BESOINS
Elles servent de base pour la planification et le découpage des tâches.
    Une User Story suit généralement un format de phrase standardisé :
      En tant que [type d’utilisateur], je veux [action ou objectif], afin
      de [bénéfice ou valeur ajoutée].
    Un processus d’utilisation des User Stories commence traditionnelle-
ment par la collecte des besoins. Les techniques sont les mêmes que pour
les cahiers des charges classiques. En revanche on considère que les User
Stories doivent être écrite en collaboration avec les parties prenantes. Les
méthodes agiles impliquent en général des parties prenantes dans ce pro-
cessus pour assurer que le produit final répondra bien à leur besoin. Les User
Stories pourront inclure également leurs propres critères d’acceptation. Elle
permettront également de produire des critères qui permettront d’accepter
ou non la réalisation du produit et de valider leur réalisation.
    Les User stories ont un point de vue très orientées vers les utilisateurs de
l’application. Il s’agit de se mettre à la place d’un des utilisateurs de l’appli-
cation et d’imaginer différentes situations d’utilisation.

  Exemple :
  Exemple 1 : Consultation du Planning
         En tant que pompier, je veux pouvoir consulter mon planning en ligne,
         afin de connaître mes horaires d’astreinte sans devoir appeler la caserne.
  Critères d’acceptation :
     — L’utilisateur peut voir son planning à jour depuis l’application mobile et web.
     — Les informations affichées sont correctes et synchronisées.
     — L’utilisateur peut naviguer entre différentes semaines.


  Exemple :
  Exemple 2 : Notification en cas de Changement
         En tant que pompier, je veux recevoir une notification lorsqu’une modi-
         fication est faite sur mon planning, afin de être informé rapidement des
         changements.
  Critères d’acceptation :
     — Une notification est envoyée immédiatement après une modification du plan-
       ning.
2.5. LES USER STORIES : DÉFINITION, UTILISATION ET EXEMPLES                             87

    — L’utilisateur peut choisir son mode de notification (SMS, e-mail, push mobile).


 Exemple :
 Exemple 3 : Demande de Remplacement
        En tant que pompier, je veux pouvoir signaler une absence et proposer
        un remplaçant, afin de ne pas perturber l’organisation des astreintes.
 Critères d’acceptation :
    — L’utilisateur peut soumettre une demande d’absence en moins de 3 clics.
    — Le responsable de garde reçoit une alerte immédiatement.
    — Le planning est mis à jour après validation de la demande.


 Exemple :
 Exemple 4 : Accès Mobile au Planning
        En tant que pompier, je veux pouvoir accéder à mon planning depuis
        mon téléphone, afin de vérifier mes astreintes en déplacement.
 Critères d’acceptation :
    — L’application est accessible depuis un smartphone sous Android et iOS.
    — L’affichage est optimisé pour un écran mobile.
    — La connexion est sécurisée via une authentification.

    Les user stories, comme les exigences classiques doivent respecter un
certain nombre de critères de qualité :
  — Clarté :
       — La User Story doit être formulée dans un langage simple et ac-
         cessible, évitant le jargon technique excessif.
       — Elle doit être compréhensible par tous les membres de l’équipe,
         les parties prenantes et les utilisateurs finaux.
  — Précision :
       — Le besoin exprimé dans la User Story doit être défini avec exacti-
         tude, sans laisser place à des interprétations ambiguës.
       — Cette précision permet d’orienter efficacement le développement
         et de limiter les risques de divergences.
88                                    CHAPITRE 2. ANALYSE DES BESOINS
     — Indépendance :
         — Chaque User Story doit être conçue de manière autonome, afin
           de pouvoir être développée et testée indépendamment des autres.
         — Cette indépendance facilite la planification, l’ordonnancement
           et la gestion des User Stories.
     — Valeur métier :
         — La User Story doit impérativement répondre à un besoin réel de
           l’utilisateur ou à un objectif métier spécifique.
         — Cette valeur métier garantit que le développement apporte une
           contribution significative au produit.
     — Mesurabilité :
         — Des critères d’acceptation clairs et précis doivent être associés
           à chaque User Story, afin de pouvoir vérifier objectivement sa
           conformité.
         — Ces critères permettent de valider la fonctionnalité développée
           et de s’assurer qu’elle répond aux attentes.
     — Estimation :
         — Une user story doit être suffisament petite pour qu’elle puisse
           etre estimé par l’équipe de developpement.
     — Testable :
         — Une user story doit permettre de réaliser des tests.


Utilisation des User Stories avec UML

    Les User Stories sont souvent accompagnées de tests d’acceptation et
de diagrammes UML pour mieux formaliser les interactions avec le sys-
tème. La figure 2.2 est un exemple de diagramme de cas d’utilisation qui
illustre les principales fonctions disponibles pour un pompier qui veut consul-
ter son planning. Ce type de diagramme permet d’avoir une vue rapide des
différentes fonctions en jeu mais n’est pas toujours adapté pour des grandes
applications. Il n’apporte pas toujours suffisamment d’informations.
2.5. LES USER STORIES : DÉFINITION, UTILISATION ET EXEMPLES                  89




 FIGURE 2.2 – Diagramme de cas d’utilisation - Consultation du planning




2.5.1   Transformation des User Stories en Tâches et Actions de
        Développement


    Dans une approche agile, une User Story décrit une fonctionnalité du
point de vue de l’utilisateur. Cependant, pour qu’elle puisse être développée
efficacement, elle doit être décomposée en tâches techniques et actions
concrètes.

     L’objectif de cette transformation est de clarifier les étapes nécessaires
à l’implémentation, de faciliter l’estimation de la charge de travail. Elle per-
met également d’assigner les tâches aux membres de l’équipe et d’assurer
un suivi efficace dans un outil de gestion de projet (ex : Jira, Trello, GitHub
Issues).

    Avant de décomposer la User Story, on définit les critères d’acceptation
qui permettent de valider son implémentation :
90                                             CHAPITRE 2. ANALYSE DES BESOINS
 Exemple :

     Critère                      Description
     Lien de réinitialisation     Un email contenant un lien unique est envoyé à l’uti-
                                  lisateur.
     Expiration du lien           Le lien expire après 15 minutes.
     Validation du nouveau        L’utilisateur doit entrer un mot de passe respectant
     mot de passe                 des règles de sécurité.


   La User Story est ensuite décomposée en tâches spécifiques attribuables
aux développeurs.

 Exemple :

     Tâche                        Description
     Créer la base de données     Ajouter une table password_reset avec un champ
     pour stocker les jetons      token et une date d’expiration.
     de réinitialisation
     Développer l’API d’envoi     Implémenter un endpoint qui génère un jeton et en-
     d’email                      voie un email à l’utilisateur.
     Créer l’interface utilisa-   Ajouter un formulaire permettant de saisir un email
     teur                         et recevoir un lien de réinitialisation.
     Gérer l’expiration du lien   Vérifier si le token est encore valide avant de per-
                                  mettre la modification du mot de passe.
     Valider le nouveau mot       Appliquer des règles de validation (longueur mini-
     de passe                     male, caractères spéciaux).



Chaque tâche peut être encore plus détaillée en actions précises :

 Exemple :
       1. Créer la base de données :
               — Ajouter une table password_reset avec les champs id, email, token,
                 expiration_date.
               — Écrire une migration pour appliquer la structure à la base de données.
       2. Développer l’API d’envoi d’email :
2.5. LES USER STORIES : DÉFINITION, UTILISATION ET EXEMPLES                                91

           — Créer une route API /password/reset.
           — Générer un jeton aléatoire et le stocker en base.
           — Utiliser un service de messagerie (ex : SendGrid) pour envoyer l’email.
     3. Créer l’interface utilisateur :
           — Ajouter un formulaire HTML avec un champ "Email" et un bouton "En-
             voyer".
           — Connecter le formulaire à l’API pour envoyer la requête.
     4. Gérer l’expiration du lien :
           — Ajouter une vérification de la date d’expiration avant d’autoriser la modi-
             fication du mot de passe.
           — Supprimer les tokens expirés de la base de données.
     5. Valider le nouveau mot de passe :
           — Vérifier la complexité du mot de passe (8 caractères, chiffres et lettres).
           — Hacher le mot de passe avec bcrypt avant de le stocker.


    Une fois les tâches identifiées, elles peuvent être intégrées dans un outil
de gestion de projet comme Jira, Trello ou GitHub Issues.

  Exemple :
  Exemple d’intégration dans Jira :
     — Epic : Réinitialisation du mot de passe
     — User Story : En tant qu’utilisateur, je veux pouvoir réinitialiser mon mot de passe.
     — Tâches associées :
           — Dev Backend : Implémentation de l’API
           — Dev Frontend : Création de l’interface utilisateur
           — Test : Vérification des critères d’acceptation


    La transformation d’une User Story en tâches de développement est une
étape essentielle dans le flux de travail agile, permettant de décomposer les
fonctionnalités en actions concrètes et gérables. Ce processus contribue si-
gnificativement à clarifier les étapes de mise en uvre, en détaillant les actions
nécessaires pour atteindre l’objectif de la User Story. De plus, il structure le
travail de manière à le rendre plus facilement estimable, facilitant ainsi la
planification des sprints et l’allocation des ressources. La répartition des res-
ponsabilités est également optimisée, car chaque membre de l’équipe peut
92                                        CHAPITRE 2. ANALYSE DES BESOINS
se voir attribuer des tâches spécifiques, favorisant ainsi la collaboration et
l’efficacité. Enfin, le suivi de l’avancement de la réalisation est grandement
facilité grâce à l’utilisation d’outils agiles, qui permettent de visualiser l’état
d’avancement de chaque tâche et de garantir le respect des délais.
    Cette approche garantit une meilleure gestion du projet et une livraison
efficace des fonctionnalités.
    Les User Stories permettent d’exprimer clairement et simplement les be-
soins utilisateurs tout en favorisant l’agilité et la communication dans un
projet. Elles doivent être courtes, précises et accompagnées de critères d’ac-
ceptation, et peuvent être complétées par des tests et des modélisations UML.



Utilisation des LLM pour améliorer la documentation

     Les modèles de langage (LLM) comme ChatGPT présentent un poten-
tiel considérable pour optimiser diverses étapes du processus de dévelop-
pement logiciel. Ils peuvent, en premier lieu, générer automatiquement des
spécifications fonctionnelles à partir d’une description sommaire du pro-
blème, ce qui permet de gagner du temps et d’assurer une certaine exhaus-
tivité. En second lieu, ils sont capables de vérifier la cohérence et la clarté
des exigences, identifiant ainsi les éventuelles ambiguïtés ou contradictions.
Enfin, ils peuvent résumer et organiser les retours des parties prenantes, fa-
cilitant ainsi l’analyse et la prise de décision.
     Exemple de prompt pour générer une user story :

     Prompt :

     Génère une user story pour un pompier souhaitant signaler une absence dans un
     logiciel de gestion de plannings.



     Resultat :
     ChatGPT
2.5. LES USER STORIES : DÉFINITION, UTILISATION ET EXEMPLES                              93

   2.5.2     User Story : Signalement d’une Absence par un
             Pompier
   Titre Signalement d’une absence dans le logiciel de gestion de plannings.

   Description En tant que pompier, je veux pouvoir signaler une absence direc-
   tement via le logiciel de gestion de plannings, afin que mon chef de caserne puisse
   être informé rapidement et réattribuer mon créneau si nécessaire.

   Critères d’acceptation
      — L’utilisateur doit pouvoir accéder à la section "Mes absences" depuis son
        tableau de bord.
      — Un formulaire doit permettre d’indiquer la date et l’heure de l’absence, ainsi
        que la raison.
      — Une confirmation doit être demandée avant l’envoi du signalement.
      — Une notification doit être envoyée automatiquement au chef de caserne
        après la soumission.
      — Si l’absence est urgente (moins de 24h avant la garde), un message d’alerte
        doit s’afficher et un email prioritaire doit être envoyé au responsable.
      — Le pompier doit pouvoir suivre le statut de sa demande (en attente, approu-
        vée, refusée).

   Priorité Haute

   Notes supplémentaires L’absence peut être modifiée ou annulée tant
   qu’elle n’a pas encore été validée par un responsable. Une historique des absences
   signalées doit être conservé.




   Prompt :

   Fais une spécfication détaillée de ce module avec un diagramme des interactions
   et une liste de taches à réaliser
94                                           CHAPITRE 2. ANALYSE DES BESOINS
     Resultat :
     ChatGPT : Spécification Détaillée du Module : Signalement d’une Absence


     1. Introduction
     Le module de signalement d’une absence permet aux pompiers d’indiquer leurs
     indisponibilités dans le système de gestion des plannings. L’objectif est d’assurer
     une gestion efficace des absences, en informant les responsables et en facilitant la
     réattribution des créneaux.


     2. User Story
     Titre Signalement d’une absence dans le logiciel de gestion de plannings.

     Description En tant que pompier, je veux pouvoir signaler une absence direc-
     tement via le logiciel de gestion de plannings, afin que mon chef de caserne puisse
     être informé rapidement et réattribuer mon créneau si nécessaire.

     Critères d’acceptation
        — L’utilisateur doit pouvoir accéder à la section "Mes absences" depuis son
          tableau de bord.
        — Un formulaire doit permettre d’indiquer la date et l’heure de l’absence, ainsi
          que la raison.
        — Une confirmation doit être demandée avant l’envoi du signalement.
        — Une notification doit être envoyée automatiquement au chef de caserne
          après la soumission.
        — Si l’absence est urgente (moins de 24h avant la garde), un message d’alerte
          doit s’afficher et un email prioritaire doit être envoyé au responsable.
        — Le pompier doit pouvoir suivre le statut de sa demande (en attente, approu-
          vée, refusée).
        — Un historique des absences signalées doit être accessible dans l’espace per-
          sonnel du pompier.

     Priorité Haute

     Notes supplémentaires L’absence peut être modifiée ou annulée tant
     qu’elle n’a pas encore été validée par un responsable.
2.5. LES USER STORIES : DÉFINITION, UTILISATION ET EXEMPLES                                95

    3. Liste des Tâches à Réaliser
    3.1 Développement Backend
       — Créer une API REST pour la gestion des absences (POST /absences, GET
         /absences, PATCH /absences/{id}, DELETE /absences/{id}).
       — Mettre en place un modèle de base de données pour stocker les absences.
       — Implémenter les règles de validation des absences (date, urgences,
         contraintes métier).
       — Gérer l’envoi automatique des notifications aux responsables après soumis-
         sion.
       — Ajouter une logique pour envoyer des emails prioritaires en cas d’urgence.


    3.2 Développement Frontend
       — Ajouter un onglet "Mes absences" dans le tableau de bord du pompier.
       — Développer le formulaire permettant de saisir une nouvelle absence.
       — Mettre en place une modale de confirmation avant soumission.
       — Afficher un message d’alerte si l’absence est signalée moins de 24h avant la
         garde.
       — Ajouter une section "Historique des absences" dans l’espace personnel de
         l’utilisateur.
       — Permettre la modification ou l’annulation d’une absence tant qu’elle n’a pas
         été validée.


    3.3 Tests et Validation
       — Tester l’API REST et la validation des données via des tests unitaires.
       — Vérifier le bon fonctionnement de l’envoi des notifications et des emails
         prioritaires.
       — Tester l’interface utilisateur et la saisie d’absences via des tests UI automa-
         tisés.
       — Effectuer des tests utilisateurs avec des pompiers pour valider l’ergonomie
         du module.


   Conclusion
   Une bonne documentation des exigences est essentielle pour assurer la
réussite du projet. Elle doit être claire, structurée et évolutive. En combinant
96                                    CHAPITRE 2. ANALYSE DES BESOINS
différentes approches (cahier des charges, user stories, UML), on obtient
une vision complète et exploitable pour la conception et le développement
du logiciel.

2.5.3   Vérification et Validation des Exigences
    Définition et objectifs
    Une fois les exigences définies et documentées, il est essentiel de s’as-
surer qu’elles sont correctes, complètes et réalisables. C’est le rôle des pro-
cessus de vérification et de validation, qui garantissent que le produit final
correspond aux attentes des parties prenantes.

Différence entre Vérification et Validation
Vérification : "Construisons-nous le produit correctement ?" La vérifi-
cation est un processus essentiel dans l’ingénierie logicielle, permettant de
s’assurer que les exigences définies sont correctement mises en uvre dans
le produit final. Contrairement à la validation, qui s’intéresse à la satisfac-
tion des besoins utilisateurs, la vérification vise à garantir la conformité des
exigences par rapport aux spécifications et aux standards établis.
    L’un des objectifs majeurs de la vérification est de garantir que le produit
respecte bien les exigences documentées. Cela signifie que chaque fonc-
tionnalité, chaque contrainte technique et chaque aspect de performance
doivent être analysés et comparés aux spécifications initiales pour éviter
toute déviation.
    Le processus de vérification est principalement un processus interne,
impliquant différentes méthodes telles que les revues de code, les inspec-
tions techniques et les tests statiques. Ces approches permettent de détec-
ter des anomalies, des incohérences ou des erreurs de conception avant que
le produit n’entre en phase de validation ou de mise en production.
    Un autre avantage clé de la vérification est sa capacité à identifier les
erreurs en amont du cycle de développement. En corrigeant les problèmes
dès les premières phases du projet, on réduit le risque d’échec en phase de
validation et on minimise les coûts liés aux corrections tardives.
    Ainsi, la vérification constitue une étape incontournable du processus
de développement, assurant la qualité et la conformité du produit final avant
2.5. LES USER STORIES : DÉFINITION, UTILISATION ET EXEMPLES                    97
son déploiement auprès des utilisateurs.
    Exemple : Vérifier que l’application de gestion des plannings affiche bien
les horaires tels que définis dans les exigences.




Validation : "Construisons-nous le bon produit ?" La validation est une
étape cruciale du développement logiciel qui permet de s’assurer que le pro-
duit répond aux besoins des utilisateurs. Contrairement à la vérification, qui
garantit la conformité aux spécifications, la validation vise à déterminer si le
logiciel apporte une réelle valeur ajoutée et s’il est fonctionnellement adapté
à son usage final.
    L’un des objectifs fondamentaux de la validation est de vérifier que le
produit correspond aux attentes réelles des utilisateurs. Il ne s’agit pas seule-
ment de confirmer que toutes les fonctionnalités ont été implémentées se-
lon les exigences documentées, mais aussi de s’assurer qu’elles sont intui-
tives, utiles et efficaces pour les utilisateurs finaux.
     Ce processus est avant tout externe, impliquant directement les parties
prenantes du projet, telles que les utilisateurs, les clients et les décideurs mé-
tier. La validation repose sur des méthodes telles que les tests utilisateurs,
les prototypes interactifs et les retours d’expérience en conditions réelles.
Ces interactions permettent d’identifier d’éventuels problèmes d’ergono-
mie, des lacunes fonctionnelles ou des besoins non anticipés.
   Un des bénéfices majeurs de la validation est qu’elle permet d’éviter des
fonctionnalités inutiles ou mal conçues. En intégrant des retours d’utilisa-
teurs dès les premières phases du développement, il est possible d’ajuster le
produit pour mieux répondre aux attentes du marché et d’éviter les dérives
fonctionnelles qui pourraient entraîner une adoption limitée.
    Ainsi, la validation assure non seulement que le logiciel est conforme aux
besoins exprimés, mais aussi qu’il est réellement adapté à son usage, garan-
tissant une meilleure satisfaction des utilisateurs et une adoption optimale.
    Exemple : Demander aux pompiers s’ils trouvent l’interface de consul-
tation de leur planning intuitive et facile à utiliser.
98                                      CHAPITRE 2. ANALYSE DES BESOINS
Méthodes et Techniques de Vérification et Validation
Vérification des Exigences La vérification des exigences vise à s’assurer
que les spécifications sont conformes aux attentes initiales et respectent les
standards en vigueur. Plusieurs techniques peuvent être employées pour ga-
rantir cette conformité :
     — Revues de documents : Une équipe composée d’analystes, de clients
       et de développeurs inspecte les spécifications pour identifier d’éven-
       tuelles incohérences, ambiguïtés ou omissions. Ce processus permet
       d’aligner les parties prenantes sur une vision commune et de détecter
       les erreurs avant la phase de développement.
     — Prototypage rapide : La création d’un prototype fonctionnel ou d’une
       maquette interactive permet de valider l’interprétation des exigences
       avant le développement. Cette approche est particulièrement utile pour
       les interfaces utilisateur, où l’aspect visuel et l’ergonomie sont des élé-
       ments critiques.
     — Analyse statique : Cette technique repose sur des outils d’analyse au-
       tomatique permettant de vérifier le respect des standards et la cohé-
       rence des spécifications. Elle est souvent utilisée pour examiner le code
       source sans l’exécuter, détecter des erreurs de syntaxe ou des viola-
       tions de normes de codage.
     — Traçabilité des exigences : L’utilisation de matrices de traçabilité per-
       met de s’assurer que chaque exigence est correctement prise en compte
       dans les différentes phases du développement. Cette approche per-
       met d’identifier les exigences non couvertes et de vérifier que chaque
       test ou module correspond bien aux besoins exprimés.

Validation des Exigences La validation des exigences vise à s’assurer que
le produit final répond aux attentes réelles des utilisateurs et qu’il est fonc-
tionnellement adapté à son usage. Différentes techniques permettent d’at-
teindre cet objectif :
     — Tests d’acceptation : Ils consistent à vérifier si chaque fonctionnalité
       remplit son objectif en se basant sur les critères d’acceptation définis
       dans les User Stories. Ces tests permettent d’évaluer le comportement
2.5. LES USER STORIES : DÉFINITION, UTILISATION ET EXEMPLES                 99
        du logiciel en conditions réelles et de s’assurer qu’il correspond aux
        attentes métier.
  — Scénarios et cas de test : La définition de scénarios réalistes permet de
    tester l’application en simulant des usages concrets. Chaque scénario
    décrit une séquence d’actions réalisée par un utilisateur type, et les cas
    de test associés permettent d’évaluer si le système réagit correctement
    aux différentes situations.
  — Démonstrations et POC (Proof of Concept) : Un prototype fonctionnel
    ou une version limitée d’une fonctionnalité clé est développée pour
    obtenir un retour rapide des parties prenantes. Cette approche est sou-
    vent utilisée pour valider des concepts innovants ou des fonctionna-
    lités critiques avant leur implémentation complète.
  — Tests utilisateurs : Des utilisateurs finaux sont sollicités pour tester le
    produit avant sa mise en production. Leurs retours permettent d’iden-
    tifier des problèmes d’ergonomie, de navigation ou de compréhension
    et d’ajuster l’interface et les fonctionnalités en conséquence.
     En combinant ces différentes techniques de vérification et de validation,
il est possible d’assurer que le produit respecte à la fois les spécifications
techniques et les attentes des utilisateurs, minimisant ainsi les risques d’er-
reurs et d’inadéquation fonctionnelle.

2.5.4     Méthodes et Techniques de Vérification et Validation
Vérification des Exigences
    La vérification des exigences vise à s’assurer que les spécifications défi-
nies sont correctes, complètes et cohérentes avec les attentes initiales du
projet. Cette étape est essentielle pour éviter des erreurs dès la phase de
conception et garantir la conformité aux standards établis. Différentes tech-
niques permettent d’effectuer cette vérification :
  — Revues de documents : Cette technique consiste à examiner les spéci-
    fications fonctionnelles et techniques en groupe. Les analystes, clients
    et développeurs participent à ces revues afin d’identifier les éventuelles
    incohérences, ambiguïtés ou omissions. Elle permet une validation
    préliminaire des exigences avant leur mise en uvre.
100                                   CHAPITRE 2. ANALYSE DES BESOINS
  — Prototypage rapide : La création d’un prototype interactif permet de
    tester visuellement l’interprétation des exigences avant le développe-
    ment complet. Cette approche est particulièrement utile pour valider
    les interfaces utilisateur et détecter les problèmes d’ergonomie ou de
    navigation.
  — Analyse statique : Ce processus repose sur l’utilisation d’outils auto-
    matisés permettant d’examiner le respect des standards et la cohé-
    rence des spécifications sans exécuter le logiciel. Il est souvent utilisé
    pour détecter les erreurs syntaxiques, les redondances ou les viola-
    tions des normes de codage.
  — Traçabilité des exigences : L’usage de matrices de traçabilité permet
    de vérifier que chaque exigence est bien prise en compte à toutes les
    étapes du développement. Cette technique assure un suivi efficace et
    permet d’éviter l’omission de certaines fonctionnalités critiques.

Validation des Exigences
    La validation des exigences a pour objectif de s’assurer que le produit
final correspond aux besoins réels des utilisateurs et répond aux attentes
définies. Il ne s’agit pas seulement de vérifier la conformité technique, mais
aussi de garantir que l’application est fonctionnelle et utile. Pour cela, plu-
sieurs techniques sont employées :
  — Tests d’acceptation : Ils permettent de vérifier que chaque fonction-
    nalité répond aux critères d’acceptation définis dans les User Stories.
    Ces tests sont essentiels pour évaluer la conformité du logiciel avec les
    attentes métier.
  — Scénarios et cas de test : L’élaboration de scénarios basés sur des si-
    tuations réelles permet d’évaluer le comportement du logiciel en condi-
    tions d’usage. Ces cas de test incluent des actions typiques réalisées
    par l’utilisateur, afin de s’assurer que les fonctionnalités couvrent bien
    les besoins exprimés.
  — Démonstrations et Proof of Concept (PoC) : La réalisation de dé-
    monstrations ou de prototypes fonctionnels permet de recueillir rapi-
    dement des retours des parties prenantes. Cette approche est souvent
2.5. LES USER STORIES : DÉFINITION, UTILISATION ET EXEMPLES               101
      utilisée pour valider des concepts avant leur implémentation com-
      plète.
  — Tests utilisateurs : Cette méthode consiste à faire tester l’application
    par des utilisateurs finaux avant la mise en production. Les retours
    permettent d’identifier des problèmes d’ergonomie, des difficultés d’uti-
    lisation ou des fonctionnalités mal adaptées. Ces tests sont primor-
    diaux pour assurer une bonne adoption du produit.
   La combinaison de ces différentes méthodes garantit un haut niveau
de qualité en s’assurant que les exigences sont bien définies, correctement
mises en uvre et conformes aux attentes des utilisateurs.

Tests d’acceptation du Système de Gestion des Plannings Pour garantir
la conformité du système aux attentes des utilisateurs, plusieurs scénarios
de test d’acceptation sont définis. Chaque scénario représente une action clé
réalisée par un utilisateur et est validé selon des critères de succès précis.
  — Consulter son planning : L’utilisateur doit pouvoir accéder à son plan-
    ning de garde et visualiser les créneaux à jour. Le test est réussi si le
    planning est affiché correctement, en tenant compte des éventuelles
    modifications effectuées par les responsables.
  — Recevoir une notification : À chaque modification du planning (ajout,
    suppression ou modification d’une garde), l’utilisateur doit être alerté
    via une notification. Le test est validé si l’alerte est bien envoyée en
    temps réel et reçue par l’utilisateur concerné.
  — Demander un remplacement : Un pompier doit pouvoir soumettre
    une demande de remplacement pour une garde à laquelle il ne peut
    assister. Le responsable doit être notifié et disposer de la possibilité
    d’accepter ou de refuser la demande. Le test est réussi si la demande
    est bien transmise et que le statut de la demande est mis à jour en
    fonction de la décision du responsable.
   Ces tests d’acceptation permettent de s’assurer que le système répond
bien aux besoins des utilisateurs et qu’il fonctionne de manière fiable en
conditions réelles.
102                                           CHAPITRE 2. ANALYSE DES BESOINS
  Exemple :
  Exemple de Test d’Acceptation
        Test 001 - Consultation du planning
        Préconditions : - L’utilisateur est authentifié. - Il a un planning défini par
        le responsable.
        Étapes du test : 1. L’utilisateur accède à l’application. 2. Il navigue vers la
        section "Mon planning". 3. Il consulte ses horaires et vérifie leur exacti-
        tude.
        Résultat attendu : - Le planning affiché est correct et correspond aux
        données du système. - L’utilisateur peut naviguer entre les différentes se-
        maines.


Conclusion
    Dans le processus de développement logiciel, il est essentiel de garantir
la conformité et la pertinence du produit tout au long de son cycle de vie.
Pour cela, deux approches complémentaires sont utilisées : la vérification et
la validation.
    La vérification joue un rôle crucial en s’assurant que les exigences sont
bien définies et techniquement réalisables. Cette étape consiste à exami-
ner les spécifications, les modèles et le code source afin d’identifier d’éven-
tuelles incohérences ou erreurs avant même la phase d’implémentation. Elle
repose sur des techniques telles que les revues de documents, l’analyse sta-
tique et la traçabilité des exigences.
    De son côté, la validation s’assure que le produit final répond aux at-
tentes des utilisateurs. Elle se concentre sur l’expérience réelle des utilisa-
teurs en testant si le logiciel satisfait aux besoins exprimés. Pour cela, des
tests d’acceptation, des démonstrations et des tests utilisateurs sont réali-
sés afin d’évaluer l’ergonomie, la fonctionnalité et la pertinence du produit
dans son contexte d’utilisation.
    Enfin, l’utilisation conjointe de revues, tests et démonstrations contri-
bue à améliorer significativement la qualité du projet. En combinant ces dif-
férentes méthodes, il est possible d’identifier et de corriger les erreurs plus
tôt dans le processus, d’éviter les écarts entre les attentes des utilisateurs et
les fonctionnalités développées, et de garantir une meilleure adoption du
produit final.
2.6. APPORT DES LLM DANS L’ANALYSE DES BESOINS                               103
     Ainsi, une bonne gestion de la vérification et de la validation est essen-
tielle pour assurer la robustesse, la conformité et l’utilité du logiciel tout en
optimisant les coûts et le temps de développement.


2.6     Apport des LLM dans l’analyse des besoins
    L’ingénierie des exigences est une étape clé du développement logiciel,
visant à recueillir, analyser et formaliser les besoins des parties prenantes.
L’émergence des modèles de langage à grande échelle (LLM - Large Lan-
guage Models) ouvre de nouvelles perspectives pour améliorer la précision,
la rapidité et la structuration de cette phase cruciale.
    Dans cette section, nous allons détailler les différentes façons dont un
LLM peut être utilisé pour la collecte des besoins, en examinant ses appli-
cations, ses avantages et ses limites.


2.6.1    Analyse des documents et extraction automatique des exi-
         gences
    Traditionnellement, la collecte des exigences implique l’analyse de do-
cuments variés : cahiers des charges, spécifications techniques, échanges
d’e-mails, rapports métier, etc. Un LLM peut automatiser cette tâche en ap-
pliquant des techniques de traitement du langage naturel (NLP) pour ex-
traire les exigences clés.


2.6.2    Génération automatique de user stories
   Un LLM peut être utilisé directement pour écrire des User Stories sur la
base d’une simple intention.

    Prompt :

    Génère des user stories pour une application de gestion de tâches.
104                                          CHAPITRE 2. ANALYSE DES BESOINS
      Resultat :
      Mistral LeChat :
          1. En tant qu’utilisateur, je veux pouvoir créer une nouvelle tâche afin de
             pouvoir suivre ce que je dois faire.
               — Je peux ajouter un titre et une description à la tâche.
               — Je peux définir une date d’échéance.
               — Je peux assigner la tâche à une catégorie ou un projet.
          2. En tant qu’utilisateur, je veux pouvoir marquer une tâche comme ter-
             minée afin de suivre ma progression.
               — Une tâche marquée comme terminée est visuellement distincte des
                 tâches en cours.
               — Je peux filtrer les tâches pour voir uniquement celles qui sont termi-
                 nées.
          3. En tant qu’utilisateur, je veux recevoir des notifications pour les tâches
             à venir afin de ne pas oublier les échéances importantes.
               — Je reçois une notification un jour avant la date d’échéance.
               — Je peux configurer la fréquence et le type de notifications.
          4. En tant qu’utilisateur, je veux pouvoir organiser mes tâches en catégo-
             ries ou projets afin de mieux gérer différents aspects de ma vie.
               — Je peux créer, modifier et supprimer des catégories ou projets.
               — Je peux assigner une tâche à plusieurs catégories si nécessaire.
          5. En tant qu’utilisateur, je veux pouvoir définir des priorités pour mes
             tâches afin de savoir sur quoi me concentrer en premier.
               — Je peux marquer une tâche comme haute, moyenne ou basse priorité.
               — Les tâches sont triées par priorité dans ma liste de tâches.
          6. En tant qu’utilisateur, je veux pouvoir collaborer avec d’autres per-
             sonnes sur des tâches afin de travailler en équipe.
               — Je peux inviter d’autres utilisateurs à voir et modifier une tâche.
               — Les modifications apportées par d’autres utilisateurs sont visibles en
                 temps réel.
          7. En tant qu’utilisateur, je veux pouvoir voir un résumé de mes tâches
             pour la journée afin de planifier efficacement mon temps.
               — Je vois une liste des tâches prévues pour aujourd’hui dès que j’ouvre
                 l’application.
               — Je peux marquer des tâches comme importantes pour les mettre en
                 avant dans le résumé.
2.6. APPORT DES LLM DANS L’ANALYSE DES BESOINS                                             105

        8. En tant qu’utilisateur, je veux pouvoir rechercher parmi mes tâches afin
           de retrouver rapidement une tâche spécifique.
             — Je peux rechercher par titre, description, catégorie ou date
               d’échéance.
             — Les résultats de recherche sont affichés de manière claire et organi-
               sée.



2.6.3    Reformulation et clarification des exigences
   Les LLM peuvent détecter des ambiguïtés et reformuler les exigences :
   Prompt :

   corrige ce besoin : le système doit être rapide


   Resultat :
   Mistral LeChat


   Exigence de Performance du Système
   Exigence :
   Le système doit répondre aux interactions de l’utilisateur en moins de 2 secondes
   pour 95% des requêtes afin de garantir une expérience utilisateur fluide et réactive.
   Critères de validation :
        1. Temps de réponse :
             — Le temps de chargement initial de l’application ne doit pas dépasser
               3 secondes.
             — Les actions courantes (comme l’ajout, la modification ou la suppres-
               sion de tâches) doivent être complétées en moins de 2 secondes.
        2. Performance sous charge :
             — Le système doit maintenir les temps de réponse spécifiés même avec
               100 utilisateurs actifs simultanément.
        3. Optimisation des ressources :
             — L’application doit être optimisée pour fonctionner efficacement sur
               les appareils mobiles et de bureau courants.
106                                            CHAPITRE 2. ANALYSE DES BESOINS

                — Les animations et transitions doivent être fluides, sans saccades ni
                  délais perceptibles.
          4. Tests de performance :
                — Des tests de performance réguliers doivent être effectués pour s’as-
                  surer que le système respecte ces exigences.
                — Les résultats des tests doivent être documentés et les problèmes de
                  performance doivent être corrigés en priorité.




2.6.4      Génération de diagrammes UML à partir d’une description
           textuelle

    Certains LLM permettent de produire automatiquement du code UML
utilisable avec PlantUML.

      Prompt :

      Génère un diagramme de cas d’utilisation en PlantUML pour une application de
      gestion de tâches.



      Resultat :
      Claude Sonnet 2.7 : Je vais créer un diagramme de cas d’utilisation en PlantUML
      pour une application de gestion de tâches.
      Ce diagramme de cas d’utilisation illustre les principales fonctionnalités d’une ap-
      plication de gestion de tâches avec trois acteurs principaux :
      Utilisateur : peut créer, modifier, supprimer et consulter des tâches, marquer des
      tâches comme terminées, définir des échéances, ajouter des pièces jointes, assi-
      gner des tâches et créer des projets.
      Administrateur : peut gérer les utilisateurs et générer des rapports. Système : gère
      les notifications et la sauvegarde des données.
      Le diagramme montre également que plusieurs cas d’utilisation nécessitent une
      authentification préalable (relation d’inclusion avec le cas d’utilisation "S’authen-
      tifier").
      Vous pouvez utiliser ce code PlantUML dans un outil compatible pour générer le
      diagramme graphique.
2.6. APPORT DES LLM DANS L’ANALYSE DES BESOINS   107
108                                            CHAPITRE 2. ANALYSE DES BESOINS
2.6.5      Production d’un cahier des charges avec un LLM
   Un cahier des charges (SRS Software Requirements Specification) est
un document essentiel dans tout projet logiciel.

2.6.6      Exemple de cahier des charges généré par un LLM
    Pour tester les possibilités de dfférents LLM, nous avons fourni le résultat
de l’analyse de l’entretien de la page 44 à différents LLM pour leur demander
de générer le cahier des charges le plus complet possible

      Prompt :

      Est-ce que tu peux écrire un cahier des charges le plus complet possible à partir de
      cette description de besoin :


    Les résultats sont dans l’annexe B. Ils montrent qu’à l’heure actuelle,
les LLM peuvent fournir une structure pour le document mais qu’il fau-
dra continuer à détailler les différentes sections pour arriver à un document
complet.

2.6.7      Réécriture de besoins
   La réécriture de besoins est probablement une des fonctions où les LLM
sont les plus efficaces.

      Prompt :

      Améliore le besoin suivant : L’application doit permettre aux recruteurs de gérer les
      candidatures.


      Resultat :
      ChatGPT 4o
      Version améliorée : L’application doit permettre aux recruteurs de gérer efficace-
      ment les candidatures tout au long du processus de recrutement grâce aux fonc-
      tionnalités suivantes :
2.6. APPORT DES LLM DANS L’ANALYSE DES BESOINS                                             109

       — Réception et enregistrement des candidatures soumises via un formulaire
         en ligne, par e-mail ou importation de CV.
       — Consultation et tri des candidatures selon divers critères (statut, expérience,
         compétences, score d’évaluation, date de soumission).
       — Mise à jour du statut des candidatures (nouvelle, en cours d’examen, entre-
         tien planifié, accepté, refusé).
       — Ajout de notes et commentaires par les recruteurs pour faciliter l’évaluation
         et la prise de décision.
       — Attribution des candidatures à un recruteur ou à une équipe spécifique.
       — Recherche avancée avec filtres (mots-clés, années d’expérience, localisa-
         tion, etc.).
       — Exportation des données au format CSV ou PDF pour analyse et reporting.
    Pourquoi c’est mieux ?
        1. Clarté et précision : on détaille ce que signifie "gérer les candidatures".
        2. Exhaustivité : on couvre toutes les étapes importantes du processus.
        3. Actionnabilité : chaque point correspond à une fonctionnalité concrète et
           mesurable.
        4. Expérience utilisateur : on anticipe les besoins des recruteurs pour amélio-
           rer leur efficacité.
    Si besoin, on peut encore adapter en fonction des spécificités de l’entreprise et du
    workflow de recrutement.




    Voilà un autre exemple. Les LLM peuvent réécrire, détailler, préciser sans
difficulté. Il faut cependant faire attention à ce que le LLM ne prenne pas de
décisions concernant les besoins qui ne seraient pas justifiées. Le contrôle
sur le document doit rester aux analystes.


    Prompt :

    "Les administrateurs RH doivent pouvoir supprimer des offres d’emploi obsolètes
    ou annulées."
110                                           CHAPITRE 2. ANALYSE DES BESOINS
      Resultat :
      Gemini Proposition améliorée :
         — "Les administrateurs RH doivent être en mesure de supprimer des offres
           d’emploi dans les situations suivantes :"
               — "Offres ayant dépassé la date de clôture prévue."
               — "Offres dont le processus de recrutement a été annulé."
               — "Offres contenant des informations erronées ou obsolètes, nécessi-
                 tant leur retrait immédiat."
               — "Offres dupliquées par erreur dans le système."
               — "Archivage d’offres ayant été pourvues."

      Améliorations apportées
         — Précision des situations : Détail des cas concrets pour éviter les ambiguï-
           tés, ajout de l’archivage.
         — Terminologie professionnelle : Utilisation de "être en mesure de" au lieu
           de "pouvoir".
         — Exhaustivité : Ajout de cas supplémentaires pour couvrir un éventail plus
           large.

      Autres éléments à considérer
         — Gestion des droits d’accès.
         — Historique des modifications.
         — Notifications.
         — Processus de suppression et de validation.
         — Critères de recherche et de filtres.
         — Gestion des candidatures associées.




    Pour suivre, on va regarder les différences entre trois LLM différents sur
la base des mêmes instructions et du même prompt, Gemini, GPT 4.0 et Le-
Chat de Mistral. Les résultats ont été réduits pour des raisons de mise en
page. On peut voir que malgré quelques nuances, les propositions sont très
similaires et permettent de préciser le besoin. Elles permettront à l’analyste
de pousser sa réflexion.
2.6. APPORT DES LLM DANS L’ANALYSE DES BESOINS                                              111
   Prompt :

   corrige et complète : Les candidats doivent pouvoir joindre des documents à leur
   candidature.


   Resultat :
   Gemini "L’application doit permettre aux candidats de joindre les documents sui-
   vants à leur candidature :"
      — "Un curriculum vitae (CV) à jour, au format PDF de préférence."
      — "Une lettre de motivation personnalisée, au format PDF."
      — "Tout diplôme ou certificat pertinent, au format PDF."
      — "Un portfolio ou des exemples de travaux, si applicable, dans un format
        couramment utilisé (PDF, liens vers des sites web, etc.)."
   "L’application doit :"
      — "limiter la taille maximale des fichiers joints, et afficher un message d’erreur
        clair si cette limite est dépassée."
      — "Accepter les formats de documents couramment utilisés (PDF, DOC,
        DOCX, etc.), avec une préférence pour le format PDF pour assurer la com-
        patibilité."
      — "Fournir un message de confirmation visuel ou textuel après le télécharge-
        ment réussi de chaque document."

   Améliorations apportées
      — Précision des documents attendus : Liste des documents courants avec
        possibilité d’ajouter d’autres types.
      — Contraintes techniques : Gestion de la taille, des formats et des erreurs.
      — Expérience utilisateur : Messages de confirmation et modifications pos-
        sibles.


   Resultat :
   ChatGPT 4o
   Les candidats doivent pouvoir joindre des documents pertinents à leur candida-
   ture, tels que leur CV, une lettre de motivation et d’autres justificatifs requis. Ces
   documents doivent être acceptés sous différents formats (PDF, DOCX, etc.) et ne
   doivent pas dépasser une taille maximale définie.
112                                              CHAPITRE 2. ANALYSE DES BESOINS
      Prompt :

      corrige et complète Les candidats doivent pouvoir joindre des documents à leur
      candidature.




      Resultat :
      mistral.ai :

      Exigence : Joindre des Documents à la Candidature Description :
      Les candidats doivent avoir la possibilité de joindre divers documents à leur candi-
      dature afin de fournir des informations complémentaires et de soutenir leur profil
      professionnel.
      Fonctionnalités Attendues :
          1. Types de Documents Acceptés :
                   — CV (format PDF, DOCX)
                   — Lettre de motivation (format PDF, DOCX)
                   — Portfolio ou travaux réalisés (formats variés : PDF, images, liens vers
                     des sites web)
                   — Diplômes et certificats (format PDF)
                   — Recommandations ou références (format PDF, DOCX)
          2. Limites et Contraintes :
                   — Taille maximale des fichiers : 10 Mo par document.
                   — Nombre maximal de documents joints : 5 par candidature.
          3. Interface Utilisateur :
                   — Bouton clair et accessible pour ajouter des documents.
                   — Aperçu des documents joints avant l’envoi de la candidature.
                   — Possibilité de supprimer ou remplacer un document avant l’envoi.
          4. ...
      Objectif : Faciliter le processus de candidature pour les postulants en leur permet-
      tant de fournir des documents pertinents de manière simple et sécurisée, tout en
      assurant une gestion efficace des candidatures pour les recruteurs.
2.7. CONCLUSION                                                           113
2.7    Conclusion

    L’analyse des besoins est une étape essentielle du développement logi-
ciel, car elle conditionne la réussite du projet en garantissant que les attentes
des utilisateurs et des parties prenantes sont correctement identifiées et for-
malisées. Une mauvaise gestion de cette phase peut entraîner des incohé-
rences, des fonctionnalités inadaptées ou des dépassements de coûts. L’in-
tégration des modèles de langage à grande échelle (Large Language Models -
LLM ), tels que GPT-4 ou BERT, apporte une nouvelle dimension à cette dis-
cipline en automatisant certaines tâches, en améliorant la structuration des
exigences et en facilitant leur validation. Cependant, si ces modèles offrent
des gains de productivité indéniables, ils soulèvent également des défis qu’il
convient d’examiner.
    Dans ce chapitre, nous avons exploré les méthodes classiques de col-
lecte et de formalisation des besoins, en les mettant en perspective avec les
possibilités offertes par les LLM. Traditionnellement, l’ingénierie des exi-
gences repose sur des techniques telles que les interviews avec les parties
prenantes, l’étude des systèmes existants ou encore l’analyse documentaire.
Ces approches, bien qu’efficaces, sont souvent chronophages et nécessitent
une grande rigueur pour éviter les ambiguïtés et les contradictions. Les mo-
dèles de langage permettent d’accélérer ce processus en analysant automa-
tiquement de vastes volumes d’informations pour extraire des exigences struc-
turées, en générant des spécifications techniques normalisées et en identi-
fiant des incohérences potentielles dès les premières phases du projet.
    L’un des principaux apports des LLM réside dans leur capacité à assister
les analystes dans la rédaction et la reformulation des exigences. En partant
d’une description en langage naturel, ils peuvent proposer une version plus
formelle et alignée avec les standards en vigueur, comme les normes IEEE
830 ou ISO 29148. Cette capacité est particulièrement utile pour transformer
des besoins métier en spécifications détaillées, facilitant ainsi la communi-
cation entre les différentes parties prenantes du projet. De plus, les modèles
de langage peuvent être utilisés pour suggérer des critères d’acceptation et
générer des scénarios de test, ce qui améliore la traçabilité et la vérifiabilité
des exigences.
    Néanmoins, malgré ces avantages, l’utilisation des LLM dans l’analyse
114                                   CHAPITRE 2. ANALYSE DES BESOINS
des besoins présente plusieurs limites. L’une des principales préoccupations
concerne la fiabilité des résultats générés. En effet, bien que ces modèles
soient capables de produire des textes cohérents et bien structurés, ils ne
disposent pas d’une véritable compréhension du contexte métier et peuvent
générer des exigences erronées ou inadaptées. Une validation humaine reste
donc indispensable pour garantir la pertinence des propositions. Par ailleurs,
ces modèles étant entraînés sur des bases de données générales, ils peuvent
manquer de précision lorsqu’ils sont appliqués à des secteurs très spécia-
lisés. L’adaptation des LLM aux domaines spécifiques, via des techniques
d’affinage (fine-tuning ) ou l’intégration de bases de connaissances métiers,
constitue une piste intéressante pour améliorer leur efficacité.
     Un autre défi réside dans la gestion de la confidentialité et de la sécu-
rité des données. L’analyse des besoins implique souvent le traitement d’in-
formations sensibles, notamment dans des secteurs réglementés comme la
finance ou la santé. L’utilisation de modèles de langage hébergés sur des ser-
veurs distants peut poser des risques de fuite de données, ce qui nécessite
l’adoption de solutions adaptées, telles que le déploiement de modèles en
local ou l’utilisation de techniques de chiffrement avancées.
    Malgré ces défis, il apparaît clairement que l’avenir de l’ingénierie des
exigences s’orientera vers une collaboration étroite entre intelligence artifi-
cielle et expertise humaine. Les LLM ne doivent pas être perçus comme des
substituts aux analystes, mais plutôt comme des outils complémentaires
permettant d’accélérer certaines tâches tout en laissant aux experts le soin
d’apporter la validation et la finesse d’analyse nécessaires. Une approche hy-
bride, combinant l’automatisation offerte par l’intelligence artificielle et la
supervision des analystes, semble être la meilleure manière de tirer parti des
avancées technologiques tout en conservant un haut niveau de qualité dans
la définition des exigences.
     L’intégration progressive des LLM dans les outils de gestion des exigences,
tels que Jira ou IBM DOORS, ainsi que le développement de systèmes d’ap-
prentissage actif capables de s’adapter aux besoins spécifiques d’un pro-
jet, ouvrent de nouvelles perspectives pour l’avenir. Il devient envisageable
de concevoir des modèles de langage spécialisés, capables de mieux com-
prendre les contraintes métier et de s’intégrer directement dans les proces-
sus de développement logiciel. Toutefois, pour garantir une adoption effi-
2.7. CONCLUSION                                                                               115
cace et sécurisée, il sera essentiel d’établir des bonnes pratiques et des cadres
méthodologiques clairs, afin que ces technologies restent des facilitateurs et
non des sources d’erreurs ou de confusion.
     En conclusion, l’analyse des besoins reste un pilier fondamental du dé-
veloppement logiciel, et son importance n’a cessé de croître avec la com-
plexification des systèmes informatiques. L’apport des LLM dans ce domaine
est indéniable, mais leur utilisation doit être encadrée par des experts métier
et adaptée aux spécificités de chaque projet. L’avenir de l’ingénierie des exi-
gences repose ainsi sur une approche équilibrée, où l’intelligence artificielle
et l’expertise humaine collaborent pour garantir des logiciels de meilleure
qualité, plus conformes aux attentes des utilisateurs et aux exigences du
marché. Pour finir, nous avons demandé leur avis à ChatGPT, Gemini and
Mistral.

    Prompt :

    ChatGPT : Que penses tu de l’usage des LLM pour l’analyse des besoins


    Resultat :
    ChatGPT :


    Introduction
    L’ingénierie des exigences est une phase essentielle du développement logiciel,
    consistant à identifier, structurer et valider les besoins des parties prenantes. Cette
    tâche, bien que fondamentale, est souvent complexe et chronophage, impliquant
    une analyse approfondie de documents, des interactions avec les utilisateurs et la
    formalisation d’exigences claires et cohérentes. L’essor des modèles de langage à
    grande échelle (Large Language Models - LLM ), comme GPT-4, BERT ou LLaMA,
    ouvre de nouvelles perspectives pour automatiser et optimiser ces processus.
    L’usage des LLM permet d’assister les analystes en proposant des outils capables
    d’extraire des exigences à partir de documents existants, de générer des spécifica-
    tions techniques et de vérifier la cohérence des besoins exprimés. Cependant, leur
    intégration dans l’ingénierie des exigences doit être analysée avec précaution, car
    ces modèles, bien qu’efficaces dans la génération de texte, ne disposent pas d’une
    compréhension véritable du contexte métier et peuvent produire des erreurs ou
    des résultats biaisés.
116                                            CHAPITRE 2. ANALYSE DES BESOINS

      Avantages des LLM dans l’Analyse des Besoins
      L’un des principaux bénéfices des LLM réside dans leur capacité à traiter de
      grands volumes d’informations en un temps record. Lors de la collecte des be-
      soins, les analystes doivent souvent examiner de nombreux documents, tels que
      des cahiers des charges, des spécifications techniques ou des retours d’expérience
      utilisateur. Grâce à leurs capacités en Natural Language Processing (NLP), les LLM
      peuvent analyser ces sources, en extraire les informations pertinentes et les struc-
      turer sous forme d’exigences formelles.
      De plus, ces modèles facilitent la rédaction et la reformulation des exigences.
      Une exigence exprimée de manière vague ou ambiguë peut être automatiquement
      réécrite selon les standards de l’industrie, comme la norme IEEE 830 ou ISO/IEC
      29148. Cette fonctionnalité est particulièrement utile pour garantir une documen-
      tation homogène et compréhensible par toutes les parties prenantes du projet.
      Un autre avantage notable est la vérification automatique des exigences. Les LLM
      peuvent détecter les incohérences, les contradictions ou les lacunes dans les spé-
      cifications. Par exemple, si une exigence mentionne une compatibilité avec tous
      les navigateurs web tout en imposant l’utilisation d’une fonctionnalité exclusive à
      Chrome, un LLM peut signaler cette contradiction et proposer une reformulation.


      Limitations et Défis de l’Usage des LLM
      Malgré ces avantages, l’utilisation des LLM dans l’ingénierie des exigences pré-
      sente plusieurs limitations. L’un des principaux défis est le manque de compré-
      hension métier. Contrairement aux analystes humains, qui possèdent une exper-
      tise sectorielle et un sens critique, un LLM repose uniquement sur son entraîne-
      ment statistique. Il peut ainsi générer des exigences plausibles en apparence, mais
      inadaptées aux contraintes spécifiques d’un projet.
      Un autre problème majeur est la fiabilité et la véracité des informations géné-
      rées. Les LLM fonctionnent sur des modèles prédictifs qui ne garantissent pas tou-
      jours l’exactitude des résultats. Ils peuvent introduire des erreurs ou reformuler des
      exigences de manière incorrecte, nécessitant une validation systématique par un
      analyste humain. Cette problématique est particulièrement critique dans des do-
      maines réglementés comme l’aéronautique, la santé ou la finance, où la précision
      des exigences est un impératif.
      Par ailleurs, l’usage des LLM soulève des problèmes de confidentialité et de sé-
      curité. L’analyse des besoins implique souvent des données sensibles, comme des
      stratégies d’entreprise ou des informations confidentielles sur les utilisateurs. En-
      voyer ces informations à un modèle d’IA hébergé sur des serveurs tiers peut poser
      un risque de fuite de données. Pour pallier ce problème, des solutions locales ou
      des modèles entraînés sur des données spécifiques à l’entreprise peuvent être en-
      visagés.
2.7. CONCLUSION                                                                                 117

   Intégration des LLM dans les Processus de Développement
   Pour maximiser les bénéfices des LLM tout en minimisant leurs risques, leur
   utilisation doit être encadrée par des processus rigoureux. Une approche effi-
   cace consiste à combiner l’intelligence artificielle et l’expertise humaine. Par
   exemple, un LLM peut être utilisé pour générer une première version d’un cahier
   des charges, qui sera ensuite révisée et validée par un analyste métier.
   L’intégration des LLM peut également être optimisée en les associant à des outils
   de gestion des exigences, tels que Jira, IBM DOORS ou Confluence. Ces plateformes
   permettent de centraliser la documentation, d’assurer la traçabilité des exigences
   et d’automatiser certaines vérifications. L’ajout de fonctionnalités d’apprentissage
   actif permettrait aux LLM d’affiner progressivement leurs analyses en fonction des
   retours des utilisateurs.
   Une autre piste d’amélioration réside dans l’entraînement des modèles sur des
   données spécifiques à un domaine. Actuellement, la plupart des LLM sont for-
   més sur des données généralistes, ce qui limite leur capacité à traiter des exigences
   très spécialisées. En développant des modèles spécialisés, entraînés sur des bases
   de connaissances métiers, il serait possible d’améliorer significativement leur per-
   tinence et leur fiabilité.


   Conclusion
   L’usage des modèles de langage à grande échelle dans l’analyse des besoins repré-
   sente une avancée prometteuse, mais encore perfectible. Ils permettent d’automa-
   tiser certaines tâches fastidieuses, d’améliorer la structuration des exigences et de
   faciliter leur vérification. Toutefois, leur adoption doit être réfléchie, car ils ne rem-
   placent pas l’expertise humaine et nécessitent une validation rigoureuse des résul-
   tats qu’ils produisent.
   À l’avenir, l’évolution des LLM vers des modèles spécialisés et leur intégration ac-
   crue dans les outils de gestion des exigences pourraient renforcer leur rôle dans le
   développement logiciel. Toutefois, la réussite de cette transformation dépendra de
   la capacité des organisations à encadrer leur usage et à mettre en place des proces-
   sus garantissant la fiabilité et la sécurité des informations manipulées.
   Loin d’être une solution miracle, les LLM doivent être perçus comme des as-
   sistants intelligents capables d’améliorer l’ingénierie des exigences, à condition
   qu’ils soient utilisés de manière critique et supervisée. La collaboration entre intel-
   ligence artificielle et expertise humaine constitue la clé pour exploiter pleinement
   le potentiel de ces technologies tout en garantissant la qualité et la conformité des
   exigences logicielles.
118                                            CHAPITRE 2. ANALYSE DES BESOINS
      Resultat :
      Gemini 2.0
      L’utilisation des modèles de langage de grande taille (LLM) pour l’analyse des be-
      soins en LaTeX présente un potentiel intéressant, mais aussi des défis à considérer.


      Avantages potentiels
         — Automatisation de la documentation :
                — Les LLM peuvent aider à générer automatiquement des documents
                  de spécification des besoins en LaTeX à partir de descriptions en lan-
                  gage naturel.
                — Ils peuvent également faciliter la création de diagrammes UML et
                  d’autres représentations visuelles des besoins.
         — Analyse et clarification des besoins :
                — Les LLM peuvent être utilisés pour analyser les documents de besoins
                  existants, identifier les incohérences, les ambiguïtés et les lacunes.
                — Ils peuvent également aider à poser des questions de clarification aux
                  parties prenantes.
         — Génération de cas de test :
                — À partir des spécifications des besoins en LaTeX, les LLM peuvent ai-
                  der à générer des cas de test pour vérifier la conformité du logiciel aux
                  exigences.


      Défis et limitations
         — Précision et fiabilité :
                — Les LLM peuvent parfois générer des résultats incorrects ou incohé-
                  rents.
                — Il est essentiel de valider et de vérifier soigneusement les résultats gé-
                  nérés par les LLM.
         — Compréhension du contexte :
                — Les LLM peuvent avoir du mal à comprendre le contexte spécifique
                  d’un projet.
                — Il est important de fournir aux LLM un contexte suffisant et de les
                  entraîner sur des données spécifiques au domaine.
         — Sécurité et confidentialité :
                — L’utilisation de LLM pour l’analyse des besoins peut soulever des
                  questions de sécurité et de confidentialité.
2.7. CONCLUSION                                                                            119

             — Il est important de choisir des LLM qui respectent les normes de sé-
               curité et de confidentialité appropriées.
      — Gestion des packages LaTeX :
             — Il existe une quantité astronomique de packages LaTeX qui existe, et
               tous ne sont pas connus des LLM.
             — De plus il faut bien connaitre les compatibilités entre les packages et
               leurs versions pour ne pas engendrer d’incompatibilité avec le mo-
               teur de rendu de LaTeX.


   Conclusion
   Les LLM offrent un potentiel intéressant pour améliorer l’efficacité et la qualité de
   l’analyse des besoins en LaTeX. Cependant, il est important de les utiliser avec pru-
   dence et de prendre en compte leurs limitations. En tant que professeur en génie
   logiciel, je recommande d’explorer les possibilités offertes par les LLM, mais aussi
   de rester critique et de ne pas les considérer comme une solution miracle. Il est
   essentiel de combiner l’utilisation des LLM avec l’expertise humaine et les bonnes
   pratiques d’ingénierie logicielle.




   Resultat :

   LeChat (Mistral.ai)


   Avantages
      — Automatisation et Efficacité : Les LLM peuvent automatiser une partie du
        processus d’analyse des besoins, ce qui peut réduire le temps et les efforts
        nécessaires pour collecter et analyser les informations.
      — Analyse de Grandes Quantités de Données : Les LLM peuvent traiter et
        analyser de grandes quantités de données textuelles, ce qui peut être par-
        ticulièrement utile pour les projets complexes ou les organisations avec de
        nombreux utilisateurs.
      — Identification de Patterns : Les LLM peuvent identifier des patterns et des
        tendances dans les données qui pourraient être difficiles à détecter manuel-
        lement. Cela peut aider à mieux comprendre les besoins des utilisateurs.
      — Amélioration de la Communication : Les LLM peuvent aider à formuler
        des questions plus précises et à clarifier les besoins des utilisateurs, ce qui
        peut améliorer la communication entre les parties prenantes.
120                                            CHAPITRE 2. ANALYSE DES BESOINS

      Défis
         — Compréhension Contextuelle : Bien que les LLM soient puissants, ils
           peuvent parfois manquer de compréhension contextuelle, ce qui peut
           conduire à des interprétations incorrectes des besoins des utilisateurs.
         — Biais et Précision : Les LLM peuvent être sujets à des biais présents dans
           les données d’entraînement, ce qui peut affecter la précision et l’objectivité
           de l’analyse des besoins.
         — Confidentialité et Sécurité : L’utilisation de LLM pour analyser des don-
           nées sensibles peut soulever des préoccupations en matière de confiden-
           tialité et de sécurité. Il est crucial de s’assurer que les données sont traitées
           de manière sécurisée.
         — Dépendance Technologique : Une trop grande dépendance à l’égard des
           LLM peut réduire la capacité des analystes à utiliser leur jugement critique
           et leur expertise humaine.


      Conclusion
      L’utilisation des LLM pour l’analyse des besoins peut être un outil puissant, mais
      elle doit être utilisée avec discernement. Il est important de combiner les capacités
      des LLM avec l’expertise humaine pour obtenir les meilleurs résultats. Les organi-
      sations doivent également être conscientes des limites et des défis associés à cette
      technologie et prendre des mesures pour les atténuer.
Chapitre 3

Conception logicielle avec des
LLM

3.1    Introduction
    La conception logicielle est une étape cruciale du développement d’un
système informatique. Elle se situe entre l’analyse des besoins et l’implé-
mentation, jouant un rôle fondamental dans la structuration du logiciel afin
d’assurer sa modularité, sa maintenabilité et son évolutivité. Une bonne con-
ception réduit les coûts de développement à long terme, facilite les mises à
jour et améliore la qualité du code. Inversement, une conception négligée
conduit souvent à une dette technique élevée et à des systèmes rigides et
difficiles à faire évoluer [16].
    Depuis les premières méthodologies formelles de conception, comme
la programmation structurée de Dijkstra [7], jusqu’aux architectures mo-
dernes en microservices [20], les principes de conception ont évolué pour
répondre aux défis croissants de la complexité logicielle. Aujourd’hui, les
concepteurs s’appuient sur des modèles et des abstractions notamment à
travers UML, les principes SOLID [15] ou les patrons de conception [9] pour
structurer efficacement leurs logiciels.
    Dans ce contexte, l’émergence des grands modèles de langage (LLM),
tels que GPT [21] ou BERT [6], ouvre de nouvelles perspectives. Grâce à leur
capacité d’analyse et de synthèse du langage naturel, ces modèles offrent


                                    121
122              CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM
un support inédit aux concepteurs en facilitant la génération de modèles
UML, en suggérant des architectures adaptées aux besoins métier ou en-
core en proposant des optimisations fondées sur des principes éprouvés.
Cependant, leur usage dans la conception logicielle soulève des questions
méthodologiques et éthiques : dans quelle mesure peuvent-ils automatiser
certaines décisions de conception ? Quels sont leurs biais et leurs limites ?
Comment les intégrer efficacement dans un processus de développement
collaboratif ?
    Ce chapitre explore d’abord les fondements de la conception logicielle,
en rappelant ses principes et méthodologies. Nous analyserons ensuite com-
ment les LLM peuvent être utilisés pour assister les différentes étapes de la
conception, en nous appuyant sur des exemples concrets et des cas d’usage.
Enfin, nous discuterons des défis et limites liés à leur adoption, avant d’es-
quisser les perspectives d’évolution de ces technologies dans le domaine du
génie logiciel.


3.2     Les principes de la conception

3.3     Principes fondamentaux de la conception logicielle
    La conception logicielle est une phase essentielle du cycle de vie du dé-
veloppement logiciel. Elle vise à structurer et organiser le code de manière à
assurer sa maintenabilité, sa réutilisabilité et son évolutivité [13]. Une bonne
conception permet de minimiser la complexité du logiciel, de réduire les
coûts de maintenance et d’améliorer la qualité du produit final. Plusieurs
principes fondamentaux guident la conception logicielle.


3.3.1   Abstraction et décomposition
    L’abstraction consiste à identifier les caractéristiques essentielles d’un
système tout en cachant les détails d’implémentation [4]. Elle permet de
simplifier la compréhension du système en ne mettant en avant que les as-
pects pertinents. La décomposition, quant à elle, divise un problème com-
plexe en sous-problèmes plus simples et plus faciles à gérer.
3.3. PRINCIPES FONDAMENTAUX DE LA CONCEPTION LOGICIELLE 123
   Un exemple courant est la gestion des paiements. Plutôt que d’écrire
une classe unique gérant tous les types de paiements (carte, PayPal, vire-
ment), on définit une interface Paiement, que chaque type de paiement im-
plémente séparément.




   FIGURE 3.1 – Exemple d’abstraction avec une interface de paiement


Le diagramme UML ci-dessus a été généré avec PlantUML 1 :

          Listing 3.1 – Code PlantUML pour l’interface Paiement
@startuml
interface Paiement {
  + effectuerPaiement ( montant : double )
}

class CarteBancaire implements Paiement {
  + effectuerPaiement ( montant : double )
}

class PayPal implements Paiement {
  + effectuerPaiement ( montant : double )
}

class Virement implements Paiement {
  + effectuerPaiement ( montant : double )
}
@enduml


  1. https://plantuml.com/fr/
124              CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM
3.3.2    Modularité et encapsulation
    La modularité favorise la séparation du logiciel en composants indépen-
dants et réutilisables, ce qui améliore la flexibilité du système [24]. L’encap-
sulation, un concept clé de la programmation orientée objet (POO), permet
de restreindre l’accès aux données et de protéger l’intégrité des objets en
définissant des interfaces claires.
    Un exemple classique d’encapsulation est la gestion d’un compte ban-
caire. Pour éviter toute modification directe du solde par des classes externes,
on le déclare comme un attribut privé et on fournit des méthodes publiques
pour interagir avec lui.




        FIGURE 3.2 – Encapsulation dans une classe CompteBancaire


3.3.3    Cohésion et couplage
     Une bonne conception cherche à maximiser la cohésion la mesure dans
laquelle les éléments d’un module sont fortement liés et servent un objec-
tif commun et à minimiser le couplage, c’est-à-dire la dépendance entre
les modules [16]. Un faible couplage rend un logiciel plus facile à tester et à
modifier.
     Idéalement on cherche à concevoir des classes qui n’ont qu’une seule
responsabilité claire en regroupant les méthodes et les données qui ont un
lien logique fort. Ceci permet de d’assurer une forte cohésion. Une faible
cohésion signifie qu’une classe contient des méthodes ou attributs non liés,
ce qui rend le code difficile à maintenir et à comprendre.
     Le couplage mesure le degré de dépendance entre différents modules
d’un logiciel [24]. Un faible couplage signifie que les modules sont indépen-
3.3. PRINCIPES FONDAMENTAUX DE LA CONCEPTION LOGICIELLE 125




                    FIGURE 3.3 – La classe UserManager


dants et peuvent évoluer séparément. Un couplage fort signifie que les mo-
dules dépendent trop les uns des autres, rendant les modifications risquées
et compliquées. Il faut réduire les dépendances directes entre les classes.
Pour ça, on va programmer pour des interfaces et des abstractions pour dé-
coupler les composants.
    L’objectif d’une bonne conception est donc de maximiser la cohésion et
minimiser le couplage pour rendre un logiciel plus flexible et maintenable.
Ces deux propriétés sont certainement les plus importantes pour réussir
une bonne conception.
    Prenons un exemple où un système de gestion des utilisateurs est mal
conçu, avec une classe unique UserManager qui gère trop de responsabilités
(faible cohésion).
  — Elle s’occupe de créer un utilisateur, authentifier un utilisateur et gérer
    la base de données.
  — Cela crée un fort couplage entre l’authentification et la gestion des uti-
    lisateurs.
    UserManager a trop de responsabilités : la création d’utilisateur, l’au-
thentification, la gestion de la base de données. Si on veut changer la mé-
thode d’authentification, on doit modifier UserManager, ce qui risque d’in-
troduire des bugs ailleurs (fort couplage).
    Pour améliorer la conception, nous allons séparer la logique en trois clas-
ses distinctes pour augmenter la cohésion et introduire une interface "Au-
thentificationService" pour réduire le couplage.
    UserService ne fait plus que la création d’utilisateur (forte cohésion).
Authentification s’occupe uniquement de l’authentification (faible cou-
126              CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM




              FIGURE 3.4 – L’interface AuthentificationService

plage avec UserService). Database est un module séparé qui gère la per-
sistance.


3.3.4   Séparation des responsabilités
     La séparation des responsabilités est un principe clé en conception lo-
gicielle. Il stipule qu’une classe ou un module doit être responsable d’une
seule tâche et ne doit pas assumer plusieurs rôles à la fois [16]. Ce principe
est directement lié au premier principe de SOLID : le Principe de Responsa-
bilité Unique (SRP - Single Responsibility Principle) [15].
     Séparer les responsabilités facilite la maintenance : si une classe a une
seule responsabilité, les changements sont plus localisés et affectent moins
d’autres parties du code. Cela améliore la lisibilité : une classe bien défi-
nie avec une seule responsabilité est plus compréhensible. Cela réduit le
couplage : les différentes parties du système sont plus indépendantes les
unes des autres. Le risque d’une mauvaise conception est d’avoir une classe
"Tout-en-un", une classe qui viole la séparation des responsabilités contient
des méthodes non liées qui devraient être réparties entre plusieurs classes.
3.3. PRINCIPES FONDAMENTAUX DE LA CONCEPTION LOGICIELLE 127




                 FIGURE 3.5 – La classe GestionCommande




                 FIGURE 3.6 – La classe CommandeService


    Exemple : Une classe GestionCommande qui s’occupe à la fois de la créa-
tion de commandes, de la gestion des paiements et de l’envoi des notifica-
tions. Si on veut modifier le mode de paiement, on risque d’affecter la ges-
tion des commandes et les notifications.
    Il faut une meilleure répartition des responsabilités

  — CommandeService ne fait plus que la gestion des commandes (forte
    cohésion).

  — PaiementService s’occupe uniquement du paiement (faible couplage
    avec CommandeService).

  — NotificationService gère les notifications sans dépendre du reste
    du système.
128               CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM




                  FIGURE 3.7 – La classe GestionEmploye

3.4     Les principes SOLID en programmation orientée
        objet
    Les principes SOLID, formalisés par Robert C. Martin [15], sont un en-
semble de bonnes pratiques pour concevoir des systèmes orientés objet flexi-
bles et maintenables. Chaque principe vise à améliorer la structuration du
code et à réduire le couplage.

3.4.1   Principe de Responsabilité Unique (Single Responsibility
        Principle - SRP)
    Principe de Responsabilité Unique : Une classe ne doit avoir qu’une seule
raison de changer. Cela signifie qu’une classe doit être responsable d’une
seule tâche ou fonctionnalité [15]. Une classe surchargée de responsabilités
devient difficile à maintenir et à tester. Ce principe est lié à celui concernant
la cohésion. Une classe avec une seule responsabilité a une cohésion forte.
    Cela facilite la maintenance : si une classe a plusieurs responsabilités,
toute modification dans une fonctionnalité risque d’impacter les autres. Cela
améliore également la lisibilité : Une classe avec une seule responsabilité
est plus facile à comprendre. Pour finir, cela favorise la modularité : Chaque
composant peut être modifié indépendamment des autres.
    Imaginons une classe GestionEmploye qui gère à la fois les données
d’un employé, la génération de rapports et la gestion des salaires. Si on veut
changer le format du rapport, on risque d’impacter la gestion des salaires.
    La solution est de séparer les responsabilités
  — Employe : Stocke les informations de l’employé.
3.4. LES PRINCIPES SOLID EN PROGRAMMATION ORIENTÉE OBJET 129




               FIGURE 3.8 – Les classes de la nouvelle solution

  — GestionSalaire : Gère les paiements.
  — RapportService : Génère les rapports.


3.4.2   Principe Ouvert/Fermé (Open/Closed Principle - OCP)
     Principe Ouvert/Fermé : Un module doit être ouvert à l’extension mais
fermé à la modification [18]. Cela implique que l’ajout de nouvelles fonc-
tionnalités doit se faire sans modifier le code existant, ce qui réduit les risques
d’introduction de bugs. L’utilisation de l’héritage et du polymorphisme faci-
lite l’application de ce principe.
     Ouvert à l’extension signifie qu’il doit être possible d’ajouter de nouvelles
fonctionnalités sans modifier le code existant. Fermé à la modification signi-
fie qu’une classe ou un module déjà testé et validé ne doit pas être directe-
ment modifié pour éviter d’introduire des bugs.
     Suivre ce principe permet de réduire le risque de régression : Modifier du
code en production peut par ailleurs causer des bugs imprévus. Cela amé-
liore également la maintenabilité : ajouter de nouvelles fonctionnalités sans
toucher au code existant simplifie le travail des développeurs. Cela facilite
aussi l’évolutivité : On peut enrichir un système sans casser ce qui fonc-
tionne déjà.
     Supposons une classe CalculateurRemise qui applique des réductions
sur les prix des produits en fonction de leur type (ProduitStandard ou Pro-
duitPremium) (figure 3.9).
130              CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM




          FIGURE 3.9 – Ne respecte pas le principe Ouvert/Fermé


    Chaque fois qu’un nouveau type de produit est ajouté (ex. ProduitVIP),
on doit modifier la classe CalculateurRemise. Cela va à l’encontre du prin-
cipe "fermé à la modification".
    On peut utiliser le polymorphisme pour
  — définir une interface Remise qui sera implémentée par différentes stra-
    tégies (RemiseStandard, RemisePremium, etc.) (figure 3.10).
  — CalculateurRemise dépend d’une abstraction (Remise) et non de
    types concrets, ce qui permet d’ajouter facilement de nouveaux types
    sans modifier la classe existante.
   Remise est une interface permettant d’ajouter des stratégies de remise
sans modifier CalculateurRemise. CalculateurRemise n’a pas besoin d’être
modifié quand on ajoute une nouvelle classe de remise (RemiseVIP, RemiseFi-
delite, etc.). Le système est extensible sans modifier le code existant


3.4.3   Principe de Substitution de Liskov (Liskov Substitution Prin-
        ciple - LSP)
    Introduit par Barbara Liskov en 1987, le principe de substitution de Lis-
kov (LSP) énonce que les classes dérivées (sous-classes) doivent pouvoir être
3.4. LES PRINCIPES SOLID EN PROGRAMMATION ORIENTÉE OBJET 131




             FIGURE 3.10 – Respecte le principe Ouvert/Fermé


utilisées à la place de leurs classes mères sans altérer le comportement at-
tendu du programme [1]. Ce principe est une extension du concept d’héri-
tage en programmation orientée objet, qui assure que les sous-classes res-
pectent les contrats définis par leurs superclasses. Il garantit ainsi la compa-
tibilité des types et évite des erreurs difficiles à détecter.
    Ce principe est essentiel pour préserver la robustesse et la cohérence
d’un logiciel. Une mauvaise application de l’héritage peut entraîner des vio-
lations du LSP, rendant le code fragile et imprévisible. Lorsque l’on substi-
tue une classe par une autre qui ne respecte pas totalement l’interface de
sa classe mère, des comportements inattendus peuvent survenir. Cela va à
l’encontre de la modularité et de la maintenabilité du code.
    Prenons un exemple pour illustrer une violation du LSP. Supposons une
classe Rectangle possédant deux attributs largeur et hauteur, ainsi que des
méthodes pour définir ces valeurs. Une classe Carre en hérite en imposant
que largeur et hauteur soient toujours égales (figure 3.11). À première vue,
cette hiérarchie semble correcte : un carré est un cas particulier d’un rec-
tangle. Cependant, elle pose un problème fondamental : si un programme
132              CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM




                   FIGURE 3.11 – Le LSP n’est pas respecté


utilise un Rectangle et modifie sa largeur sans affecter sa hauteur, il s’at-
tend à ce que seule la largeur change. Or, dans le cas de Carre, modifier une
dimension entraîne une modification involontaire de l’autre, brisant ainsi
les attentes du programme et violant le LSP.
    Pour corriger ce problème, il est préférable de ne pas forcer une relation
d’héritage entre Rectangle et Carre, mais plutôt de concevoir une abstrac-
tion commune, par exemple une interface Forme qui expose des méthodes
génériques de calcul d’aire et de périmètre (figure 3.12). Ainsi, chaque classe
implémente ces comportements de manière adaptée, sans altérer les prin-
cipes de substitution.
    Dans cette version, Rectangle et Carre ne partagent plus une relation
d’héritage stricte, mais implémentent une abstraction commune. Cela per-
met d’éviter les conflits et garantit que chaque classe respecte ses propres
règles tout en offrant une interface cohérente.
    Le principe de substitution de Liskov joue un rôle crucial dans la concep-
tion orientée objet en assurant la compatibilité des types et la réutilisation
du code sans surprises. Sa violation peut sembler subtile, mais elle conduit
à des architectures fragiles et difficiles à maintenir. En adoptant des abstrac-
tions bien pensées et en évitant les relations d’héritage inadéquates, on ga-
rantit un code plus robuste, évolutif et respectueux des principes du génie
3.4. LES PRINCIPES SOLID EN PROGRAMMATION ORIENTÉE OBJET 133




                   FIGURE 3.12 – Solution qui respecte le LSP


logiciel.

3.4.4       Principe de Ségrégation des Interfaces (Interface Segrega-
            tion Principle - ISP)
     Le principe de ségrégation des interfaces (ISP) stipule qu’une classe ne
doit pas être obligée d’implémenter des méthodes qu’elle n’utilise pas [15].
Il encourage la conception d’interfaces spécifiques et cohérentes plutôt que
des interfaces générales contenant un trop grand nombre de méthodes.
     En programmation orientée objet, une interface définit un contrat que
les classes implémentent. Cependant, si une interface devient trop impor-
tante, elle impose aux classes dérivées l’implémentation de méthodes qui
ne sont pas pertinentes pour elles. Cela entraîne une dépendance excessive
et nuit à la flexibilité du code. Une interface bien conçue doit être cohérente
avec les besoins des classes qui l’implémentent, ce qui facilite l’évolution du
code sans impact sur des fonctionnalités non concernées.
     Une violation de l’ISP se produit lorsqu’une interface unique regroupe
des méthodes qui ne sont pas applicables à toutes les classes qui l’implé-
mentent. Prenons un exemple où une interface Oiseau définit les méthodes
134              CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM




                    FIGURE 3.13 – Ne respecte pas l’ISP

voler(), marcher() et nager() (figure 3.13). Si nous avons des classes comme
Aigle et Pingouin, nous constatons un problème : le pingouin ne peut pas
voler, et il doit implémenter une méthode qui n’a aucun sens pour lui. Cette
situation mène à une conception fragile, où des classes implémentent des
méthodes qu’elles ne peuvent pas réellement utiliser.
    Pour corriger cela, nous devons diviser l’interface en plusieurs interfaces
plus petites et spécifiques aux capacités réelles des classes. Ainsi, au lieu
d’une unique interface Oiseau, nous pouvons définir trois interfaces dis-
tinctes : OiseauVolant, OiseauMarcheur et OiseauNageur (figure 3.14). Cha-
que classe implémentera uniquement l’interface correspondant à ses carac-
téristiques, garantissant ainsi une conception plus propre et évolutive.
    Dans ce schéma, l’interface Oiseau regroupe des méthodes qui ne sont
pas adaptées à toutes les classes qui l’implémentent. Le Pingouin est obligé
d’implémenter voler(), bien que cette méthode ne lui soit pas applicable,
ce qui représente une violation du principe ISP.
    Dans cette version, nous avons décomposé Oiseau en plusieurs inter-
faces spécialisées :
  — OiseauVolant ne contient que voler().
  — OiseauMarcheur ne contient que marcher().
  — OiseauNageur ne contient que nager().
3.4. LES PRINCIPES SOLID EN PROGRAMMATION ORIENTÉE OBJET 135




                         FIGURE 3.14 – Respecte l’ISP


Ainsi, chaque classe implémente uniquement les interfaces qui lui sont per-
tinentes. Le Pingouin n’a plus de méthode voler(), respectant ainsi le prin-
cipe de ségrégation des interfaces et améliorant la flexibilité du code.
    Le principe de ségrégation des interfaces est essentiel pour maintenir un
code modulaire, évolutif et facile à comprendre. En évitant les interfaces sur-
chargées, on réduit le couplage et on permet à chaque classe d’implémenter
uniquement ce dont elle a besoin. Cette approche favorise une meilleure or-
ganisation du code et facilite son extension sans altérer les parties existantes
du système.


3.4.5   Principe d’inversion des dépendances (Dependency Inver-
        tion Principle - DIP)
    Le principe d’inversion des dépendances (DIP) stipule que les modules
de haut niveau ne doivent pas dépendre des modules de bas niveau, mais
que les deux doivent dépendre d’abstractions [15]. Autrement dit, une classe
ne doit pas dépendre directement d’une implémentation concrète, mais plu-
tôt d’une interface ou d’une abstraction.
    Ce principe vise à réduire le couplage fort entre les composants d’un
système. Lorsqu’un module de haut niveau dépend d’une implémentation
concrète, toute modification de cette implémentation peut entraîner des ef-
136              CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM




      FIGURE 3.15 – Ne respecte pas principe d’injection de dépendance


fets en cascade et rendre l’évolution du code difficile. En introduisant des
interfaces, on crée une couche d’abstraction qui permet de remplacer une
implémentation sans impacter le code existant.
    Un problème classique qui viole ce principe arrive lorsque les classes de
haut niveau dépendent directement de classes de bas niveau, ce qui rend
les modifications complexes et risque d’introduire des erreurs. Une solution
consiste à injecter les dépendances via une interface, permettant ainsi une
plus grande flexibilité et favorisant les tests unitaires grâce à l’utilisation de
mocks ou de faux objets.
    Prenons un exemple concret : une classe GestionCommande qui dépend
directement d’une implémentation ServicePaiementStripe (figure 3.15).
Si demain on souhaite ajouter un autre service de paiement comme Service-
PaiementPayPal, il faudra modifier GestionCommande, ce qui enfreint le
principe d’injection de dépendance.
    Dans cette conception, GestionCommande dépend directement de Service-
PaiementStripe. Si l’on veut changer de service de paiement, il faudra mo-
difier GestionCommande, ce qui introduit un couplage fort et complique la
maintenance du code.
    Dans cette version améliorée, GestionCommande ne dépend plus direc-
tement d’une implémentation spécifique (ServicePaiementStripe), mais
d’une interface abstraite ServicePaiement. On peut ainsi ajouter de nou-
3.4. LES PRINCIPES SOLID EN PROGRAMMATION ORIENTÉE OBJET 137




                   FIGURE 3.16 – Respecte DIP
138               CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM
veaux services de paiement (ServicePaiementPayPal, ServicePaiement-
ApplePay, etc.) sans modifier GestionCommande, rendant le code plus mo-
dulaire et évolutif.
    Le principe d’inversion des dépendances (DIP) permet de réduire le cou-
plage en s’appuyant sur des abstractions plutôt que sur des implémenta-
tions concrètes. Cela facilite l’évolution du code sans modifications majeures
et améliore les tests unitaires en permettant de substituer facilement des im-
plémentations réelles par des mocks.


3.4.6   Synthèse des principes SOLID et discussion sur l’apport des
        LLM
     Les principes SOLID constituent un socle fondamental pour la concep-
tion logicielle orientée objet. Ils permettent guider la structuration d’un logi-
ciel de manière modulaire, flexible et évolutive, tout en réduisant les risques
de dette technique. Leur adoption favorise un code plus lisible, testable et
maintenable, répondant ainsi aux exigences des projets logiciels modernes.
     Le principe de responsabilité unique (SRP) assure qu’une classe n’ait
qu’une seule raison de changer, évitant ainsi un couplage excessif entre dif-
férentes fonctionnalités et assurant un plus forte cohésion. Le principe ou-
vert/fermé (OCP) garantit que le code est extensible sans devoir être modi-
fié, limitant ainsi les risques d’introduire des erreurs lors de l’ajout de nou-
velles fonctionnalités. Le principe de substitution de Liskov (LSP) veille à
ce que les sous-classes puissent être interchangées avec leurs classes mères
sans altérer le comportement attendu, garantissant ainsi la robustesse des
abstractions. Le principe de ségrégation des interfaces (ISP) encourage la
création d’interfaces spécifiques et adaptées aux besoins réels des classes,
réduisant ainsi le couplage inutile. Enfin, le principe d’inversion des dépen-
dances (DIP) impose que les modules dépendent d’abstractions plutôt que
d’implémentations concrètes, facilitant l’évolutivité et les tests unitaires.


L’impact des LLM sur l’application des principes SOLID

   Avec l’émergence des Large Language Models (LLM), comme GPT-4, Code
Llama ou Copilot, les développeurs disposent d’un nouvel outil puissant
3.4. LES PRINCIPES SOLID EN PROGRAMMATION ORIENTÉE OBJET 139
pour appliquer ces principes de manière efficace. Ces modèles de langage
peuvent assister la conception logicielle en fournissant :
  — Des explications et recommandations instantanées : Un LLM peut ana-
    lyser un bout de code et suggérer des améliorations basées sur les prin-
    cipes SOLID. Par exemple, il peut détecter une violation du SRP et re-
    commander une refactorisation.
  — La génération de modèles UML et d’architectures : Plutôt que de conce-
    voir manuellement une architecture, un LLM peut proposer un dia-
    gramme UML correspondant à une bonne conception en respectant
    les principes OCP et DIP.
  — L’automatisation de la détection des violations SOLID : En analysant
    du code source, un LLM peut signaler des interfaces trop larges (viola-
    tion de l’ISP) ou des classes dérivées qui modifient le comportement
    de leurs superclasses (violation du LSP).
  — La suggestion de refactorisation : Lorsqu’une classe est couplée trop
    fortement à une implémentation, un LLM peut recommander l’intro-
    duction d’une abstraction pour respecter le DIP.
  — L’aide à la documentation : L’un des défis des principes SOLID est qu’ils
    demandent une bonne compréhension et une documentation claire.
    Un LLM peut générer automatiquement des explications pédagogiques
    et des commentaires pour aider les développeurs à mieux structurer
    leur code.

Limites et défis de l’usage des LLM en conception logicielle

    Malgré leurs avantages, les LLM ne remplacent pas l’expertise humaine
et doivent être utilisés comme des assistants plutôt que des décideurs au-
tonomes. Plusieurs défis se posent dans leur intégration au processus de
conception logicielle :
  — Compréhension limitée du contexte métier : Un LLM peut proposer
    des solutions génériques conformes aux principes SOLID, mais il ne
    comprend pas toujours les contraintes spécifiques d’un projet. Une
    analyse humaine reste essentielle pour valider ses recommandations.
140              CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM
  — Risque de sur-généralisation : Les LLM s’appuient sur des données
    d’entraînement qui peuvent biaiser leurs suggestions vers des solu-
    tions classiques, sans toujours prendre en compte les spécificités du
    projet.
  — Besoins de validation et d’itération : Les suggestions d’un LLM doivent
    être revues et ajustées pour éviter des erreurs ou des implémentations
    inadaptées.
  — Dépendance aux outils et à l’environnement : Certains LLM sont inté-
    grés dans des IDE modernes (ex. GitHub Copilot, Tabnine), mais leur
    efficacité dépend du contexte d’utilisation et de la qualité des prompts
    fournis par le développeur.


Vers une intégration intelligente des LLM dans la conception logicielle

    À mesure que les LLM évoluent, leur intégration dans les outils de déve-
loppement pourrait faciliter l’application des principes SOLID de plusieurs
manières : L’analyse statique et dynamique du code en temps réel permet de
détecter les violations des principes SOLID tout en suggérant des refactori-
sations directement dans l’environnement de développement (IDE). La gé-
nération automatique de documentation UML et de schémas d’architecture
facilite la modélisation du système avant son implémentation. De plus, des
outils de revue de code augmentée par l’intelligence artificielle analysent
les Pull Requests afin d’identifier les mauvaises conceptions et proposer des
améliorations pertinentes. Enfin, les systèmes hybrides combinant IA et ex-
pertise humaine offrent une aide à la décision grâce aux modèles de langage
tout en laissant aux développeurs le contrôle final sur la conception.


Conclusion

    Les principes SOLID jouent un rôle essentiel dans la conception logi-
cielle, assurant des systèmes modulaires, maintenables et extensibles. Leur
application exige une compréhension approfondie et une rigueur dans la
structuration du code, ce qui peut représenter un défi, notamment dans les
projets complexes.
3.4. LES PRINCIPES SOLID EN PROGRAMMATION ORIENTÉE OBJET 141
    Avec l’essor des LLM, une nouvelle approche hybride émerge, où l’intel-
ligence artificielle accompagne les développeurs dans la mise en uvre des
bonnes pratiques de conception. Ces modèles permettent d’automatiser cer-
taines tâches, de faciliter la revue de code et de proposer des améliorations
basées sur les principes SOLID. Toutefois, ils ne remplacent pas le jugement
humain et doivent être utilisés avec discernement.
    L’avenir de la conception logicielle se dirige vers un équilibre entre ex-
pertise humaine et assistance IA, où les développeurs tirent parti des capa-
cités des LLM pour optimiser la conception, tout en conservant un contrôle
total sur les décisions architecturales. Dans ce contexte, l’apprentissage des
principes SOLID reste indispensable, car une bonne conception logicielle
repose avant tout sur une compréhension approfondie des bases du génie
logiciel.

3.4.7    Exemples d’utilisation de LLM
   Voici quelques exemples

    Prompt :

    Dis moi comment ce qui ne vas pas dans ce schéma par rapport aux principes de
    conception SOLID (copie du code PlantUML de la figure 3.17)


    Resultat :
    Claude 3.7 : Voici les problèmes avec ce schéma UML par rapport aux principes
    SOLID :
        1. Principe de Responsabilité Unique (Single Responsibility Principle)
             — La classe ‘Drone‘ a trop de responsabilités : elle gère à la fois son état
               (batteryLevel, currentLocation) et le comportement de livraison (de-
               liver).
             — La classe ‘Delivery‘ contient à la fois l’état de la livraison et la logique
               de mise à jour du statut.
        2. Principe d’Ouverture/Fermeture (Open/Closed Principle)
             — Le système n’est pas facilement extensible pour ajouter de nouveaux
               types de livraisons ou méthodes de transport.
142          CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM




      FIGURE 3.17 – Schéma passé à Claude au format plantuml
3.4. LES PRINCIPES SOLID EN PROGRAMMATION ORIENTÉE OBJET 143

             — La méthode ‘deliver()‘ dans ‘Drone‘ est rigide et ne permet pas d’ex-
               tension sans modification de la classe.
       3. Principe de Substitution de Liskov (Liskov Substitution Principle)
             — Les classes ‘SmallPackage‘ et ‘LargePackage‘ sont vides et n’ajoutent
               aucun comportement spécifique, ce qui peut suggérer un problème
               de conception.
             — Rien ne garantit que ces sous-classes peuvent être utilisées à la place
               de la classe ‘Package‘ sans problèmes.
       4. Principe de Ségrégation d’Interface (Interface Segregation Principle)
             — Absence d’interfaces pour définir des comportements spécifiques.
             — ‘Drone‘ est contraint à implémenter une méthode ‘deliver()‘ qui
               pourrait ne pas être appropriée pour tous les types de drones.
       5. Principe d’Inversion de Dépendance (Dependency Inversion Principle)
             — ‘Delivery‘ dépend directement des classes concrètes ‘Package‘ et
               ‘Drone‘ au lieu de dépendre d’abstractions.
             — Le couplage fort entre ‘Delivery‘, ‘Package‘ et ‘Drone‘ rend le système
               difficile à étendre et à tester.
       6. Autres problèmes de conception
             — Couplage fort entre les classes sans utilisation d’interfaces ou de
               classes abstraites.
             — Manque de séparation entre les entités de domaine et les comporte-
               ments.
             — Absence d’un mécanisme pour gérer différentes stratégies de livrai-
               son.
   Une refactorisation conforme aux principes SOLID introduirait des interfaces, sé-
   parerait les responsabilités, et inverserait les dépendances.




   Prompt :

   est-ce que tu pourrais faire cette refactorisation ?
144          CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM




      FIGURE 3.18 – Le schéma refactoré (produit en PlantUML)
3.4. LES PRINCIPES SOLID EN PROGRAMMATION ORIENTÉE OBJET 145
   Resultat :
   Claude 3.7 : Voici une refactorisation du schéma UML conforme aux principes SO-
   LID :
   Cette refactorisation respecte les principes SOLID :
      1. Principe de Responsabilité Unique (SRP)
            — J’ai séparé les responsabilités : ‘DeliveryStatus‘ gère uniquement
              l’état, ‘IDeliveryOperation‘ s’occupe des opérations de livraison.
            — Les véhicules (‘Drone‘, ‘Truck‘) ne gèrent que leurs propres états et
              capacités.
      2. Principe d’Ouverture/Fermeture (OCP)
            — Le système est maintenant extensible : on peut ajouter de nouveaux
              types de colis, véhicules ou stratégies de livraison sans modifier le
              code existant.
            — J’ai utilisé des interfaces qui permettent d’étendre le comportement
              par composition plutôt que par héritage.
      3. Principe de Substitution de Liskov (LSP)
            — Les sous-classes (comme ‘SmallPackage‘ et ‘LargePackage‘) peuvent
              être substituées à leurs classes mères sans altérer le comportement.
            — Les classes concrètes implémentent correctement les comporte-
              ments définis par leurs interfaces.
      4. Principe de Ségrégation d’Interface (ISP)
            — J’ai créé plusieurs interfaces spécifiques (‘IPackage‘, ‘ITransportVe-
              hicle‘, ‘IDeliveryOperation‘, ‘IDeliveryStatus‘) plutôt qu’une seule
              grande interface.
            — Chaque classe n’implémente que les interfaces dont elle a besoin.
      5. Principe d’Inversion de Dépendance (DIP)
            — ‘Delivery‘ dépend maintenant d’abstractions (‘IPackage‘, ‘ITrans-
              portVehicle‘, ‘IDeliveryStrategy‘) plutôt que de classes concrètes.
            — L’injection de dépendances est utilisée pour fournir les implémenta-
              tions concrètes.
      6. Autres améliorations :
            — Introduction du pattern Stratégie avec ‘IDeliveryStrategy‘ pour gérer
              différentes méthodes de livraison
            — Ajout d’une nouvelle classe ‘Truck‘ pour démontrer l’extensibilité
            — Utilisation du pattern État avec ‘DeliveryStatus‘
            — Classes abstraites (‘AbstractPackage‘, ‘AbstractVehicle‘) pour parta-
              ger du code commun
146                  CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM

               —
      Cette conception est plus flexible, maintenable et adaptable aux changements fu-
      turs.


   Cette proposition est peut être un peu complexe en fonction du pro-
blème posé mais elle propose une solution qui respecte tous les principes
SOLID. On pourrait poursuivre en demandant la documentation.

      Resultat :
      Mistral Le chat :
      Le schéma que vous avez fourni présente plusieurs violations des principes de
      conception SOLID. Voici une analyse détaillée des problèmes et des suggestions
      pour les corriger :
         1. Principe de Responsabilité Unique (SRP) Problème : La classe Delivery
            semble avoir plusieurs responsabilités. Elle gère à la fois l’état de la livraison
            et l’assignation du drone. Solution : Séparer les responsabilités en créant des
            classes distinctes pour gérer l’état de la livraison et l’assignation du drone.
         2. Principe Ouvert/Fermé (OCP) Problème : Les classes SmallPackage et Lar-
            gePackage héritent directement de Package sans ajouter de comportement
            spécifique. Cela peut rendre le système rigide et difficile à étendre. Solution :
            Utiliser des interfaces ou des classes abstraites pour définir des comporte-
            ments spécifiques aux types de colis.
         3. Principe de Substitution de Liskov (LSP) Problème : Les classes SmallPa-
            ckage et LargePackage n’ajoutent aucun comportement spécifique, ce qui
            peut violer le principe de substitution de Liskov. Solution : Assurez-vous que
            les sous-classes peuvent être substituées à leur classe parente sans altérer
            le comportement attendu.
         4. Principe de Ségrégation des Interfaces (ISP) Problème : La classe Drone a
            une méthode deliver qui prend un Package et une destination. Cela peut
            être trop spécifique et limiter la réutilisabilité. Solution : Définir des inter-
            faces plus granulaires pour les différentes responsabilités du drone.
         5. Principe d’Inversion des Dépendances (DIP) Problème : La classe Delivery
            dépend directement de la classe Drone. Cela crée un couplage fort entre les
            deux classes. Solution : Utiliser des interfaces pour définir les dépendances,
            ce qui permet de réduire le couplage.


    LeChat de Mistral.ai a fournit une solution en PlantUml sans que celà lui
soit demandé
3.4. LES PRINCIPES SOLID EN PROGRAMMATION ORIENTÉE OBJET 147




          FIGURE 3.19 – La version de leChat du refactoring
148              CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM
    On voit que pour des problèmes simples, les LLM sont capables de four-
nir des évaluations correctes de la validité des schémas et de proposer des
solutions plus ou moins sophistiquées. Il reste au concepteur à décider de
la version qui lui convient le mieux pour son problème et éventuellement à
l’adapter si nécessaire.


3.5     Les méthodes de conception
3.5.1   Introduction à la conception logicielle
    Dans le cycle de vie du développement logiciel, la conception logicielle
joue un rôle fondamental en assurant que le passage des besoins métier à
une solution technique soit structuré, efficace et maintenable. Elle inter-
vient après l’analyse des exigences et précède l’implémentation, constituant
ainsi un pont entre la compréhension du problème et sa réalisation concrète
sous forme de code. La conception logicielle ne se limite pas à un simple
exercice de modélisation ; elle vise avant tout à définir une architecture ro-
buste, des relations cohérentes entre les composants et des structures lo-
giques facilitant l’évolution du système. Un logiciel bien conçu est plus simple
à maintenir, plus évolutif et plus résistant aux changements futurs. À l’in-
verse, une conception déficiente peut entraîner une dette technique impor-
tante, des coûts de maintenance élevés et une rigidité limitant l’évolutivité
du produit [24].
    La conception logicielle peut être définie comme le processus consistant
à structurer un logiciel en composants interconnectés, selon une logique qui
permet de satisfaire les exigences fonctionnelles et non fonctionnelles. Elle
repose sur un ensemble de principes, de méthodes et de bonnes pratiques
permettant d’assurer que le logiciel réponde aux critères suivants :
  — Modularité : le système doit être divisé en composants réutilisables et
    autonomes.
  — Maintenabilité : les modifications futures doivent être faciles à inté-
    grer sans risque de casser le système.
  — Scalabilité : la conception doit permettre au logiciel d’évoluer sans
    compromettre ses performances.
3.5. LES MÉTHODES DE CONCEPTION                                                149
  — Séparation des responsabilités : chaque composant doit être respon-
    sable d’une seule fonction, facilitant ainsi son test et son évolution.

  — Faible couplage et forte cohésion : les composants doivent interagir
    de manière minimale tout en restant bien définis et cohérents.


    La conception logicielle s’appuie sur plusieurs outils et techniques, tels
que les diagrammes UML (Unified Modeling Language) pour visualiser les
relations entre les classes et les composants, les patrons de conception (de-
sign patterns) pour proposer des solutions éprouvées à des problèmes ré-
currents, ou encore les principes SOLID et GRASP qui guident la structura-
tion du code orienté objet.
     Historiquement, les premières méthodes de conception étaient linéaires
et prédictives, comme le modèle en cascade (Waterfall)[25], où la concep-
tion était une phase rigide et complète avant toute implémentation. Avec
l’évolution des besoins métier et l’émergence de nouvelles technologies, les
pratiques de conception se sont adaptées, intégrant des approches itératives
et agiles, où la conception est affinée tout au long du développement. Dans
ce contexte, les méthodes modernes comme Domain-Driven Design (DDD)
[8], Event-Driven Architecture (EDA) ou encore les architectures microser-
vices permettent une approche plus flexible et modulaire de la conception.
   Une des étapes les plus critiques en ingénierie logicielle est la transition
entre l’analyse et la conception. L’analyse vise à comprendre et formaliser les
besoins du client, généralement sous forme de cas d’utilisation (use cases)
ou de modèles métier. La conception, quant à elle, consiste à traduire ces
besoins en une structure technique exploitable.
    Cette transition repose sur l’identification des classes et des objets prin-
cipaux à partir des exigences métier, suivie de la définition des relations entre
ces classes sous forme de diagrammes UML. Elle implique également l’ap-
plication de principes de conception tels que GRASP, SOLID et les design
patterns afin de structurer le code de manière optimale.
    Une conception bien réalisée assure ainsi que l’implémentation sera plus
fluide, les tests plus faciles à automatiser, et l’évolution du logiciel plus aisée.
150              CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM
L’émergence des LLM dans la conception logicielle
     L’arrivée des Large Language Models (LLM), tels que GPT-4, Code Llama
ou GitHub Copilot, transforme progressivement le rôle de la conception lo-
gicielle. Ces modèles d’intelligence artificielle peuvent assister les concep-
teurs en générant des modèles UML à partir de descriptions textuelles, en
proposant des corrections et des optimisations basées sur des principes éprou-
vés comme SOLID ou GRASP, et en expliquant certaines décisions architec-
turales en fonction du contexte du projet. De plus, ils sont capables de détec-
ter des incohérences dans une conception et de suggérer des améliorations
pertinentes.
     Par exemple, un LLM peut analyser un scénario métier et suggérer une
première ébauche de conception sous forme de diagramme UML, ou encore
recommander un design pattern adapté à une situation donnée. Il peut éga-
lement proposer des refactorisations pour améliorer l’attribution des res-
ponsabilités en respectant GRASP.
     Cependant, bien que prometteurs, ces outils ne remplacent pas l’exper-
tise humaine. Ils restent limités dans leur compréhension des exigences mé-
tier complexes et doivent être utilisés avec un regard critique pour éviter des
choix architecturaux inappropriés.
     La conception logicielle est une phase essentielle du développement,
qui garantit que le logiciel sera robuste, évolutif et maintenable. Elle repose
sur des principes fondamentaux tels que la séparation des responsabilités,
la modularité et l’application de standards éprouvés comme GRASP et SO-
LID. Avec l’émergence des LLM, les ingénieurs logiciels disposent aujour-
d’hui d’outils avancés capables de les assister dans l’élaboration des archi-
tectures et la structuration du code. Toutefois, ces modèles doivent être uti-
lisés avec discernement, en complément de l’expertise humaine.
     Dans les sections suivantes, nous explorerons plus en détail la transi-
tion de l’analyse à la conception, les principes GRASP, et comment les LLM
peuvent aider à automatiser et optimiser ces processus.

3.5.2   Du modèle d’analyse au modèle de conception
    Le passage de l’analyse à la conception logicielle constitue une transi-
tion essentielle dans le développement d’un logiciel. À ce stade, il ne s’agit
3.5. LES MÉTHODES DE CONCEPTION                                            151
plus uniquement de comprendre et modéliser les besoins métier, mais de
traduire ces besoins en une architecture logicielle cohérente et exploitable.
Cette étape consiste à identifier les composants logiciels, leurs interactions,
ainsi que les principes de structuration qui garantiront un logiciel modu-
laire, maintenable et évolutif.
    L’enjeu principal de cette transition est d’éviter une correspondance trop
rigide entre les modèles d’analyse et les modèles de conception. En effet,
une modélisation purement métier (exprimée sous forme de diagrammes
de classes conceptuelles ou de cas d’utilisation) ne prend pas toujours en
compte les contraintes techniques, les performances ou la réutilisabilité du
code. Il est donc crucial d’introduire des abstractions techniques adaptées
tout en conservant l’intégrité des exigences fonctionnelles.
    Dans cette section, nous allons illustrer ce passage avec l’exemple que
nous avons déjà vu de conception d’un système de gestion des plannings
des pompiers dans une caserne, en tenant compte des contraintes régle-
mentaires et organisationnelles.

De l’analyse des besoins à la définition du modèle conceptuel
    Avant d’entrer dans la conception technique, nous devons analyser les
besoins fonctionnels et non fonctionnels du système. Dans notre cas, l’ap-
plication doit gérer les plannings des pompiers en respectant :
   1. Les disponibilités des pompiers : chaque pompier peut déclarer ses
      jours de disponibilité.
   2. Les besoins de la caserne : un nombre minimum de pompiers doit être
      affecté à chaque garde.
   3. Les compétences : certaines interventions nécessitent des qualifica-
      tions spécifiques (ex. conduite de camions, secours avancé, gestion
      des incendies complexes).
   4. Les limites réglementaires : un pompier ne peut pas dépasser un cer-
      tain nombre d’heures de garde par semaine et doit respecter des temps
      de repos obligatoires.
   À partir de cette analyse, nous pouvons identifier les principales entités
métier du système :
152             CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM




       FIGURE 3.20 – Modèle d’analyse pour une caserne (simplifié)


  — Pompier (nom, grade, compétences, disponibilités)
  — Garde (date, durée, pompiers affectés)
  — Caserne (besoin en effectifs par garde)
  — Réglementation (temps de repos minimum, heures maximales de
    service)
     Ces éléments sont représentés sous forme de diagramme de classes d’ana-
lyse (figure 3.20).
     Ce modèle conceptuel permet de comprendre le domaine métier, mais
il n’intègre pas encore les considérations techniques de l’implémentation.

Transformation du modèle d’analyse en modèle de conception
    Le passage de l’analyse à la conception implique d’introduire des abs-
tractions techniques, en intégrant des principes comme GRASP, SOLID et
les patrons de conception pour organiser le code efficacement.
    Dans notre modèle de conception, nous devons structurer l’application
de manière à :
  1. Séparer les responsabilités (principe SRP de SOLID)
  2. Réduire le couplage entre les composants (principe Low Coupling de
     GRASP)
3.5. LES MÉTHODES DE CONCEPTION                                           153
   3. Faciliter l’extension du système (principe OCP de SOLID)
   Pour cela, nous allons introduire des classes techniques qui interagiront
avec les classes métier (figure 3.21) :
  — PompierService : gère les informations des pompiers.
  — GardeService : planifie les gardes en fonction des disponibilités et
    des contraintes.
  — ReglementationService : vérifie la conformité des plannings avec
    les règles en vigueur.
  — NotificationService : envoie des alertes aux pompiers sur leurs af-
    fectations.
     Ces services permettent d’éviter d’avoir une seule classe centrale qui gère
toute la logique, ce qui améliorera la cohésion et réduira le couplage. Ce dé-
composition en quatre services est délibèrement exagérée. D’autres choix
seraient également acceptables comme de fusionner GardeService et Re-
glementationService en réduisant un peu la cohésion des classes mais on
voit tout de même l’intérêt de les séparer. Il est important de rappeler qu’il
y a toujours plusieurs solutions de conception.
     L’implémentation doit également intégrer des patrons de conception pour
faciliter la gestion des affectations :
  — Factory Method : pour créer des objets Garde en fonction des dispo-
    nibilités des pompiers.
  — Observer : pour notifier les pompiers lorsqu’ils sont affectés à une garde.
  — Strategy : pour permettre différentes stratégies d’affectation des gardes
    (priorité aux volontaires, rotation équilibrée, etc.).
    Ce modèle introduit des interfaces (PlanificateurGarde) et des ser-
vices spécialisés, améliorant la modularité et l’extensibilité du système. On
peut également améliorer le modèle en ajoutant de l’injection de dépen-
dance (DIP) pour les services et les repository qui eux ont en charge la ges-
tion de la persistance. Dans cette nouvelle version (figure 3.22,
  — PompierService reçoit une instance de PompierRepository via un
    constructeur ou un framework d’injection (ex. Spring).
154             CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM




FIGURE 3.21 – Diagramme de classe pour la conception de l’application ca-
serne

  — GardeService reçoit une instance de GardeRepository, PompierSer-
    vice et ReglementationService via injection.
  — Permet d’éviter que PompierService ou GardeService créent leurs
    propres instances des repositories, réduisant ainsi le couplage.
  — PompierRepository et GardeRepository définissent une interface
    pour l’accès aux bases de données.
  — PompierRepositoryImpl et GardeRepositoryImpl sont des implé-
    mentations concrètes, qui pourraient utiliser un ORM (ex. Hibernate,
    JPA).
  — findById(), save(), et findDisponibles() permettent de gérer les
    objets métier sans exposer la logique de stockage.


Apport des LLM dans cette transition
   Les LLM (Large Language Models) comme GPT-4, Code Llama ou Gi-
tHub Copilot peuvent faciliter cette transition en :
3.5. LES MÉTHODES DE CONCEPTION                                    155




FIGURE 3.22 – Diagramme de classe de conception incluant l’injection de
dépendance et la persistence
156                  CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM
  — générant automatiquement des modèles UML à partir d’une descrip-
    tion textuelle,
  — identifiant des classes techniques et des relations à partir des exigences
    métier,
  — recommandant des patrons de conception pour organiser la structure
    logicielle,
  — validant les modèles et suggérant des améliorations pour réduire le
    couplage ou améliorer la cohésion.
    Par exemple on peut demander à un LLM d’analyser un diagramme de
classe de conception par rapport aux bons principes de conception. Dans
le cas qui suit nous avons passé le diagramme PlantUML de la figure 3.22 à
Gemini.
      Prompt :

      Évalue ce diagramme de classe par rapport aux critères SOLID. Évalue également
      les niveaux de cohésion et de couplage


      Resultat :
      gemini-1.5-flash : Résultats de l’évaluation Ce diagramme de classe présente une
      architecture raisonnable, mais on peut améliorer certains aspects selon les prin-
      cipes SOLID et en examinant la cohésion et le couplage.
      Évaluation selon les principes SOLID :
         — S - Single Responsibility Principle (Principe de responsabilité unique) : La
           plupart des classes semblent respecter ce principe. Cependant, GardeSer-
           vice fait beaucoup de choses : assigner des pompiers, vérifier la conformité
           avec la réglementation, et envoyer des notifications. Il serait préférable de
           décomposer GardeService en plusieurs services plus petits (ex : GardeAssi-
           gnmentService, GardeComplianceService, GardeNotificationService).
         — O - Open/Closed Principle (Principe ouvert/fermé) : L’utilisation de l’inter-
           face PlanificateurGarde est un bon exemple de respect de ce principe. On
           peut ajouter de nouvelles stratégies de planification sans modifier le Gar-
           deService.
         — L - Liskov Substitution Principle (Principe de substitution de Liskov) :
           Ce principe semble respecté. Les types d’implémentations des inter-
           faces (PompierRepositoryImpl, GardeRepositoryImpl, PlanificateurStan-
3.5. LES MÉTHODES DE CONCEPTION                                                          157

          dard) peuvent être substitués à leurs interfaces respectives sans modifier
          le comportement attendu.
      — I - Interface Segregation Principle (Principe de ségrégation des interfaces) :
        Les interfaces sont relativement petites et ciblées. Il n’y a pas de signe
        évident de violation de ce principe.
      — D - Dependency Inversion Principle (Principe d’inversion des dépen-
        dances) : L’injection de dépendances est visiblement utilisée (ex : Pompier-
        Service dépend de PompierRepository via une injection de dépendance im-
        plicite). C’est une bonne pratique qui améliore la testabilité et la maintena-
        bilité.

   Cohésion :
      — Pompier : Cohésion élevée. Toutes les attributs sont directement liés à la
        représentation d’un pompier.
      — Garde : Cohésion élevée. Représente bien une garde avec ses attributs per-
        tinents.
      — Caserne : Cohésion élevée. Simple et bien définie.
      — Reglementation : Cohésion élevée. Contient les règles.
      — PompierRepository, GardeRepository : Cohésion élevée. Chacune gère un
        seul type d’entité.
      — PompierService, GardeService, ReglementationService : Cohésion
        moyenne à basse. GardeService a une responsabilité trop large, comme
        mentionné précédemment. Les autres services ont une cohésion plus
        élevée.
      — NotificationService : Cohésion élevée.

   Couplage : Le couplage est raisonnablement faible grâce à l’utilisation d’inter-
   faces et de l’injection de dépendances. Cependant, le GardeService a un couplage
   relativement élevé car il dépend de plusieurs autres services. Décomposer ce ser-
   vice réduirait le couplage.

   Améliorations suggérées :
      — Décomposer GardeService : Créer des services plus petits et plus spécialisés
        pour gérer les différentes responsabilités de GardeService.
      — Considérer un CaserneService : Si des opérations sur les casernes sont pré-
        vues, il serait judicieux de créer un service dédié.
158                  CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM

         — Gestion des erreurs : L’implémentation actuelle ne gère pas les erreurs. Il
           faut ajouter une gestion des exceptions ou des codes de retour pour signaler
           les problèmes.
         — Définition des listes : Spécifier le type des listes (ex : List<Pompier>,
           List<Date>).
         — Injection de dépendances explicite : Au lieu d’une injection implicite
           (constructeur non montré), utiliser une injection de dépendances explicite
           via le constructeur pour améliorer la lisibilité et la testabilité.
         — En résumé, le diagramme est un bon point de départ, mais une refactori-
           sation pour décomposer GardeService et gérer explicitement l’injection de
           dépendances améliorerait considérablement la qualité du code en respec-
           tant davantage les principes SOLID et en réduisant le couplage.


     Ici le résultat est intéressant mais discutable en particulier parce que le
LLM manque un peu d’information sur les intentions des différentes classe.
GardeService est une sorte de contrôleur et utilise déjà des services plus
petits et spécialisés. Le commentaire concernant sa décomposition n’est to-
talement pas justifié. Il aurait pu recommander de mettre en place des in-
terfaces pour ces services pour découpler la gestion des gardes d’implanta-
tions. Le commentaire concernant l’ajout d’une classe CaserneService est
sans doute en trop également. Il est fait une hypothèse qui n’a pas de jus-
tification. On peut également discuter le commentaire concernant la spé-
cification du type des listes. Ce n’est probablement pas indispensable. Ce
commentaire retourné de façon instantanée est cependant bien utile pour
conforter ou questionner le concepteur sur ses choix.
     La même question posée à ChatGPT donne le résultat suivant :

      Resultat :

      Évaluation du diagramme de classe par rapport aux critères SOLID
         1. Single Responsibility Principle (SRP)
            Le principe de responsabilité unique stipule qu’une classe ne doit avoir
            qu’une seule raison de changer.
            Pompier, Garde, Caserne, et Reglementation suivent ce principe, car elles
            encapsulent uniquement des données relatives à leurs responsabilités spé-
            cifiques. PompierService, GardeService, NotificationService, et Reglemen-
3.5. LES MÉTHODES DE CONCEPTION                                                            159

          tationService sont également conformes, car chaque service gère un aspect
          métier distinct (disponibilité, assignation, notification, conformité). Plani-
          ficateurStandard respecte également le SRP car il se concentre uniquement
          sur la planification des gardes.
          Globalement, le diagramme respecte bien le SRP.
       2. Open/Closed Principle (OCP)
          Les classes doivent être ouvertes à l’extension mais fermées à la modifica-
          tion.
          L’utilisation d’interfaces telles que PompierRepository et GardeRepository
          permet d’ajouter de nouvelles implémentations sans modifier les classes
          existantes. Le Pattern Strategy est appliqué via l’interface Planificateur-
          Garde, permettant d’ajouter d’autres stratégies de planification sans chan-
          ger la logique métier.
          Le diagramme est conforme à ce principe grâce aux interfaces et aux stra-
          tégies.
       3. Liskov Substitution Principle (LSP)
          Les objets des sous-classes doivent pouvoir être remplacés par des objets
          de la classe parente sans altérer la fonctionnalité.
          Les classes PompierRepositoryImpl et GardeRepositoryImpl implémentent
          correctement les interfaces PompierRepository et GardeRepository. Les im-
          plémentations peuvent être substituées sans problème.
          Le diagramme est conforme au principe LSP.
       4. Interface Segregation Principle (ISP)
          Les interfaces doivent être spécifiques à un rôle et non générales.
          Les interfaces PompierRepository, GardeRepository et PlanificateurGarde
          sont bien définies et spécialisées. Aucune interface ne contient de méthodes
          non pertinentes ou inutilisées.
          Le diagramme respecte l’ISP.
       5. Dependency Inversion Principle (DIP)
          Les modules de haut niveau ne doivent pas dépendre de modules de bas
          niveau, mais d’abstractions.
          Les services utilisent l’injection de dépendance via les interfaces Pompier-
          Repository et GardeRepository. Les dépendances sont inversées avec l’uti-
          lisation de services pour les opérations métier et de notification.
          Le principe DIP est respecté grâce à l’injection de dépendance.

   Évaluation de la Cohésion et du Couplage
   Cohésion La cohésion est élevée dans les classes métier (par exemple, Pom-
   pier, Garde, Caserne) car chaque classe encapsule les attributs directement liés à
160                   CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM

      son rôle. Les services sont également cohérents car chaque service traite une res-
      ponsabilité métier spécifique.
      Les niveaux de cohésion sont globalement élevés.

      Couplage Le couplage est relativement faible grâce à l’utilisation d’interfaces
      (réduction de la dépendance directe). Le pattern Strategy permet de remplacer les
      stratégies de planification sans modifier la classe GardeService. Les services ne sont
      pas directement liés aux implémentations des dépôts, ce qui réduit également le
      couplage.
      Le diagramme présente un faible couplage, conformément aux bonnes pratiques.


      Synthèse
      Ce diagramme est bien conçu selon les principes SOLID. Les niveaux de cohésion
      sont élevés et le couplage est réduit grâce à l’utilisation judicieuse des interfaces et
      de l’injection de dépendance. De plus, l’usage du pattern Strategy pour la planifi-
      cation des gardes améliore la flexibilité et l’extensibilité du système. Les responsa-
      bilités sont clairement séparées, et les dépendances sont correctement inversées.



    Ainsi, grâce aux LLM, la conception logicielle peut être améliorée en temps
réel, permettant aux ingénieurs de tester différentes architectures et d’appli-
quer plus facilement les principes GRASP et SOLID.
     Le passage de l’analyse à la conception est une étape clé du développe-
ment logiciel. Il nécessite une transformation du modèle métier en modèle
technique, en intégrant des principes de conception solides et des abstrac-
tions adaptées. Avec l’aide des LLM, cette transition devient plus fluide, per-
mettant d’automatiser certaines tâches de conception et d’optimiser les mo-
dèles existants. Toutefois, ces outils restent des assistants et ne remplacent
pas le jugement humain dans la prise de décision architecturale. En particu-
lier, il est une opération importante dans le passage de l’analyse à la concep-
tion. C’est celle qui consiste à assigner des responsabilités aux classes, voire
à créer de nouvelles classes pour leur assigners ces responsabilités. C’est ce
qui a été fait dans le problème que nous avons vu ici avec des classes res-
ponsable de la persistance par exemple. Le chapitre suivant est consacré
à GRASP (General Responsibility Assignement Software Patterns), présenté
par Craig Larman dans son livre [13], qui est une boite à outils permettant de
réfléchir à l’assignation des responsabilités à des classes lors de la concep-
3.5. LES MÉTHODES DE CONCEPTION   161
tion d’un logiciel.
162   CHAPITRE 3. CONCEPTION LOGICIELLE AVEC DES LLM
Chapitre 4

Les principes GRASP :
Attribution des responsabilités
aux classes

     Dans la conception logicielle orientée objet, l’attribution des responsa-
bilités est une question centrale. Elle consiste à déterminer quelles classes
doivent prendre en charge quelles fonctions au sein du système. Une mau-
vaise répartition des responsabilités peut entraîner un code rigide, difficile
à maintenir et fortement couplé, tandis qu’une bonne répartition favorise
un logiciel modulaire, extensible et facilement testable.
    L’attribution des responsabilités ne repose pas uniquement sur des choix
intuitifs ou sur une simple correspondance entre les objets du monde réel et
les classes du logiciel. Elle suit un ensemble de principes et de bonnes pra-
tiques permettant de structurer le code de manière efficace. Parmi ces prin-
cipes, GRASP (General Responsibility Assignment Software Patterns) pro-
pose un cadre méthodologique qui aide les concepteurs à prendre des déci-
sions rationnelles et cohérentes dans l’affectation des responsabilités[13].
    Les principes GRASP ne sont pas des règles strictes, mais des lignes di-
rectrices permettant aux concepteurs de prendre des décisions éclairées et
justifiées dans la répartition des responsabilités. Ils répondent à des ques-
tions courantes telles que :


                                     163
164                                    CHAPITRE 4. LES PRINCIPES GRASP
  — Quelle classe doit être responsable de la création d’un objet ?
  — Où placer une certaine logique métier pour éviter la duplication et le
    couplage excessif ?
  — Comment organiser les interactions entre objets pour garantir flexibi-
    lité et maintenabilité ?
  — Comment protéger certaines parties du système contre les change-
    ments futurs ?

    En appliquant ces principes, un système devient plus modulaire, plus
évolutif et plus robuste face aux changements. Par ailleurs, ils s’intègrent
parfaitement avec d’autres bonnes pratiques de conception, notamment les
principes SOLID et les patrons de conception.
    Dans la section suivante, nous allons détailler les neuf principes GRASP,
illustrés par des exemples concrets et des diagrammes UML, afin de mieux
comprendre comment ces principes peuvent guider l’attribution des res-
ponsabilités dans un système logiciel. Ces principes s’appuient sur des no-
tions fondamentales comme l’encapsulation, le faible couplage, la haute co-
hésion, l’indirection et la protection contre les variations.


4.1    Le principe créateur
     L’un des choix les plus fondamentaux en conception logicielle est qui est
responsable de la création des objets ?. La réponse à cette question influence
directement le couplage, la maintenabilité et l’évolutivité du système. Le
principe de Créateur (Creator) de GRASP aide à attribuer cette responsa-
bilité de manière cohérente, en évitant que la création des objets soit dis-
persée de manière incontrôlée dans tout le code. Une mauvaise gestion des
instanciations (c’est-à-dire faire des new partout sans réflexion) crée une dé-
pendance forte entre les classes et réduit considérablement la flexibilité du
système.
     Quand une classe A crée une instance d’une classe B en utilisant direc-
tement new B(), elle établit une dépendance forte entre ces deux classes.
Cela signifie que tout changement dans B peut affecter A, et que A ne peut
pas fonctionner avec une autre implémentation sans être modifiée.
4.1. LE PRINCIPE CRÉATEUR                                                 165




         FIGURE 4.1 – Couplage fort entre GardeService et Garde


    Une classe A devrait créer une instance de la classe B si l’une des condi-
tions suivantes est remplie :
  — A contient B (agrégation ou composition).
  — A utilise B de manière intensive.
  — A stocke B en tant qu’attribut.
  — A a les informations nécessaires pour initialiser B correctement.
    Imaginons une classe GardeService qui gère les plannings des pom-
piers et qui doit créer des objets Garde. Si GardeService crée directement
des instances de Garde, on introduit un couplage fort entre les deux classes.
GardeService est fortement couplé à Garde car il instancie directement
l’objet (figure 4.1). Si la création d’un Garde évolue (ex. ajout de nouvelles
règles métier), il faudra modifier GardeService.
public class GardeService {
    public void creerGarde ( Date date , int duree ) {
        Garde garde = new Garde ( date , duree ) ; //
           Dépendance forte !
        // Logique métier ...
    }
}
166                                    CHAPITRE 4. LES PRINCIPES GRASP
     GardeService dépend directement de Garde, ce qui signifie que toute
modification du constructeur de Garde impactera GardeService. Il est im-
possible de remplacer Garde par une sous-classe ou une autre implémenta-
tion sans modifier GardeService. Le couplage est fort : GardeService n’est
pas réutilisable pour d’autres types de gardes (ex. GardeSpéciale).
     Lorsque des instanciations (new) sont disséminées un peu partout dans
un programme, cela complexifie la maintenance et empêche toute évolu-
tion flexible du système. Les classes sont difficile à tester, il est impossible
d’injecter des objets simulés (mock) pour les tests unitaires. On ne peut pas
substituer Garde par une version factice pour tester GardeService. Si on
veut utiliser un autre type de Garde (ex. GardeSpéciale), il faut modifier chaque
endroit où new Garde() est utilisé. Les possibilités d’extension sont réduites.
Il n’est pas possible d’appliquer le principe Ouvert/Fermé (OCP) de SOLID.
Chaque changement dans Garde oblige à modifier tout le code qui l’instan-
cie.
     On propose de créer une classe dédiée à la création des objets (GardeFac-
tory) prend en charge la création des instances de Garde, réduisant ainsi le
couplage. Cette solution peut paraître un peu extrême dans ce simple cas et
c’est vrai. Chaque décision de conception peut être discutable. Dans le cas
présent nous l’utilisons à titre d’illustration (figure 4.2)
     GardeFactory est maintenant responsable de la création des objets Garde.
GardeService ne dépend plus directement de Garde, ce qui facilite les évo-
lutions concernant la création. Il devient possible d’implémenter plusieurs
stratégies de création de Garde sans impacter GardeService.

// Fabrique dédiée à la création des objets Garde
public class GardeFactory {
    public Garde creerGarde ( Date date , int duree ) {
        return new Garde ( date , duree ) ;
    }
}

// GardeService utilise maintenant GardeFactory
public class GardeService {
    private GardeFactory factory ;

      // Injection de la dépendance
4.1. LE PRINCIPE CRÉATEUR                                          167




      FIGURE 4.2 – GardeFactory a la responsabilité de création.
168                                  CHAPITRE 4. LES PRINCIPES GRASP
      public GardeService ( GardeFactory factory ) {
          this . factory = factory ;
      }

      public void creerGarde ( Date date , int duree ) {
          Garde garde = factory . creerGarde ( date , duree ) ;
             // Indirection et découplage
          // Logique métier ...
      }
}

   On pourrait utiliser l’injection de dépendances pour aller encore un peu
plus loin dans le découplage

// Interface pour respecter le DIP
public interface FabriqueGarde {
    Garde creerGarde ( Date date , int duree ) ;
}

// Implémentation concrète
public class GardeFactory implements FabriqueGarde {
    public Garde creerGarde ( Date date , int duree ) {
        return new Garde ( date , duree ) ;
    }
}

// Service utilisant l ’ injection de dépendances
public class GardeService {
    private FabriqueGarde fabriqueGarde ;

      // Injection via le constructeur
      public GardeService ( FabriqueGarde fabriqueGarde ) {
          this . fabriqueGarde = fabriqueGarde ;
      }

      public void creerGarde ( Date date , int duree ) {
          Garde garde = fabriqueGarde . creerGarde ( date ,
             duree ) ; // Totalement découplé
          // Logique métier ...
      }
4.2. LE PRINCIPE D’EXPERT EN INFORMATION                                      169
}

    Ne pas respecter le principe Créateur conduit à un code rigide et difficile
à faire évoluer, à un fort couplage entre classes, rendant les modifications
risquées et une plus grande difficulté à tester car les objets ne peuvent pas
être remplacés par des mocks.
    En appliquant le principe Créateur avec une fabrique et une injection
de dépendances, on obtient un code plus flexible et modulaire, respectant
le DIP, une meilleure testabilité, grâce à l’injection de GardeFactory et une
réduction du couplage, facilitant l’évolution du système.
    Ainsi, au lieu d’écrire des new partout dans le code sans réflexion, il est
préférable d’adopter une approche centralisée, où la création des objets est
structurée et découplée via des fabriques dédiées et des interfaces.


4.2    Le principe d’Expert en Information
    Le principe d’Expert en Information (Information Expert) de GRASP pro-
pose une solution claire : attribuer une responsabilité à la classe qui possède
naturellement les informations nécessaires pour l’exécuter. Ce principe fa-
vorise une répartition logique des responsabilités et améliore l’organisation
du code.
    Lorsqu’une classe ne dispose pas directement des informations néces-
saires pour réaliser une tâche, elle doit demander ces informations à d’autres
classes. Cela introduit un couplage inutile et peut conduire à des violations
de l’encapsulation. Plusieurs problèmes peuvent se poser si on ne respecte
pas ce principe. D’abord, il peut y avoir un couplage excessif : Une classe
qui dépend d’autres pour obtenir des informations devient trop liée à elles.
Toute modification de ces classes risque d’impacter l’ensemble du système.
Ensuite, le code sera plus difficile à maintenir : Si une classe effectue des cal-
culs à partir de données qu’elle ne possède pas directement, toute modifica-
tion des règles métier oblige à modifier plusieurs classes au lieu d’une seule.
Enfin, il risque d’y avoir violation de l’encapsulation : Une classe ne devrait
pas devoir demander des détails internes à une autre classe pour accomplir
une tâche.
    Le principe d’Expert en Information recommande que chaque objet gère
170                                        CHAPITRE 4. LES PRINCIPES GRASP
lui-même ses propres données et effectue les traitements associés. Une classe
A doit exécuter une opération si elle possède toutes les informations néces-
saires. Sinon, cette responsabilité devrait être déléguée à une autre classe.
    Dans notre système de gestion des pompiers, nous devons calculer le
nombre total d’heures travaillées par un pompier en fonction des gardes
auxquelles il a participé. Dans cette version, la classe GardeService cal-
cule le total des heures travaillées à partir des informations contenues dans
Pompier.
public class GardeService {
    public int c a lc u l e r H e u r e s T r a v a i l l e e s ( Pompier
       pompier ) {
        int total = 0;
        for ( Garde garde : pompier . getGardes () ) {                            //
           Accès direct à l ’ état interne
            total += garde . getDuree () ;
        }
        return total ;
    }
}

    GardeService doit accéder directement aux gardes d’un Pompier, ce
qui viole l’encapsulation. GardeService doit connaître la structure interne
de Pompier, ce qui crée une forte dépendance. Si la logique de calcul change
(ex. prise en compte des pauses), il faudra modifier GardeService au lieu
de Pompier, ce qui n’est pas logique.
    Avec le principe d’Expert en Information, c’est la classe Pompier qui doit
connaître ses propres heures travaillées, car elle possède déjà les données
nécessaires (ses gardes).
public class Pompier {
    private List < Garde > gardes ;

      public int c a lc u l e r H e u r e s T r a v a i l l e e s () {   // L ’
         expert en information est Pompier
          int total = 0;
          for ( Garde garde : gardes ) {
              total += garde . getDuree () ;
          }
4.2. LE PRINCIPE D’EXPERT EN INFORMATION                                                      171
              return total ;
      }
}

    Pompier est responsable de ses propres données et les manipule lui-
même. GardeService n’a plus besoin d’accéder aux gardes d’un pompier.
Cela entraîne une réduction du couplage. Si la logique métier évolue (ex. in-
tégration des pauses), seule la classe Pompier sera modifiée, et non GardeSer-
vice.
    Il est donc important de respecter ce principe. Cela évite un couplage
excessif quand des classes accèdent aux données d’autres classes au lieu de
laisser ces classes gérer leurs propres données. Cela évite également une vio-
lation de l’encapsulation quand une classe doit exposer ses détails internes
au lieu d’offrir des méthodes dédiées. Enfin, cela évite d’avoir des difficul-
tés de maintenance quand un changement dans les règles métier impacte
plusieurs classes au lieu d’une seule.
    Ainsi, chaque objet gère lui-même ses propres données, réduisant d’au-
tant le couplage. On assure une meilleure encapsulation et moins de dépen-
dances entre les classes. La maintenance est simplifiée. Une modification
impacte une seule classe et non plusieurs.
    Avec un LLM on peut essayer de vérifier si le principe est respecté ou
demander comment faire pour le respecter.

    Prompt :

    Est-ce que tu peux me dire quelle classe doit avoir la responsabilité du calcul des
    heures travaillées d’un pompier dans ce schéma : (Schema en PlantUML)


    Resultat :
    Claude 3.7 : Pour le calcul des heures travaillées d’un pompier, je suggère d’attribuer
    cette responsabilité à la classe ‘PompierService‘.
    Voici pourquoi :
          1. ‘PompierService‘ gère déjà les données des pompiers, comme l’indique la
             relation "gère les données de" entre ‘PompierService‘ et ‘Pompier‘.
          2. Le calcul des heures travaillées est une opération qui concerne directement
172                                            CHAPITRE 4. LES PRINCIPES GRASP

             les données d’un pompier, notamment ses affectations aux gardes.
          3. Cette classe possède déjà la méthode ‘getDisponibilites(pompier : Pom-
             pier)‘, ce qui montre qu’elle s’occupe de la gestion du temps des pompiers.
          4. Dans une architecture orientée services comme celle-ci, il est logique que le
             service gérant une entité soit aussi responsable des calculs associés à cette
             entité.
      Pour implémenter cette fonctionnalité, vous pourriez ajouter une méthode comme
      ‘calculerHeuresTravaillees(pompier : Pompier, periode : Periode)‘ à la classe ‘Pom-
      pierService‘. Cette méthode pourrait :
         — - Récupérer toutes les gardes auxquelles le pompier a participé durant la
           période spécifiée
         — - Calculer la somme des durées de ces gardes
         — - Retourner le total des heures travaillées
      Cette approche permettrait ensuite à ‘ReglementationService‘ d’utiliser ce calcul
      pour vérifier la conformité avec les règles d’heures maximum, tout en respectant
      le principe de séparation des responsabilités.


    Ici on voit que Claude propose une autre solution qui est également per-
tinente mais qu’on pourrait discuter pour différentes raisons en particulier
parce qu’elle va obliger Pompier à donner des informations sur sa représen-
tation à PompierService.


4.3       Le principe de Contrôleur
     Dans une architecture orientée objet, l’une des premières décisions de
conception est de déterminer quelle classe doit gérer les interactions entre
l’utilisateur et le système. Il serait tentant d’attribuer cette responsabilité aux
classes métier, mais cela mélangerait la logique applicative et la logique mé-
tier, rendant le code difficile à maintenir.
     Le principe de Contrôleur (Controller) de GRASP résout ce problème en
introduisant une couche intermédiaire entre l’interface utilisateur et le mo-
dèle métier. Un Contrôleur est une classe responsable de recevoir les événe-
ments (ex. clics, requêtes HTTP), de déclencher les actions appropriées sur
les objets du domaine et d’orchestrer les appels aux différents services.
     Une application logicielle repose souvent sur trois couches principales :
4.3. LE PRINCIPE DE CONTRÔLEUR                                            173
  — L’interface utilisateur (UI) : interagit avec l’utilisateur (ex. une page
    web ou une application mobile).
  — La logique métier : contient les règles et les objets métier (ex. Pompier,
    Garde).
  — La couche d’application (Controller) : sert d’intermédiaire entre l’UI
    et la logique métier.
Sans un contrôleur, plusieurs problèmes apparaissent. D’abord un couplage
fort entre l’UI et la logique métier : l’interface graphique ou les API inter-
agissent directement avec les objets métier. Tout changement dans l’UI im-
plique une modification du modèle, et inversement. Il peut également y avoir
unne violation du principe de responsabilité unique (SRP) : une classe Pom-
pier ou GardeService se retrouve à gérer à la fois la logique métier et la
gestion des requêtes. Pour finir, cela peut également entrainer des difficul-
tés à tester et à faire évoluer le système : il devient impossible de tester la
logique métier sans une interface graphique. Une réorganisation de l’inter-
face (ex. passage d’un site web à une API REST) impose des modifications
dans la logique métier.
    Le principe de Contrôleur permet donc de séparer ces responsabilités
et de rendre le code plus modulaire. Le principe recommande d’attribuer la
responsabilité du contrôle à une classe représentant un "cas d’utilisation"
de haut niveau (ex. GardeController pour gérer les plannings des pom-
piers) ou à un objet façade gérant les interactions externes avec le système.
    Dans un système Web ou avec une API 1 REST, les contrôleurs sont gé-
néralement des points d’entrée qui reçoivent les requêtes utilisateur et ap-
pellent les services appropriés. Prenons l’exemple concret de la gestion de
planning de pompiers. Nous devons concevoir une API permettant d’affec-
ter des pompiers à une garde. L’utilisateur envoie une requête via une inter-
face graphique ou un appel API REST, et le système doit :
  — Recevoir la requête (interface utilisateur).
  — Valider les données (vérifier que les pompiers sont disponibles).
  — Déléguer la gestion des gardes à un service métier (GardeService).
  — Retourner une réponse à l’utilisateur.
  1. Application Programming Interface
174                                    CHAPITRE 4. LES PRINCIPES GRASP
   Dans cette première version, l’interface utilisateur appelle directement
GardeService, ce qui couple fortement l’UI et la logique métier.
      public class GardeService {
      public void assignerPompier ( Pompier pompier , Garde
         garde ) {
          if (! pompier . estDisponible ( garde . getDate () ) ) {
               // Logique metier appelée directement
              throw new Il l e g al A r g um e n t Ex c e p ti o n ( " Pompier
                    non disponible " ) ;
          }
          garde . ajouterPompier ( pompier ) ;
      }
}

    L’interface utilisateur doit appeler directement GardeService, ce qui
couple les deux couches. Si on décide de changer l’UI (ex. passer d’un site
web à une API REST), il faudra modifier GardeService. La gestion des er-
reurs et des validations est mélangée avec la logique métier.
    En introduisant un contrôleur, on sépare les responsabilités. Le contrô-
leur gère les requêtes et valide les données. La logique métier est encapsulée
dans GardeService.
// Controleur ( point d ’ entrée de l ’ application )
public class GardeController {
    private GardeService gardeService ;

      // Injection de dépendance
      public GardeController ( GardeService gardeService ) {
          this . gardeService = gardeService ;
      }

      public Response assignerPompier ( int idPompier , int
         idGarde ) {
          try {
              gardeService . assignerPompier ( idPompier ,
                  idGarde ) ;
              return new Response ( " Affectation reussie " ,
                  200) ;
          } catch ( Exception e ) {
4.3. LE PRINCIPE DE CONTRÔLEUR                                             175
                return new Response ( " Erreur : " + e .
                   getMessage () , 400) ;
           }
     }
}

// Service ( logique métier )
public class GardeService {
    private PompierRepository pompierRepo ;
    private GardeRepository gardeRepo ;

     public GardeService ( PompierRepository pompierRepo ,
        GardeRepository gardeRepo ) {
         this . pompierRepo = pompierRepo ;
         this . gardeRepo = gardeRepo ;
     }

     public void assignerPompier ( int idPompier , int
        idGarde ) {
         Pompier pompier = pompierRepo . findById (
            idPompier ) ;
         Garde garde = gardeRepo . findById ( idGarde ) ;

           if (! pompier . estDisponible ( garde . getDate () ) ) {
               throw new Il l e g al A r g um e n t Ex c e p ti o n ( " Pompier
                    non disponible " ) ;
           }

           garde . ajouterPompier ( pompier ) ;
           gardeRepo . save ( garde ) ;
     }
}

    GardeController gère la requête et valide l’entrée utilisateur. GardeService
ne dépend plus de l’interface utilisateur le modèle métier est réutilisable.
L’application est plus modulaire : on pourrait maintenant utiliser le même
GardeService pour une API REST, une interface graphique, ou un script en
ligne de commande.
    L’ajout de la classe GardeController sert d’intermédiaire entre la classe
176                          CHAPITRE 4. LES PRINCIPES GRASP




      FIGURE 4.3 – Ajout de la classe GardeControleur
4.4. LE PRINCIPE DE FAIBLE COUPLAGE                                             177
métier GardeService et l’interface utilisateur. Cela permet une meilleure
isolation de cette partie métier qui est découplée de l’UI. Cela permet en
outre de faire fonctionner le même composant métier avec différents type
d’UI. Cela facilite également la maintenance et les tests ainsi que l’évolution.


4.4     Le principe de faible couplage
    L’un des défis majeurs en conception logicielle est de garantir qu’un sys-
tème soit flexible, évolutif et facile à maintenir. Pour cela, il est essentiel que
les différentes classes et composants du système ne soient pas trop dépen-
dants les uns des autres. Un couplage excessif entraîne une architecture ri-
gide, où la modification d’un module a des effets en cascade sur le reste du
code, augmentant ainsi les risques d’erreurs et les coûts de maintenance.
    Le principe de Faible Couplage (Low Coupling) de GRASP recommande
de réduire au maximum les dépendances inutiles entre les classes. Un sys-
tème bien conçu doit permettre d’effectuer des changements localisés, sans
nécessiter de refactoriser de larges portions du code. Ce principe est fon-
damental pour assurer la modularité, améliorer la testabilité et faciliter la
réutilisation des composants.
    Un couplage fort signifie que deux classes sont fortement dépendantes
l’une de l’autre. Lorsqu’une classe connaît trop de détails sur une autre et dé-
pend directement de son implémentation, elle devient vulnérable aux chan-
gements. Toute modification dans la classe dont dépendent les autres peut
obliger à mettre à jour toutes les classes qui l’utilisent, ce qui rend le code fra-
gile et difficile à faire évoluer. Dans un projet logiciel, ce problème est parti-
culièrement visible lorsque les classes interagissent directement sans passer
par des abstractions comme les interfaces. Une modification mineure dans
une classe risque alors d’avoir un impact imprévu sur l’ensemble du projet,
ce qui complique la maintenance et rend les tests unitaires plus difficiles à
isoler.
    L’un des signes révélateurs d’un couplage excessif est la présence d’un
grand nombre d’instanciations directes (new) dans le code, ce qui empêche
de remplacer facilement un objet par un autre. Un autre indicateur est la
dépendance explicite à des classes spécifiques au lieu d’interfaces ou d’abs-
tractions, ce qui rend la réutilisation difficile dans d’autres contextes.
178                                  CHAPITRE 4. LES PRINCIPES GRASP
    La meilleure approche pour réduire le couplage consiste à introduire des
interfaces et à utiliser des mécanismes d’injection de dépendances. Plutôt
que de faire dépendre une classe d’une autre directement, il est préférable
de passer par une abstraction qui définira un contrat d’interaction entre les
objets. Cela permet de remplacer facilement une implémentation sans im-
pacter le reste du système.
    Dans le cadre de notre application de gestion des plannings des pom-
piers, supposons que nous ayons une classe GardeService qui gère les gardes
des pompiers et une classe NotificationService responsable d’envoyer
des notifications aux pompiers assignés. Si GardeService dépend directe-
ment de NotificationService, cela signifie que toute modification dans
NotificationService pourrait impacter GardeService, ce qui crée une
dépendance forte et rend le système moins flexible.
    Si nous voulons modifier NotificationService pour ajouter un autre
mode de notification (ex. SMS en plus de l’email), nous serions obligés de
modifier GardeService. Une meilleure approche consiste à introduire une
interface NotificationHandler, que NotificationService implémente.
De cette façon, GardeService n’a plus à connaître l’implémentation exacte
de NotificationService et peut fonctionner avec n’importe quelle classe
respectant le contrat défini par NotificationHandler.
    Dans une conception avec un couplage fort, GardeService instancie di-
rectement NotificationService, ce qui empêche d’utiliser un autre type
de notification sans modifier GardeService.

public class GardeService {
    private NotificationService notificationService ;

      public GardeService () {
          this . notificationService = new
             NotificationService () ; // Couplage fort
      }

      public void assignerPompier ( Pompier pompier , Garde
         garde ) {
          garde . ajouterPompier ( pompier ) ;
          notificationService . envoyerNotification ( pompier
             , garde ) ;
4.4. LE PRINCIPE DE FAIBLE COUPLAGE                                   179
     }
}

    Si nous souhaitons introduire un autre mode de notification, il faudra
modifier GardeService, ce qui n’est pas idéal.
    En appliquant le principe de Faible Couplage, GardeService ne dépend
plus directement d’une implémentation spécifique, mais d’une interface.
L’injection de dépendances permet de fournir n’importe quelle implémen-
tation sans modifier GardeService.

public interface NotificationHandler {
    void envoyerNotification ( Pompier pompier , Garde
       garde ) ;
}

public class Em a i l No t i f ic a t i on S e r vi c e implements
   NotificationHandler {
    public void envoyerNotification ( Pompier pompier ,
       Garde garde ) {
        System . out . println ( " Email envoyé au pompier " +
            pompier . getNom () ) ;
    }
}

public class Sms No ti fi cat io nS er vic e implements
   NotificationHandler {
    public void envoyerNotification ( Pompier pompier ,
       Garde garde ) {
        System . out . println ( " SMS envoyé au pompier " +
           pompier . getNom () ) ;
    }
}

public class GardeService {
    private NotificationHandler notificationHandler ;

     public GardeService ( NotificationHandler
        notificationHandler ) { // Injection de
        dépendance
180                                   CHAPITRE 4. LES PRINCIPES GRASP




          FIGURE 4.4 – Diagramme avec un plus faible couplage


           this . notificationHandler = notificationHandler ;
      }

      public void assignerPompier ( Pompier pompier , Garde
         garde ) {
          garde . ajouterPompier ( pompier ) ;
          notificationHandler . envoyerNotification ( pompier
             , garde ) ; // Indépendant de l ’
             implémentation
      }
}

     Grâce à cette approche, GardeService ne dépend plus directement d’une
implémentation spécifique, mais d’une abstraction (NotificationHandler).
Il est ainsi possible d’introduire de nouvelles implémentations sans modi-
fier GardeService, rendant le système plus flexible et évolutif. La figure 4.4
montre la nouvelle structure du programme.
     Un couplage fort empêche la réutilisation des composants, complique
la maintenance et augmente les effets de bord lors des modifications. En
appliquant le principe de Faible Couplage, un système devient plus flexible,
4.5. LE PRINCIPE DE HAUTE COHÉSION                                           181
plus testable et plus évolutif.
    En combinant Faible Couplage avec l’injection de dépendances et l’uti-
lisation d’interfaces, on obtient une architecture modulaire et extensible,
où chaque classe peut être modifiée ou remplacée indépendamment des
autres.


4.5    Le principe de haute cohésion
    Un bon design logiciel ne se limite pas seulement à réduire le couplage
entre les classes ; il est tout aussi important de garantir que chaque classe
soit bien organisée en interne et ne prenne en charge que des responsabili-
tés cohérentes. Une classe qui gère trop de responsabilités devient difficile
à comprendre, à maintenir et à tester.
    Le principe de Haute Cohésion (High Cohesion) de GRASP recommande
donc que chaque classe soit responsable d’un ensemble de tâches étroite-
ment liées. Une classe bien conçue doit avoir une responsabilité claire et
unique, en évitant d’être un fourre-tout regroupant des fonctionnalités dis-
parates.
    Dans un système logiciel, une classe qui possède une faible cohésion re-
groupe des fonctionnalités qui n’ont pas forcément de lien direct entre elles.
Cela conduit à plusieurs problèmes :
  — des classes trop complexes et difficiles à comprendre. Une classe qui
    gère des responsabilités trop diverses devient illisible. Il est difficile de
    comprendre son rôle principal, ce qui complique la maintenance.
  — une plus grande difficulté de modification et de réutilisation. Si une
    classe regroupe plusieurs préoccupations différentes, toute modifica-
    tion peut impacter plusieurs aspects du système. Elle devient difficile
    à réutiliser, car elle ne remplit pas une mission bien définie.
  — des dépendances excessives avec d’autres classes. Une classe peu co-
    hésive finit souvent par interagir avec trop d’autres classes, ce qui aug-
    mente le couplage et rend le code fragile aux modifications.
Une haute cohésion garantit que chaque classe regroupe des comportements
et des données qui ont un lien logique fort. Cela simplifie la compréhension
182                                    CHAPITRE 4. LES PRINCIPES GRASP
du code, facilite son extension et limite les effets de bord en cas de modifi-
cation.
    Dans notre système de gestion des plannings des pompiers, supposons
que nous ayons une classe GardeService qui gère à la fois l’affectation des
pompiers, les notifications, les vérifications réglementaires, et l’enregistre-
ment des données en base.
public class GardeService {
    private List < Garde > gardes = new ArrayList < >() ;

      public void assignerPompier ( Pompier pompier , Garde
         garde ) {
          // Verification des regles reglementaires
          if ( pompier . getHeuresTravaillees () + garde .
             getDuree () > 48) { // Logique
             réglementaire dans GardeService
               throw new Il l e g al A r g um e n t Ex c e p ti o n ( "
                   Depassement des heures maximales
                   autorisees " ) ;
          }

           garde . ajouterPompier ( pompier ) ;
           gardes . add ( garde ) ; // GardeService gere lui -
              meme la persistance

           // Envoi de notification
           envoyerNotification ( pompier , garde ) ;
      }

      public void envoyerNotification ( Pompier pompier ,
         Garde garde ) {
          // code de l ’ envoi d ’ un email
          System . out . println ( " Email envoye au pompier " +
              pompier . getNom () ) ;
      }
}

     GardeService gère trop de responsabilités : il affecte les pompiers, vé-
rifie la réglementation, enregistre les données et envoie des notifications. La
classe devient difficile à comprendre, car elle traite des aspects qui ne sont
4.5. LE PRINCIPE DE HAUTE COHÉSION                                       183
pas directement liés. Elle est difficile à modifier, car toute évolution dans
l’une de ces responsabilités peut impacter les autres.
    Une meilleure approche consiste à répartir les responsabilités entre plu-
sieurs classes, en veillant à ce que chaque classe soit spécialisée dans une
tâche unique et bien définie.
    Une solution consiste à découper GardeService en trois classes dis-
tinctes :
    — GardeService : Gère uniquement l’affectation des pompiers aux gardes.
    — NotificationService : Responsable de l’envoi des notifications.
    — ReglementationService : Vérifie que les règles réglementaires sont
      respectées.

      public class GardeService {
      private Regle ment atio nServ ice regl emen tatio nSer vice
         ;
      private GardeRepository gardeRepository ;

      public GardeService ( Reg leme ntat ionSe rvic e
         reglementationService , GardeRepository
         gardeRepository ) {
          this . r eglem enta tion Serv ice =
             regle ment atio nSer vice ;
          this . gardeRepository = gardeRepository ;
      }

      public void assignerPompier ( Pompier pompier , Garde
         garde ) {
          if (! reg lemen tati onSe rvice .
             verif ierD ispo nibi lite ( pompier , garde ) ) {
              throw new Il l e g al A r g um e n t Ex c e p ti o n ( " Le
                   pompier ne peut pas etre affecté " ) ;
          }

            garde . ajouterPompier ( pompier ) ;
            gardeRepository . save ( garde ) ;
      }
}
184                                    CHAPITRE 4. LES PRINCIPES GRASP
// Service dédié aux notifications
public class NotificationService {
    public void envoyerNotification ( Pompier pompier ,
       Garde garde ) {
        System . out . println ( " Notification envoyée au
           pompier " + pompier . getNom () ) ;
    }
}

    Une faible cohésion entraîne une accumulation de responsabilités au
sein d’une même classe, ce qui complique la lisibilité, la maintenance et
l’évolution du système. En appliquant le principe de Haute Cohésion, on ob-
tient une architecture plus claire et plus modulaire, où chaque classe remplit
un rôle bien défini.




            FIGURE 4.5 – Schéma avec une plus haute cohésion

    En combinant Haute Cohésion avec Faible Couplage, on favorise une
conception flexible et facilement testable, où chaque composant peut évo-
luer indépendamment des autres.
4.5. LE PRINCIPE DE HAUTE COHÉSION                                                           185
   Avec les LLM (Large Language Models) comme GPT-4 ou Copilot, il est
possible d’analyser automatiquement le code pour détecter les classes avec
une faible cohésion.

   Prompt :

   Ma classe GardeService gère les affectations, les notifications et les règles régle-
   mentaires. Est-ce une bonne pratique ?"


   Resultat :
   GPT-4o : Cette approche semble combiner plusieurs responsabilités dans une seule
   classe GardeService, ce qui pourrait aller à l’encontre du principe de responsabilité
   unique (SRP - Single Responsibility Principle). Voici ce que je recommande pour
   améliorer la conception :

   Séparer les responsabilités en créant plusieurs classes plus spé-
   cialisées :
      — AffectationService : gestion des affectations de garde
      — NotificationService : gestion des notifications
      — ReglementationService : vérification de conformité avec les règles régle-
        mentaires

   Utiliser le pattern Façade si nécessaire :           Conserver GardeService
   comme façade qui coordonne les autres services Déléguer les tâches spécifiques
   aux services spécialisés

   Considérer l’injection de dépendances :                 Injecter les services spéciali-
   sés dans la façade Faciliter les tests unitaires en permettant de simuler les dépen-
   dances

   Définir des interfaces claires :
      — Concevoir des interfaces bien définies pour chaque service
      — Permettre différentes implémentations selon les besoins
   Cette approche rendra votre code plus maintenable, évolutif et testable. Chaque
   classe aura une responsabilité bien définie, ce qui facilite les modifications fu-
   tures et la compréhension du code. Avez-vous des contraintes particulières ou un
   contexte spécifique qui vous ont amené à regrouper ces fonctionnalités dans une
   seule classe ?
186                                     CHAPITRE 4. LES PRINCIPES GRASP
4.6    Le principe de polymorphisme
     Dans une conception orientée objet, un système logiciel doit souvent gé-
rer plusieurs comportements similaires tout en évitant un code redondant
et rigide. Lorsqu’un programme doit effectuer une action qui peut varier se-
lon le type d’objet concerné, une approche naïve consisterait à utiliser des
structures conditionnelles (if, switch) pour déterminer quel comportement
appliquer. Cette approche entraîne un couplage fort et complexifie la main-
tenance du code.
     Le principe de Polymorphisme (Polymorphism) de GRASP résout ce pro-
blème en permettant à des objets différents de répondre à un même mes-
sage de manière spécifique. Il favorise l’extensibilité, réduit le besoin d’ajou-
ter des conditions complexes et permet une meilleure séparation des res-
ponsabilités.
     Un code rigide repose souvent sur des conditions multiples pour gérer
les variations de comportement en fonction du type d’objet manipulé. Cela
entraîne plusieurs problèmes. L’ajout de nouveaux comportements pose une
difficulté majeure, car il nécessite de modifier le code existant, ce qui aug-
mente considérablement le risque d’introduire des bugs. De plus, l’usage ré-
pété de structures conditionnelles imbriquées, telles que les instructions if
et switch, rend le code illisible et complexe, ce qui complique sa compréhen-
sion et sa maintenance. Par ailleurs, la réutilisation du code est faible, car le
comportement d’une classe est souvent figé et ne peut pas être adapté sans
intervenir directement sur son implémentation. Le polymorphisme permet
d’éviter ces problèmes en déléguant la variation du comportement aux ob-
jets eux-mêmes, grâce à l’héritage et aux interfaces.
     Dans notre application de gestion des plannings des pompiers, suppo-
sons que nous ayons plusieurs types de pompiers :
  — le pompier volontaire, qui ne peut pas dépasser un certain nombre
    d’heures de garde par mois.
  — le pompier professionnel, qui suit un régime de travail différent.
  —
Une première solution naïve consisterait à gérer ces différences avec une
structure conditionnelle dans GardeService.
4.6. LE PRINCIPE DE POLYMORPHISME                                        187

      public class GardeService {
      public void assignerPompier ( Pompier pompier , Garde
         garde ) {
          if ( pompier . getType () . equals ( " volontaire " ) ) {
               if ( pompier . getHeuresTravaillees () + garde .
                   getDuree () > 48) {
                    throw new Il l e g al A r g um e n t Ex c e p ti o n ( "
                       Volontaire : depassement des heures
                         autorisees " ) ;
               }
          } else if ( pompier . getType () . equals ( "
             professionnel " ) ) {
               if ( pompier . getHeuresTravaillees () + garde .
                   getDuree () > 60) {
                    throw new Il l e g al A r g um e n t Ex c e p ti o n ( "
                       Professionnel : depassement des
                       heures autorisees " ) ;
               }
          }
          garde . ajouterPompier ( pompier ) ;
      }
}

    GardeService doit connaître tous les types de pompiers, ce qui aug-
mente son couplage. Si on ajoute un nouveau type de pompier avec d’autres
règles (ex. Pompier contractuel), il faudra modifier cette classe, ce qui en-
freint le principe Ouvert/Fermé (OCP). Le code devient difficile à maintenir
et à faire évoluer.
    Plutôt que de gérer les différences dans GardeService, il est préférable
de déléguer la logique de validation aux classes spécifiques via une méthode
polymorphique.
    La solution consiste à :
    — Définir une classe abstraite Pompier, qui contient les attributs com-
      muns et une méthode abstraite pour vérifier les disponibilités.
    — Créer des sous-classes (PompierVolontaire, PompierProfessionnel),
      qui implémentent leurs propres règles.
    — Modifier GardeService pour qu’il utilise le polymorphisme et n’ait
188                                  CHAPITRE 4. LES PRINCIPES GRASP
      plus besoin de connaître les types de pompiers.

// Classe abstraite définissant l ’ interface commune
public abstract class Pompier {
    protected String nom ;
    protected int heuresTravaillees ;

      public Pompier ( String nom , int heuresTravaillees ) {
          this . nom = nom ;
          this . heuresTravaillees = heuresTravaillees ;
      }

      public abstract boolean estDisponible ( int
         dureeGarde ) ;
}

// Implémentation spécifique pour les pompiers
   volontaires
public class PompierVolontaire extends Pompier {
    public PompierVolontaire ( String nom , int
       heuresTravaillees ) {
        super ( nom , heuresTravaillees ) ;
    }

      @Override
      public boolean estDisponible ( int dureeGarde ) {
          return ( heuresTravaillees + dureeGarde ) <= 48;
      }
}

// Implémentation spécifique pour les pompiers
   professionnels
public class PompierProfessionnel extends Pompier {
    public PompierProfessionnel ( String nom , int
       heuresTravaillees ) {
        super ( nom , heuresTravaillees ) ;
    }

      @Override
      public boolean estDisponible ( int dureeGarde ) {
4.6. LE PRINCIPE DE POLYMORPHISME                                       189
           return ( heuresTravaillees + dureeGarde ) <= 60;
     }
}

// GardeService utilise maintenant le polymorphisme
public class GardeService {
    public void assignerPompier ( Pompier pompier , Garde
       garde ) {
        if (! pompier . estDisponible ( garde . getDuree () ) ) {
            throw new Il l e g al A r g um e n t Ex c e p ti o n ( " Pompier
                  non disponible " ) ;
        }
        garde . ajouterPompier ( pompier ) ;
    }
}

   La figure 4.6 montre le diagramme de classe de la transformation utili-
sant le polymorphisme




           FIGURE 4.6 – Le schéma utilisant le polymorphisme

   Une conception rigide basée sur des conditions multiples entraîne un
couplage fort et une complexité croissante à mesure que de nouveaux cas
sont ajoutés. Le polymorphisme permet de déléguer les responsabilités aux
190                                             CHAPITRE 4. LES PRINCIPES GRASP
objets eux-mêmes, rendant le code plus extensible et plus facile à maintenir.
    Le polymorphisme est particulièrement utile pour éviter les longues struc-
tures if/else, simplifier le remplacement d’une implémentation et rendre
le code plus réutilisable et modulaire.
    Il est possible d’utiliser un LLM pour identifier des possibilités d’amélio-
ration dans un schéma. Par exemple, on peut demander
      Prompt :

      Est ce que le principe de polymorphisme est respecté dans ce schéma ? (PlantUML
      de la figure 3.21)


      Resultat :
      Claude 3.7 : Dans ce schéma, le principe de polymorphisme est partiellement res-
      pecté.
      Le polymorphisme se manifeste uniquement à travers le pattern Strategy pour la
      planification des gardes :
          1. Une interface ‘PlanificateurGarde‘ est définie avec la méthode ‘planifier-
             Garde(garde : Garde) : List‘
          2. Une classe concrète ‘PlanificateurStandard‘ implémente cette interface
          3. La classe ‘GardeService‘ utilise ‘PlanificateurGarde‘ (l’interface) et non la
             classe d’implémentation
          4.
      Cependant, celui-ci présente des limitations :
          1. Absence de repositories et d’interfaces pour les services : Les classes de ser-
             vice (‘PompierService‘, ‘GardeService‘, etc.) sont directement implémen-
             tées sans interface. Il n’y a pas d’abstraction au niveau de la persistance des
             données
          2. Dépendances directes : Les services dépendent directement les uns des
             autres, sans passer par des interfaces. Il n’y a pas d’application claire du
             principe d’inversion de dépendance
      Ainsi, le polymorphisme est présent uniquement pour le comportement de plani-
      fication, mais absent dans le reste de l’architecture. Pour une meilleure application
      du polymorphisme, il serait recommandé :
         — De définir des interfaces pour chacun des services
         — D’introduire une couche de repositories avec des interfaces
         — D’utiliser l’injection de dépendances pour favoriser le découplage
4.7. LE PRINCIPE DE FABRICATION PURE                                                     191
   Prompt :

   Est ce que le principe de polymorphisme est respecté dans ce schéma ? (PlantUML
   de la figure 3.22


   Resultat :
   Claude 3.7 : Oui, le principe de polymorphisme est bien respecté dans ce schéma
   UML. On observe plusieurs applications du polymorphisme :
      — Pattern Repository : Vous avez défini des interfaces ‘PompierRepository‘ et
        ‘GardeRepository‘. Ces interfaces sont implémentées par ‘PompierReposi-
        toryImpl‘ et ‘GardeRepositoryImpl‘. Les services utilisent les interfaces et
        non les implémentations concrètes (‘PompierService –> PompierReposi-
        tory‘)
      — Pattern Strategy (comme dans le schéma précédent) : Interface ‘Planifica-
        teurGarde‘ avec la méthode ‘planifierGarde(garde : Garde) : List‘. Implé-
        mentation concrète ‘PlanificateurStandard‘. ‘GardeService‘ dépend de l’in-
        terface et non de l’implémentation.
      — Inversion de dépendance (DIP) : Explicitement mentionnée dans votre dia-
        gramme ("injecte via DIP"). Les services dépendent des abstractions (inter-
        faces) et non des implémentations concrètes.
   Ces éléments constituent une application solide du polymorphisme, permettant :
      — La substitution de différentes implémentations à l’exécution
      — Le découplage entre les composants
      — La facilité de test via des mocks ou des implémentations alternatives
      — L’extension future de votre système avec de nouvelles implémentations sans
        modifier le code existant
   Votre architecture suit les bonnes pratiques de conception orientée objet, notam-
   ment le principe de substitution de Liskov et le principe d’inversion de dépendance
   des principes SOLID.




4.7    Le principe de Fabrication pure
    Dans un système orienté objet bien conçu, chaque classe doit idéale-
ment correspondre à un concept du domaine métier. Par exemple, une ap-
plication de gestion des pompiers aura des classes telles que Pompier, Garde,
192                                    CHAPITRE 4. LES PRINCIPES GRASP
ou Caserne, qui modélisent fidèlement les entités réelles du métier. Cepen-
dant, certains comportements ne s’intègrent pas naturellement à une seule
classe métier sans violer des principes de conception, tels que Haute Cohé-
sion et Faible Couplage.
     Le principe de Fabrication Pure (Pure Fabrication) de GRASP propose
une solution en suggérant la création de classes artificielles qui ne corres-
pondent pas directement à un concept métier, mais qui ont pour but de ré-
partir intelligemment les responsabilités pour améliorer la modularité et la
réutilisabilité. Ces classes sont souvent utilisées pour gérer des opérations
complexes, les accès aux bases de données, ou encore les services externes,
sans surcharger les objets métier.
     Dans une conception naïve, il peut être tentant d’ajouter de nombreuses
responsabilités directement aux classes métier. Cependant, cela pose plu-
sieurs problèmes. Cela viole le principe de Haute Cohésion. Ainsi, une classe
Pompier devrait représenter un pompier, et non pas gérer des tâches comme
l’envoi de notifications ou la gestion des bases de données. Cela augmente
le couplage Si une classe métier prend en charge des responsabilités non es-
sentielles, elle devient dépendante de plusieurs autres composants, ce qui
complique son évolution et sa testabilité. Cela rend la réutilisation plus dif-
ficile. Un comportement utile dans plusieurs parties du système (ex. géné-
ration de rapports, persistance des données) ne devrait pas être intégré aux
classes métier, car cela limiterait sa réutilisabilité ailleurs.
     Le principe de Fabrication Pure encourage la création de classes utili-
taires ou de services spécialisés pour isoler ces responsabilités, permettant
ainsi de préserver la cohésion des objets métier tout en rendant le système
plus modulaire.
     Dans notre application de gestion des plannings des pompiers, suppo-
sons que nous souhaitions enregistrer en base de données les affectations
des pompiers aux gardes. Une approche naïve serait d’ajouter cette respon-
sabilité directement à la classe Garde.
      public class Garde {
      private Date date ;
      private List < Pompier > pompiers ;

      public void ajouterPompier ( Pompier pompier ) {
          pompiers . add ( pompier ) ;
4.7. LE PRINCIPE DE FABRICATION PURE                                      193
           sauvegarderEnBase () ; // Mauvaise pratique :
              responsabilité supplémentaire
     }

     private void sauvegarderEnBase () {
         System . out . println ( " Sauvegarde en base de la
            garde ... " ) ;
         // Code de persistance ici ...
     }
}

   Garde mélange la logique métier (gestion des pompiers) avec la persis-
tance des données. La classe devient difficile à tester, car elle dépend de la
base de données. Si on change la technologie de stockage (ex. passage de
SQL à NoSQL), il faudra modifier la classe Garde, ce qui viole le principe
Ouvert/Fermé (OCP).
   Une meilleure approche consiste à déléguer la gestion de la persistance
à une classe de Fabrication Pure, telle qu’un GardeRepository.
    // Classe responsable de la persistance (
       Fabrication Pure )
public class GardeRepository {
    public void sauvegarder ( Garde garde ) {
        System . out . println ( " Sauvegarde de la garde en
           base ... " ) ;
        // Implémentation de la persistance ici ...
    }
}

// Classe Garde qui ne gére plus la persistance
public class Garde {
    private Date date ;
    private List < Pompier > pompiers ;

     public void ajouterPompier ( Pompier pompier ,
        GardeRepository repository ) {
         pompiers . add ( pompier ) ;
         repository . sauvegarder ( this ) ; // Délégation a
            une classe spécialisée
     }
194                                       CHAPITRE 4. LES PRINCIPES GRASP
}

    Garde ne gère plus directement la persistance, ce qui préserve sa cohé-
sion. GardeRepository peut être réutilisé pour gérer d’autres opérations de
stockage sans impacter Garde. Le système devient plus modulaire et plus fa-
cile à tester. On peut donner d’autres exemples de fabrication pure.
    Pour la gestion des notifications

    — Mauvaise pratique : Pompier contient une méthode envoyerNotifi-
      cation().
    — Bonne approche : Une classe NotificationService envoie les noti-
      fications sans impacter Pompier.

      Pour des calculs complexes

    — Mauvaise pratique : Caserne implémente une méthode calculerEf-
      fectifMinimum().
    — Bonne approche : Une classe EffectifCalculator gère ce calcul in-
      dépendamment.

      Pour la génération de rapports

    — Mauvaise pratique : Garde contient une méthode genererRapport().
    — Bonne approche : Une classe RapportService génère les rapports sans
      modifier Garde.

    Une conception naïve pousse souvent les développeurs à ajouter des
responsabilités techniques (persistance, notifications, calculs) directement
aux classes métier. Cela réduit leur cohésion, augmente le couplage et rend
le code plus difficile à maintenir et à tester. Le principe de Fabrication Pure
propose une approche plus modulaire, où les responsabilités techniques
sont confiées à des classes spécialisées, facilitant ainsi la réutilisation, la tes-
tabilité et l’évolution du code.
    Avec les LLM (Large Language Models) comme GPT-4 ou Copilot, il est
possible de détecter automatiquement les classes qui enfreignent le prin-
cipe de Fabrication Pure.
4.8. LE PRINCIPE D’INDIRECTION                                                              195
    Prompt :

    Est ce que le principe de fabrication pure est respecté dans ce schéma ? (PlantUML
    de la figure 3.21


    Resultat :
    Claude 3.7 : Je vais analyser votre diagramme de classes UML par rapport au prin-
    cipe de fabrication pure.
    Le principe de fabrication pure (Pure Fabrication) est un principe du GRASP (Ge-
    neral Responsibility Assignment Software Patterns) qui consiste à attribuer des res-
    ponsabilités à une classe qui n’est pas directement liée au domaine métier, mais qui
    est créée spécifiquement pour encapsuler ces responsabilités.
    Dans votre diagramme :
        1. Les classes métier (domain model) sont clairement identifiées : - ‘Pompier‘
           - ‘Garde‘ - ‘Caserne‘ - ‘Reglementation‘
        2. Les classes techniques (pure fabrication) sont aussi présentes : - ‘Pompier-
           Service‘ - ‘GardeService‘ - ‘ReglementationService‘ - ‘NotificationService‘ -
           ‘PlanificateurGarde‘ (interface) - ‘PlanificateurStandard‘
    Oui, le principe de fabrication pure est bien respecté dans ce schéma. Les responsa-
    bilités techniques comme la planification des gardes, la notification des pompiers,
    et la vérification de la conformité ont été attribuées à des classes spécifiques (fa-
    brications pures) plutôt que d’être intégrées directement dans les classes métier.
    Par exemple :
       — La classe ‘GardeService‘ gère la planification des gardes plutôt que d’inté-
         grer cette logique dans la classe ‘Garde‘ elle-même
       — Le ‘NotificationService‘ s’occupe d’envoyer des notifications aux pompiers
       — Le pattern Strategy avec ‘PlanificateurGarde‘ permet de varier l’algorithme
         de planification
    Cette séparation entre le modèle de domaine et les services techniques correspond
    bien à l’application du principe de fabrication pure et favorise une meilleure cohé-
    sion et un couplage plus faible dans votre architecture.




4.8     Le principe d’Indirection
    Dans un système logiciel bien conçu, les relations entre les objets doivent
être soigneusement gérées afin d’éviter un couplage excessif. Lorsqu’une
196                                    CHAPITRE 4. LES PRINCIPES GRASP
classe interagit directement avec une autre, un lien fort se crée, rendant toute
modification plus complexe et risquée. Pour garantir une plus grande flexi-
bilité, le principe d’Indirection (Indirection) de GRASP propose d’introduire
une intermédiaire qui servira d’interface entre les classes concernées.
     L’indirection consiste à insérer un médiateur entre deux composants qui
interagissent, permettant ainsi de réduire le couplage direct et de faciliter
l’évolution du système. Cette approche est particulièrement utile lorsque
deux classes doivent communiquer tout en restant indépendantes, comme
dans le cas des systèmes modulaires, des architectures en couches ou des
services interopérables. Une classe qui dépend directement d’une autre de-
vient difficile à modifier sans impacter l’ensemble du système. Toute mo-
dification dans la classe dépendante peut entraîner des effets de bord im-
prévus, rendant le code fragile et difficile à faire évoluer. L’introduction d’un
intermédiaire permet de découpler ces classes, améliorant ainsi la mainte-
nabilité et la réutilisabilité du code.
     Dans une architecture bien pensée, l’indirection permet de séparer les
préoccupations et d’implémenter des patterns comme le Médiateur, le Proxy,
ou encore l’Adaptateur. Ces mécanismes garantissent une meilleure struc-
turation du système et rendent les interactions entre objets plus souples et
évolutives.
     L’indirection est particulièrement utile dans les architectures où plusieurs
composants doivent interagir sans dépendre les uns des autres, comme dans
une application basée sur des services ou dans un système distribué. Elle
permet d’interposer une couche qui gère les interactions, ce qui offre une
meilleure extensibilité.
     Dans notre application de gestion des plannings des pompiers, suppo-
sons que GardeService doive notifier les pompiers lorsqu’ils sont affectés à
une garde. Une approche naïve consisterait à appeler directement Notifica-
tionService à chaque affectation.
public class GardeService {
    private NotificationService notificationService ;

      public GardeService () {
          this . notificationService = new
             NotificationService () ;
      }
4.8. LE PRINCIPE D’INDIRECTION                                        197


     public void assignerPompier ( Pompier pompier , Garde
        garde ) {
         garde . ajouterPompier ( pompier ) ;
         notificationService . envoyerNotification ( pompier
            , garde ) ;
     }
}

    Dans cette conception, GardeService dépend directement de Notifica-
tionService. Si l’on souhaite modifier le mode de notification (ajouter un
SMS en plus de l’email, par exemple), il faudra modifier GardeService, ce
qui viole le principe Ouvert/Fermé (OCP). Cette approche empêche égale-
ment de changer dynamiquement l’implémentation du service de notifica-
tion, car GardeService est lié à une implémentation spécifique.
    Pour éviter ce couplage direct, on peut introduire un intermédiaire sous
la forme d’une interface que GardeService utilisera au lieu de dépendre
directement d’une implémentation spécifique.
public interface NotificationHandler {
    void envoyerNotification ( Pompier pompier , Garde
       garde ) ;
}

public class Em a i l No t i f ic a t i on S e r vi c e implements
   NotificationHandler {
    public void envoyerNotification ( Pompier pompier ,
       Garde garde ) {
        System . out . println ( " Email envoye au pompier " +
            pompier . getNom () ) ;
    }
}

public class Sms No ti fi cat io nS er vic e implements
   NotificationHandler {
    public void envoyerNotification ( Pompier pompier ,
       Garde garde ) {
        System . out . println ( " SMS envoye au pompier " +
           pompier . getNom () ) ;
    }
198                                   CHAPITRE 4. LES PRINCIPES GRASP
}

public class NotificationMediator {
    private List < NotificationHandler > handlers = new
       ArrayList < >() ;

      public void ajouterHandler ( NotificationHandler
         handler ) {
          handlers . add ( handler ) ;
      }

      public void notifier ( Pompier pompier , Garde garde )
         {
           for ( NotificationHandler handler : handlers ) {
               handler . envoyerNotification ( pompier , garde )
                   ;
          }
      }
}

public class GardeService {
    private NotificationMediator notificationMediator ;

      public GardeService ( NotificationMediator
         notificationMediator ) {
          this . notificationMediator =
             notificationMediator ;
      }

      public void assignerPompier ( Pompier pompier , Garde
         garde ) {
          garde . ajouterPompier ( pompier ) ;
          notificationMediator . notifier ( pompier , garde ) ;
      }
}

Avec cette approche, GardeService ne dépend plus directement d’un ser-
vice de notification particulier. Il interagit uniquement avec NotificationMe-
diator, qui est responsable d’envoyer les notifications en utilisant différents
modes selon les implémentations disponibles.
4.8. LE PRINCIPE D’INDIRECTION                                            199




   FIGURE 4.7 – Le schéma avec un médiateur introduisant l’indirection


     L’ajout d’un nouveau canal de notification (ex. une notification push mo-
bile) se fait sans modifier GardeService, ce qui facilite l’évolutivité du sys-
tème.
     Ce modèle introduit une couche d’indirection (NotificationMediator),
permettant d’ajouter de nouveaux types de notifications sans modifier Garde-
Service (c.f. figure 4.7). L’indirection est utilisée dans de nombreuses archi-
tectures logicielles pour réduire le couplage et faciliter la gestion des dépen-
dances. Elle est particulièrement utile pour mettre en place des patrons de
conception comme Médiateur, Adaptateur ou Proxy, qui améliorent la flexi-
bilité et la modularité du système et que l’on verra en détail dans le prochain
chapitre.
200                                             CHAPITRE 4. LES PRINCIPES GRASP
    En introduisant un intermédiaire entre deux classes fortement couplées,
on obtient un système plus facilement modifiable, extensible et réutilisable.
L’ajout de nouvelles fonctionnalités devient plus simple, car il ne nécessite
pas de modifier les composants existants.


      Prompt :

      Est ce que le principe d’indirection est respecté dans ce schéma ? (PlantUML de la
      figure 3.21




      Resultat :
      Gemini 2.0 flash : Oui, le principe d’indirection de GRASP est respecté dans ce
      schéma. Voici pourquoi :
         — Séparation des responsabilités : Les classes métier (Pompier, Garde, Ca-
           serne, Règlementation) sont séparées des classes de service (PompierSer-
           vice, GardeService, RèglementationService, NotificationService). Cela per-
           met de déléguer les fonctionnalités de gestion et de traitement à des classes
           dédiées.
         — Faible couplage : L’indirection, notamment via les classes de service, réduit
           le couplage entre les classes métier. Par exemple, la classe ‘Garde‘ n’a pas
           besoin de connaître les détails de la gestion des pompiers ou de la vérifica-
           tion de la réglementation. Elle interagit avec ‘GardeService‘, qui se charge
           de ces aspects.
         — Flexibilité et extensibilité : L’utilisation de classes de service comme inter-
           médiaires facilite la modification et l’extension du système. Par exemple, si
           vous devez changer la façon dont les pompiers sont affectés à une garde,
           vous modifiez ‘GardeService‘ sans impacter directement les classes métier.
         — Utilisation du pattern Strategy : L’introduction de l’interface ‘Planifica-
           teurGarde‘ et de ses implémentations (‘PlanificateurStandard‘) ajoute une
           couche d’indirection supplémentaire. Cela permet de changer la stratégie
           de planification des gardes sans modifier la classe ‘GardeService‘.
         —
      En résumé, le schéma utilise l’indirection pour distribuer les responsabilités, ré-
      duire le couplage, et rendre le système plus flexible et maintenable, ce qui corres-
      pond au principe d’indirection de GRASP.
4.9. LE PRINCIPE DE PROTECTION CONTRE LES VARIATIONS                       201
4.9    Le principe de protection contre les variations
    Un bon système logiciel doit être capable d’évoluer sans nécessiter de
modifications trop profondes à chaque changement. Dans un projet réel,
certains éléments du système sont susceptibles de changer fréquemment :
les exigences métier, les technologies sous-jacentes, les règles de gestion, ou
encore les interactions avec des services externes. Si ces variations ne sont
pas anticipées dès la conception, chaque mise à jour risque d’introduire des
effets de bord, d’augmenter la complexité du code et de générer des coûts
de maintenance élevés.
    Le principe de Protection contre les Variations (Protected Variations) de
GRASP propose de concevoir le système de manière à minimiser l’impact
des changements. Il s’agit d’isoler les parties instables du système derrière
des abstractions, afin de limiter les modifications aux seules parties concer-
nées lorsqu’un changement survient.
    L’un des pièges classiques en conception logicielle est de coupler direc-
tement des composants stables avec des composants susceptibles d’évo-
luer. Lorsqu’un élément du système est amené à changer, il est préférable
de l’encapsuler derrière une interface ou un point d’extension plutôt que de
le référencer directement. Cette approche permet de modifier ou de rem-
placer une partie du système sans affecter le reste du code.
    L’application de ce principe repose souvent sur des patrons de concep-
tion comme le polymorphisme, l’indirection, l’injection de dépendances, ou
encore le patron Proxy et l’Adaptateur. Ces mécanismes permettent de pro-
téger les parties stables du système contre les modifications imprévisibles,
garantissant ainsi une meilleure évolutivité.
    Dans notre application de gestion des plannings des pompiers, suppo-
sons que GardeService doive interagir avec un système externe de paie-
ment pour rémunérer les pompiers en fonction de leurs gardes. Une pre-
mière solution naïve consisterait à intégrer directement le service de paie-
ment dans GardeService.
public class GardeService {
    private PaiementService paiementService ;

      public GardeService () {
202                                  CHAPITRE 4. LES PRINCIPES GRASP
          this . paiementService = new PaiementService () ;
             // Couplage direct
      }

      public void payerPompier ( Pompier pompier , double
         montant ) {
          paiementService . effectuerPaiement ( pompier ,
             montant ) ;
      }
}

Dans cette implémentation, GardeService dépend directement de Paiement-
Service. Si l’on décide de changer de prestataire de paiement (passer de
PayPal à Stripe, par exemple), il faudra modifier GardeService, ce qui in-
troduit un couplage fort et des risques d’effets de bord.
    Si d’autres parties du système utilisent également PaiementService, il
faudra les modifier une par une, ce qui complique la maintenance et aug-
mente les coûts de développement.
    Pour éviter ce problème, la solution consiste à isoler la partie instable
du système, ici le service de paiement, derrière une interface qui servira
de point d’extension. Ainsi, GardeService ne dépendra plus directement
d’une implémentation spécifique mais d’une abstraction, ce qui permettra
de changer facilement de prestataire de paiement sans impacter le reste du
code.
// Interface qui définit le contrat pour tout service
   de paiement
public interface PaiementHandler {
    void effectuerPaiement ( Pompier pompier , double
       montant ) ;
}

// Implementation pour un service de paiement
   spécifique
public class PayPa lPai emen tSer vice implements
   PaiementHandler {
    public void effectuerPaiement ( Pompier pompier ,
       double montant ) {
        System . out . println ( " Paiement de " + montant + "
4.9. LE PRINCIPE DE PROTECTION CONTRE LES VARIATIONS                     203
               \ euro a " + pompier . getNom () + " via PayPal
               .");
     }
}

// Implémentation alternative avec un autre prestataire
public class Stri pePai emen tSer vice implements
   PaiementHandler {
    public void effectuerPaiement ( Pompier pompier ,
       double montant ) {
        System . out . println ( " Paiement de " + montant + "
           \ euro a " + pompier . getNom () + " via Stripe
           .");
    }
}

// GardeService ne dépend plus d ’ une implémentation
   spécifique
public class GardeService {
    private PaiementHandler paiementHandler ;

     public GardeService ( PaiementHandler paiementHandler
        ) { // Injection de dépendances
         this . paiementHandler = paiementHandler ;
     }

     public void payerPompier ( Pompier pompier , double
        montant ) {
         paiementHandler . effectuerPaiement ( pompier ,
            montant ) ; // Protection contre les
            variations
     }
}


    Avec cette nouvelle approche, GardeService ne dépend plus d’une im-
plémentation particulière de PaiementHandler. Il est possible de changer
de prestataire de paiement sans modifier GardeService, ce qui facilite l’évo-
lution du système.
    Si un jour l’organisation souhaite ajouter un nouveau mode de paiement
204                                     CHAPITRE 4. LES PRINCIPES GRASP
(ex. virement bancaire), il suffit d’implémenter un nouveau PaiementHandler,
sans toucher aux classes existantes. La figure 4.8 illustre cette nouvelle solu-
tion.




       FIGURE 4.8 – La mise en oeuvre de la protection des variations

   Le principe de Protection contre les Variations est particulièrement utile
pour gérer les dépendances externes, les choix technologiques et les mo-
dules évolutifs d’un système logiciel. Il est utilisé dans de nombreux contextes,
comme :

  — La gestion des bases de données, où une abstraction permet de chan-
    ger de moteur SQL sans impacter la logique métier.
  — L’interaction avec des API externes, en passant par des adaptateurs qui
    encapsulent les appels spécifiques à un service tiers.
  — La configuration et la personnalisation du comportement d’une ap-
    plication, en utilisant des interfaces et l’injection de dépendances.

    En anticipant les variations potentielles dès la conception, il devient plus
facile d’adapter un système aux nouvelles exigences sans le restructurer en-
tièrement.
4.10. CONCLUSION SUR GRASP                                                  205
4.10     Conclusion sur GRASP

    L’attribution des responsabilités dans un système logiciel est un enjeu
fondamental de la conception orientée objet. Une mauvaise répartition peut
conduire à un code rigide, difficile à maintenir et à faire évoluer, tandis qu’une
approche réfléchie permet de créer un système modulaire, extensible et com-
préhensible. Les principes GRASP (General Responsibility Assignment Soft-
ware Patterns) offrent un cadre méthodologique structurant qui aide à conce-
voir des logiciels plus robustes en s’appuyant sur des décisions rationnelles
dans l’affectation des responsabilités.
    Chaque principe répond à une problématique spécifique et contribue à
améliorer la qualité du code. Le Créateur (Creator) permet d’éviter un cou-
plage excessif en attribuant la responsabilité de la création des objets aux
classes qui en ont naturellement la charge. L’Expert en Information (Infor-
mation Expert) garantit que chaque classe prend en charge les responsabili-
tés pour lesquelles elle détient les informations nécessaires, évitant ainsi un
transfert excessif de données entre objets. Le Contrôleur (Controller) struc-
ture les interactions entre l’interface utilisateur et la logique métier, facili-
tant la séparation des préoccupations.
    D’autres principes visent à optimiser la structure et l’évolutivité du code.
Le Faible Couplage (Low Coupling) cherche à minimiser les interdépendances
entre classes afin de réduire les effets de bord en cas de modification. En
complément, la Haute Cohésion (High Cohesion) assure que chaque classe
regroupe des responsabilités qui sont fortement liées, rendant ainsi le code
plus lisible et maintenable. Le Polymorphisme (Polymorphism) permet de
remplacer les structures conditionnelles rigides par des mécanismes d’abs-
traction et d’héritage, facilitant l’extension du code sans modification intru-
sive.
    Certains principes GRASP introduisent des éléments architecturaux vi-
sant à structurer le système de manière plus flexible. La Fabrication Pure
(Pure Fabrication) encourage la création de classes artificielles pour des tâches
qui ne correspondent pas directement à un concept métier mais qui per-
mettent de mieux organiser le code, comme la persistance des données ou
la gestion des rapports. L’Indirection (Indirection) insère des intermédiaires
pour réduire le couplage direct entre les classes, favorisant ainsi une meilleure
206                                      CHAPITRE 4. LES PRINCIPES GRASP
évolutivité. Enfin, la Protection contre les Variations (Protected Variations)
anticipe les évolutions futures en encapsulant les parties du système suscep-
tibles de changer derrière des interfaces et des abstractions, limitant ainsi
l’impact des modifications.
    L’application rigoureuse de ces principes permet d’obtenir une archi-
tecture logicielle souple, modulaire et facile à tester. Un bon concepteur de
logiciels ne cherche pas seulement à produire du code fonctionnel, mais à
construire un système qui pourra évoluer sans nécessiter de refonte majeure
à chaque nouvelle exigence. Les principes GRASP ne sont pas des règles
strictes, mais des guides de conception qui doivent être adaptés au contexte
du projet. Ils se combinent naturellement avec d’autres bonnes pratiques
comme les principes SOLID et les patrons de conception, formant ainsi une
base solide pour une ingénierie logicielle efficace.
    En définitive, comprendre et appliquer les principes GRASP, c’est adop-
ter une approche méthodique pour la conception des logiciels. Cela permet
non seulement de structurer le code de manière plus rationnelle, mais aussi
de faciliter la collaboration entre développeurs en garantissant une réparti-
tion claire et logique des responsabilités au sein du système. Un logiciel bien
conçu, fondé sur ces principes, sera plus robuste face aux évolutions, plus
facile à tester, à maintenir et à faire évoluer, garantissant ainsi un investisse-
ment durable dans le développement.


4.11     Passage des concepts GRASP à une conception
         orientée objet robuste
    Les principes GRASP offrent un cadre méthodologique essentiel pour at-
tribuer les responsabilités dans un système logiciel, mais leur véritable va-
leur réside dans leur application concrète pour construire une architecture
orientée objet robuste, modulaire et évolutive. Un bon design logiciel ne se
limite pas à organiser le code de manière fonctionnelle ; il vise à garantir
que le système puisse s’adapter aux changements, minimiser les effets de
bord et encourager la réutilisabilité. L’application des principes GRASP à une
conception orientée objet permet d’atteindre ces objectifs en structurant le
système autour d’entités bien définies et en favorisant des interactions co-
4.11. DE GRASP À LA CONCEPTION                                              207
hérentes entre elles.
     L’une des premières étapes dans la transition vers une architecture ro-
buste consiste à établir une séparation claire des responsabilités. Cela passe
par la mise en place de contrôleurs qui font office de points d’entrée du sys-
tème, limitant ainsi le couplage entre l’interface utilisateur et la logique mé-
tier. En déléguant les responsabilités aux experts en information, chaque
classe devient responsable de ses propres données et des opérations qui lui
sont directement liées, ce qui améliore la cohésion du code et réduit les dé-
pendances inutiles.
     Un système robuste repose également sur une gestion maîtrisée de la
création des objets, évitant ainsi une instanciation anarchique qui pour-
rait rigidifier le code. L’introduction de fabriques et de constructeurs dédiés
permet d’encapsuler cette responsabilité, réduisant ainsi le couplage et fa-
cilitant la gestion des dépendances. Combinée à des mécanismes comme
l’injection de dépendances, cette approche garantit que les composants du
système restent interchangeables, ce qui est fondamental pour assurer leur
évolutivité.
     L’usage du polymorphisme joue un rôle clé dans la réduction des struc-
tures conditionnelles rigides et dans la facilitation de l’ajout de nouvelles
fonctionnalités sans altérer le code existant. En définissant des interfaces et
des classes abstraites, il devient possible de créer des comportements spé-
cifiques tout en assurant une interface commune pour leur manipulation.
Cela s’inscrit pleinement dans le principe Ouvert/Fermé (OCP) des prin-
cipes SOLID, qui favorise l’extensibilité du système sans nécessiter de mo-
difications intrusives.
     Un des aspects fondamentaux d’une conception robuste est également
la capacité du système à limiter l’impact des variations. Certains éléments,
comme les services externes, les bases de données ou les API tierces, sont
particulièrement sujets aux changements. En appliquant le principe de Pro-
tection contre les Variations, ces parties instables du système peuvent être
encapsulées derrière des interfaces et des adaptateurs, garantissant ainsi
que tout changement dans leur implémentation n’affecte pas le reste du sys-
tème. Cette approche permet de maintenir un code stable et prévisible, tout
en facilitant les évolutions futures.
     Enfin, une conception orientée objet robuste repose sur une gestion co-
208                                    CHAPITRE 4. LES PRINCIPES GRASP
hérente des interactions entre les objets. L’introduction d’indirection à tra-
vers des médiateurs ou des interfaces permet d’éviter un couplage excessif
entre les composants et facilite leur orchestration dans des systèmes com-
plexes. De même, l’utilisation de fabrications pures pour isoler les aspects
techniques non liés directement au métier (comme la persistance ou la ges-
tion des logs) permet de conserver un modèle métier clair et indépendant
des contraintes techniques spécifiques.
     La transition des principes GRASP vers une conception orientée objet
robuste ne consiste pas seulement à appliquer mécaniquement des règles
de design, mais à adopter une vision architecturale cohérente, où chaque
composant joue un rôle précis et interagit avec les autres de manière contrô-
lée. En combinant ces principes avec des patterns de conception, des prin-
cipes SOLID et une gestion rigoureuse des dépendances, il devient possible
de construire des systèmes pérennes, maintenables et extensibles, capables
d’évoluer sans nécessiter de refontes majeures.
     En définitive, l’application des concepts GRASP dans une architecture
orientée objet bien pensée permet de transformer une simple implémenta-
tion logicielle en un système structuré, modulaire et agile, prêt à s’adapter
aux besoins changeants tout en garantissant une lisibilité et une maintena-
bilité optimales.


4.12     Apports des LLM
    L’essor des LLMs a profondément transformé la manière dont les déve-
loppeurs abordent la conception logicielle. Ces modèles offrent une assis-
tance précieuse en permettant d’analyser, suggérer et améliorer la structura-
tion des responsabilités dans un système orienté objet. Dans le contexte des
principes GRASP, ils jouent un rôle clé en facilitant l’application des bonnes
pratiques et en aidant les développeurs à identifier les faiblesses architectu-
rales d’un projet.
    L’un des premiers apports des LLM est leur capacité à analyser du code
existant et à détecter des violations des principes de conception. Par exemple,
lorsqu’un service métier prend en charge plusieurs responsabilités sans dis-
tinction claire, un LLM peut suggérer une meilleure séparation des préoc-
cupations en proposant un refactoring vers une structure plus cohésive. De
4.12. APPORTS DES LLM                                                     209
même, si une classe instancie directement d’autres objets sans passer par un
Créateur, le modèle peut recommander l’introduction d’une fabrique pour
réduire le couplage. Grâce à leur compréhension fine des modèles de concep-
tion et des architectures logicielles, les LLM permettent d’automatiser la dé-
tection des problèmes structurels qui, autrement, nécessiteraient une revue
de code approfondie.
     Les LLM sont également utiles pour générer du code conforme aux prin-
cipes GRASP. Lorsqu’un développeur souhaite introduire un Contrôleur pour
structurer l’interaction entre l’interface utilisateur et la logique métier, le
modèle peut fournir une implémentation type, en tenant compte des bonnes
pratiques. De même, lorsqu’un projet nécessite une extension de son mo-
dèle objet via le polymorphisme, un LLM peut proposer une hiérarchie d’hé-
ritage optimisée, évitant ainsi l’utilisation de structures conditionnelles ri-
gides. Ces modèles sont particulièrement efficaces pour accélérer la mise en
uvre des concepts théoriques en fournissant des exemples concrets et adap-
tés au contexte du projet.
     Un autre avantage réside dans leur capacité à expliquer et enseigner les
principes de conception. Lorsqu’un développeur se pose des questions sur
la meilleure manière d’appliquer un principe de Faible Couplage ou sur les
bénéfices d’une Fabrication Pure, les LLM peuvent fournir des explications
détaillées, accompagnées d’illustrations et d’exemples en code. Cette ap-
proche pédagogique facilite l’apprentissage progressif des bonnes pratiques
et permet aux équipes de monter en compétence sur la conception logicielle
sans nécessiter de formation formelle.
     Toutefois, malgré ces avantages indéniables, les LLM présentent plusieurs
limites qui doivent être prises en compte. Tout d’abord, leur compréhension
du contexte reste limitée. Bien qu’ils soient capables d’analyser du code et
de proposer des améliorations, ils ne prennent pas en compte l’ensemble
des contraintes métier, des choix d’architecture et des spécificités du pro-
jet. Un modèle peut suggérer une approche théoriquement correcte mais
inadaptée aux exigences réelles du système. Il est donc essentiel que les re-
commandations issues d’un LLM soient validées par un développeur expé-
rimenté avant d’être mises en uvre.
     Par ailleurs, les LLM ne peuvent pas garantir la cohérence globale d’un
projet. Si un système est conçu avec des choix architecturaux spécifiques, un
210                                    CHAPITRE 4. LES PRINCIPES GRASP
LLM peut proposer des modifications qui, bien que localement optimisées,
entrent en conflit avec les décisions de conception générales. De plus, ces
modèles ne disposent pas de mémoire persistante au fil des interactions,
ce qui limite leur capacité à suivre l’évolution d’un projet et à proposer des
recommandations cohérentes sur le long terme.
     Enfin, les LLM peuvent parfois proposer des solutions naïves qui ne tien-
nent pas compte des compromis liés à la performance, à la scalabilité ou à la
lisibilité du code. Une conception robuste repose souvent sur des arbitrages
entre plusieurs principes, et un modèle automatique peut sur-optimiser un
aspect au détriment d’un autre. Par exemple, dans certains cas, une faible
cohésion peut être tolérée pour éviter un nombre excessif de petites classes,
mais un LLM pourrait systématiquement préconiser une fragmentation trop
poussée du code.
     En définitive, les LLM constituent un outil puissant pour assister les dé-
veloppeurs dans l’application des principes GRASP, en facilitant l’analyse,
la génération de code et la formation sur les bonnes pratiques. Toutefois,
leur usage doit rester complémentaire à l’expertise humaine, car ils ne rem-
placent ni le jugement d’un architecte logiciel, ni une analyse approfondie
du projet et de ses contraintes spécifiques. Un développeur expérimenté
saura tirer parti des suggestions d’un LLM tout en les adaptant aux réali-
tés du projet, garantissant ainsi une conception logicielle à la fois robuste,
cohérente et maintenable.


4.13     Synthèse et discussion : vers une conception aug-
         mentée par l’IA
    L’évolution des technologies et l’essor des modèles d’intelligence arti-
ficielle (IA) transforment profondément la manière dont les logiciels sont
conçus et développés. Loin de remplacer l’expertise humaine, ces outils vien-
nent enrichir le processus de conception en offrant une assistance intelli-
gente pour structurer, analyser et améliorer l’architecture des systèmes. En
combinant les principes GRASP, les bonnes pratiques de conception orien-
tée objet et les capacités des LLM (Large Language Models), on assiste à
l’émergence d’une conception augmentée par l’IA, où l’intelligence artifi-
4.13. SYNTHÈSE ET DISCUSSION                                               211
cielle joue un rôle de guide, de conseiller et d’assistant technique.
     L’IA permet aujourd’hui de détecter des problèmes de conception en
analysant du code existant et en mettant en évidence des violations des prin-
cipes de faible couplage, de haute cohésion ou encore d’expert en informa-
tion. Elle peut suggérer des refactorisations adaptées, proposer des struc-
tures de classes optimisées et générer du code conforme aux principes SO-
LID et GRASP. Cette assistance accélère la prise de décision et améliore la
qualité globale des architectures logicielles, tout en réduisant la dette tech-
nique.
     Dans un contexte de développement agile, l’IA permet également d’au-
tomatiser certaines tâches répétitives, comme la génération de modèles UML,
la documentation du code, ou encore la rédaction de tests unitaires. En inté-
grant ces modèles dans des environnements de développement intelligents,
les équipes gagnent en efficacité et peuvent se concentrer sur les décisions
stratégiques et métier, plutôt que sur des corrections de conception tardives
et coûteuses.
     Cependant, l’intelligence artificielle ne remplace pas l’expérience et l’in-
tuition des architectes logiciels. Son rôle est d’assister, mais pas de dicter
la conception d’un système. Elle excelle dans l’analyse des structures exis-
tantes et l’application des bonnes pratiques connues, mais reste limitée lors-
qu’il s’agit de prendre en compte les spécificités métier, les contraintes or-
ganisationnelles ou les compromis architecturaux complexes. Une concep-
tion robuste ne repose pas uniquement sur des règles strictes, mais sur une
capacité à adapter ces principes aux besoins réels du projet.
     L’avenir de la conception logicielle repose ainsi sur une collaboration in-
telligente entre l’humain et l’IA. Les LLM deviennent des co-pilotes, appor-
tant un soutien dans l’analyse et l’optimisation du code, tandis que les dé-
veloppeurs et architectes logiciels conservent leur rôle central dans la prise
de décision. En maîtrisant ces outils et en les intégrant dans leur flux de tra-
vail, les équipes peuvent construire des systèmes plus flexibles, plus main-
tenables et mieux adaptés aux évolutions futures.
     Dans le prochain chapitre, nous allons étudier l’outil suivant à notre dis-
position pour nous aider à conduire une activité de conception, les patrons
de conception.
212   CHAPITRE 4. LES PRINCIPES GRASP
Chapitre 5

Les patrons de conception

5.1    Introduction
     La conception logicielle repose sur des principes fondamentaux visant à
créer des systèmes robustes, flexibles et maintenables. Après avoir exploré
les principes GRASP, qui guident l’attribution des responsabilités dans un
système orienté objet, il est naturel d’aborder les design patterns. Contrai-
rement aux principes GRASP, qui définissent des règles générales de struc-
turation du code, les design patterns fournissent des solutions éprouvées à
des problèmes récurrents de conception logicielle. Ils représentent des mo-
dèles abstraits applicables à divers contextes et facilitent la réutilisation et
l’amélioration de l’architecture des logiciels.
     Les principes GRASP et les design patterns partagent une même finalité :
garantir une bonne organisation du code en séparant les responsabilités, en
réduisant le couplage et en assurant une cohésion forte.
     Les design patterns (ou patrons de conception) sont apparus dans le do-
maine du génie logiciel comme une réponse aux défis récurrents rencontrés
lors du développement de logiciels complexes. Leur origine remonte aux an-
nées 1970 et 1980, mais leur concept trouve ses racines dans l’architecture
et l’urbanisme.
     Le concept de pattern est initialement issu de l’architecture, notamment
grâce aux travaux de Christopher Alexander, un architecte américain reconnu
pour ses contributions aux modèles de conception architecturale. Dans son


                                     213
214                         CHAPITRE 5. LES PATRONS DE CONCEPTION
ouvrage "A Pattern Language" publié en 1977, Alexander propose un en-
semble de solutions réutilisables pour concevoir des bâtiments et des es-
paces urbains. Son approche consistait à formaliser des solutions éprouvées
pour des problèmes récurrents, afin de guider les architectes dans la créa-
tion de structures harmonieuses et efficaces et de permettre de transmettre
une expérience face à des questions de conception parfois difficile à forma-
liser.
     L’idée de réutiliser ces concepts dans le développement logiciel est po-
pularisée au début des années 1990 par un groupe de quatre ingénieurs en
informatique souvent appelés les Gang of Four (GoF) : Erich Gamma, Ri-
chard Helm, Ralph Johnson et John Vlissides. Leur ouvrage phare "Design
Patterns : Elements of Reusable Object-Oriented Software" (1994) marque
un tournant dans l’ingénierie logicielle en introduisant une méthodologie
structurée pour résoudre des problèmes courants de conception logicielle.
     Les auteurs identifient 23 patrons de conception essentiels, regroupés
en trois catégories :
     Patrons de création (ex : Factory Method, Singleton) pour gérer la créa-
tion d’objets. Patrons structurels (ex : Adapter, Composite) pour organiser
les relations entre objets. Patrons comportementaux (ex : Observer, Strategy)
pour gérer les interactions entre objets.
     Les design patterns jouent un rôle fondamental dans la conception lo-
gicielle moderne en apportant plusieurs avantages majeurs :
  — La réutilisabilité du code : ils fournissent des solutions éprouvées et
    standardisées pour des problèmes courants, réduisant ainsi l’effort de
    conception.
  — Une meilleure compréhension et communication entre les dévelop-
    peurs : les développeurs partagent un langage commun pour expri-
    mer des idées de conception, facilitant la collaboration et la mainte-
    nance.
  — Une extensibilité et une maintenance facilité : les patrons encouragent
    l’extension sans modification directe du code existant, respectant ainsi
    les principes SOLID.
  — une plus grande fiabilité et robustesse des logiciels : en appliquant des
    pratiques reconnues, les développeurs limitent les risques d’erreurs
5.1. INTRODUCTION                                                            215
        conceptuelles et favorisent des architectures plus robustes.
     Depuis la publication du livre du Gang of Four, de nombreux autres pat-
terns ont été développés pour répondre aux besoins spécifiques de domaines
variés tels que l’ingénierie logicielle, les architectures distribuées, et les sys-
tèmes orientés services (SOA). Des frameworks modernes comme Spring et
des langages comme Java ou Python intègrent directement certains de ces
patterns, prouvant leur pertinence et leur efficacité à grande échelle.
     En fin de compte, les design patterns représentent une synthèse de bonnes
pratiques accumulées au fil des décennies. Ils permettent aux développeurs
d’adopter une approche méthodique et rationnelle pour résoudre des pro-
blèmes complexes tout en améliorant la qualité et la maintenabilité des sys-
tèmes logiciels.
     L’objectif de ce chapitre est d’explorer les principaux design patterns en
mettant en évidence leur utilité, leur mise en oeuvre et leur relation avec
les principes GRASP. Nous étudierons comment chaque patron répond à
des problèmes spécifiques et comment son application peut améliorer la
conception d’un logiciel.
     Enfin, nous examinerons le rôle de l’IA et des LLM dans l’identification
et l’application des design patterns. Les modèles d’intelligence artificielle
sont aujourd’hui capables d’analyser du code et de détecter des structures
correspondant à des patterns connus. Ils peuvent suggérer des refactorisa-
tions pour améliorer la conception et même générer des implémentations
conformes aux bonnes pratiques. Toutefois, ces outils ont leurs limites, et
leur utilisation doit être guidée par une compréhension approfondie des en-
jeux architecturaux.
     Dans les sections suivantes, nous détaillerons les patterns les plus cou-
ramment utilisés, en illustrant leur application par des exemples concrets
et des diagrammes UML, tout en mettant en perspective leur impact sur la
qualité et la maintenabilité des logiciels.

5.1.1     Les principaux patterns
   Dans ce chapitre, nous passerons en revue les principaux patrons décrits
dans le livre original du "Gang of Four". Ces patrons restent à ce jour les plus
importants et les plus connus des développeurs. Ils définissent un vocabu-
216                          CHAPITRE 5. LES PATRONS DE CONCEPTION
laire qui devrait être maîtrisé par la plupart des ingénieurs dans le domaine
du logiciel.

Les patterns de création (Creational Patterns)
    Ces patterns facilitent la création des objets en dissociant l’instanciation
de l’utilisation.
  — Factory Method : Définit une méthode qui délègue la création d’objets
    à des sous-classes.
  — Abstract Factory : Fournit une interface pour créer des familles d’ob-
    jets liés sans spécifier leurs classes concrètes.
  — Builder : Permet de construire un objet complexe pas à pas avec une
    API fluide.
  — Prototype : Crée des objets en copiant un modèle existant (clonage).
  — Singleton : Garantit qu’une classe n’a qu’une seule instance et fournit
    un point d’accès global.

Les patterns structurels (Structural Patterns)
   Ces patterns concernent l’organisation et la composition des classes et
objets.
  — Adapter : Convertit l’interface d’une classe pour la rendre compatible
    avec un autre système.
  — Bridge : Sépare l’abstraction de son implémentation pour les faire évo-
    luer indépendamment.
  — Composite : Permet de traiter un groupe d’objets comme un objet unique
    (arborescence récursive).
  — Decorator : Ajoute dynamiquement des fonctionnalités à un objet sans
    modifier sa structure.
  — Facade : Fournit une interface simplifiée pour un ensemble de classes
    complexes.
  — Flyweight : Optimise la mémoire en partageant des objets immuables
    au lieu d’en créer plusieurs.
5.1. INTRODUCTION                                                      217
  — Proxy : Interpose un objet intermédiaire pour contrôler l’accès ou op-
    timiser l’exécution.


Les patterns comportementaux (Behavioral Patterns)

   Ces patterns concernent la communication entre objets et la gestion du
comportement.

  — Chain of Responsibility : Transmet une requête à travers une chaîne
    d’objets jusqu’à ce qu’un la traite.
  — Command : Encapsule une requête dans un objet pour en différer ou
    annuler l’exécution.
  — Interpreter : Définit une grammaire et un interpréteur pour exécuter
    des expressions.
  — Iterator : Permet de parcourir une collection sans exposer sa structure
    interne.
  — Mediator : Centralise la communication entre objets pour éviter les
    dépendances directes.
  — Memento : Permet de sauvegarder et restaurer l’état d’un objet (ex.
    Undo/Redo).
  — Observer : Un objet notifie automatiquement ses abonnés lorsqu’il
    change d’état.
  — State : Modifie dynamiquement le comportement d’un objet selon son
    état.
  — Strategy : Définit une famille d’algorithmes interchangeables à exécu-
    ter dynamiquement.
  — Template Method : Définit le squelette d’un algorithme en laissant cer-
    taines étapes être implémentées par des sous-classes.
  — Visitor : Permet d’ajouter de nouveaux traitements sur une structure
    existante sans la modifier.
  —
218                         CHAPITRE 5. LES PATRONS DE CONCEPTION
5.2     Le pattern Factory Method

    Lorsqu’un logiciel repose sur la création dynamique d’objets, une ques-
tion centrale se pose : qui doit être responsable de cette instanciation et
comment éviter un couplage excessif avec des classes spécifiques ? Dans une
approche naïve, une classe qui a besoin d’un objet instancie directement
celui-ci en utilisant new. Cependant, cette pratique pose plusieurs problèmes :
elle rend le code rigide, difficile à modifier et complexifie la maintenance en
cas d’évolution.


5.2.1   Problème posé et justification

    Le pattern Factory Method propose une solution en déléguant la créa-
tion des objets à une méthode spécialisée. Plutôt que d’instancier un objet
directement, une classe appellera une méthode qui renverra l’instance dé-
sirée. Cette approche permet de découpler la logique métier de la logique
d’instanciation, rendant le système plus flexible et extensible.




                       FIGURE 5.1 – Factory Method
5.2. LE PATTERN FACTORY METHOD                                           219
Exemple de mise en oeuvre

    Prenons l’exemple d’un système de gestion de commandes où différentes
livraisons peuvent être effectuées selon le type de transport sélectionné (ca-
mion, avion, bateau). Une première implémentation naïve pourrait ressem-
bler à ceci :
public class Commande {
    private Transport transport ;

     public Commande ( String type ) {
         if ( type . equals ( " camion " ) ) {
              this . transport = new Camion () ;
         } else if ( type . equals ( " bateau " ) ) {
              this . transport = new Bateau () ;
         } else if ( type . equals ( " avion " ) ) {
              this . transport = new Avion () ;
         }
     }

     public void livrer () {
         transport . livrer () ;
     }
}

     Cette implémentation viole plusieurs principes de conception. Tout d’abord,
la classe Commande est fortement couplée aux différentes implémentations
de Transport. Ajouter un nouveau mode de livraison impliquerait de modi-
fier Commande, ce qui viole le principe ouvert/fermé (OCP) et rend le code
moins maintenable.
     Le Factory Method permet de résoudre ce problème en déléguant la créa-
tion des objets Transport à une méthode spécialisée, située dans une classe
dédiée ou une sous-classe.
     L’application du pattern Factory Method passe par l’introduction d’une
méthode abstraite qui laisse aux sous-classes la responsabilité de fournir
l’implémentation spécifique.
     Définition de l’interface commune pour les transports
public interface Transport {
220                           CHAPITRE 5. LES PATRONS DE CONCEPTION
       void livrer () ;
}

Implémentations concrètes des transports
public class Camion implements Transport {
    public void livrer () {
        System . out . println ( " Livraison par camion . " ) ;
    }
}

public class Bateau implements Transport {
    public void livrer () {
        System . out . println ( " Livraison par bateau . " ) ;
    }
}

public class Avion implements Transport {
    public void livrer () {
        System . out . println ( " Livraison par avion . " ) ;
    }
}

      Définition d’une classe abstraite avec le Factory Method
public abstract class Commande {
    protected abstract Transport creerTransport () ; //
       Methode Factory

       public void livrer () {
           Transport transport = creerTransport () ;
           transport . livrer () ;
       }
}

Implémentations spécifiques de la commande selon le mode de transport
public class CommandeCamion extends Commande {
    @Override
    protected Transport creerTransport () {
        return new Camion () ;
    }
5.2. LE PATTERN FACTORY METHOD                                          221
}

public class CommandeBateau extends Commande {
    @Override
    protected Transport creerTransport () {
        return new Bateau () ;
    }
}

public class CommandeAvion extends Commande {
    @Override
    protected Transport creerTransport () {
        return new Avion () ;
    }
}

Utilisation du Factory Method
public class Main {
    public static void main ( String [] args ) {
        Commande commande = new CommandeCamion () ;
        commande . livrer () ; // Affiche : Livraison par
           camion .

             commande = new CommandeBateau () ;
             commande . livrer () ; // Affiche : Livraison par
                bateau .
       }
}



5.2.2      Avantages du Factory Method
     L’application de ce pattern apporte plusieurs bénéfices :
    — Faible couplage : Commande ne dépend plus directement des classes
      Camion, Bateau ou Avion.
    — Haute cohésion : La responsabilité de la création des objets Transport
      est déplacée vers les sous-classes, ce qui permet à Commande de se
      concentrer uniquement sur la logique métier.
222                           CHAPITRE 5. LES PATRONS DE CONCEPTION
  — Extensibilité : Ajouter un nouveau type de transport (ex. Drone) ne né-
    cessite aucune modification de Commande, mais simplement l’ajout
    d’une nouvelle sous-classe qui implémente creerTransport().
  — Meilleure organisation du code : En suivant le principe de séparation
    des responsabilités, chaque classe a un rôle bien défini.

5.2.3     Factory Method et les principes GRASP
      Le Factory Method s’aligne parfaitement avec plusieurs principes GRASP :
  — Principe de Créateur : Il confie la responsabilité de l’instanciation des
    objets Transport aux classes qui en ont besoin, suivant ainsi le prin-
    cipe d’attribution naturelle des responsabilités.
  — Faible Couplage : En éliminant les dépendances directes à des classes
    spécifiques, il réduit le couplage entre Commande et Transport.
  — Haute Cohésion : Chaque classe est responsable de sa propre logique,
    et la gestion des objets Transport est bien isolée.
  — Polymorphisme : L’utilisation d’une méthode abstraite permet d’évi-
    ter les structures if-else rigides et de déléguer les variations à des sous-
    classes.

5.2.4     Rôle des LLM dans l’identification et l’application du Fac-
          tory Method
   Les modèles d’IA comme GPT-4 ou Copilot peuvent grandement aider
dans l’application et la refactorisation en Factory Method.

Détection de code rigide nécessitant un Factory Method Un LLM peut
analyser du code et identifier les structures conditionnelles (if, switch) qui
pourraient être remplacées par une approche polymorphique avec Factory
Method.
    Un LLM peut aider à automatiser l’implémentation d’un Factory Me-
thod en générant une structure conforme aux bonnes pratiques.
    Bien que l’IA puisse suggérer des implémentations, elle ne remplace pas
l’analyse humaine. Un développeur doit toujours valider si l’application d’un
5.3. LE PATTERN ABSTRACT FACTORY                                           223
pattern est pertinente pour le projet. Un Factory Method peut parfois ajou-
ter de la complexité inutile si le nombre de variantes est limité et peu sujet
à modification.

5.2.5   Conclusion
    Le Factory Method est un pattern essentiel pour gérer la création d’ob-
jets de manière flexible et extensible. Il s’intègre parfaitement aux principes
GRASP, notamment ceux de Créateur, Faible Couplage et Polymorphisme.
Grâce à l’IA et aux LLM, il devient plus facile d’identifier les situations né-
cessitant son application et de générer du code conforme aux bonnes pra-
tiques. Cependant, son utilisation doit être justifiée en fonction des besoins
réels du projet pour éviter une complexité inutile.


5.3     Le pattern Abstract Factory
    Lorsqu’un logiciel doit gérer plusieurs familles d’objets liés, il devient
complexe de s’assurer que chaque type d’objet est correctement instancié et
cohérent avec les autres. Le pattern Abstract Factory répond à ce problème
en proposant une interface pour créer des familles d’objets sans spécifier
leurs classes concrètes. Contrairement au Factory Method, qui se concentre
sur la création d’un seul type d’objet, l’Abstract Factory permet de créer un
ensemble d’objets compatibles, garantissant ainsi la cohérence des produits
générés.

5.3.1   Problème posé et justification du Abstract Factory
    Prenons un exemple d’interface utilisateur multiplateforme. Supposons
que nous devions développer une application qui fonctionne sur Windows
et macOS avec une interface graphique adaptée à chaque système.
    Une implémentation naïve pourrait ressembler à ceci :
public class UIFactory {
    public static Button createButton ( String os ) {
        if ( os . equals ( " Windows " ) ) {
             return new WindowsButton () ;
224                          CHAPITRE 5. LES PATRONS DE CONCEPTION




                    FIGURE 5.2 – Schéma Abstract Factory

             } else if ( os . equals ( " Mac " ) ) {
                 return new MacButton () ;
             }
             return null ;
       }

       public static Checkbox createCheckbox ( String os ) {
           if ( os . equals ( " Windows " ) ) {
                return new WindowsCheckbox () ;
           } else if ( os . equals ( " Mac " ) ) {
                return new MacCheckbox () ;
           }
           return null ;
       }
}

      Ce code est problématique :
    — Il viole le principe ouvert/fermé (OCP) : ajouter un nouveau type d’OS
      nécessiterait de modifier chaque méthode de création.
    — Il ne garantit pas la compatibilité entre les objets : un WindowsButton
      pourrait accidentellement être utilisé avec un MacCheckbox, ce qui
      briserait la cohérence visuelle.
5.3. LE PATTERN ABSTRACT FACTORY                                            225
  — Il nuit à la testabilité : le code est fortement couplé à des instanciations
    spécifiques.
    Le pattern Abstract Factory résout ces problèmes en encapsulant la créa-
tion des objets UI dans des usines dédiées pour chaque plateforme. 2. Im-
plémentation du Abstract Factory




               FIGURE 5.3 – Exemple avec l’Abstract Factory

   L’implémentation suit plusieurs étapes :
  — Définir des interfaces communes pour chaque type de produit (Button,
    Checkbox).
  — Créer une fabrique abstraite définissant les méthodes de création (GUI-
    Factory).
  — Implémenter des fabriques concrètes (WindowsFactory, MacFactory)
    qui produisent des objets compatibles entre eux.
  — Faire en sorte que l’application ne dépende que de l’interface abstraite,
    sans connaître les classes concrètes.

5.3.2   Avantages du Abstract Factory
  — Cohérence entre les objets créés : Chaque fabrique garantit que les ob-
    jets créés sont compatibles entre eux (ex. un WindowsButton ne sera
226                           CHAPITRE 5. LES PATRONS DE CONCEPTION
        jamais utilisé avec un MacCheckbox).
  — Faible couplage : Le client (Application) dépend uniquement de GUI-
    Factory, pas des classes concrètes.
  — Facilité d’extension : Ajouter une nouvelle plateforme (ex. Linux) né-
    cessite seulement une nouvelle fabrique sans modifier le code exis-
    tant.
  — Encapsulation de la logique de création : L’instanciation des objets est
    déléguée aux fabriques, évitant la duplication de code.

5.3.3     Abstract Factory et les principes GRASP
      L’Abstract Factory respecte plusieurs principes GRASP :
  — Créateur : La fabrique est responsable de l’instanciation des objets.
  — Faible Couplage : Application ne dépend pas des classes concrètes des
    composants UI.
  — Haute Cohésion : Chaque fabrique gère uniquement la création des
    objets compatibles.
  — Polymorphisme : Application fonctionne avec n’importe quelle fabrique
    implémentant GUIFactory.

5.3.4     Comment les LLM peuvent aider à appliquer l’Abstract Fac-
          tory ?
Détection des instanciations multiples incompatibles Un LLM peut iden-
tifier du code où des objets de familles différentes sont utilisés ensemble et
suggérer une refactorisation vers Abstract Factory.

Génération automatique du code Un LLM peut générer une structure
Abstract Factory complète à partir d’une description du besoin.

5.3.5     Conclusion
    Le pattern Abstract Factory est un outil puissant pour gérer la création
de familles d’objets liés sans couplage excessif. Il est essentiel pour assurer la
5.4. LE PATTERN BUILDER                                                    227
cohérence des objets instanciés et simplifier l’extension des systèmes. Avec
l’aide des LLM, il devient plus facile d’identifier quand l’appliquer et de gé-
nérer du code conforme aux bonnes pratiques.


5.4      Le pattern Builder
    Lorsqu’un objet possède de nombreuses propriétés configurables, son
instanciation devient complexe et peu lisible. L’utilisation de constructeurs
avec de multiples paramètres peut rendre le code difficile à comprendre et
à maintenir, et l’alternative basée sur de nombreux setters risque de laisser
un objet dans un état incohérent.
    Le pattern Builder répond à ce problème en permettant de construire un
objet étape par étape en encapsulant la logique de création dans une classe
dédiée. Il sépare ainsi la construction de l’objet de sa représentation finale,
rendant le code plus lisible, flexible et évolutif.

5.4.1     Problème posé et justification du Builder
   Prenons l’exemple de la création d’un compte utilisateur (User). Suppo-
sons que notre classe possède de nombreuses propriétés optionnelles :
        public class User {
        private String nom ;
        private String email ;
        private int age ;
        private String adresse ;
        private String telephone ;
        private boolean newsletter ;

        public User ( String nom , String email , int age ,
           String adresse , String telephone , boolean
           newsletter ) {
            this . nom = nom ;
            this . email = email ;
            this . age = age ;
            this . adresse = adresse ;
            this . telephone = telephone ;
            this . newsletter = newsletter ;
228              CHAPITRE 5. LES PATRONS DE CONCEPTION




      FIGURE 5.4 – Le schéma du pattern builder
5.4. LE PATTERN BUILDER                                                    229
      }
}

    Pour créer un utilisateur, nous devons passer tous les paramètres même
si certains sont optionnels, ce qui rend l’utilisation lourde :
        User user = new User ( " Alice " , " alice@example . com " ,
           30 , " " , " " , true ) ;

Une autre approche consiste à utiliser des setters après l’instanciation, mais
cela peut laisser l’objet dans un état incomplet et n’assure pas que toutes les
propriétés essentielles sont bien initialisées.
    Le pattern Builder propose une solution en permettant de construire
un objet progressivement, en appelant des méthodes dédiées pour définir
chaque propriété avant d’obtenir l’objet final.

5.4.2     Implémentation du Builder
    L’implémentation suit plusieurs étapes :
    1. Définir la classe User en lecture seule (immutable).
    2. Créer une classe interne UserBuilder qui contiendra les mêmes pro-
       priétés que User et des méthodes pour les définir.
    3. Ajouter une méthode build() dans UserBuilder qui retourne un ob-
       jet User avec les valeurs configurées.
    En suite le builder peut s’utiliser de la façon suivant :
        public class Main {
        public static void main ( String [] args ) {
            User user = new UserBuilder ()
                    . setNom ( " Alice " )
                    . setEmail ( " alice@example . com " )
                    . setAge (30)
                    . setNewsletter ( true )
                    . build () ;

            System . out . println ( " Utilisateur : " + user .
               getNom () + " , Email : " + user . getEmail () ) ;
      }
230                            CHAPITRE 5. LES PATRONS DE CONCEPTION




            FIGURE 5.5 – Schéma du pattern Buider pour l’exemple


}




5.4.3     Avantages du Builder

    — Code plus lisible : On peut voir clairement quelles propriétés sont dé-
      finies lors de la création de l’objet.
    — Facilité d’ajout de nouvelles propriétés : Si User évolue, il suffit d’ajou-
      ter une méthode dans le Builder, sans modifier les instanciations exis-
      tantes.
    — Sécurisation de l’état de l’objet : User est immutable, car il n’a pas de
      setters après sa construction.
    — Chaînage fluide (fluent interface) : Les méthodes retournent this, per-
      mettant d’enchaîner les appels (builder.setX().setY().build()).
5.4. LE PATTERN BUILDER                                                                    231
5.4.4    Le pattern Builder et les principes GRASP
   Le pattern Builder respecte plusieurs principes GRASP :
  — Créateur : UserBuilder est responsable de la création des objets User,
    ce qui évite l’utilisation de constructeurs longs et difficiles à lire.
  — Haute Cohésion : User est responsable uniquement de ses données,
    tandis que UserBuilder gère la logique de construction.
  — Faible Couplage : UserBuilder encapsule la complexité de la construc-
    tion, évitant ainsi des dépendances excessives entre classes.

5.4.5    Comment l’IA et les LLM peuvent aider à appliquer le Buil-
         der ?
Détection des constructeurs surchargés trop longs Un LLM peut identi-
fier les classes avec trop de paramètres dans leurs constructeurs et suggérer
une refactorisation vers un Builder.

Génération automatique d’un Builder Un LLM peut générer un Builder
complet à partir d’une simple description du modèle de données.
    Prompt :

    "J’ai une classe Voiture avec plusieurs options (marque, modèle, couleur, motorisa-
    tion, GPS, toit ouvrant, etc.). Peux-tu générer une implémentation en Java utilisant
    le pattern Builder ?"


    Resultat :
    Claude 2.7 : Je vais vous générer une implémentation de la classe Voiture en Java
    en utilisant le pattern Builder. Ce pattern est idéal pour la construction d’objets
    complexes avec de nombreuses options comme c’est le cas ici. Implémentation du
    pattern Builder pour la classe VoitureClick to open codeTap to open Cette implé-
    mentation utilise le pattern Builder pour créer des instances de la classe Voiture
    avec différentes options. Voici les points clés de cette implémentation :
    Classe Voiture :
        — Ses attributs sont déclarés final pour assurer l’immutabilité
232                                 CHAPITRE 5. LES PATRONS DE CONCEPTION

         — Le constructeur est privé (accessible uniquement via le Builder)
         — Contient des getters pour tous les attributs
      Classe VoitureBuilder (classe statique interne) :
         — Contient les mêmes attributs que la classe Voiture
         — Les attributs obligatoires (marque, modèle) sont requis dans le construc-
           teur
         — Les attributs optionnels ont des valeurs par défaut
         — Chaque méthode pour définir un attribut optionnel retourne this pour per-
           mettre le chaînage
         — La méthode build() crée et retourne l’instance finale de Voiture
      Avantages de cette approche :
         — Construction d’objets complexes étape par étape
         — Code client plus lisible grâce au chaînage des méthodes
         — Pas besoin de multiples constructeurs avec différentes combinaisons de pa-
           ramètres
         — Les objets sont immuables une fois créés
      L’exemple dans la classe Main montre comment créer différentes configurations de
      voitures, d’une version luxueuse avec toutes les options à une version basique avec
      seulement les attributs obligatoires.
      public class Voiture {
          // Attributs obligatoires
          private final String marque ;
          private final String modele ;

             // Attributs optionnels
             private final String couleur ;
             private final String motorisation ;
             private final boolean gps ;
             private final boolean toitOuvrant ;
             private final boolean climatisation ;
             private final String systemeAudio ;
             private final boolean siegesElectriques ;
             private final boolean assistanceFreinage ;

             // Constructeur prive - accessible uniquement
                 via le Builder
5.4. LE PATTERN BUILDER                                     233

       private Voiture ( VoitureBuilder builder ) {
           this . marque = builder . marque ;
           this . modele = builder . modele ;
           this . couleur = builder . couleur ;
           this . motorisation = builder . motorisation ;
           this . gps = builder . gps ;
           this . toitOuvrant = builder . toitOuvrant ;
           this . climatisation = builder .
              climatisation ;
           this . systemeAudio = builder . systemeAudio ;
           this . siegesElectriques = builder .
              siegesElectriques ;
           this . assistanceFreinage = builder .
              assistanceFreinage ;
       }

       // Getters pour tous les attributs

       /* *
        * Classe Builder statique pour la
            construction d ’ objets Voiture
        */
       public static class VoitureBuilder {
            // Attributs obligatoires
            private final String marque ;
            private final String modele ;

            // Attributs optionnels avec valeurs par
               defaut
            private String couleur = " Blanc " ;
            private String motorisation = " Essence " ;
            private boolean gps = false ;
            private boolean toitOuvrant = false ;
            private boolean climatisation = true ;
            private String systemeAudio = " Standard " ;
            private boolean siegesElectriques = false
               ;
            private boolean assistanceFreinage = true
234                      CHAPITRE 5. LES PATRONS DE CONCEPTION

                  ;

               /* *
                 * Constructeur du Builder avec les
                     attributs obligatoires
                 */
               public VoitureBuilder ( String marque ,
                    String modele ) {
                     this . marque = marque ;
                     this . modele = modele ;
               }

               /* *
                 * Méthodes pour definir les attributs
                     optionnels
                 */
               public VoitureBuilder couleur ( String
                    couleur ) {
                     this . couleur = couleur ;
                     return this ;
               }

               public VoitureBuilder motorisation ( String
                   motorisation ) {
                   this . motorisation = motorisation ;
                   return this ;
               }

               public VoitureBuilder gps ( boolean gps ) {
                   this . gps = gps ;
                   return this ;
               }

      // ...

               /* *
                * Methode pour construire l ’ objet
                    Voiture
5.4. LE PATTERN BUILDER                                         235

              */
            public Voiture build () {
                 return new Voiture ( this ) ;
            }
       }
   }

   /* *
    * Exemple d ’ utilisation
    */
   public class Main {
        public static void main ( String [] args ) {
            // Création d ’ une voiture avec toutes les
                options
            Voiture voitureLuxe = new Voiture .
               VoitureBuilder ( " Mercedes " , " Classe S " )
                     . couleur ( " Noir " )
                     . motorisation ( " Hybride " )
                     . gps ( true )
                     . toitOuvrant ( true )
                     . climatisation ( true )
                     . systemeAudio ( " Premium " )
                     . siegesElectriques ( true )
                     . assistanceFreinage ( true )
                     . build () ;

            System . out . println ( voitureLuxe ) ;

            // Création d ’ une voiture avec options
               minimales
            Voiture voitureBasique = new Voiture .
               VoitureBuilder ( " Renault " , " Clio " )
                    . build () ;

            System . out . println ( voitureBasique ) ;

            // Creation d ’ une voiture avec quelques
               options
236                          CHAPITRE 5. LES PATRONS DE CONCEPTION

               Voiture voitureMoyenne = new Voiture .
                  VoitureBuilder ( " Peugeot " , " 308 " )
                       . couleur ( " Rouge " )
                       . gps ( true )
                       . systemeAudio ( " Bluetooth " )
                       . build () ;

               System . out . println ( voitureMoyenne ) ;
           }
      }




Refactorisation assistée Un LLM peut suggérer une transition progres-
sive vers le Builder en générant un plan de refactoring pour éviter une re-
fonte trop brutale.


5.4.6     Conclusion
    Le pattern Builder est une solution élégante pour éviter les constructeurs
complexes, rendre la création d’objets plus lisible et assurer la cohérence
des données. Il s’intègre parfaitement aux principes GRASP, en particulier
Créateur, Haute Cohésion et Faible Couplage.
    Grâce aux LLM et à l’IA, il devient plus facile de détecter les classes né-
cessitant un Builder et de générer automatiquement les classes correspon-
dantes. Cependant, ce pattern ajoute une couche supplémentaire et n’est
utile que si l’objet possède de nombreuses propriétés configurables.


5.5       Le pattern Prototype
    Lorsqu’un programme doit créer plusieurs copies d’un objet complexe,
l’instanciation par constructeur peut devenir coûteuse et inefficace. Le pat-
tern Prototype offre une solution en permettant de cloner un objet existant
plutôt que d’en créer un nouveau à partir de zéro.
    Ce pattern repose sur le principe suivant :
5.5. LE PATTERN PROTOTYPE                                                 237
    Plutôt que d’instancier un objet avec un constructeur, on copie un objet
existant en utilisant une méthode de clonage (clone() ou équivalent). Cela
évite les coûts liés à l’initialisation complète d’un nouvel objet, surtout si
ce dernier contient des structures imbriquées ou des objets déjà configurés.
Il permet aussi d’éviter des dépendances inutiles aux classes concrètes et
favorise la flexibilité.


5.5.1    Problème posé et justification du Prototype
    Imaginons que nous ayons un système de gestion de documents où les
utilisateurs peuvent dupliquer un document avec ses propriétés (titre, contenu,
auteur, etc.).
    Une approche naïve consisterait à réinstancier un nouvel objet et copier
chaque champ à la main :
        public class Document {
        private String titre ;
        private String contenu ;
        private String auteur ;

     public Document ( String titre , String contenu ,
        String auteur ) {
         this . titre = titre ;
         this . contenu = contenu ;
         this . auteur = auteur ;
     }

     public Document dupliquer () {
         return new Document ( this . titre , this . contenu ,
            this . auteur ) ;
     }
}

    Ici, dupliquer() recrée un nouvel objet Document en recopiant ma-
nuellement ses attributs. Cela fonctionne, mais ceci est redondant et néces-
site de modifier dupliquer() à chaque ajout d’attribut.
    Le pattern Prototype formalise cette approche en introduisant une inter-
face standard de clonage, permettant une duplication générique et flexible.
238                           CHAPITRE 5. LES PATRONS DE CONCEPTION




                  FIGURE 5.6 – Schéma du pattern Prototype


5.5.2     Implémentation du Prototype
      L’implémentation repose sur les étapes suivantes :
  1. Définir une interface Prototype avec une méthode clone().
  2. Implémenter cette interface dans la classe cible (ConcretePrototype).
  3. Utiliser clone() pour dupliquer les objets sans passer par le construc-
     teur.

public interface Prototype {
    Prototype clone () ;
}

public class Document implements Prototype {
5.5. LE PATTERN PROTOTYPE                                   239
    private String titre ;
    private String contenu ;
    private String auteur ;

    public Document ( String titre , String contenu ,
       String auteur ) {
        this . titre = titre ;
        this . contenu = contenu ;
        this . auteur = auteur ;
    }

    @Override
    public Document clone () {
        return new Document ( this . titre , this . contenu ,
           this . auteur ) ;
    }

    public void afficher () {
        System . out . println ( " Document : " + titre + " |
           Auteur : " + auteur ) ;
    }
}




public class Main {
    public static void main ( String [] args ) {
        Document original = new Document ( " Rapport " , "
           Contenu du rapport " , " Alice " ) ;

         // Clonage du document
         Document copie = original . clone () ;

         // Modification du titre du clone
         copie . afficher () ; // Affiche : Document :
            Rapport | Auteur : Alice
    }
}
240                            CHAPITRE 5. LES PATRONS DE CONCEPTION
5.5.3     Prototype et clonage profond vs clonage superficiel
      Le clonage dans Java (et d’autres langages) peut être :
    — Superficiel (shallow copy) : Copie l’objet mais garde les références des
      objets internes.
    — Profond (deep copy) : Crée une copie complète de l’objet et de tous
      ses objets internes.

Problème avec le clonage superficiel Si un objet contient des objets im-
briqués, le clonage superficiel ne copie que la référence, ce qui peut causer
des effets indésirables.
public class Adresse {
    String rue ;
    public Adresse ( String rue ) {
        this . rue = rue ;
    }
}

public class Personne implements Prototype {
    private String nom ;
    private Adresse adresse ;
    public Personne ( String nom , Adresse adresse ) {
        this . nom = nom ;
        this . adresse = adresse ;
    }

       @Override
       public Personne clone () {
           return new Personne ( this . nom , this . adresse ) ; //
               Copie superficielle
       }
}

Ici, si on modifie adresse dans le clone, cela modifie aussi l’original, car adresse
est copiée par référence.
@Override
public Personne clone () {
5.5. LE PATTERN PROTOTYPE                                                  241
        return new Personne ( this . nom , new Adresse ( this .
           adresse . rue ) ) ; // Copie complete
}


5.5.4     Avantages du Prototype
    — Permet de dupliquer des objets sans dépendre de leur classe concrète.
    — Optimise la performance en évitant des constructions lourdes.
    — Facilite la gestion d’objets configurés dynamiquement.
    — Évite l’utilisation directe de new, respectant ainsi le principe Ouvert/-
      Fermé (OCP).

5.5.5     Problèmes et controverses du Prototype
     Le pattern Prototype présente certains défis, notamment lorsqu’il s’agit
de gérer des objets complexes ou imbriqués. Le principal problème réside
dans la complexité accrue liée aux objets imbriqués : pour garantir un clo-
nage profond, il est nécessaire d’implémenter la méthode clone() sur toutes
les sous-classes. Cela peut vite devenir complexe et source d’erreurs, en par-
ticulier lorsque l’objet contient des références à d’autres objets. Un clonage
mal maîtrisé peut aboutir à des copiés de références plutôt qu’à des ins-
tances indépendantes, ce qui compromet la cohérence des données.
     Par ailleurs, l’utilisation de clone() peut entraîner un manque de clarté
dans le code. Contrairement à un appel explicite à new, le clonage rend la
création d’objets implicite, ce qui peut dérouter les développeurs moins ex-
périmentés et rendre le code plus difficile à maintenir. On perd ainsi en trans-
parence sur la manière dont l’instanciation est réalisée.
     En outre, certains langages, comme Java, offrent un support limité et
parfois problématique pour le clonage. Bien que clone() soit défini dans la
classe Object, il est nécessaire d’implémenter l’interface Cloneable, ce qui
pose des problèmes de sécurité et de conception. En effet, la méthode par
défaut réalise un clonage superficiel (shallow copy) qui ne convient pas aux
objets composés de références imbriquées. Pour cette raison, beaucoup de
développeurs préfèrent implémenter eux-mêmes le clonage ou utiliser des
techniques alternatives pour garantir la profondeur de la copie.
242                                CHAPITRE 5. LES PATRONS DE CONCEPTION
    En somme, bien que le pattern Prototype soit puissant pour la dupli-
cation rapide d’objets, il nécessite une maîtrise technique et une vigilance
particulière pour éviter les pièges liés aux copies superficielles et à la perte
de lisibilité.

5.5.6      Prototype et principes GRASP
  — Faible Couplage : Le client ne dépend pas de la classe concrète de l’ob-
    jet cloné.
  — Créateur : L’objet lui-même est responsable de sa duplication.
  — Cohésion moyenne : Ajoute une responsabilité à la classe (clonage).

5.5.7      Comment les LLM peuvent aider à appliquer le pattern Pro-
           totype ?
Détection d’objets copiés manuellement Un LLM peut analyser un pro-
jet et repérer des méthodes qui recréent des objets manuellement et suggé-
rer l’utilisation du Prototype.

Génération automatique de méthodes clone() Un LLM peut générer une
implémentation de clonage profond pour une classe avec des objets imbri-
qués.
      Prompt :

      J’ai une classe Vehicule avec des objets imbriqués (Moteur, Roues). Peux-tu me pro-
      poser une implémentation en Java du pattern Prototype avec clonage profond ?


      Resultat :
      Voici une implémentation du pattern Prototype avec clonage profond en Java pour
      une classe Vehicule avec des objets imbriqués Moteur et Roues. Cette implémen-
      tation utilise l’interface Cloneable et la méthode clone() pour réaliser le clonage
      profond.

      // Interface Prototype
5.5. LE PATTERN PROTOTYPE                                243

   public interface Prototype {
       Prototype clone () ;
   }

   // Classe Moteur
   public class Moteur implements Cloneable {
       private String type ;
       private int puissance ;

       public Moteur ( String type , int puissance ) {
           this . type = type ;
           this . puissance = puissance ;
       }

       public String getType () {
           return type ;
       }

       public int getPuissance () {
           return puissance ;
       }

       @Override
       protected Object clone () throws
          CloneNotSupportedException {
           return super . clone () ;
       }
   }

   // Classe Roues
   public class Roues implements Cloneable {
       private int taille ;
       private String marque ;

       public Roues ( int taille , String marque ) {
           this . taille = taille ;
           this . marque = marque ;
       }
244                     CHAPITRE 5. LES PATRONS DE CONCEPTION


          public int getTaille () {
              return taille ;
          }

          public String getMarque () {
              return marque ;
          }

          @Override
          protected Object clone () throws
             CloneNotSupportedException {
              return super . clone () ;
          }
      }

      // Classe Vehicule
      public class Vehicule implements Prototype {
          private String modele ;
          private Moteur moteur ;
          private Roues roues ;

          public Vehicule ( String modele , Moteur moteur ,
              Roues roues ) {
              this . modele = modele ;
              this . moteur = moteur ;
              this . roues = roues ;
          }

          public String getModele () {
              return modele ;
          }

          public Moteur getMoteur () {
              return moteur ;
          }

          public Roues getRoues () {
5.5. LE PATTERN PROTOTYPE                                                        245

             return roues ;
       }

       @Override
       public Prototype clone () {
           Vehicule clone = null ;
           try {
               clone = ( Vehicule ) super . clone () ;
               clone . moteur = ( Moteur ) this . moteur .
                    clone () ;
               clone . roues = ( Roues ) this . roues .
                    clone () ;
           } catch ( C l o n e N o t S u p p o r t e d E x c e p t i o n e ) {
               e . printStackTrace () ;
           }
           return clone ;
       }
   }

   // Exemple d ’ utilisation
   public class Main {
       public static void main ( String [] args ) {
           Moteur moteur = new Moteur ( " Essence " ,
              150) ;
           Roues roues = new Roues (16 , " Michelin " ) ;
           Vehicule vehiculeOriginal = new Vehicule (
              " Berline " , moteur , roues ) ;

             Vehicule vehiculeClone = ( Vehicule )
                vehiculeOriginal . clone () ;

             System . out . println ( " Véhicule original : "
                 + vehiculeOriginal . getModele () ) ;
             System . out . println ( " Véhicule cloné : " +
                vehiculeClone . getModele () ) ;

             // Vérification du clonage profond
246                               CHAPITRE 5. LES PATRONS DE CONCEPTION

                       System . out . println ( " Moteur original : " +
                           vehiculeOriginal . getMoteur () . getType
                          () ) ;
                       System . out . println ( " Moteur cloné : " +
                          vehiculeClone . getMoteur () . getType () ) ;

                       System . out . println ( " Roues originales : "
                          + vehiculeOriginal . getRoues () .
                          getMarque () ) ;
                       System . out . println ( " Roues clonées : " +
                          vehiculeClone . getRoues () . getMarque () ) ;
             }
      }

      Explications :
          1. Interface Prototype : Déclare une méthode clone() qui sera implémentée
             par les classes concrètes.
          2. Classes Moteur et Roues : Implémentent Cloneable et redéfinissent la mé-
             thode clone() pour retourner une copie superficielle de l’objet.
          3. Classe Vehicule : Implémente l’interface Prototype et redéfinit la méthode
             clone() pour réaliser un clonage profond. Elle clone également les objets
             imbriqués Moteur et Roues.
          4. Exemple d’utilisation : Montre comment cloner un objet Vehicule et vérifie
             que les objets imbriqués sont également clonés profondément.
      Cette implémentation assure que lorsque vous clonez un Vehicule, les objets Mo-
      teur et Roues sont également clonés, créant ainsi une copie complètement indé-
      pendante de l’objet original.




5.5.8      Conclusion

    Le pattern Prototype est une alternative efficace aux constructeurs com-
plexes pour cloner des objets configurés dynamiquement. Cependant, son
usage doit être justifié, notamment lorsqu’il est nécessaire d’éviter des construc-
tions coûteuses. Cependant avec l’aide des LLM, il devient plus simple de
générer automatiquement des méthodes de clonage et de refactoriser les
instanciations répétitives.
5.6. LE PATTERN SINGLETON                                                    247
5.6     Le pattern Singleton
    Le pattern Singleton est probablement l’un des design patterns les plus
connus et utilisés, mais aussi l’un des plus controversés. Son objectif est d’as-
surer qu’une classe ne puisse avoir qu’une seule instance dans tout le pro-
gramme et de fournir un point d’accès global à cette instance. Cette unicité
est souvent utilisée pour des services partagés, comme des gestionnaires de
configuration, des journaux d’événements (logs) ou des connexions à une
base de données.
    Bien que simple à implémenter, le Singleton pose plusieurs problèmes
en matière de testabilité, couplage et évolutivité, ce qui en fait un pattern à
utiliser avec précaution.

5.6.1   Problème posé et justification du Singleton
   Certains composants d’un logiciel doivent être accessibles globalement,
mais ne doivent pas être instanciés plusieurs fois pour éviter des incohé-
rences ou des surconsommations de ressources. Par exemple :
  — Un gestionnaire de logs qui enregistre les événements d’une applica-
    tion.
  — Une connexion à une base de données pour éviter d’ouvrir trop de
    connexions simultanées.
  — Un gestionnaire de configuration chargé de lire un fichier de configu-
    ration au démarrage.
Une solution naïve consisterait à utiliser une variable globale contenant l’ins-
tance du service :
public static Logger logger = new Logger () ;



5.6.2   Implémentation du Singleton
   L’implémentation classique d’un Singleton en Java repose sur :
  — Un constructeur privé, empêchant toute instanciation extérieure.
  — Une variable statique privée contenant l’unique instance.
248                            CHAPITRE 5. LES PATRONS DE CONCEPTION
    — Une méthode getInstance() qui fournit l’instance unique.
        public class Singleton {
        private static Singleton instance ;

      private Singleton () {
      // Constructeur privé
      }

      public static Singleton getInstance () {
          if ( instance == null ) {
               instance = new Singleton () ;
          }
          return instance ;
      }
}

    Avec cette approche, la première fois que getInstance() est appelé,
l’instance est créée. Les appels suivants retournent la même instance.

5.6.3    Problèmes du Singleton et pourquoi il est controversé
    Bien que le Singleton semble être une solution élégante, il présente plu-
sieurs problèmes majeurs en termes de maintenabilité et de testabilité.

Couplage fort et difficulté de test Le Singleton agit comme une variable
globale, ce qui introduit un couplage fort entre les classes qui l’utilisent. Il est
alors difficile de tester les composants individuellement, car ils dépendent
d’une instance globale qui ne peut pas être remplacée facilement par un
mock.

Problème dans les environnements multi-threadés L’implémentation
naïve du Singleton n’est pas thread-safe. Si deux threads appellent getInstan-
ce() en même temps, il peut y avoir deux instances créées simultanément.

Difficulté à étendre et à refactoriser Si un Singleton devient inutile ou
doit être remplacé par plusieurs instances, il est très difficile de le refactori-
ser, car toutes les classes du projet en dépendent.
5.6. LE PATTERN SINGLETON                                                              249
Alternative : Factory + Injection de dépendances Au lieu d’utiliser un
Singleton, on peut définir une factory qui retourne toujours la même ins-
tance (ou une instance par contexte).


5.6.4    Singleton et principes GRASP
   Le Singleton est problématique vis-à-vis des principes GRASP :
  — Le faible couplage n’est pas respecté. Le Singleton crée un couplage
    fort entre les classes qui l’utilisent.
  — La haute Cohésion n’est pas respectée. En ajoutant une responsabilité
    de contrôle d’instance à une classe, le Singleton brise la cohésion.
  — Le Créateur est respecté. Le Singleton contrôle bien la création de son
    instance unique.
En résumé, bien que le Singleton soit un Créateur efficace, il brise d’autres
principes fondamentaux et doit être utilisé avec prudence.


5.6.5    Rôle des LLM pour identifier et éviter les abus du Singleton
Détection automatique de Singletons problématiques Un LLM peut ana-
lyser un codebase et repérer les classes qui utilisent trop de dépendances
globales, suggérant un remplacement par une injection de dépendances.

Proposition d’alternatives Un LLM peut recommander d’utiliser une Fac-
tory ou un Service Locator plutôt qu’un Singleton.

Refactorisation automatique Un LLM peut transformer une classe Sin-
gleton en une classe injectée avec un Container ou un Factory.

    Prompt :

    J’ai une classe DatabaseManager qui est un Singleton. Est-ce une bonne pratique,
    et comment puis-je la refactoriser pour éviter le couplage fort ?
250                                 CHAPITRE 5. LES PATRONS DE CONCEPTION
      Resultat :
      Gemini 2.0 Flash : Le Singleton pour un DatabaseManager est une pratique cou-
      rante, mais elle peut entraîner des problèmes de couplage fort et de tests unitaires.
      Voici une analyse des avantages et inconvénients, ainsi que des pistes de refactori-
      sation.
      Avantages du Singleton pour un DatabaseManager :
         — Accès unique à la base de données : Garantit qu’une seule instance de la
           connexion à la base de données est utilisée, évitant ainsi les conflits et les
           problèmes de performance.
         — Gestion centralisée : Permet de centraliser la logique de gestion de la base
           de données, facilitant la maintenance et la mise à jour du code.
         — Configuration simplifiée : Facilite la configuration unique de la connexion
           à la base de données.
      Inconvénients du Singleton pour un DatabaseManager :
         — Couplage fort : Les classes qui utilisent le DatabaseManager sont fortement
           couplées à cette implémentation spécifique, ce qui rend le code difficile à
           tester et à maintenir.
         — Tests unitaires complexes : Le Singleton rend les tests unitaires plus diffi-
           ciles, car il est difficile de remplacer l’instance de la base de données par un
           mock ou un stub.
         — Difficulté de parallélisation : Un Singleton peut introduire des difficultés
           lors de l’exécution de tests en parallèle ou dans des environnements multi-
           threadés.
         — Masquage des dépendances : Le Singleton rend les dépendances implicites,
           ce qui nuit à la clarté et à la lisibilité du code.

      Refactorisation pour éviter le couplage fort :
          1. Injection de dépendances : Au lieu d’utiliser un Singleton, passez l’ins-
             tance du DatabaseManager en tant que dépendance aux classes qui en ont
             besoin. Utilisez un conteneur d’injection de dépendances (comme Guice,
             Dagger ou Spring) pour gérer la création et l’injection des dépendances.
             Cela permet de découpler les classes du DatabaseManager et de faciliter les
             tests unitaires en fournissant des mocks ou des stubs.
          2. Interface DatabaseManager :
             Définissez une interface DatabaseManager qui spécifie les opérations de
             base de données. Créez une implémentation concrète de cette interface. In-
             jectez l’interface DatabaseManager au lieu de l’implémentation concrète,
             ce qui permet de changer d’implémentation facilement.
5.7. LE PATTERN ADAPTER                                                                   251

        3. Pattern Repository :
           Utilisez le pattern Repository pour encapsuler la logique d’accès aux don-
           nées. Les Repositories agissent comme une couche d’abstraction entre la
           couche de service et la couche d’accès aux données. Cela permet de décou-
           pler la logique métier de la logique d’accès aux données et de faciliter les
           tests unitaires.
        4. Configuration via un fichier externe :
           Extrayez les informations de configuration de la base de données (URL,
           nom d’utilisateur, mot de passe) vers un fichier de configuration externe.
           Cela permet de modifier la configuration sans avoir à recompiler le code.



5.6.6    Conclusion
    Le Singleton est un pattern puissant mais risqué, souvent utilisé par ré-
flexe, alors que d’autres solutions existent. Ses principaux problèmes concer-
nent le couplage fort, la difficulté de test et les performances en multi-threading.
    Les alternatives recommandées sont :
  — Factory + Injection de dépendances : Pour un meilleur contrôle et une
    flexibilité accrue.
  — Service Locator : Pour centraliser l’accès aux services sans imposer un
    couplage direct.
  — Stockage dans un contexte : Si l’instance doit être unique par utilisa-
    teur ou par session.
    Grâce aux LLM et à l’IA, il devient plus facile de détecter les abus du Sin-
gleton et de proposer des solutions adaptées, garantissant ainsi une archi-
tecture plus évolutive et maintenable.


5.7     Le pattern Adapter
    Dans un système logiciel, il arrive fréquemment que l’on doive intégrer
une nouvelle classe ou une API externe dont l’interface n’est pas compa-
tible avec notre code existant. Modifier directement la classe externe peut
être impossible (par exemple si c’est une bibliothèque tierce) ou risqué (cela
pourrait casser d’autres parties du système).
252                         CHAPITRE 5. LES PATRONS DE CONCEPTION
    Le pattern Adapter (ou Adaptateur) (Figure 5.7) permet de rendre deux
interfaces incompatibles compatibles en insérant un intermédiaire qui tra-
duit les appels d’un format à un autre. Il agit comme un pont entre deux sys-
tèmes et favorise la réutilisation de composants existants sans modification
intrusive.




                  FIGURE 5.7 – Schéma du patron Adapter



5.7.1    Problème posé et justification du Adapter
    Il peut arriver qu’il existe une incompatibilité entre une classe existante
et une nouvelle dépendance. Imaginons que nous ayons un système de paie-
ment qui utilise une ancienne interface AncienPaiement. Nous devons main-
tenant intégrer une nouvelle API NouveauPaiement fournie par un tiers, mais
son interface est différente.
    Notre code existant fonctionne ainsi :
        public class ApplicationPaiement {
        private AncienPaiement paiement ;

      public ApplicationPaiement ( AncienPaiement paiement )
          {
          this . paiement = paiement ;
      }
5.7. LE PATTERN ADAPTER                                                  253
       public void traiterPaiement ( double montant ) {
           paiement . effectuerPaiement ( montant ) ;
       }
}

   Mais la nouvelle API NouveauPaiement a une méthode payer(double
montant, String devise), ce qui n’est pas compatible avec le code exis-
tant.
   Le pattern Adapter va nous permettre d’interfacer la nouvelle API sans
modifier ApplicationPaiement.

5.7.2    Implémentation du Adapter
     L’Adapter peut être implémenté de deux manières :
    — Adapter par composition (Object Adapter) : L’adaptateur contient une
      instance de l’objet à adapter et délègue les appels.
    — Adapter par héritage (Class Adapter) : L’adaptateur hérite à la fois de
      l’ancienne interface et de la nouvelle classe (nécessite une prise en
      charge du multi-héritage).

public interface AncienPaiement {
    void effectuerPaiement ( double montant ) ;
}

public class NouveauPaiement {
    public void payer ( double montant , String devise ) {
        System . out . println ( " Paiement de " + montant + "
            " + devise + " effectué via la nouvelle
           API . " ) ;
    }
}

     ObjectAdapter
        public class AdaptateurPaiement implements
           AncienPaiement {
        private NouveauPaiement adaptee ;
254                      CHAPITRE 5. LES PATRONS DE CONCEPTION




            FIGURE 5.8 – Schéma pour un exemple d’adapter


      public AdaptateurPaiement ( NouveauPaiement adaptee )
         {
           this . adaptee = adaptee ;
      }

      @Override
      public void effectuerPaiement ( double montant ) {
          adaptee . payer ( montant , " EUR " ) ; // Conversion d ’
             interface
      }
}


public class ApplicationPaiement {
    private AncienPaiement paiement ;

      public ApplicationPaiement ( AncienPaiement paiement )
          {
          this . paiement = paiement ;
      }
5.7. LE PATTERN ADAPTER                                                  255


      public void traiterPaiement ( double montant ) {
          paiement . effectuerPaiement ( montant ) ;
      }

        public static void main ( String [] args ) {
            NouveauPaiement nouveauPaiement = new
               NouveauPaiement () ;
            AncienPaiement adaptateur = new
               AdaptateurPaiement ( nouveauPaiement ) ;

            ApplicationPaiement app = new
                ApplicationPaiement ( adaptateur ) ;
            app . traiterPaiement (100.0) ; // " Paiement de
                100.0 EUR effectué via la nouvelle API . "
      }
}

     Variante par héritage
      public class AdaptateurPaiement extends
         NouveauPaiement implements AncienPaiement {
      @Override
      public void effectuerPaiement ( double montant ) {
          payer ( montant , " EUR " ) ;
      }
}

    En Java, cette approche ne fonctionne pas, car une classe ne peut pas hé-
riter de plusieurs classes. C’est pourquoi l’Adapter par composition est pré-
férable.


5.7.3     Avantages du patron Adapter
    — Permet d’intégrer facilement des bibliothèques tierces sans modifier
      l’existant.
    — Respecte le principe Ouvert/Fermé (OCP) : On adapte du code sans
      modifier la classe existante.
256                          CHAPITRE 5. LES PATRONS DE CONCEPTION
  — Favorise la réutilisation du code en convertissant des interfaces in-
    compatibles.
  — Réduit les risques d’erreurs lors de la migration entre anciennes et nou-
    velles API.


5.7.4   Problèmes et controverses du patron Adapter
    Le pattern Adapter, bien qu’efficace pour intégrer des systèmes ou des
interfaces incompatibles, présente certaines limites qu’il est important de
considérer avant de l’adopter dans un projet.
    Tout d’abord, il peut entraîner une complexité accrue lorsque de nom-
breuses classes doivent être adaptées. Si le système comporte un grand nom-
bre de classes incompatibles, il faudra créer un adaptateur pour chacune
d’entre elles. Cette prolifération d’adaptateurs peut rendre le code verbeux
et difficile à maintenir, car chaque nouvelle classe ou variante d’interface né-
cessite la mise en place d’un nouvel adaptateur. Cela peut également com-
pliquer la gestion des dépendances et rendre le code plus difficile à com-
prendre pour les développeurs qui rejoignent le projet.
    En outre, l’utilisation d’un adaptateur introduit un léger overhead de per-
formance. Chaque appel de méthode est redirigé à travers l’adaptateur, ce
qui ajoute une couche supplémentaire d’indirection. Bien que cet impact
soit souvent négligeable pour la plupart des applications, il peut poser pro-
blème dans des systèmes où la performance est un critère critique, notam-
ment lorsqu’un grand nombre d’appels rapides et fréquents est nécessaire.
    Enfin, un risque important du pattern Adapter est qu’il peut cacher des
incompatibilités conceptuelles. Bien que l’Adapter permette de traduire des
appels entre interfaces, il ne garantit pas que les concepts ou les logiques
métiers sous-jacents soient effectivement compatibles. Cela signifie que l’on
peut adapter des objets qui n’ont pas de réelle cohérence sémantique, ce
qui conduit à des comportements inattendus ou à des erreurs difficiles à
diagnostiquer.
    Ainsi, bien que l’Adapter soit un outil puissant pour rendre compatibles
des systèmes hérités ou des bibliothèques externes, il est crucial de s’assurer
que les concepts eux-mêmes sont alignés et que l’utilisation de l’adaptateur
est justifiée par un réel besoin d’interopérabilité. Le recours systématique
5.7. LE PATTERN ADAPTER                                                                  257
à ce pattern doit être évité pour préserver la clarté et la maintenabilité du
projet.

5.7.5    Adapter et principes GRASP
  — Faible Couplage : Le système existant n’a pas besoin d’être modifié
    pour fonctionner avec une nouvelle API.
  — Indirection : L’Adapter introduit une couche intermédiaire pour ré-
    duire les dépendances directes.
  — Haute Cohésion : L’Adapter se concentre sur une seule responsabilité :
    convertir l’interface d’une classe en une autre.

5.7.6    Comment les LLM peuvent aider à appliquer l’Adapter ?
Détection de classes incompatibles Un LLM peut analyser le code et dé-
tecter des appels incompatibles entre une classe et une API externe.

Génération automatique d’un Adapter Un LLM peut proposer un adap-
tateur automatique à partir de la description des classes existantes et de la
nouvelle API.
    Prompt :

    J’ai une classe LegacyPrinter avec une méthode printText(String text), et une nou-
    velle API ModernPrinter avec printPDF(String pdfContent). Peux-tu me proposer
    un Adapter en Java ?


    Resultat :
    Adapter entre une classe LegacyPrinter et ModernPrinter en Java Contexte
    Vous avez une ancienne classe LegacyPrinter qui utilise la méthode :

    public void printText ( String text ) ;

    Vous disposez d’une nouvelle API ModernPrinter qui utilise la méthode :

    public void printPDF ( String pdfContent ) ;
258                                CHAPITRE 5. LES PATRONS DE CONCEPTION

      L’objectif est de rendre la nouvelle API compatible avec l’ancienne en utilisant le
      pattern Adapter. L’Adapter doit permettre d’utiliser ModernPrinter là où on s’attend
      à utiliser une LegacyPrinter.
          1. Classe existante (LegacyPrinter)

             public class LegacyPrinter {
                 public void printText ( String text ) {
                     System . out . println ( " Legacy Printing :
                        " + text ) ;
                 }
             }

          2. Nouvelle API (ModernPrinter)

             public class ModernPrinter {
                 public void printPDF ( String pdfContent ) {
                     System . out . println ( " Modern Printing (
                        PDF ) : " + pdfContent ) ;
                 }
             }

          3. Interface cible (Target)
             Pour assurer l’uniformité, nous définissons une interface commune que
             l’Adapter va implémenter.

             public interface Printer {
                 void print ( String content ) ;
             }

          4. Adapter (ModernPrinterAdapter)
             L’Adapter va convertir les appels à print() en appels à printPDF().

             public class ModernPrinterAdapter implements
                Printer {
                 private ModernPrinter modernPrinter ;

                    public ModernPrinterAdapter ( ModernPrinter
                        modernPrinter ) {
                        this . modernPrinter = modernPrinter ;
                    }
5.7. LE PATTERN ADAPTER                                          259


               @Override
               public void print ( String content ) {
                   System . out . println ( " Adaptation du
                      contenu pour l ’ impression moderne
                      ... " ) ;
                   String pdfContent = convertToPDF (
                      content ) ;
                   modernPrinter . printPDF ( pdfContent ) ;
               }

               private String convertToPDF ( String
                  content ) {
                   // Simulation de conversion en PDF
                   return " PDF Format : " + content ;
               }
        }

     5. Utilisation de l’Adapter dans le client

        public class Application {
            public static void main ( String [] args ) {
                // Utilisation de l ’ ancien système d ’
                   impression
                Printer legacyPrinter = new
                   LegacyPrinter () ;
                legacyPrinter . print ( " Document texte
                   classique . " ) ;

                      // Utilisation de l ’ impression
                         moderne via l ’ Adapter
                      Printer modernPrinter = new
                         ModernPrinterAdapter ( new
                         ModernPrinter () ) ;
                      modernPrinter . print ( " Rapport annuel
                         de la caserne . " ) ;
               }
        }
260                                 CHAPITRE 5. LES PATRONS DE CONCEPTION

          6. Résultat de l’exécution

             Legacy Printing : Document texte classique .
             Adaptation du contenu pour l ’ impression
                moderne ...
             Modern Printing ( PDF ) : PDF Format : Rapport
                annuel de la caserne .


      Analyse de l’approche Adapter
      Pourquoi ce pattern est-il pertinent ici ?
         — Compatibilité ascendante L’Adapter permet d’utiliser la nouvelle API Mo-
           dernPrinter dans les parties du code qui attendent une interface Printer,
           sans nécessiter de refonte du code existant.
         — Réutilisation de l’ancien code Au lieu de réécrire toutes les parties du projet,
           on utilise un Adapter pour assurer la compatibilité.
         — Encapsulation des détails techniques La conversion de texte en PDF est en-
           capsulée dans l’Adapter, ce qui permet de masquer la complexité aux utili-
           sateurs finaux.
      Les avantages de l’Adapter dans ce cas
         — Séparation des responsabilités : L’Adapter est responsable de l’adaptation
           de l’interface, sans impacter les classes existantes.
         — Facilité de migration : Permet d’intégrer progressivement la nouvelle API
           sans devoir tout refactoriser.
         — Interopérabilité : Garantit que la nouvelle API ModernPrinter est utilisable
           dans des contextes où l’ancien système est requis.


      Conclusion
      Le pattern Adapter permet ici de faire le lien entre l’ancienne classe LegacyPrinter
      et la nouvelle API ModernPrinter sans modifier le code existant. Cette solution per-
      met d’assurer l’interopérabilité et la réutilisation des composants hérités, tout en
      intégrant progressivement des technologies plus modernes.
5.8. LE PATTERN FACADE                                                     261
5.7.7   Conclusion
    Le pattern Adapter est une solution essentielle pour intégrer des sys-
tèmes incompatibles sans refondre le code existant. Il permet de faire évo-
luer une architecture progressivement et d’incorporer facilement des biblio-
thèques tierces.
    Toutefois, il doit être utilisé avec précaution pour éviter une proliféra-
tion excessive d’adaptateurs et s’assurer que les concepts sous-jacents sont
réellement compatibles.


5.8     Le pattern Facade
    Dans les architectures logicielles complexes, il est fréquent d’avoir un
sous-système composé de nombreuses classes et interfaces qui doivent in-
teragir pour accomplir une tâche. Un client qui doit utiliser ces classes di-
rectement risque de se retrouver confronté à une interface compliquée, avec
trop de détails techniques et des dépendances difficiles à gérer.
    Le pattern Facade propose une solution élégante :
  — il fournit une interface unique et simplifiée pour accéder à un sous-
    système complexe.
  — il réduit le couplage entre le client et les classes internes du sous-système.
  — il améliore la lisibilité du code en cachant la complexité interne.
   Contrairement au pattern Adapter, qui transforme une interface exis-
tante pour la rendre compatible, Facade crée une nouvelle interface de haut
niveau pour simplifier l’accès à un ensemble de composants.

5.8.1   Problème posé et justification du Facade
     Prenons l’exemple d’un système de gestion multimédia qui permet de
lire des fichiers audio et vidéo. Ce système repose sur plusieurs classes bas
niveau :
  — AudioPlayer : Gère la lecture des fichiers audio.
  — VideoPlayer : Gère la lecture des vidéos.
  — CodecManager : Configure les codecs nécessaires.
262                           CHAPITRE 5. LES PATRONS DE CONCEPTION
    — MetadataExtractor : Extrait les métadonnées du fichier.
    Le client qui souhaite lire un fichier vidéo doit appeler plusieurs classes
et connaître leurs interactions internes :
public class Application {
    public static void main ( String [] args ) {
        CodecManager codec = new CodecManager () ;
        codec . load ( " H264 " ) ;

             MetadataExtractor extractor = new
                MetadataExtractor () ;
             extractor . extract ( " film . mp4 " ) ;

             VideoPlayer videoPlayer = new VideoPlayer () ;
             videoPlayer . play ( " film . mp4 " ) ;
       }
}

     Si l’on ajoute de nouvelles fonctionnalités ou que le système évolue, tous
les clients devront être modifiés, ce qui rend le code fragile et difficile à main-
tenir. Le pattern Facade permet de cacher cette complexité derrière une in-
terface unique (MediaFacade), simplifiant l’utilisation du sous-système.

5.8.2      Implémentation du pattern Facade
      L’implémentation suit plusieurs étapes :
    — Définir les classes du sous-système.
    — Créer une classe Facade qui centralise l’accès aux fonctionnalités.
    — Le client interagit uniquement avec la Facade, sans dépendre directe-
      ment des classes internes (figure 5.9).
      Implantation de la Facade
public class MediaFacade {
    private AudioPlayer audioPlayer ;
    private VideoPlayer videoPlayer ;
    private CodecManager codecManager ;
    private MetadataExtractor metadataExtractor ;
5.8. LE PATTERN FACADE                                          263




               FIGURE 5.9 – Schéma d’un exemple de Facade



     public MediaFacade () {
         this . audioPlayer = new AudioPlayer () ;
         this . videoPlayer = new VideoPlayer () ;
         this . codecManager = new CodecManager () ;
         this . metadataExtractor = new MetadataExtractor
            () ;
     }

     public void playMedia ( String file , String type ) {
         metadataExtractor . extract ( file ) ;
         if ( type . equalsIgnoreCase ( " audio " ) ) {
              audioPlayer . playAudio ( file ) ;
         } else if ( type . equalsIgnoreCase ( " video " ) ) {
              codecManager . load ( " H264 " ) ;
              videoPlayer . playVideo ( file ) ;
         } else {
              System . out . println ( " Format non reconnu " ) ;
         }
     }
}

    Utilisation de la Facade dans le client
public class Application {
264                           CHAPITRE 5. LES PATRONS DE CONCEPTION
        public static void main ( String [] args ) {
            MediaFacade mediaFacade = new MediaFacade () ;

             mediaFacade . playMedia ( " chanson . mp3 " , " audio " ) ;
             mediaFacade . playMedia ( " film . mp4 " , " video " ) ;
       }
}



5.8.3      Avantages du pattern Facade
    — Simplifie l’utilisation d’un sous-système complexe : Le client n’a pas
      besoin de connaître les détails internes. Une seule classe (MediaFacade)
      suffit pour accéder aux fonctionnalités clés.
    — Réduit le couplage entre le client et les classes internes : Si les classes
      du sous-système changent, seule la Facade doit être mise à jour.
    — Favorise la séparation des préoccupations : Les classes internes du
      sous-système restent indépendantes, tandis que la Facade se charge
      de l’orchestration.
    — Encapsulation des détails d’implémentation : Le client ne voit pas com-
      ment les objets internes collaborent entre eux.


5.8.4      Problèmes et controverses du Facade
    Le pattern Facade est très utile pour simplifier l’accès à des sous-systèmes
complexes en exposant une interface unifiée. Cependant, il présente aussi
certains inconvénients qu’il est important de considérer avant de l’adopter.
    Tout d’abord, la Facade ajoute une couche supplémentaire dans l’archi-
tecture logicielle, ce qui peut devenir contre-productif si le sous-système est
déjà simple ou bien structuré. Dans de tels cas, l’introduction d’une Facade
peut être perçue comme une complexité artificielle qui alourdit inutilement
le code. Il est crucial de peser le bénéfice apporté par l’unification contre
l’impact d’une couche d’abstraction supplémentaire. Si l’objectif est simple-
ment de masquer quelques appels directs sans réelle complexité, il peut être
plus judicieux d’accéder aux classes directement.
5.8. LE PATTERN FACADE                                                      265
     Un autre risque important est la création d’une God Class. Si trop de res-
ponsabilités sont centralisées dans la Facade, celle-ci devient trop complexe
et rigide, allant à l’encontre des principes de modularité et de séparation des
responsabilités. Une Facade qui regroupe des fonctions trop diverses ou hé-
térogènes peut devenir difficile à maintenir et évoluer en une classe mono-
lithique, opposée aux bonnes pratiques de conception. Pour éviter ce piège,
il est essentiel de définir clairement le périmètre des responsabilités de la
Facade et de veiller à ne pas l’utiliser comme un simple fourre-tout pour
masquer une mauvaise organisation du sous-système.
     Ainsi, bien que la Facade soit utile pour simplifier l’accès aux systèmes
complexes, son utilisation doit être bien réfléchie. Elle doit viser à améliorer
la lisibilité et la maintenabilité sans centraliser à outrance les responsabili-
tés, sous peine de produire un composant trop complexe et difficile à main-
tenir.


5.8.5   Facade et principes GRASP

  — Indirection : La Facade introduit une couche intermédiaire pour ré-
    duire le couplage direct entre le client et le sous-système.
  — Faible Couplage : Le client ne dépend que de la Facade, et non des
    classes internes.
  — Haute Cohésion : La Facade a une responsabilité bien définie : simpli-
    fier l’accès au sous-système.


5.8.6   Comment les LLM peuvent aider à appliquer le Facade ?

Détection d’un sous-système trop exposé Un LLM peut analyser un co-
debase et détecter qu’un client dépend directement de trop de classes in-
ternes.


Génération automatique d’une Facade Un LLM peut créer une Facade
en identifiant les classes et leurs interactions.
266                                CHAPITRE 5. LES PATRONS DE CONCEPTION
      Prompt :

      J’ai plusieurs classes indépendantes (FileManager, NetworkManager, Logger) que
      mon code appelle directement. Peux-tu proposer une Facade pour simplifier l’ac-
      cès à ces services ?


      Resultat :
      Claude 2.7 : Je vais créer une Facade pour simplifier l’accès à vos différents mana-
      gers. Le pattern Facade est parfait pour ce cas d’usage car il permet de fournir une
      interface unifiée pour un ensemble de sous-systèmes.


      // AppServiceFacade . java
      public class AppServiceFacade {
          private final FileManager fileManager ;
          private final NetworkManager networkManager ;
          private final Logger logger ;

            // Singleton instance
            private static AppServiceFacade instance ;

            // Constructeur privé pour le pattern
               Singleton
            private AppServiceFacade () {
                this . fileManager = new FileManager () ;
                this . networkManager = new NetworkManager
                   () ;
                this . logger = new Logger () ;
            }

            // Méthode d ’ accès au singleton
            public static synchronized AppServiceFacade
               getInstance () {
                if ( instance == null ) {
                     instance = new AppServiceFacade () ;
                }
                return instance ;
            }
5.8. LE PATTERN FACADE                                        267


       // Méthodes déléguées pour FileManager
       public boolean saveFile ( String path , byte []
          data ) {
           logger . log (" Tentative de sauvegarde du
               fichier : " + path ) ;
           boolean result = fileManager . saveFile (
               path , data ) ;
           logger . log (" Résultat de la sauvegarde : "
               + result ) ;
           return result ;
       }

       public byte [] loadFile ( String path ) {
           logger . log (" Chargement du fichier : " +
              path ) ;
           return fileManager . loadFile ( path ) ;
       }

       public boolean deleteFile ( String path ) {
           logger . log (" Suppression du fichier : " +
              path ) ;
           return fileManager . deleteFile ( path ) ;
       }

       // Méthodes déléguées pour NetworkManager
       public String sendRequest ( String url , String
          payload ) {
           logger . log (" Envoi de requête à : " + url ) ;
           return networkManager . sendRequest ( url ,
              payload ) ;
       }

       public boolean isNetworkAvailable () {
           boolean result = networkManager .
              checkConnectivity () ;
           logger . log (" Statut réseau : " + ( result ?
              " disponible " : " indisponible ") ) ;
268                 CHAPITRE 5. LES PATRONS DE CONCEPTION

          return result ;
      }

      public void downloadFile ( String url , String
         destination ) {
          logger . log (" Téléchargement depuis " + url
              + " vers " + destination ) ;
          networkManager . downloadFile ( url ,
             destination ) ;
      }

      // Méthodes déléguées pour Logger
      public void logInfo ( String message ) {
          logger . log ( message ) ;
      }

      public void logError ( String message ,
         Exception e ) {
          logger . logError ( message , e ) ;
      }

      // Méthodes composites qui combinent
         plusieurs services
      public boolean downloadAndSaveFile ( String url
         , String localPath ) {
          logger . log (" Téléchargement et sauvegarde
             depuis " + url + " vers " + localPath )
             ;

          if (! networkManager . checkConnectivity () )
             {
               logger . logError (" Échec : réseau
                  indisponible " , null ) ;
               return false ;
          }

          byte [] data = networkManager . downloadData
             ( url ) ;
5.8. LE PATTERN FACADE                                          269

                if ( data == null || data . length == 0) {
                     logger . logError (" Échec :
                        téléchargement échoué " , null ) ;
                     return false ;
                }

                return fileManager . saveFile ( localPath ,
                   data ) ;
         }

         public String loadAndSendData ( String filePath
            , String url ) {
             logger . log (" Chargement et envoi de " +
                filePath + " vers " + url ) ;

                byte [] data = fileManager . loadFile (
                   filePath ) ;
                if ( data == null || data . length == 0) {
                     logger . logError (" Échec : fichier non
                        trouvé ou vide " , null ) ;
                     return null ;
                }

                if (! networkManager . checkConnectivity () )
                   {
                     logger . logError (" Échec : réseau
                        indisponible " , null ) ;
                     return null ;
                }

                return networkManager . sendRequest ( url ,
                   new String ( data ) ) ;
         }
   }
   Voici comment utiliser cette façade dans votre code :
   // Exemple d ’ utilisation
   public class Application {
270                                 CHAPITRE 5. LES PATRONS DE CONCEPTION

             public static void main ( String [] args ) {
                 // Obtenir l ’ instance de la façade
                 AppServiceFacade services =
                    AppServiceFacade . getInstance () ;

                    // Utiliser les services via la façade
                    services . logInfo ( " Application démarrée " ) ;

                    if ( services . isNetworkAvailable () ) {
                         // Télécharger et sauvegarder un
                            fichier
                         services . downloadAndSaveFile ( " https
                            :// example . com / data . json " , " data /
                            local . json " ) ;

                           // Charger un fichier et envoyer son
                              contenu
                           String response = services .
                              loadAndSendData ( " data / config . json "
                              , " https :// api . example . com / config "
                              );
                           services . logInfo ( " Réponse reçue : " +
                              response ) ;
                    }
            }
      }


      Avantages de cette Facade
          1. Interface simplifiée : Au lieu d’interagir avec trois classes différentes, votre
             code n’utilise maintenant qu’une seule interface.
          2. Logging automatique : La façade intègre automatiquement le logging pour
             la plupart des opérations.
          3. Fonctionnalités combinées : Elle offre des méthodes qui combinent plu-
             sieurs services (‘downloadAndSaveFile‘, ‘loadAndSendData‘).
          4. Pattern Singleton : Garantit qu’il n’y a qu’une seule instance de la façade
             dans toute l’application.
5.9. LE PATTERN DECORATOR                                                              271

        5. Découplage : Votre code client ne dépend plus directement des implémen-
           tations des services, ce qui facilite les modifications futures.
    Vous pouvez bien sûr adapter cette implémentation selon vos besoins spécifiques,
    comme ajouter des méthodes supplémentaires ou modifier la façon dont les ser-
    vices sont initialisés.



5.8.7    Conclusion
   Le pattern Facade est un excellent moyen de cacher la complexité d’un
sous-système derrière une interface simple et intuitive. Il améliore la mo-
dularité, facilite la maintenance, et réduit le couplage entre les composants.
Toutefois, il doit être utilisé avec parcimonie, car ajouter une couche sup-
plémentaire peut rendre le code inutilement complexe.


5.9     Le Pattern Decorator
    Dans de nombreuses applications, il est courant de vouloir ajouter dy-
namiquement des fonctionnalités à un objet sans modifier son code source
ni créer une explosion de sous-classes. Le pattern Decorator répond à ce
besoin en permettant d’enrichir un objet de manière flexible, sans altérer sa
structure. Il repose sur le principe de l’encapsulation récursive, où un ob-
jet peut être emballé dans un autre objet du même type, ajoutant ainsi des
comportements spécifiques.
    Contrairement à l’héritage, qui fixe les comportements à la compilation,
le Decorator permet de modifier dynamiquement un objet, ce qui le rend
plus souple et extensible.

5.9.1    Problème posé et justification du Decorator
   Prenons l’exemple d’un système de notifications (Notification) qui
peut être envoyée par email, SMS, ou les deux.
   Une première approche par héritage pourrait ressembler à ceci :
public class Notification {
    public void envoyer () {
272                           CHAPITRE 5. LES PATRONS DE CONCEPTION
             System . out . println ( " Notification envoyée " ) ;
       }
}

public class EmailNotification extends Notification {
    @Override
    public void envoyer () {
        super . envoyer () ;
        System . out . println ( " Envoyée par email " ) ;
    }
}

public class SmsNotification extends Notification {
    @Override
    public void envoyer () {
        super . envoyer () ;
        System . out . println ( " Envoyée par SMS " ) ;
    }
}

    Le problème est que si nous voulons une notification mixte (Email +
SMS), il faut ajouter une nouvelle sous-classe (EmailSmsNotification).
    Cela peut entraîner une explosion combinatoire des sous-classes si d’autres
types sont ajoutés (ex. PushNotification).
    Le pattern Decorator permet d’ajouter des fonctionnalités sans multi-
plier les sous-classes en composant les objets entre eux.

5.9.2      Implémentation du Decorator
      L’implémentation suit plusieurs étapes :
    1. Définir une interface ou une classe abstraite (Component).
    2. Créer une classe de base (ConcreteComponent) qui implémente l’in-
       terface.
    3. Créer une classe Decorator qui implémente également l’interface et
       contient une référence à un Component.
    4. Créer des décorateurs concrets (ConcreteDecoratorX) qui ajoutent dy-
       namiquement des fonctionnalités.
5.9. LE PATTERN DECORATOR                                  273




        FIGURE 5.10 – Diagramme UML du pattern Decorator
274                          CHAPITRE 5. LES PATRONS DE CONCEPTION
      Définition de l’interface Component
       public interface Notification {
       void envoyer () ;
}

      Implémentation de base (ConcreteComponent)
public class NotificationSimple implements Notification
    {
    @Override
    public void envoyer () {
        System . out . println ( " Notification envoyée " ) ;
    }
}

      Implémentation du Decorator générique
       public abstract class Notif icat ionD ecor ator
          implements Notification {
       protected Notification wrappee ; // Contient une
          référence à un Notification existant

       public Not ifica tion Deco rato r ( Notification wrappee )
          {
            this . wrappee = wrappee ;
       }

       @Override
       public void envoyer () {
           wrappee . envoyer () ; // Délègue à l ’ objet
              encapsulé
       }
}

   Implémentation des décorateurs concrets (ConcreteDecoratorA, Concre-
teDecoratorB)
       public class EmailNotification extends
          Notif icat ionD ecora tor {
       public EmailNotification ( Notification wrappee ) {
           super ( wrappee ) ;
5.9. LE PATTERN DECORATOR                                               275
     }

     @Override
     public void envoyer () {
         super . envoyer () ;
         System . out . println ( " Envoyée par email " ) ;
     }
}

public class SmsNotification extends
   Notif icat ionD ecora tor {
    public SmsNotification ( Notification wrappee ) {
        super ( wrappee ) ;
    }

     @Override
     public void envoyer () {
         super . envoyer () ;
         System . out . println ( " Envoyée par SMS " ) ;
     }
}

    Utilisation du Decorator dans le client
      public class Application {
      public static void main ( String [] args ) {
          // Notification simple
          Notification notification = new
             NotificationSimple () ;
          notification . envoyer () ;

           System . out . println ( " \ nAjout de l ’ email ... " ) ;
           // Ajout du décorateur email
           Notification emailNotification = new
              EmailNotification ( notification ) ;
           emailNotification . envoyer () ;

           System . out . println ( " \ nAjout de l ’ SMS ... " ) ;
           // Ajout du décorateur SMS
           Notification smsNotification = new
              SmsNotification ( emailNotification ) ;
276                         CHAPITRE 5. LES PATRONS DE CONCEPTION
             smsNotification . envoyer () ;
       }
}

      Sortie console
Notification envoyée

Ajout de l ’ email ...
Notification envoyée
Envoyée par email

Ajout de l ’ SMS ...
Notification envoyée
Envoyée par email
Envoyée par SMS


5.9.3      Avantages du Decorator
    — Ajout dynamique de fonctionnalités sans modifier le code source.
    — Évite l’explosion des sous-classes en remplaçant l’héritage par de la
      composition.
    — Permet de combiner plusieurs décorateurs de manière flexible.
    — Respecte le principe Ouvert/Fermé (OCP) : Les objets peuvent être
      étendus sans être modifiés.

5.9.4      Problèmes et controverses du Decorator
     Le pattern Decorator est largement utilisé pour ajouter dynamiquement
des fonctionnalités à un objet sans modifier sa structure de base. Bien qu’il
offre une grande flexibilité et permette d’enrichir les objets de manière mo-
dulaire, il comporte également des inconvénients qui peuvent poser des dé-
fis en termes de conception et de maintenance.
     Tout d’abord, l’usage du pattern Decorator peut augmenter la complexité
du code. En effet, chaque fonctionnalité supplémentaire nécessite la créa-
tion d’un nouvel objet décorateur, ce qui peut rapidement entraîner une
prolifération de classes si les options de décoration sont nombreuses. Cela
5.9. LE PATTERN DECORATOR                                                   277
rend le code verbeux et difficile à suivre, surtout lorsque les décorateurs
s’enchaînent les uns aux autres. L’architecture devient alors difficile à com-
prendre et à maintenir, et il peut devenir compliqué de savoir quel décora-
teur est effectivement en cours d’utilisation à un instant donné.
     Un autre problème réside dans la surcharge d’appels récursifs. Lorsqu’un
objet est décoré par plusieurs couches successives, chaque appel à une mé-
thode peut se propager récursivement à travers tous les décorateurs empi-
lés. Si l’un des décorateurs ajoute une fonctionnalité particulièrement lourde
ou gourmande en calculs, l’accumulation d’appels successifs peut dégrader
les performances de manière significative. Ce phénomène est particulière-
ment critique dans les systèmes en temps réel où la réactivité est primor-
diale.
    Enfin, l’utilisation de plusieurs décorateurs imbriqués rend souvent le
système difficile à déboguer. Lorsqu’un objet est entouré de multiples couches
de décoration, il devient complexe de suivre le chemin d’exécution et de
comprendre précisément quel décorateur est en train de modifier le com-
portement de l’objet initial. Cette superposition d’interventions peut entraî-
ner des erreurs subtiles, difficiles à diagnostiquer et à corriger. La traçabilité
des opérations devient alors un véritable défi pour les développeurs.
    En somme, bien que le pattern Decorator soit un outil puissant pour
ajouter des comportements de manière dynamique, son utilisation néces-
site une planification rigoureuse et une conception prudente pour éviter
une complexité excessive, des baisses de performance et des difficultés de
débogage.



5.9.5   Decorator et principes GRASP

  — Ouvert/Fermé (OCP) : Permet d’ajouter des fonctionnalités sans mo-
    difier le code existant.

  — Haute Cohésion : Chaque classe a une responsabilité bien définie.

  — Indirection : Les responsabilités sont réparties entre plusieurs classes,
    plutôt qu’une seule classe massive.
278                                CHAPITRE 5. LES PATRONS DE CONCEPTION
5.9.6      Comment les LLM peuvent aider à appliquer le Decorator ?
Détection des sous-classes redondantes Un LLM peut analyser un projet
et repérer des sous-classes créées uniquement pour ajouter des fonctionna-
lités, suggérant une refactorisation vers le pattern Decorator.

Génération automatique d’un Decorator Un LLM peut générer un De-
corator générique en se basant sur une classe existante.
      Prompt :

      J’ai une classe Message qui peut être encryptée et compressée. Peux-tu me propo-
      ser une implémentation du pattern Decorator en Java ?


      Resultat :
      Mistral Le Chat Le pattern Decorator est un modèle de conception structurel qui
      permet d’ajouter dynamiquement des comportements à des objets en les envelop-
      pant dans des objets décorateurs. Voici comment vous pourriez implémenter le
      pattern Decorator pour une classe Message qui peut être encryptée et compressée
      en Java :
      Étape 1 : Définir l’interface commune
      public interface Message {
          String getContent () ;
      }

      Étape 2 : Implémenter la classe de base
      public class BasicMessage implements Message {
          private String content ;

            public BasicMessage ( String content ) {
                this . content = content ;
            }

            @Override
            public String getContent () {
                return content ;
            }
5.9. LE PATTERN DECORATOR                                                        279

   }

   Étape 3 : Créer une classe abstraite pour les décorateurs

   public abstract class MessageDecorator implements
       Message {
       protected Message decoratedMessage ;

         public MessageDecorator ( Message
            decoratedMessage ) {
             this . decoratedMessage = decoratedMessage ;
         }

         @Override
         public String getContent () {
             return decoratedMessage . getContent () ;
         }
   }

   Étape 4 : Implémenter les décorateurs concrets Décorateur pour l’encryption

   public class EncryptedMessage extends
      MessageDecorator {

         public EncryptedMessage ( Message
            decoratedMessage ) {
             super ( decoratedMessage ) ;
         }

         @Override
         public String getContent () {
             String content = super . getContent () ;
             // Simuler l ’ encryption ( par exemple ,
                inverser la chaîne )
             return new StringBuilder ( content ) . reverse
                () . toString () ;
         }
   }

   Décorateur pour la compression
280                                 CHAPITRE 5. LES PATRONS DE CONCEPTION


      public class CompressedMessage extends
         MessageDecorator {

             public CompressedMessage ( Message
                decoratedMessage ) {
                 super ( decoratedMessage ) ;
             }

             @Override
             public String getContent () {
                 String content = super . getContent () ;
                 // Simuler la compression ( par exemple ,
                    supprimer les espaces )
                 return content . replaceAll ( " \\ s + " , " " ) ;
             }
      }

      Étape 5 : Utiliser les décorateurs

      public class Main {
          public static void main ( String [] args ) {
              Message message = new BasicMessage ( " Ceci
                 est un message secret . " ) ;

                    // Encrypter le message
                    Message encryptedMessage = new
                       EncryptedMessage ( message ) ;
                    System . out . println ( " Message encrypté : "
                       + encryptedMessage . getContent () ) ;

                    // Compresser le message encrypté
                    Message c o m p r e s s e d E n c r y p t e d M e s s a g e = new
                       CompressedMessage ( encryptedMessage ) ;
                    System . out . println ( " Message encrypté et
                       compressé : " +
                       c o m p r e s s e d E n c r y p t e d M e s s a g e . getContent
                       () ) ;
             }
5.10. LE PATTERN OBSERVER                                                                281

    }

    Explication
        — Message : Interface commune pour tous les types de messages.
        — BasicMessage : Implémentation de base de l’interface Message.
        — MessageDecorator : Classe abstraite qui implémente Message et contient
          une référence à un objet Message.
        — EncryptedMessage et CompressedMessage : Décorateurs concrets qui
          ajoutent des fonctionnalités d’encryption et de compression respective-
          ment.
    Avec cette implémentation, vous pouvez facilement ajouter ou retirer des fonction-
    nalités à un objet Message sans modifier son code source




5.9.7    Conclusion
    Le pattern Decorator est une alternative efficace à l’héritage pour ajouter
dynamiquement des fonctionnalités à un objet. Il améliore la modularité et
l’évolutivité, tout en limitant l’explosion des sous-classes. Cependant, il doit
être utilisé avec modération, car une chaîne excessive de décorateurs peut
compliquer la lisibilité et la maintenance du code.


5.10      Le pattern Observer
    Dans de nombreuses applications, il est essentiel de notifier plusieurs
objets lorsqu’un événement se produit, sans que l’émetteur de l’événement
connaisse directement les objets concernés.
    Le pattern Observer répond à ce besoin en permettant de décorréler
l’objet émetteur (le sujet) des objets récepteurs (les observateurs). Il repose
sur un mécanisme de publication/souscription, où :
  — Un sujet maintient une liste d’observateurs et les notifie lorsque son
    état change.
  — Les observateurs s’abonnent au sujet et réagissent automatiquement
    aux changements.
282                           CHAPITRE 5. LES PATRONS DE CONCEPTION
   Ce pattern est largement utilisé dans les interfaces graphiques, les sys-
tèmes de gestion d’événements, et les architectures réactives.


5.10.1     Problème posé et justification du Observer
    Imaginons un système de notifications où plusieurs composants doivent
être informés lorsqu’un nouvel article est publié sur un site web :

    — Un service d’envoi d’email pour informer les abonnés.
    — Un service de logs pour enregistrer les publications.
    — Une interface graphique qui met à jour la liste des articles affichés.

Une solution naïve consisterait à ajouter manuellement des appels à chaque
service dans la classe ArticlePublisher :
public class ArticlePublisher {
    private EmailService emailService ;
    private LogService logService ;

       public void publierArticle ( String article ) {
           System . out . println ( " Nouvel article : " +
              article ) ;
           emailService . envoyerNotification ( article ) ;
           logService . enregistrerLog ( article ) ;
       }
}

      Cette implantation a plusieurs problèmes :
    — Fort couplage : ArticlePublisher dépend directement de EmailSer-
      vice et LogService, ce qui rend son code rigide et difficile à mainte-
      nir.
    — Difficulté d’extension : Ajouter un nouveau service nécessite de modi-
      fier ArticlePublisher, ce qui viole le principe Ouvert/Fermé (OCP).
    Le pattern Observer permet de découpler la logique de notification, en
laissant chaque observateur s’inscrire et se désinscrire dynamiquement.
5.10. LE PATTERN OBSERVER                                          283




          FIGURE 5.11 – Diagramme UML du pattern Observer


5.10.2   Implémentation du pattern Observer
   L’implémentation suit plusieurs étapes (figure 5.11) :
  — Définir une interface Observer que tous les observateurs implémen-
    teront.
  — Définir une interface Subject qui permet de gérer les abonnements
    et notifications.
  — Créer une classe ConcreteSubject qui stocke les observateurs et les
    notifie en cas de changement.
  — Créer plusieurs observateurs (ConcreteObserver) qui réagissent aux
    notifications.
   Définition de l’interface Observer
public interface Observer {
    void update ( String data ) ;
}
284                        CHAPITRE 5. LES PATRONS DE CONCEPTION
Définition de l’interface Subject
import java . util . ArrayList ;
import java . util . List ;

public interface Subject {
    void addObserver ( Observer o ) ;
    void removeObserver ( Observer o ) ;
    void notifyObservers () ;
}

Implémentation du sujet (ConcreteSubject)
public class ArticlePublisher implements Subject {
    private List < Observer > observers = new ArrayList
       < >() ;
    private String lastArticle ;

      @Override
      public void addObserver ( Observer o ) {
          observers . add ( o ) ;
      }

      @Override
      public void removeObserver ( Observer o ) {
          observers . remove ( o ) ;
      }

      @Override
      public void notifyObservers () {
          for ( Observer observer : observers ) {
              observer . update ( lastArticle ) ;
          }
      }

      public void publierArticle ( String article ) {
          this . lastArticle = article ;
          System . out . println ( " Nouvel article publié : " +
               article ) ;
          notifyObservers () ; // Notifie tous les abonnés
      }
5.10. LE PATTERN OBSERVER                                     285
}

Implémentation des observateurs (ConcreteObserver)
public class EmailService implements Observer {
    @Override
    public void update ( String article ) {
        System . out . println ( " [ Email ] Notification
           envoyée pour l ’ article : " + article ) ;
    }
}

public class LogService implements Observer {
    @Override
    public void update ( String article ) {
        System . out . println ( " [ Log ] Enregistrement de l ’
           article : " + article ) ;
    }
}

    Utilisation du pattern Observer dans le client
public class Application {
    public static void main ( String [] args ) {
        ArticlePublisher publisher = new
           ArticlePublisher () ;

           Observer emailService = new EmailService () ;
           Observer logService = new LogService () ;

           // Ajout des observateurs
           publisher . addObserver ( emailService ) ;
           publisher . addObserver ( logService ) ;

           // Publication d ’ un article ( tous les
              observateurs sont notifiés )
           publisher . publierArticle (" Les nouveautés en
              Java 21") ;

           // Suppression d ’ un observateur
           publisher . removeObserver ( emailService ) ;
286                          CHAPITRE 5. LES PATRONS DE CONCEPTION


             // Nouvelle publication ( seul le service de
                logs est notifié )
             publisher . publierArticle ( " L ’ impact de l ’ IA sur
                le développement logiciel " ) ;
       }
}

      Sortie Console
Nouvel article publié : Les nouveautés en Java 21
[ Email ] Notification envoyée pour l ’ article : Les
    nouveautés en Java 21
[ Log ] Enregistrement de l ’ article : Les nouveautés en
    Java 21

Nouvel article publié : L ’ impact de l ’ IA sur le
    développement logiciel
[ Log ] Enregistrement de l ’ article : L ’ impact de l ’ IA
    sur le développement logiciel



5.10.3     Avantages du pattern Observer
    — Faible couplage : ArticlePublisher ne dépend pas directement des ob-
      servateurs.
    — Facilement extensible : On peut ajouter de nouveaux observateurs sans
      modifier ArticlePublisher.
    — Modularité : Chaque observateur implémente une réaction indépen-
      dante.

5.10.4     Problèmes et controverses du Observer
    Le pattern Observer est particulièrement utile lorsqu’il s’agit de notifier
automatiquement plusieurs objets en cas de modification d’un objet cen-
tral. Il permet de maintenir la synchronisation entre les objets de manière
dynamique. Cependant, son utilisation présente également des défis qu’il
est important de prendre en compte.
5.10. LE PATTERN OBSERVER                                                   287
     Tout d’abord, un inconvénient majeur est la propagation des mises à
jour coûteuse. Lorsque le sujet (subject) est suivi par un grand nombre d’ob-
servateurs, chaque mise à jour peut entraîner l’envoi de nombreuses no-
tifications simultanées. Cela peut rapidement ralentir le système si les ob-
servateurs effectuent des opérations complexes ou consommatrices de res-
sources. Plus il y a d’observateurs, plus le coût de mise à jour devient impor-
tant, risquant de dégrader les performances globales de l’application.
     Un autre problème notable est que l’ordre d’exécution des observateurs
n’est pas garanti. La plupart des implémentations du pattern Observer n’im-
posent aucun ordre particulier lors de la notification des observateurs. Si
certains observateurs dépendent les uns des autres, ce manque de contrôle
peut provoquer des incohérences ou des comportements inattendus. Cela
rend difficile la gestion des dépendances implicites entre observateurs, no-
tamment dans des systèmes complexes où l’ordre d’exécution est critique.
     Enfin, l’utilisation intensive du pattern Observer peut rendre le code dif-
ficile à suivre. Les notifications étant déclenchées de manière dynamique
et réactive, il devient complexe de comprendre quelles classes réagissent à
quelles mises à jour. Cette exécution implicite peut poser un sérieux défi en
matière de débogage et de maintenance, surtout si de nombreux observa-
teurs sont attachés au même sujet. Lorsque plusieurs couches de notifica-
tions sont en jeu, il devient ardu d’identifier qui réagit à quoi et dans quel
ordre.
     En somme, bien que le pattern Observer soit très efficace pour la ges-
tion d’événements et la synchronisation automatique, il doit être utilisé avec
précaution dans les systèmes à grande échelle ou à fort trafic d’événements.
Une bonne conception de l’architecture et une documentation claire des in-
teractions entre les observateurs sont essentielles pour en limiter les effets
indésirables.

5.10.5    Observer et principes GRASP
  — Indirection : Sépare le sujet et les observateurs, réduisant les dépen-
    dances directes.
  — Haute Cohésion : Chaque classe a une responsabilité claire.
  — Faible Couplage : Permet d’ajouter ou de supprimer des observateurs
288                              CHAPITRE 5. LES PATRONS DE CONCEPTION
       sans affecter le sujet.

5.10.6     Comment les LLM peuvent aider à appliquer l’Observer ?
Détection des dépendances directes et proposition d’un Observer Les
Large Language Models (LLM) sont particulièrement efficaces pour analyser
le code existant et détecter les dépendances directes entre objets. Ils peuvent
identifier les appels récurrents d’une classe vers une autre et proposer de
remplacer ces interactions explicites par un mécanisme d’observation dy-
namique. Par exemple, si une classe A appelle fréquemment une méthode
de la classe B, un LLM peut suggérer de faire de B un observateur de A, ré-
duisant ainsi le couplage et améliorant la modularité du code.

Génération automatique d’un système de notification basé sur Obser-
ver L’utilisation des LLM pour la génération automatique d’un système de
notification basé sur le pattern Observer représente une avancée significa-
tive dans l’automatisation de la conception logicielle. Grâce à leur capacité à
analyser la structure du code et à identifier les interactions répétitives entre
composants, les modèles peuvent proposer une architecture adaptée en uti-
lisant l’Observer.

5.10.7     Conclusion
    Le pattern Observer est essentiel pour les événements et les notifica-
tions. Il améliore la flexibilité et réduit le couplage, mais doit être utilisé avec
précaution pour éviter une propagation excessive des mises à jour.


5.11      Une variation du pattern Observer asynchrone
    Dans un système temps réel ou fortement événementiel, il est souvent
nécessaire que les notifications aux observateurs ne bloquent pas le fil d’exé-
cution principal. Un problème de l’implémentation classique de l’Observer
est que tous les observateurs sont notifiés immédiatement et de manière
synchrone, ce qui peut ralentir le sujet si un observateur met du temps à
traiter l’événement.
5.11. UNE VARIATION DU PATTERN OBSERVER ASYNCHRONE                         289
   Une solution efficace consiste à utiliser des événements asynchrones
avec une exécution en parallèle via des threads ou un pool d’exécuteurs (Exe-
cutorService en Java).


5.11.1     Problème posé et justification de l’Observer asynchrone
   Reprenons notre exemple d’un système de notifications d’articles, mais
imaginons que :

    — Le service de logs doit écrire sur un fichier, ce qui prend du temps.
    — Le service d’email doit envoyer un email via un serveur SMTP externe,
      ce qui est lent.

    Dans une version synchrone, la méthode notifyObservers() bloque
l’exécution tant que tous les observateurs ont terminé leur traitement :
public void notifyObservers () {
    for ( Observer observer : observers ) {
        observer . update ( lastArticle ) ; // Bloque jusq u ’à
             la fin de chaque notification
    }
}

   Si un observateur est lent, tous les autres doivent attendre. Cela peut blo-
quer l’application si un service met trop de temps à répondre. Il faut donc
exécuter les observateurs en parallèle (événements asynchrones).


5.11.2     Implémentation de l’Observer asynchrone
   L’implémentation suit les mêmes principes qu’un Observer classique,
mais avec une exécution parallèle des observateurs via ExecutorService.
   Définition de l’interface Observer
    public interface Observer {
       void update ( String data ) ;
}

     Définition de l’interface Subject
290                         CHAPITRE 5. LES PATRONS DE CONCEPTION




       FIGURE 5.12 – Diagramme UML du Pattern Observer asynchrone



import java . util . List ;
import java . util . concurrent . ExecutorService ;
import java . util . concurrent . Executors ;

public interface Subject {
    void addObserver ( Observer o ) ;
    void removeObserver ( Observer o ) ;
    void notifyObservers () ;
}

      Implémentation de AsyncSubject avec exécution parallèle
import     java . util . ArrayList ;
import     java . util . List ;
import     java . util . concurrent . ExecutorService ;
import     java . util . concurrent . Executors ;

public class Artic lePu blis herA sync implements Subject {
    private List < Observer > observers = new ArrayList
       < >() ;
    private ExecutorService executor = Executors .
5.11. UNE VARIATION DU PATTERN OBSERVER ASYNCHRONE          291
        newFixedThreadPool (5) ; // Pool de 5 threads
     private String lastArticle ;

     @Override
     public void addObserver ( Observer o ) {
         observers . add ( o ) ;
     }

     @Override
     public void removeObserver ( Observer o ) {
         observers . remove ( o ) ;
     }

     @Override
     public void notifyObservers () {
         for ( Observer observer : observers ) {
             executor . submit (() -> observer . update (
                 lastArticle ) ) ; // Exécute chaque
                 observateur en parallèle
         }
     }

     public void publierArticle ( String article ) {
         this . lastArticle = article ;
         System . out . println ( " Nouvel article publié : " +
              article ) ;
         notifyObservers () ; // Notifie tous les abonnés
            en asynchrone
     }

     public void shutdown () {
         executor . shutdown () ; // Arrête proprement le
            pool de threads
     }
}

    Implémentation des observateurs (ConcreteObserver)
public class EmailService implements Observer {
    @Override
    public void update ( String article ) {
292                        CHAPITRE 5. LES PATRONS DE CONCEPTION
          try {
              Thread . sleep (2000) ; // Simule un délai d ’
                 envoi d ’ email
              System . out . println ( " [ Email ] Notification
                 envoyée pour l ’ article : " + article ) ;
          } catch ( InterruptedException e ) {
              Thread . currentThread () . interrupt () ;
          }
      }
}

public class LogService implements Observer {
    @Override
    public void update ( String article ) {
        try {
            Thread . sleep (1000) ; // Simule un délai d ’
               écriture dans un fichier log
            System . out . println ("[ Log ] Enregistrement de
                l ’ article : " + article ) ;
        } catch ( InterruptedException e ) {
            Thread . currentThread () . interrupt () ;
        }
    }
}

Utilisation de l’Observer asynchrone dans le client
public class Application {
    public static void main ( String [] args ) {
        Arti clePu blis herA sync publisher = new
           A rtic lePu blis herAs ync () ;
        Observer emailService = new EmailService () ;
        Observer logService = new LogService () ;
        // Ajout des observateurs
        publisher . addObserver ( emailService ) ;
        publisher . addObserver ( logService ) ;
        // Publication d ’ un article ( exécution
           asynchrone )
        publisher . publierArticle (" Les tendances IA en
           2025") ;
        // Attendre un peu pour voir l ’ effet asynchrone
5.11. UNE VARIATION DU PATTERN OBSERVER ASYNCHRONE                          293
            try {
                Thread . sleep (3000) ;
            } catch ( InterruptedException e ) {
                Thread . currentThread () . interrupt () ;
            }

            // Arrêt propre des threads
            publisher . shutdown () ;
       }
}

     Sortie console (affichée en ordre asynchrone) :
Nouvel article publié : Les tendances IA en 2025
[ Log ] Enregistrement de l ’ article : Les tendances IA en
      2025
[ Email ] Notification envoyée pour l ’ article : Les
    tendances IA en 2025

    Remarque : L’ordre d’affichage n’est pas garanti, car les notifications sont
traitées en parallèle.

5.11.3     Avantages du Observer asynchrone
    — Évite le blocage du sujet : le sujet continue son exécution immédiate-
      ment après l’émission de l’événement.
    — Meilleure réactivité : les observateurs peuvent être lents sans ralentir
      l’ensemble du système.
    — Scalabilité améliorée : utilisation efficace des threads pour gérer de
      nombreux abonnés.

5.11.4     Problèmes et controverses du Observer asynchrone
    Le pattern Observer est très utile pour notifier plusieurs objets en cas de
changement d’état, mais il présente aussi des défis techniques qui doivent
être pris en compte.
    Tout d’abord, un problème fréquent est l’ordre d’exécution non garanti
des observateurs. Si l’un d’eux dépend des résultats d’un autre, cela peut en-
traîner des comportements imprévisibles. Pour garantir un enchaînement
294                          CHAPITRE 5. LES PATRONS DE CONCEPTION
correct, il est possible d’utiliser des mécanismes comme Future ou Comple-
tableFuture en Java, qui permettent de synchroniser les tâches de manière
asynchrone et ordonnée. Cependant, cela ajoute une couche de complexité
dans la gestion des dépendances.
    Un autre risque est la surcharge si trop d’événements sont émis rapide-
ment. Lorsque le sujet envoie des notifications à une cadence élevée, les ob-
servateurs peuvent être submergés, provoquant un ralentissement global.
Pour lisser cette charge, une bonne pratique consiste à utiliser une file d’at-
tente (BlockingQueue), qui permet de tamponner les événements et de les
traiter au fur et à mesure, sans surcharger les observateurs.
    Enfin, la gestion des erreurs peut devenir complexe. Si un observateur
échoue pendant le traitement d’une notification, l’erreur doit être capturée
pour éviter qu’un thread ne meure silencieusement, ce qui compromet la
fiabilité du système. Pour prévenir cela, il est essentiel d’encapsuler chaque
mise à jour dans un bloc try-catch et de gérer les exceptions de manière
centralisée, tout en consignant les erreurs dans un journal pour faciliter le
diagnostic.
    En somme, bien que le pattern Observer permette de créer des systèmes
réactifs et dynamiques, il nécessite une gestion rigoureuse pour éviter les
problèmes de synchronisation, de surcharge et d’erreurs silencieuses.

5.11.5    Comment les LLM peuvent aider avec l’Observer asynchrone ?
  — Détection d’appels synchrones bloquants et suggestion d’asynchro-
    nisme
  — Génération automatique d’un Observer asynchrone avec ExecutorSer-
    vice ou CompletableFuture
  — Proposition de solutions de gestion des erreurs et de synchronisation

5.11.6    Conclusion
    Le pattern Observer asynchrone est un excellent moyen d’améliorer la
réactivité et la scalabilité des systèmes événementiels. Il doit cependant être
utilisé avec précaution pour éviter les surcharges et les problèmes de syn-
chronisation.
5.12. LE PATTERN STRATEGY                                                   295
5.12     Le pattern Strategy
     Dans de nombreux logiciels, une classe peut devoir exécuter plusieurs
variantes d’un algorithme, en fonction du contexte ou des préférences de
l’utilisateur. Une approche naïve consisterait à utiliser des structures condi-
tionnelles (if-else, switch) pour sélectionner l’algorithme à exécuter.
     Cependant, cette solution pose plusieurs problèmes :
  — Violation du principe Ouvert/Fermé (OCP) : Ajouter un nouvel algo-
    rithme nécessite de modifier la classe principale.
  — Faible maintenabilité : Le code devient difficile à lire et à tester.
  — Fort couplage : La classe qui exécute l’algorithme est directement dé-
    pendante de chaque variante.
   Le pattern Strategy résout ce problème en découplant l’algorithme du
contexte qui l’utilise.
  — en encapsulant chaque algorithme dans une classe distincte.
  — en permettant de modifier dynamiquement le comportement d’un
    objet sans changer son code.
  — en facilitant l’extension en ajoutant de nouvelles stratégies sans mo-
    difier le code existant.

5.12.1    Problème posé et justification du Strategy
    Prenons l’exemple d’un système de tri qui doit proposer plusieurs algo-
rithmes (tri à bulles, tri rapide, tri fusion).
    Une approche naïve consisterait à gérer les choix via un if-else dans la
classe SortContext :
public class SortContext {
    public void trier ( int [] tableau , String typeTri ) {
        if ( typeTri . equals ( " BUBBLE " ) ) {
             bubbleSort ( tableau ) ;
        } else if ( typeTri . equals ( " QUICK " ) ) {
             quickSort ( tableau ) ;
        }
    }
296                           CHAPITRE 5. LES PATRONS DE CONCEPTION




              FIGURE 5.13 – Diagramme UML du pattern Strategy



        private void bubbleSort ( int [] tableau ) { /*
           Implémentation */ }
        private void quickSort ( int [] tableau ) { /*
           Implémentation */ }
}

     Cela pose plusieurs problèmes. L’ajout d’un nouvel algorithme est dif-
ficile. Chaque nouveau tri nécessite de modifier la classe. Cela manque de
flexibilité. Il est impossible de changer d’algorithme à l’exécution sans re-
compiler. Il y a une mauvaise séparation des responsabilités. SortContext
gère à la fois la logique de tri et la sélection de l’algorithme.
     Le pattern Strategy permet de séparer ces responsabilités, en encapsu-
lant chaque algorithme dans une classe indépendante.

5.12.2      Implémentation du Strategy
      L’implémentation suit plusieurs étapes (figure 5.13) :
    — Définir une interface Strategy qui représente un algorithme.
    — Créer plusieurs classes concrètes (ConcreteStrategy) qui implémentent
      différents algorithmes.
    — Créer une classe Context qui contient une référence à une Strategy
      et l’exécute dynamiquement.
      Définition de l’interface Strategy
public interface SortStrategy {
    void trier ( int [] tableau ) ;
5.12. LE PATTERN STRATEGY                                        297
}

    Implémentation des stratégies concrètes (ConcreteStrategy)
import java . util . Arrays ;

public class BubbleSort implements SortStrategy {
    @Override
    public void trier ( int [] tableau ) {
        System . out . println ( " Tri à bulles ... " ) ;
        int n = tableau . length ;
        for ( int i = 0; i < n - 1; i ++) {
            for ( int j = 0; j < n - i - 1; j ++) {
                  if ( tableau [ j ] > tableau [ j + 1]) {
                        int temp = tableau [ j ];
                        tableau [ j ] = tableau [ j + 1];
                        tableau [ j + 1] = temp ;
                  }
            }
        }
        System . out . println ( Arrays . toString ( tableau ) ) ;
    }
}

public class QuickSort implements SortStrategy {
    @Override
    public void trier ( int [] tableau ) {
        System . out . println ( " Tri rapide ... " ) ;
        Arrays . sort ( tableau ) ;
        System . out . println ( Arrays . toString ( tableau ) ) ;
    }
}

    Implémentation du Context
public class SortContext {
    private SortStrategy strategy ;

     public void setStrategy ( SortStrategy strategy ) {
         this . strategy = strategy ;
     }
298                           CHAPITRE 5. LES PATRONS DE CONCEPTION


       public void trier ( int [] tableau ) {
           if ( strategy == null ) {
                throw new I llega lSta teEx cept ion ( " Aucune
                   stratégie de tri définie . " ) ;
           }
           strategy . trier ( tableau ) ;
       }
}

      Utilisation de Strategy dans le client

public class Application {
    public static void main ( String [] args ) {
        SortContext context = new SortContext () ;
        int [] tableau = {5 , 2 , 9 , 1 , 5 , 6};

             // Choix dynamique de l ’ algorithme
             context . setStrategy ( new BubbleSort () ) ;
             context . trier ( tableau ) ;

             context . setStrategy ( new QuickSort () ) ;
             context . trier ( tableau ) ;
       }
}




5.12.3     Avantages du pattern Strategy

    — Flexibilité maximale : Permet de changer d’algorithme dynamique-
      ment.
    — Respect du principe Ouvert/Fermé (OCP) : De nouvelles stratégies peuvent
      être ajoutées sans modifier le Context.
    — Facilement testable : Chaque stratégie peut être testée indépendam-
      ment.
    — Encapsulation des algorithmes : Évite la multiplication des if-else.
5.12. LE PATTERN STRATEGY                                                   299
5.12.4    Problèmes et controverses du Strategy

    L’un des principaux inconvénients du pattern Strategy est qu’il peut in-
troduire une complexité excessive si le nombre de stratégies devient trop
important. Chaque nouvelle variante d’un algorithme doit être encapsulée
dans une classe distincte, ce qui peut entraîner une prolifération de petites
classes, rendant le code plus difficile à gérer et à naviguer.
    Par exemple, si un système de paiement prend en charge 10 modes de
paiement différents, une implémentation naïve du pattern Strategy créerait
10 classes distinctes, chacune encapsulant un algorithme de paiement spé-
cifique. Bien que cette approche soit théoriquement propre et respecte les
principes SOLID, elle peut rendre le projet verbeux et difficile à maintenir.
Une façon d’atténuer ce problème est d’éviter d’instancier directement les
stratégies dans le code client et d’opter pour une Factory. Cette Factory peut :

  — Sélectionner la stratégie appropriée en fonction d’un paramètre (ex.
    un type de paiement, une configuration utilisateur, etc.).
  — Encapsuler la logique de création, évitant ainsi que le client ait à connaître
    directement toutes les stratégies existantes.

    Bien que le pattern Strategy apporte une grande flexibilité, il n’est pas
toujours la meilleure solution. Pour des cas simples où il n’existe que deux
ou trois variantes, une simple structure conditionnelle (if-else, switch)
peut être plus claire et efficace.


5.12.5    Strategy et les principes GRASP

  — Faible Couplage : SortContext ne dépend pas directement des stra-
    tégies concrètes.
  — Haute Cohésion : chaque classe a une seule responsabilité (exécuter
    une stratégie spécifique).
  — Polymorphisme : SortContext peut utiliser n’importe quelle stratégie
    implémentant SortStrategy.
300                                CHAPITRE 5. LES PATRONS DE CONCEPTION
5.12.6      Comment les LLM peuvent aider à appliquer le pattern
            Strategy ?
  — Détection de conditions if-else complexes et suggestion du Strategy
  — Génération automatique d’un Strategy en fonction d’un ensemble de
    comportements
  — Proposition d’une Factory pour gérer dynamiquement le choix de la
    stratégie
      Prompt :

      J’ai une classe Paiement qui gère plusieurs modes (Carte, Paypal, Crypto) avec un
      switch. Peux-tu refactoriser en utilisant le pattern Strategy ?


      Resultat :
      Gemini : Absolument ! Le pattern Strategy est idéal pour refactoriser votre classe
      Paiement et gérer plusieurs modes de paiement de manière plus flexible et main-
      tenable.
      Voici une proposition de refactorisation en utilisant le pattern Strategy :
          1. Définition de l’interface StrategyPaiement :

             public interface StrategyPaiement {
                 void payer ( double montant ) ;
             }

             Cette interface définit la méthode payer() que toutes les stratégies de paie-
             ment devront implémenter.
          2. Implémentation des stratégies concrètes :
             Carte de crédit :

             public class PaiementCarte implements
                StrategyPaiement {
                 private String numeroCarte ;
                 private String dateExpiration ;
                 private String cvv ;

                    public PaiementCarte ( String numeroCarte ,
                       String dateExpiration , String cvv ) {
5.12. LE PATTERN STRATEGY                                     301

                   this . numeroCarte = numeroCarte ;
                   this . dateExpiration = dateExpiration ;
                   this . cvv = cvv ;
               }

               @Override
               public void payer ( double montant ) {
                   System . out . println ( " Paiement par
                      carte de " + montant + " " ) ;
                   // Logique de paiement par carte
               }
        }

        PayPal :

        public class PaiementPaypal implements
           StrategyPaiement {
            private String email ;
            private String motDePasse ;

               public PaiementPaypal ( String email ,
                  String motDePasse ) {
                   this . email = email ;
                   this . motDePasse = motDePasse ;
               }

               @Override
               public void payer ( double montant ) {
                   System . out . println ( " Paiement via
                      Paypal de " + montant + " " ) ;
                   // Logique de paiement par Paypal
               }
        }

        Crypto :

        public class PaiementCrypto implements
           StrategyPaiement {
            private String adresseCrypto ;
302                                 CHAPITRE 5. LES PATRONS DE CONCEPTION


                      public PaiementCrypto ( String
                         adresseCrypto ) {
                          this . adresseCrypto = adresseCrypto ;
                      }

                      @Override
                      public void payer ( double montant ) {
                          System . out . println ( " Paiement en
                             crypto à l ’ adresse " +
                             adresseCrypto + " de " + montant
                             + "");
                          // Logique de paiement en crypto
                      }
              }

          3. La classe Paiement utilisant le pattern Strategy :

              public class Paiement {
                  private StrategyPaiement strategyPaiement
                     ;

                      public void setStrategyPaiement (
                         StrategyPaiement strategyPaiement ) {
                          this . strategyPaiement =
                             strategyPaiement ;
                      }

                      public void payerMontant ( double montant )
                         {
                           strategyPaiement . payer ( montant ) ;
                      }
              }

      Utilisation :

      public class Main {
          public static void main ( String [] args ) {
              Paiement paiement = new Paiement () ;
5.12. LE PATTERN STRATEGY                                                               303


                 // Paiement par carte
                 paiement . setStrategyPaiement ( new
                    PaiementCarte ( " 1234567890 " , " 12/24 " , "
                    123 " ) ) ;
                 paiement . payerMontant (100.0) ;

                 // Paiement par Paypal
                 paiement . setStrategyPaiement ( new
                    PaiementPaypal ( " exemple@paypal . com " , "
                    motdepasse " ) ) ;
                 paiement . payerMontant (50.0) ;

                 // Paiement en crypto
                 paiement . setStrategyPaiement ( new
                    PaiementCrypto ( " 0 x1234567890abcdef " ) ) ;
                 paiement . payerMontant (200.0) ;
           }
    }


    Avantages du pattern Strategy :
        — Flexibilité : Vous pouvez facilement ajouter de nouveaux modes de paie-
          ment sans modifier la classe Paiement.
        — Maintenance : Chaque mode de paiement est isolé dans sa propre classe, ce
          qui facilite la maintenance et les tests.
        — Couplage faible : La classe Paiement ne dépend pas directement des implé-
          mentations concrètes des modes de paiement.
    Remarques importantes :
    Les classes PaiementCarte, PaiementPaypal et PaiementCrypto sont des exemples
    simples. Dans un système réel, elles devraient contenir la logique de paiement
    complète. L’utilisation du pattern Strategy permet d’étendre facilement la classe
    Paiement avec de nouveaux modes de paiement sans modifier le code existant.



    Dans un projet avec un grand nombre de stratégies, il peut être fastidieux
d’instancier manuellement la bonne stratégie à chaque appel. Un LLM peut
suggérer et générer une Factory qui retourne automatiquement l’algorithme
304                               CHAPITRE 5. LES PATRONS DE CONCEPTION
approprié en fonction d’un paramètre.
   Exemple d’une Factory générée par un LLM
public class C o m p r e s s i o n S t r a t e g y F a c t o r y {
    public static CompressionStrategy getStrategy (
       String type ) {
        return switch ( type . toUpperCase () ) {
            case " ZIP " -> new ZipCompression () ;
            case " GZIP " -> new GzipCompression () ;
            default -> throw new
                 Il l e g al A r g um e n t Ex c e p ti o n ( " Type de
                 compression inconnu : " + type ) ;
        };
    }
}

      Utilisation simplifiée avec la Factory :
CompressionStrategy strategy =
   C o m p r e s s i o n S t r a t e g y F a c t o r y . getStrategy ( " ZIP " ) ;
strategy . compresserFichier ( " archive . zip " ) ;

    Grâce à la factory, le client n’a pas besoin de connaître les classes concrètes,
ce qui améliore la flexibilité et la maintenabilité du système.

5.12.7      Conclusion
    Le pattern Strategy est une solution élégante pour rendre les algorithmes
interchangeables, tout en réduisant le couplage et améliorant la lisibilité.
Toutefois, il doit être utilisé avec discernement, car introduire trop de stra-
tégies peut complexifier le code.


5.13       Le pattern State
    Lorsqu’un objet doit changer de comportement en fonction de son état
interne, il est courant d’utiliser des structures conditionnelles (if-else ou
switch) pour déterminer quel comportement adopter.
    Cependant, cette approche présente plusieurs inconvénients :
5.13. LE PATTERN STATE                                                    305
  — Violation du principe Ouvert/Fermé (OCP) : ajouter un nouvel état né-
    cessite de modifier toutes les conditions existantes.
  — Faible maintenabilité : le code devient lourd et difficile à comprendre,
    surtout si le nombre d’états augmente.
  — Fort couplage : l’objet principal est directement responsable de la ges-
    tion de ses états, ce qui viole le principe de responsabilité unique (SRP).
    Le pattern State permet de résoudre ces problèmes en encapsulant chaque
état dans une classe distincte. L’objet principal ne contient plus de logique
conditionnelle et délègue plutôt son comportement à une instance d’une
classe représentant son état actuel.

5.13.1   Problème posé et justification du State
   Prenons un système de gestion de commandes (Commande), qui peut être
dans l’un des états suivants :
  — En attente de validation (Pending)
  — Payée (Paid)
  — Expédiée (Shipped)
  — Livrée (Delivered)
   Une implémentation naïve basée sur des conditions ressemblerait à ceci :
public class Commande {
    private String etat ;

     public Commande () {
         this . etat = " Pending " ;
     }

     public void payer () {
         if ( etat . equals ( " Pending " ) ) {
              etat = " Paid " ;
              System . out . println ( " Commande payée . " ) ;
         } else {
              System . out . println ( " Action non permise . " ) ;
         }
306                           CHAPITRE 5. LES PATRONS DE CONCEPTION
       }

       public void expedier () {
           if ( etat . equals ( " Paid " ) ) {
                etat = " Shipped " ;
                System . out . println ( " Commande expédiée . " ) ;
           } else {
                System . out . println ( " Action non permise . " ) ;
           }
       }
}

    Le problème c’est que l’ajout d’un nouvel état difficile. Chaque nouvelle
transition doit être ajoutée dans toutes les méthodes. Le code est difficile à
maintenir. Plus il y a d’états, plus le code devient complexe et fragile.
    Le pattern State propose de remplacer cette logique conditionnelle par
des classes distinctes, chacune représentant un état.

5.13.2      Implémentation du pattern State
      L’implémentation suit plusieurs étapes (figure 5.14) :
    — Définir une interface State qui déclare les méthodes spécifiques aux
      transitions d’état.
    — Créer des classes concrètes (ConcreteState) représentant chaque état.
    — Créer une classe Context qui maintient une référence à l’état courant
      et délègue son comportement à l’état actif.
      Définition de l’interface State
public interface State {
    void payer ( Commande context ) ;
    void expedier ( Commande context ) ;
}

      Implémentation des états concrets (ConcreteState)
public class PendingState implements State {
    @Override
    public void payer ( Commande context ) {
5.13. LE PATTERN STATE                                           307




           FIGURE 5.14 – Diagramme UML du pattern State


         System . out . println ( " Commande payée . " ) ;
         context . setState ( new PaidState () ) ;
    }

    @Override
    public void expedier ( Commande context ) {
        System . out . println ( " Impossible d ’ expédier une
           commande non payée . " ) ;
    }
}

public class PaidState implements State {
    @Override
    public void payer ( Commande context ) {
        System . out . println ( " Commande déjà payée . " ) ;
    }

    @Override
    public void expedier ( Commande context ) {
        System . out . println ( " Commande expédiée . " ) ;
        context . setState ( new ShippedState () ) ;
    }
}
308                           CHAPITRE 5. LES PATRONS DE CONCEPTION
public class ShippedState implements State {
    @Override
    public void payer ( Commande context ) {
        System . out . println ( " Impossible de payer une
           commande déjà expédiée . " ) ;
    }

       @Override
       public void expedier ( Commande context ) {
           System . out . println ( " Commande déjà expédiée . " ) ;
       }
}

      Implémentation du Context
public class Commande {
    private State state ;

       public Commande () {
           this . state = new PendingState () ; // État
              initial
       }

       public void setState ( State state ) {
           this . state = state ;
       }

       public void payer () {
           state . payer ( this ) ;
       }

       public void expedier () {
           state . expedier ( this ) ;
       }
}

      Utilisation de State dans le client
public class Application {
    public static void main ( String [] args ) {
        Commande commande = new Commande () ;
5.13. LE PATTERN STATE                                                       309


            commande . payer () ;    // Commande payée .
            commande . expedier () ; // Commande expédiée .
            commande . payer () ;    // Impossible de payer une
                commande déjà expédiée .
       }
}

     Sortie console :

Commande payée .
Commande expédiée .
Impossible de payer une commande déjà expédiée .




5.13.3     Avantages du pattern State

    — Évite les structures conditionnelles lourdes (if-else) : Chaque état gère
      sa propre logique.
    — Ouvert/Fermé (OCP) respecté : Ajouter un nouvel état ne modifie pas
      les classes existantes.
    — Encapsulation des comportements liés aux états : Meilleure lisibilité
      et séparation des responsabilités.
    — Facile à étendre : De nouveaux états peuvent être ajoutés sans casser
      le code existant.


5.13.4     Problèmes et controverses du State

     Le pattern peut amener à un nombre élevé de classes. Chaque état né-
cessite une classe distincte, ce qui peut alourdir le projet si le nombre d’états
est très élevé. Les transitions d’état peuvent parfois être complexes Si un état
doit transiter vers plusieurs autres états possibles, la gestion des transitions
peut devenir difficile. La solution est d’utiliser une Factory ou une machine
à états pour gérer les transitions plus proprement.
310                                 CHAPITRE 5. LES PATRONS DE CONCEPTION
5.13.5       State et principes GRASP
  — Faible Couplage : Commande ne contient pas de logique de transition,
    tout est géré par les classes d’état.
  — Haute Cohésion : Chaque classe a une responsabilité unique.
  — Polymorphisme : Commande peut utiliser n’importe quel état implé-
    mentant State.

5.13.6       Comment les LLM peuvent aider à appliquer le pattern
             State ?
Détection de structures if-else représentant des états Un LLM peut ana-
lyser une base de code et identifier les longues conditions if-else. Il peut
proposer une refactorisation vers State.

Génération automatique d’un système basé sur State Un LLM peut gé-
nérer une interface State, des implémentations d’états, et un Context.
      Prompt :

      Je développe un jeu vidéo et j’ai un personnage qui peut être dans plusieurs états
      (Normal, Blessé, Enragé). Chaque état modifie sa vitesse, sa force et ses interactions
      avec l’environnement. Peux-tu refactoriser mon code qui utilise if-else en une im-
      plémentation avec le pattern State en Java ?


      Resultat :
      Gemini Flash 2.0
      Absolument ! Le pattern State est idéal pour gérer les changements de comporte-
      ment d’un objet en fonction de son état. Voici comment nous pouvons refactoriser
      votre code en Java pour utiliser ce pattern.
      Analyse de votre code actuel (supposé) Avant de plonger dans le refactoring, sup-
      posons que votre code actuel ressemble à ceci :
      public class Personnage {
          private String etat ;
          private int vitesse ;
          private int force ;
5.13. LE PATTERN STATE                                                         311


        public Personnage ( String etat ) {
            this . etat = etat ;
            mettreAJourAttributs () ;
        }

        public void setEtat ( String etat ) {
            this . etat = etat ;
            mettreAJourAttributs () ;
        }

        private void mettreAJourAttributs () {
            if ( etat . equals ( " Normal " ) ) {
                 vitesse = 5;
                 force = 10;
            } else if ( etat . equals ( " Blesse " ) ) {
                 vitesse = 2;
                 force = 5;
            } else if ( etat . equals ( " Enrage " ) ) {
                 vitesse = 10;
                 force = 20;
            }
        }

        public void i n t e r a g i r A v e c E n v i r o n n e m e n t () {
            if ( etat . equals ( " Normal " ) ) {
                 System . out . println ( " Interaction
                    normale . " ) ;
            } else if ( etat . equals ( " Blesse " ) ) {
                 System . out . println ( " Interaction
                    limitée . " ) ;
            } else if ( etat . equals ( " Enrage " ) ) {
                 System . out . println ( " Interaction
                    agressive . " ) ;
            }
        }

        public int getVitesse () {
312                                  CHAPITRE 5. LES PATRONS DE CONCEPTION

                    return vitesse ;
             }

             public int getForce () {
                 return force ;
             }
      }

      Ce code utilise des instructions if-else pour gérer les différents états, ce qui peut
      devenir complexe et difficile à maintenir à mesure que le nombre d’états augmente.

      Refactoring avec le pattern State Voici comment nous pouvons refacto-
      riser ce code en utilisant le pattern State :
      Créer une interface State :

      public interface Etat {
          void m ettreAJourAttributs ( Personnage
             personnage ) ;
          void i n t e r a g i r A v e c E n v i r o n n e m e n t () ;
      }

      Créer des classes pour chaque état :

      public class EtatNormal implements Etat {
          @Override
          public void mettreAJourAttributs ( Personnage
             personnage ) {
              personnage . setVitesse (5) ;
              personnage . setForce (10) ;
          }

             @Override
             public void i n t e r a g i r A v e c E n v i r o n n e m e n t () {
                 System . out . println ( " Interaction normale . "
                    );
             }
      }

      public class EtatBlesse implements Etat {
          @Override
5.13. LE PATTERN STATE                                                          313

         public void mettreAJourAttributs ( Personnage
            personnage ) {
             personnage . setVitesse (2) ;
             personnage . setForce (5) ;
         }

         @Override
         public void i n t e r a g i r A v e c E n v i r o n n e m e n t () {
             System . out . println ( " Interaction limitée . "
                );
         }
   }

   public class EtatEnrage implements Etat {
       @Override
       public void mettreAJourAttributs ( Personnage
          personnage ) {
           personnage . setVitesse (10) ;
           personnage . setForce (20) ;
       }

         @Override
         public void i n t e r a g i r A v e c E n v i r o n n e m e n t () {
             System . out . println ( " Interaction agressive
                .");
         }
   }
   Modifier la classe Personnage :
   public class Personnage {
       private Etat etat ;
       private int vitesse ;
       private int force ;

         public Personnage () {
             setEtat ( new EtatNormal () ) ; // État
                initial
         }
314                                 CHAPITRE 5. LES PATRONS DE CONCEPTION


             public void setEtat ( Etat etat ) {
                 this . etat = etat ;
                 this . etat . mettreAJourAttributs ( this ) ;
             }

             public void i n t e r a g i r A v e c E n v i r o n n e m e n t () {
                 this . etat . i n t e r a g i r A v e c E n v i r o n n e m e n t () ;
             }

             public int getVitesse () {
                 return vitesse ;
             }

             public void setVitesse ( int vitesse ) {
                 this . vitesse = vitesse ;
             }

             public int getForce () {
                 return force ;
             }

             public void setForce ( int force ) {
                 this . force = force ;
             }
      }

      Avantages du pattern State
          — Flexibilité : Ajouter de nouveaux états est facile, il suffit de créer une nou-
            velle classe qui implémente l’interface Etat.
          — Maintenance : Le code est plus facile à maintenir car chaque état est géré
            par sa propre classe.
          — Lisibilité : Le code est plus lisible et compréhensible.
      Exemple d’utilisation

      public class Main {
          public static void main ( String [] args ) {
              Personnage personnage = new Personnage () ;
5.14. LE PATTERN COMMAND                                                                    315

                  System . out . println ( " Vitesse : " +
                     personnage . getVitesse () + " , Force : "
                      + personnage . getForce () ) ;
                  personnage . i n t e r a g i r A v e c E n v i r o n n e m e n t () ;

                  personnage . setEtat ( new EtatEnrage () ) ;
                  System . out . println ( " Vitesse : " +
                     personnage . getVitesse () + " , Force : "
                      + personnage . getForce () ) ;
                  personnage . i n t e r a g i r A v e c E n v i r o n n e m e n t () ;
           }
    }

    Ce refactoring rend votre code plus propre, plus flexible et plus facile à maintenir.
    N’hésitez pas si vous avez d’autres questions ou si vous souhaitez explorer d’autres
    patterns de conception !



5.13.7     Conclusion
    Le pattern State est une excellente solution pour gérer les objets qui changent
de comportement en fonction de leur état. Il remplace les structures condi-
tionnelles complexes par un modèle plus flexible et modulaire.


5.14      Le pattern Command
    Dans de nombreuses applications, il est nécessaire de découpler un ob-
jet qui déclenche une action de l’objet qui exécute réellement cette action.
Cela permet d’enregistrer, annuler ou différer l’exécution d’une commande,
et rend le système plus flexible et extensible.
    Le pattern Command répond à ce besoin en encapsulant une requête
sous forme d’objet. Il permet :
  — De découpler l’émetteur et le récepteur d’une commande.
  — D’enregistrer, annuler ou rejouer des actions.
  — D’implémenter facilement des piles d’annulation (Undo/Redo).
316                          CHAPITRE 5. LES PATRONS DE CONCEPTION
    Ce pattern est couramment utilisé dans les interfaces utilisateur (menus,
boutons, raccourcis clavier), les jeux vidéo (systèmes d’actions), ou encore
dans des architectures distribuées où des tâches doivent être mises en file
d’attente avant d’être exécutées.


5.14.1     Problème posé et justification du Command
    Prenons un système où une télécommande peut allumer ou éteindre
plusieurs appareils (TV, Lumières, Climatiseur).
    Une implémentation naïve de la télécommande pourrait ressembler à
ceci :
public class Telecommande {
    private Television tv ;
    private Lumiere lumiere ;

       public Telecommande ( Television tv , Lumiere lumiere )
           {
           this . tv = tv ;
           this . lumiere = lumiere ;
       }

       public void appuyerSurBouton ( String action ) {
           if ( action . equals ( " TV_ON " ) ) {
                tv . allumer () ;
           } else if ( action . equals ( " TV_OFF " ) ) {
                tv . eteindre () ;
           } else if ( action . equals ( " LUMIERE_ON " ) ) {
                lumiere . allumer () ;
           } else if ( action . equals ( " LUMIERE_OFF " ) ) {
                lumiere . eteindre () ;
           }
       }
}

      Les problèmes sont les suivants

    — Couplage fort : Telecommande doit connaître tous les appareils qu’elle
      contrôle.
5.14. LE PATTERN COMMAND                                                   317
    — Peu évolutif : Si on veut ajouter un nouvel appareil, il faut modifier la
      classe.
    — Impossible d’annuler une action : On ne peut pas enregistrer un his-
      torique des actions.
   Le pattern Command permet de résoudre ces problèmes en encapsulant
chaque action (Allumer, Éteindre) dans une classe distincte.

5.14.2     Implémentation du pattern Command
     L’implémentation suit plusieurs étapes (figuire 5.15) :
    — Définir une interface Command qui représente une action.
    — Créer plusieurs commandes concrètes (ConcreteCommand) qui implé-
      mentent cette interface.
    — Créer un Invoker (télécommande) qui stocke et exécute des com-
      mandes.
    — Créer des Receivers (appareils) qui exécutent réellement les actions.
     Définition de l’interface Command
public interface Command {
    void execute () ;
    void undo () ;
}

     Implémentation des Receivers (appareils contrôlés)
public class Television {
    public void allumer () {
        System . out . println ( " Télévision allumée . " ) ;
    }

       public void eteindre () {
           System . out . println ( " Télévision éteinte . " ) ;
       }
}

public class Lumiere {
318                 CHAPITRE 5. LES PATRONS DE CONCEPTION




      FIGURE 5.15 – Diagramme UML du pattern Command
5.14. LE PATTERN COMMAND                                         319
     public void allumer () {
         System . out . println ( " Lumière allumée . " ) ;
     }

     public void eteindre () {
         System . out . println ( " Lumière éteinte . " ) ;
     }
}

    Implémentation des ConcreteCommand (Commandes spécifiques)
public class AllumerTV implements Command {
    private Television tv ;

     public AllumerTV ( Television tv ) {
         this . tv = tv ;
     }

     @Override
     public void execute () {
         tv . allumer () ;
     }

     @Override
     public void undo () {
         tv . eteindre () ;
     }
}

public class EteindreTV implements Command {
    private Television tv ;

     public EteindreTV ( Television tv ) {
         this . tv = tv ;
     }

     @Override
     public void execute () {
         tv . eteindre () ;
     }
320                        CHAPITRE 5. LES PATRONS DE CONCEPTION
       @Override
       public void undo () {
           tv . allumer () ;
       }
}

public class AllumerLumiere implements Command {
    private Lumiere lumiere ;

       public AllumerLumiere ( Lumiere lumiere ) {
           this . lumiere = lumiere ;
       }

       @Override
       public void execute () {
           lumiere . allumer () ;
       }

       @Override
       public void undo () {
           lumiere . eteindre () ;
       }
}

      Implémentation du Invoker (Télécommande)
import java . util . Stack ;

public class Telecommande {
    private Command command ;
    private Stack < Command > historique = new Stack < >() ;

       public void setCommand ( Command command ) {
           this . command = command ;
       }

       public void appuyerSurBouton () {
           command . execute () ;
           historique . push ( command ) ; // Sauvegarde de l ’
              action pour undo
       }
5.14. LE PATTERN COMMAND                                                  321


     public void an nu l er D er ni e re C om m an de () {
         if (! historique . isEmpty () ) {
             Command derniereCommande = historique . pop ()
                 ;
             derniereCommande . undo () ;
         } else {
             System . out . println (" Aucune commande à
                 annuler .") ;
         }
     }
}

    Utilisation de Command dans le client
public class Application {
    public static void main ( String [] args ) {
        Television tv = new Television () ;
        Lumiere lumiere = new Lumiere () ;
        Telecommande telecommande = new Telecommande () ;

           Command allumerTV = new AllumerTV ( tv ) ;
           Command eteindreTV = new EteindreTV ( tv ) ;
           Command allumerLumiere = new AllumerLumiere (
              lumiere ) ;

           // Allumer la télévision
           telecommande . setCommand ( allumerTV ) ;
           telecommande . appuyerSurBouton () ;

           // Allumer la lumière
           telecommande . setCommand ( allumerLumiere ) ;
           telecommande . appuyerSurBouton () ;

           // Annuler la dernière commande
           telecommande . a n nu le r De r ni e re Co m ma n de () ; //
              Éteint la lumière
     }
}

    Sortie console :
322                          CHAPITRE 5. LES PATRONS DE CONCEPTION

Télévision allumée .
Lumière allumée .
Lumière éteinte . ( Undo )


5.14.3    Avantages du pattern Command
  — Découplage entre l’invoker (Telecommande) et le receiver (TV, Lumière).
  — Possibilité d’annuler une action (Undo) grâce à une pile d’historique.
  — Ajout facile de nouvelles commandes sans modifier la télécommande.
  — Exécution différée des commandes possible (ex. ajout dans une file
    d’attente).

5.14.4    Problèmes et controverses du pattern Command
     La complexité peut être accrue s’il y a trop de commandes. Si chaque
action doit être encapsulée dans une classe, le nombre de classes explose.
On peut alors utiliser des commandes anonymes (Lambda en Java 8+). On
peut aussi surcharger la mémoire si trop d’undo sont stockés. Il faut limiter la
taille de l’historique pour éviter une consommation excessive de mémoire.

5.14.5    Pattern Command et principes GRASP
  — Faible Couplage : Telecommande ne connaît pas les classes réelles (Te-
    levision, Lumiere).
  — Indirection : Les commandes jouent un rôle intermédiaire entre l’in-
    voker et le receiver.
  — Encapsulation des actions : Chaque action est autonome et réutili-
    sable.

5.14.6    Variante du pattern Command
   Dans certains systèmes, il peut être utile de ne pas exécuter immédiate-
ment une commande mais de la stocker pour lancer son exécution ultérieu-
rement. Une telle approche est utile pour :
5.14. LE PATTERN COMMAND                                                      323
    — Les tâches en arrière-plan (ex. impression différée, tâches planifiées).
    — Les systèmes distribués (ex. files de messages, exécution asynchrone).
    — Les moteurs de jeu (ex. enregistrement des actions pour un replay).
    — Implémentation d’une file d’attente de commandes
Au lieu d’exécuter une commande immédiatement, nous allons la mettre en
file d’attente (Queue) et l’exécuter plus tard.
     Ajout d’un gestionnaire de tâches différées (CommandQueue)
import java . util . LinkedList ;
import java . util . Queue ;

public class CommandQueue {
    private Queue < Command > file = new LinkedList < >() ;

       public void ajouterCommande ( Command commande ) {
           file . add ( commande ) ;
           System . out . println ( " Commande ajoutée en file d ’
              attente . " ) ;
       }

       public void e xe c u t e r P r o c h a i n e C o m m a n d e () {
           if (! file . isEmpty () ) {
               Command commande = file . poll () ;
               commande . execute () ;
           } else {
               System . out . println ( " Aucune commande en
                   attente . " ) ;
           }
       }

       public void e x e c u t e r T o u t e s L e s C o m m a n d e s () {
           while (! file . isEmpty () ) {
               file . poll () . execute () ;
           }
       }
}

     Utilisation dans le client avec exécution différée
324                              CHAPITRE 5. LES PATRONS DE CONCEPTION

public class Application {
    public static void main ( String [] args ) {
        Television tv = new Television () ;
        Lumiere lumiere = new Lumiere () ;
        CommandQueue fileAttente = new CommandQueue () ;

             Command allumerTV = new AllumerTV ( tv ) ;
             Command allumerLumiere = new AllumerLumiere (
                lumiere ) ;

             // Ajout des commandes à la file sans exécution
                 immédiate
             fileAttente . ajouterCommande ( allumerTV ) ;
             fileAttente . ajouterCommande ( allumerLumiere ) ;

             System . out . println ( " Exécution différée des
                commandes ... " ) ;
             fileAttente . e x e c u t e r T o u t e s L e s C o m m a n d e s () ;
       }
}

      Sortie console :
Commande ajoutée en file d ’ attente .
Commande ajoutée en file d ’ attente .
Exécution différée des commandes ...
Télévision allumée .
Lumière allumée

.

Avantages de cette variante
    — Permet d’exécuter les commandes plus tard sans bloquer l’applica-
      tion.
    — Stocke les commandes dans une file, ce qui est idéal pour le traitement
      en batch.
    — Système facilement adaptable aux architectures distribuées (ex. files
      de messages avec RabbitMQ, Kafka).
5.14. LE PATTERN COMMAND                                                                    325
5.14.7    Comment les LLM peuvent aider avec le pattern Command ?
Détection des structures conditionnelles compliquées et suggestion du
Command Un LLM peut analyser un code source et repérer les endroits
où des actions sont exécutées directement, suggérant une refactorisation
vers Command.
    Exemple de code problématique :
public class Application {
    public void executerAction ( String action ) {
        if ( action . equals ( " TV_ON " ) ) {
             new Television () . allumer () ;
        } else if ( action . equals ( " TV_OFF " ) ) {
             new Television () . eteindre () ;
        }
    }
}

   Suggestion du LLM :
  — Extraire chaque action dans une Command.
  — Créer une CommandQueue pour gérer les actions dynamiquement.

5.14.8    Génération automatique de commandes et d’un Invoker
   Un LLM peut générer une structure complète Command en fonction des
besoins de l’utilisateur.
   Prompt :

   Je veux implémenter un système de macros pour un logiciel de montage vidéo. Les
   actions possibles sont Couper, Coller, Ajouter un effet. Peux-tu utiliser le pattern
   Command pour gérer ça en Java ?


   Resultat :
   Gemini 2.0 Absolument ! Le pattern Command est un excellent choix pour gérer
   les macros dans votre logiciel de montage vidéo. Il permet d’encapsuler chaque
   action (couper, coller, ajouter un effet) en tant qu’objet, ce qui facilite la gestion
326                                CHAPITRE 5. LES PATRONS DE CONCEPTION

      des macros, l’annulation et la répétition.
      Voici une proposition d’implémentation en Java :
         1. Interface Commande :

             public interface Commande {
                 void executer () ;
                 void annuler () ;
             }

             Cette interface définit les méthodes executer() et annuler() que toutes les
             commandes devront implémenter.
         2. Commandes concrètes :
            Commande Couper :

             public class CommandeCouper implements
                Commande {
                 private MontageVideo montageVideo ;
                 private int debut ;
                 private int fin ;
                 private EtatMontage etatAvantCoupe ; //
                    Pour l ’ annulation

                   public CommandeCouper ( MontageVideo
                      montageVideo , int debut , int fin ) {
                       this . montageVideo = montageVideo ;
                       this . debut = debut ;
                       this . fin = fin ;
                   }

                   @Override
                   public void executer () {
                       etatAvantCoupe = montageVideo . getEtat
                          () ;
                       montageVideo . couper ( debut , fin ) ;
                   }

                   @Override
                   public void annuler () {
                       montageVideo . setEtat ( etatAvantCoupe ) ;
5.14. LE PATTERN COMMAND                                       327

             }
       }

       Commande Coller :

       public class CommandeColler implements
          Commande {
           private MontageVideo montageVideo ;
           private int position ;
           private Clip clip ;
           private EtatMontage etatAvantCollage ; //
              Pour l ’ annulation

             public CommandeColler ( MontageVideo
                montageVideo , int position , Clip clip
                ) {
                 this . montageVideo = montageVideo ;
                 this . position = position ;
                 this . clip = clip ;
             }

             @Override
             public void executer () {
                 etatAvantCollage = montageVideo .
                    getEtat () ;
                 montageVideo . coller ( position , clip ) ;
             }

             @Override
             public void annuler () {
                 montageVideo . setEtat ( etatAvantCollage
                    );
             }
       }

       Commande AjouterEffet :

       public class CommandeAjouterEffet implements
          Commande {
328                           CHAPITRE 5. LES PATRONS DE CONCEPTION

               private MontageVideo montageVideo ;
               private Effet effet ;
               private EtatMontage etatAvantEffet ; //
                  Pour l ’ annulation

               public CommandeAjouterEffet ( MontageVideo
                  montageVideo , Effet effet ) {
                   this . montageVideo = montageVideo ;
                   this . effet = effet ;
               }

               @Override
               public void executer () {
                   etatAvantEffet = montageVideo . getEtat
                      () ;
                   montageVideo . ajouterEffet ( effet ) ;
               }

               @Override
               public void annuler () {
                   montageVideo . setEtat ( etatAvantEffet ) ;
               }
         }

      3. Classe MontageVideo (le récepteur) :

         public class MontageVideo {
             private EtatMontage etat ;

               public void couper ( int debut , int fin ) {
                   // Logique de coupe
                   etat = new EtatMontage (/* état après
                      coupe */) ;
               }

               public void coller ( int position , Clip
                  clip ) {
                   // Logique de collage
5.14. LE PATTERN COMMAND                                     329

                     etat = new EtatMontage (/* état après
                        collage */) ;
               }

               public void ajouterEffet ( Effet effet ) {
                   // Logique d ’ ajout d ’ effet
                   etat = new EtatMontage (/* état après
                      ajout d ’ effet */) ;
               }

               public EtatMontage getEtat () {
                   return etat ;
               }

               public void setEtat ( EtatMontage etat ) {
                   this . etat = etat ;
               }
        }

     4. Classe Macro (l’invocateur) :


        public class Macro {
            private List < Commande > commandes = new
               ArrayList < >() ;

               public void ajouterCommande ( Commande
                  commande ) {
                   commandes . add ( commande ) ;
               }

               public void executerMacro () {
                   for ( Commande commande : commandes ) {
                       commande . executer () ;
                   }
               }

               public void annulerMacro () {
330                                CHAPITRE 5. LES PATRONS DE CONCEPTION

                            for ( int i = commandes . size () - 1; i
                               >= 0; i - -) {
                                commandes . get ( i ) . annuler () ;
                            }
                   }
            }

            Utilisation :

            public class Main {
                public static void main ( String [] args ) {
                    MontageVideo montageVideo = new
                       MontageVideo () ;
                    Macro macro = new Macro () ;

                            macro . ajouterCommande ( new
                               CommandeCouper ( montageVideo , 10 ,
                               20) ) ;
                            macro . ajouterCommande ( new
                               CommandeColler ( montageVideo , 15 ,
                               new Clip () ) ) ;
                            macro . ajouterCommande ( new
                               CommandeAjouterEffet ( montageVideo
                               , new Effet () ) ) ;

                            macro . executerMacro () ; // Exécute les
                                commandes de la macro

                            macro . annulerMacro () ; // Annule les
                               commandes de la macro
                   }
            }

      Avantages du pattern Command :
         — Encapsulation des actions : Chaque action est un objet, ce qui facilite la ma-
           nipulation et la gestion.
         — Historique et annulation : Possibilité d’enregistrer les commandes pour
           l’annulation et la répétition.
5.14. LE PATTERN COMMAND                                                             331

        — Flexibilité : Vous pouvez facilement ajouter de nouvelles commandes sans
          modifier le code existant.
        — N’oubliez pas d’adapter les classes Clip, Effet et EtatMontage à votre
          contexte spécifique.



Proposition d’un système Undo/Redo basé sur Command Un LLM peut
générer automatiquement un gestionnaire d’annulation (UndoManager) basé
sur Command.
    Génération automatique d’une pile d’annulation :
import java . util . Stack ;

public class UndoManager {
    private Stack < Command > historique = new Stack < >() ;

      public void executerCommande ( Command cmd ) {
          cmd . execute () ;
          historique . push ( cmd ) ;
      }

      public void a nn u le r De r ni er e Co m ma nd e () {
          if (! historique . isEmpty () ) {
              historique . pop () . undo () ;
          }
      }
}


5.14.9     Conclusion
     Le pattern Command est une solution élégante pour découpler un objet
qui déclenche une action de l’objet qui l’exécute. Il offre une grande flexibi-
lité en permettant :
    — Une exécution différée des commandes grâce à une file d’attente.
    — Une gestion d’Undo/Redo efficace via une pile d’historique.
    — Une architecture plus modulaire et extensible, où de nouvelles com-
      mandes peuvent être ajoutées sans modifier le code existant.
332                          CHAPITRE 5. LES PATRONS DE CONCEPTION
   Toutefois, il faut éviter de tomber dans l’excès. Si chaque action nécessite
une nouvelle classe, le code peut devenir inutilement complexe. Pour des
commandes simples, une approche basée sur des lambdas ou des classes
anonymes peut suffire.
   Avec l’aide des LLM et de l’IA, il devient plus simple de :
  — Identifier les endroits où Command pourrait être utilisé.
  — Générer automatiquement des classes Command, des Invokers et des
    UndoManagers.
  — Refactoriser un code existant pour le rendre plus flexible et mainte-
    nable.
    En combinant le pattern Command avec des techniques modernes (queues
de messages, traitements en asynchrone), on peut concevoir des systèmes
très robustes et scalables.


5.15     Le pattern Chain of Responsibility
    Dans de nombreuses applications, une requête peut être traitée par une
série d’objets sans que l’émetteur ait connaissance de quel objet spécifique
effectuera le traitement. Le pattern Chain of Responsibility (CoR) permet
d’implémenter ce mécanisme en chaînant plusieurs objets qui peuvent soit
traiter la requête, soit la transmettre au maillon suivant.
    Ce pattern est utilisé pour :
  — Éviter les longues structures conditionnelles (if-else) qui déterminent
    qui doit traiter une requête.
  — Assurer une délégation dynamique des responsabilités.
  — Faciliter l’ajout de nouveaux traitements sans modifier le code exis-
    tant.

5.15.1    Problème posé et justification du Chain of Responsibility
   Exemple : Un système de gestion des requêtes d’accès
   Imaginons une application qui vérifie si un utilisateur a les permissions
nécessaires pour effectuer une action.
5.15. LE PATTERN CHAIN OF RESPONSIBILITY                                      333
    Une implémentation naïve basée sur des if-else pourrait ressembler à
ceci :
public class GestionAcces {
    public void verifierAcces ( String role ) {
        if ( role . equals ( " Admin " ) ) {
             System . out . println ( " Accès total accordé . " ) ;
        } else if ( role . equals ( " Manager " ) ) {
             System . out . println ( " Accès limité accordé . " )
                ;
        } else if ( role . equals ( " Utilisateur " ) ) {
             System . out . println ( " Accès restreint accordé
                .");
        } else {
             System . out . println ( " Accès refusé . " ) ;
        }
    }
}

     Les problèmes à résoudre sont les suivants : le couplage est rigide. La
classe GestionAcces doit connaître toutes les règles de validation. Il est dif-
ficile d’ajouter de nouvelles règles. Il faut modifier cette classe à chaque ajout
d’un nouveau rôle. Le code est difficile à maintenir. Il devient peu modulaire
et difficile à tester.
     Le pattern Chain of Responsibility permet de résoudre ces problèmes en
découpant chaque validation en un maillon de la chaîne, où chaque objet
peut soit traiter la requête, soit la transmettre au suivant.

5.15.2    Implémentation du Chain of Responsibility
    L’implémentation suit plusieurs étapes (figure 5.16) :
  — Définir une classe Handler (maillon de la chaîne) qui contient une
    référence vers le prochain maillon.
  — Créer des classes concrètes (ConcreteHandler) qui traitent ou trans-
    mettent la requête.
  — Configurer la chaîne dynamiquement dans le client.
    Définition de l’interface Handler (chaînage des responsabilités)
334                        CHAPITRE 5. LES PATRONS DE CONCEPTION




      FIGURE 5.16 – Diagramme UML du pattern Chain of Responsibility


public abstract class Handler {
    protected Handler next ;

       public void setNext ( Handler next ) {
           this . next = next ;
       }

       public abstract void handleRequest ( String role ) ;
}

     Implémentation des ConcreteHandlers (chaque rôle gère une partie de
la requête)
public class AdminHandler extends Handler {
    @Override
    public void handleRequest ( String role ) {
        if ( role . equals ( " Admin " ) ) {
             System . out . println ( " Accès total accordé . " ) ;
        } else if ( next != null ) {
             next . handleRequest ( role ) ;
        }
    }
}
5.15. LE PATTERN CHAIN OF RESPONSIBILITY                       335


public class ManagerHandler extends Handler {
    @Override
    public void handleRequest ( String role ) {
        if ( role . equals ( " Manager " ) ) {
             System . out . println ( " Accès limité accordé . " )
                ;
        } else if ( next != null ) {
             next . handleRequest ( role ) ;
        }
    }
}

public class UtilisateurHandler extends Handler {
    @Override
    public void handleRequest ( String role ) {
        if ( role . equals ( " Utilisateur " ) ) {
             System . out . println ( " Accès restreint accordé
                .");
        } else if ( next != null ) {
             next . handleRequest ( role ) ;
        } else {
             System . out . println ( " Accès refusé . " ) ;
        }
    }
}

   Configuration dynamique de la chaîne dans le client
public class Application {
    public static void main ( String [] args ) {
        // Création des maillons de la chaîne
        Handler adminHandler = new AdminHandler () ;
        Handler managerHandler = new ManagerHandler () ;
        Handler userHandler = new UtilisateurHandler () ;

          // Définition de la chaîne
          adminHandler . setNext ( managerHandler ) ;
          managerHandler . setNext ( userHandler ) ;

          // Test avec différents rôles
336                          CHAPITRE 5. LES PATRONS DE CONCEPTION
             System . out . println ( " Test avec un Manager : " ) ;
             adminHandler . handleRequest ( " Manager " ) ;

             System . out . println ( " \ nTest avec un Utilisateur
                :");
             adminHandler . handleRequest ( " Utilisateur " ) ;

             System . out . println ( " \ nTest avec un invité
                inconnu : " ) ;
             adminHandler . handleRequest ( " Inconnu " ) ;
       }
}

      Sortie console :
Test avec un Manager :
Accès limité accordé .

Test avec un Utilisateur :
Accès restreint accordé .

Test avec un invité inconnu :
Accès refusé .


5.15.3      Avantages du Chain of Responsibility
    — Découplage entre l’émetteur et le processeur : handleRequest ne sait
      pas quel maillon final traitera la requête.
    — Facile à étendre : ajouter un nouveau traitement ne nécessite aucune
      modification des classes existantes.
    — Modularité accrue : chaque maillon gère uniquement son propre trai-
      tement.

5.15.4      Problèmes et controverses du Chain of Responsibility
    L’exécution est non garantie. Si aucun maillon ne traite la requête, elle
peut être perdue. On peut toujours ajouter un handler de fin pour gérer les
cas non pris en charge. Il peut être difficile de suivre l’exécution Puisque la
5.15. LE PATTERN CHAIN OF RESPONSIBILITY                                  337
requête transite dynamiquement, il peut être difficile de comprendre l’ordre
d’exécution. On peut toujours ajouter des logs détaillés pour suivre le che-
min suivi par une requête.


5.15.5   Comment les LLM peuvent aider avec Chain of Responsi-
         bility ?
Détection des structures if-else longues et suggestion du pattern Chain
of Responsibility Un LLM peut analyser un code et repérer les longues
conditions où plusieurs objets se succèdent pour traiter une requête.


Génération automatique d’une chaîne de responsabilités Un LLM peut
générer :
  — Une interface Handler pour gérer une requête.
  — Plusieurs ConcreteHandler qui traitent la requête ou la passent au
    suivant.
  — Un exemple de configuration dynamique où la chaîne est construite
    et utilisée dans le client.


5.15.6   Conclusion
    Le pattern Chain of Responsibility est idéal pour gérer des traitements
en cascade, notamment pour les systèmes de validation, de sécurité, ou de
gestion d’événements.
  — Il améliore l’évolutivité en permettant d’ajouter de nouveaux traite-
    ments sans modifier le code existant.
  — Il facilite le découplage des responsabilités et rend le système plus
    flexible.
  — Avec l’IA et les LLM, il devient plus facile de détecter les longs if-else
    et de suggérer une refactorisation avec ce pattern.
   En combinant Chain of Responsibility avec d’autres patterns (Factory,
Observer, etc.), on peut concevoir des systèmes puissants et évolutifs.
338                        CHAPITRE 5. LES PATRONS DE CONCEPTION
5.16     Le pattern Mediator
     Dans un système où plusieurs objets doivent interagir, il est courant de
les laisser communiquer directement entre eux. Cependant, lorsque le nombre
d’objets augmente, le couplage devient trop fort, ce qui complique la main-
tenance et l’évolutivité du système.
     Le pattern Mediator propose une solution en introduisant un objet in-
termédiaire (le médiateur) qui centralise et orchestre les interactions entre
les objets, évitant ainsi un couplage direct entre eux.
     Ce pattern est particulièrement utile dans les :
  — interfaces utilisateur complexes (ex. dialogue entre plusieurs compo-
    sants).
  — systèmes distribués (ex. gestion d’événements entre plusieurs services).
  — systèmes de messagerie (ex. chat entre utilisateurs sans connexion di-
    recte).


5.16.1   Problème posé et justification du Mediator
   Exemple : Un système de gestion de chat
   Imaginons un chat où plusieurs utilisateurs peuvent s’envoyer des mes-
sages. Une approche naïve consisterait à faire communiquer directement
chaque utilisateur avec les autres :
public class Utilisateur {
    private String nom ;

      public Utilisateur ( String nom ) {
          this . nom = nom ;
      }

      public void envoyerMessage ( Utilisateur destinataire
         , String message ) {
          destinataire . recevoirMessage ( this . nom , message )
             ;
      }
5.16. LE PATTERN MEDIATOR                                                  339
      public void recevoirMessage ( String expediteur ,
         String message ) {
          System . out . println ( expediteur + " à " + this .
             nom + " : " + message ) ;
      }
}

    Les problèmes sont les suivants : Le couplage est fort. Chaque utilisateur
doit connaître tous les autres pour envoyer un message. De plus,le système
est difficile à étendre. Si on veut ajouter une journalisation des messages, il
faut modifier tous les objets. La complexité est quadratique. Avec 𝑁 utilisa-
teurs, il faut gérer 𝑁 2 connexions possibles.
    Une solution est d’utiliser un Mediator qui gère la communication entre
les utilisateurs.


5.16.2     Implémentation du pattern Mediator
     L’implémentation suit plusieurs étapes (figure 5.17) :
    — Définir une interface Mediator qui coordonne les interactions.
    — Créer un ConcreteMediator qui centralise les échanges.
    — Créer des Colleagues (objets communicants) qui passent toutes leurs
      interactions via le médiateur.




            FIGURE 5.17 – Diagramme UML du pattern Mediator
340                          CHAPITRE 5. LES PATRONS DE CONCEPTION
      Définition de l’interface Mediator
public interface Mediator {
    void envoyerMessage ( String expediteur , String
       message , Utilisateur sender ) ;
    void ajouterUtilisateur ( Utilisateur utilisateur ) ;
}

      Implémentation du ConcreteMediator
import java . util . ArrayList ;
import java . util . List ;

public class ChatMediator implements Mediator {
    private List < Utilisateur > utilisateurs = new
       ArrayList < >() ;

       @Override
       public void ajouterUtilisateur ( Utilisateur
          utilisateur ) {
           utilisateurs . add ( utilisateur ) ;
       }

       @Override
       public void envoyerMessage ( String expediteur ,
          String message , Utilisateur sender ) {
           for ( Utilisateur u : utilisateurs ) {
               if ( u != sender ) { // Ne pas envoyer le
                   message à soi - même
                    u . recevoirMessage ( expediteur , message ) ;
               }
           }
       }
}

      Implémentation des Colleagues (Utilisateurs)
public class Utilisateur {
    private String nom ;
    private Mediator chat ;

       public Utilisateur ( String nom , Mediator chat ) {
5.16. LE PATTERN MEDIATOR                                      341
           this . nom = nom ;
           this . chat = chat ;
           chat . ajouterUtilisateur ( this ) ;
     }

     public void envoyerMessage ( String message ) {
         System . out . println ( nom + " envoie : " + message
            );
         chat . envoyerMessage ( nom , message , this ) ;
     }

     public void recevoirMessage ( String expediteur ,
        String message ) {
         System . out . println ( expediteur + " à " + this .
            nom + " : " + message ) ;
     }
}

    Utilisation du Mediator dans le client
public class Application {
    public static void main ( String [] args ) {
        Mediator chat = new ChatMediator () ;

           Utilisateur alice = new Utilisateur ( " Alice " ,
              chat ) ;
           Utilisateur bob = new Utilisateur ( " Bob " , chat ) ;
           Utilisateur charlie = new Utilisateur ( " Charlie "
              , chat ) ;

           alice . envoyerMessage ( " Salut tout le monde ! " ) ;
           bob . envoyerMessage ( " Salut Alice ! " ) ;
     }
}

    Sortie console :
Alice envoie : Salut tout le monde !
Alice à Bob : Salut tout le monde !
Alice à Charlie : Salut tout le monde !
Bob envoie : Salut Alice !
342                         CHAPITRE 5. LES PATRONS DE CONCEPTION
Bob à Alice : Salut Alice !
Bob à Charlie : Salut Alice !



5.16.3   Avantages du pattern Mediator
  — Faible couplage entre les objets communicants : l’instance utilisateur
    ne connaît que Mediator, et pas les autres instances d’utilisateur.
  — Facilite l’extension : on peut ajouter un logger, une modération ou un
    historique sans modifier les utilisateurs.
  — Centralisation des interactions : La logique de communication est concen-
    trée dans le Mediator.
  — Évolutivité : Si le nombre d’objets communicants augmente, la com-
    plexité reste maîtrisée (O(N) au lieu de O(Nš)).


5.16.4   Problèmes et controverses du pattern Mediator
   Le Mediator risque de devenir un "God Object". Si trop de logique est
ajoutée au Mediator, il peut devenir trop complexe et difficile à maintenir.
On peut alors le découper en plusieurs médiateurs spécialisés.
   La solution peut être aussi excessive pour des interactions simples. Si
seulement deux objets interagissent, un Mediator n’est pas nécessaire.


5.16.5   Comment les LLM peuvent aider avec le pattern Media-
         tor ?
Détection des dépendances cycliques entre objets Un LLM peut analy-
ser un code et repérer les classes qui interagissent directement entre elles,
suggérant une refactorisation avec Mediator.


Génération automatique d’un système basé sur Mediator Un LLM peut
générer une interface Mediator, une classe concrète, et des objets Colleague.
5.16. LE PATTERN MEDIATOR                                                                 343
   Prompt :

   Je développe un simulateur de trafic routier où plusieurs voitures doivent interagir
   avec des feux de circulation et des carrefours. Peux-tu proposer une implémenta-
   tion avec le pattern Mediator en Java ?


   Resultat :
   Claude 2.7 : Je vais vous proposer une implémentation du pattern Mediator pour
   votre simulateur de trafic routier en Java.


   // Interface Mediator
   public interface TrafficMediator {
       void registerCar ( Car car ) ;
       void registerTrafficLight ( TrafficLight
          trafficLight ) ;
       void notifyCarArrived ( Car car , Intersection
          intersection ) ;
       void n ot i f y T r a f f i c L i g h t C h a n g e d ( TrafficLight
          trafficLight , LightColor color ) ;
       boolean canCarCross ( Car car , Intersection
          intersection ) ;
   }

   // Implémentation concrète du Mediator
   public class TrafficControlSystem implements
      TrafficMediator {
       private List < Car > cars = new ArrayList < >() ;
       private Map < Intersection , List < TrafficLight > >
            t r a f f i c L i g h t s B y I n t e r s e c t i o n = new HashMap
          < >() ;
       private Map < Intersection , List < Car > >
          carsByIntersection = new HashMap < >() ;

          @Override
          public void registerCar ( Car car ) {
              cars . add ( car ) ;
              car . setMediator ( this ) ;
344                        CHAPITRE 5. LES PATRONS DE CONCEPTION

      }

      @Override
      public void registerTrafficLight ( TrafficLight
          trafficLight ) {
          Intersection intersection = trafficLight .
                getIntersection () ;
          if (! t r a f f i c L i g h t s B y I n t e r s e c t i o n .
                containsKey ( intersection ) ) {
                  t r a f f i c L i g h t s B y I n t e r s e c t i o n . put (
                        intersection , new ArrayList < >() ) ;
          }
          t r a f f i c L i g h t s B y I n t e r s e c t i o n . get (
                intersection ) . add ( trafficLight ) ;
          trafficLight . setMediator ( this ) ;
      }

      @Override
      public void notifyCarArrived ( Car car ,
         Intersection intersection ) {
          if (! carsByIntersection . containsKey (
              intersection ) ) {
               carsByIntersection . put ( intersection ,
                    new ArrayList < >() ) ;
          }
          ca rsByIntersection . get ( intersection ) . add (
              car ) ;
          System . out . println ( " Voiture " + car . getId
              () + " est arrivée à l ’ intersection "
              + intersection . getId () ) ;
      }

      @Override
      public void n ot i f y T r a f f i c L i g h t C h a n g e d (
         TrafficLight trafficLight , LightColor
         color ) {
          System . out . println ( " Feu de circulation "
             + trafficLight . getId () + " est passé
5.16. LE PATTERN MEDIATOR                                       345

                au " + color ) ;

            // Si le feu passe au vert , vérifier les
               voitures qui attendent
            if ( color == LightColor . GREEN ) {
                 Intersection intersection =
                    trafficLight . getIntersection () ;
                 Direction direction = trafficLight .
                    getDirection () ;

                if ( carsByIntersection . containsKey (
                   intersection ) ) {
                     List < Car > carsAtIntersection =
                        carsByIntersection . get (
                        intersection ) ;
                     Iterator < Car > iterator =
                        carsAtIntersection . iterator () ;

                     while ( iterator . hasNext () ) {
                         Car car = iterator . next () ;
                         if ( car . getCurrentDirection ()
                              == direction ) {
                              System . out . println ( "
                                  Voiture " + car . getId
                                  () + " peut maintenant
                                    traverser l ’
                                  intersection " +
                                  intersection . getId () ) ;
                              car . cross () ;
                              iterator . remove () ;
                         }
                     }
                }
            }
       }

       @Override
346                        CHAPITRE 5. LES PATRONS DE CONCEPTION

      public boolean canCarCross ( Car car ,
         Intersection intersection ) {
          Direction carDirection = car .
             getCurrentDirection () ;

          // Vérifier si tous les feux pour cette
             direction sont verts
          if ( t r a f f i c L i g h t s B y I n t e r s e c t i o n .
             containsKey ( intersection ) ) {
               for ( TrafficLight light :
                     t r a f f i c L i g h t s B y I n t e r s e c t i o n . get (
                     intersection ) ) {
                       if ( light . getDirection () ==
                             carDirection && light .
                             getCurrentColor () !=
                             LightColor . GREEN ) {
                               return false ;
                       }
               }
               return true ;
          }

          // S ’ il n ’y a pas de feux à cette
             intersection , utiliser les règles de
             priorité
          return checkPriorityRules ( car ,
             intersection ) ;
      }

      private boolean checkPriorityRules ( Car car ,
         Intersection intersection ) {
          // Implémentation de règles de priorité
             de base
          // Par exemple , priorité à droite
          if (! carsByIntersection . containsKey (
             intersection ) ) {
              return true ;
          }
5.16. LE PATTERN MEDIATOR                                   347


            Direction carDirection = car .
               getCurrentDirection () ;
            Direction rightDirection =
               getRightDirection ( carDirection ) ;

            for ( Car otherCar : carsByIntersection .
               get ( intersection ) ) {
                if ( otherCar . getCurrentDirection () ==
                      rightDirection ) {
                      return false ; // Une voiture
                         arrive de la droite , pas de
                         passage
                }
            }

            return true ;
       }

       private Direction getRightDirection ( Direction
           direction ) {
           switch ( direction ) {
               case NORTH : return Direction . EAST ;
               case EAST : return Direction . SOUTH ;
               case SOUTH : return Direction . WEST ;
               case WEST : return Direction . NORTH ;
               default : return null ;
           }
       }
   }

   // Énumération pour les directions
   public enum Direction {
       NORTH , SOUTH , EAST , WEST
   }

   // Énumération pour les couleurs des feux
   public enum LightColor {
348                      CHAPITRE 5. LES PATRONS DE CONCEPTION

          RED , YELLOW , GREEN
      }

      // Classe pour les carrefours
      public class Intersection {
          private int id ;

          public Intersection ( int id ) {
              this . id = id ;
          }

          public int getId () {
              return id ;
          }
      }

      // Interface Colleague
      public interface TrafficParticipant {
          void setMediator ( TrafficMediator mediator ) ;
      }

      // Classe concrète Car ( Colleague )
      public class Car implements TrafficParticipant {
          private int id ;
          private Direction currentDirection ;
          private Intersection currentIntersection ;
          private TrafficMediator mediator ;

          public Car ( int id , Direction initialDirection
             ) {
              this . id = id ;
              this . currentDirection = initialDirection ;
          }

          @Override
          public void setMediator ( TrafficMediator
             mediator ) {
              this . mediator = mediator ;
5.16. LE PATTERN MEDIATOR                                      349

       }

       public void approachIntersection ( Intersection
           intersection ) {
           this . currentIntersection = intersection ;
           mediator . notifyCarArrived ( this ,
              intersection ) ;

            if ( mediator . canCarCross ( this ,
               intersection ) ) {
                 cross () ;
            } else {
                 System . out . println ( " Voiture " + id +
                    " attend à l ’ intersection " +
                    intersection . getId () ) ;
            }
       }

       public void cross () {
           System . out . println ( " Voiture " + id + "
              traverse l ’ intersection " +
              currentIntersection . getId () ) ;
           // Logique pour traverser l intersection
       }

       public int getId () {
           return id ;
       }

       public Direction getCurrentDirection () {
           return currentDirection ;
       }

       public void setCurrentDirection ( Direction
          direction ) {
           this . currentDirection = direction ;
       }
   }
350                             CHAPITRE 5. LES PATRONS DE CONCEPTION


      // Classe concrète TrafficLight ( Colleague )
      public class TrafficLight implements
         Traffic Participant {
          private int id ;
          private Direction direction ;
          private Intersection intersection ;
          private LightColor currentColor ;
          private TrafficMediator mediator ;

          public TrafficLight ( int id , Direction
             direction , Intersection intersection ) {
              this . id = id ;
              this . direction = direction ;
              this . intersection = intersection ;
              this . currentColor = LightColor . RED ;
          }

          @Override
          public void setMediator ( TrafficMediator
             mediator ) {
              this . mediator = mediator ;
          }

          public void changeColor ( LightColor newColor )
             {
               this . currentColor = newColor ;
               mediator . n o t i f y T r a f f i c L i g h t C h a n ge d ( this ,
                  newColor ) ;
          }

          public int getId () {
              return id ;
          }

          public Direction getDirection () {
              return direction ;
          }
5.16. LE PATTERN MEDIATOR                                    351


       public Intersection getIntersection () {
           return intersection ;
       }

       public LightColor getCurrentColor () {
           return currentColor ;
       }
   }

   // Exemple d utilisation
   public class TrafficSimulator {
       public static void main ( String [] args ) {
           // Créer le médiateur
           TrafficMediator mediator = new
              TrafficControlSystem () ;

            // Créer des intersections
            Intersection intersection1 = new
               Intersection (1) ;

            // Créer des feux de circulation
            TrafficLight lightNorth = new
               TrafficLight (1 , Direction . NORTH ,
               intersection1 ) ;
            TrafficLight lightSouth = new
               TrafficLight (2 , Direction . SOUTH ,
               intersection1 ) ;
            TrafficLight lightEast = new TrafficLight
               (3 , Direction . EAST , intersection1 ) ;
            TrafficLight lightWest = new TrafficLight
               (4 , Direction . WEST , intersection1 ) ;

            // Enregistrer les feux auprès du
               médiateur
            mediator . registerTrafficLight ( lightNorth )
               ;
352                                 CHAPITRE 5. LES PATRONS DE CONCEPTION

                   mediator . registerTrafficLight ( lightSouth )
                      ;
                   mediator . registerTrafficLight ( lightEast ) ;
                   mediator . registerTrafficLight ( lightWest ) ;

                   // Créer des voitures
                   Car car1 = new Car (1 , Direction . NORTH ) ;
                   Car car2 = new Car (2 , Direction . EAST ) ;

                   // Enregistrer les voitures auprès du
                      médiateur
                   mediator . registerCar ( car1 ) ;
                   mediator . registerCar ( car2 ) ;

                   // Simuler un changement de feu
                   lightNorth . changeColor ( LightColor . GREEN ) ;
                   lightSouth . changeColor ( LightColor . GREEN ) ;

                   // Simuler l arrivée de voitures à l
                      intersection
                   car1 . approachIntersection ( intersection1 ) ;
                   car2 . approachIntersection ( intersection1 ) ;

                   // Changer les feux
                   lightNorth . changeColor ( LightColor . RED ) ;
                   lightSouth . changeColor ( LightColor . RED ) ;
                   lightEast . changeColor ( LightColor . GREEN ) ;
                   lightWest . changeColor ( LightColor . GREEN ) ;
            }
      }

      Cette implémentation du pattern Mediator pour votre simulateur de trafic routier
      comporte les éléments suivants :
          1. TrafficMediator - L’interface Mediator qui définit les méthodes de commu-
             nication entre les composants
          2. TrafficControlSystem - L’implémentation concrète du Mediator qui gère
             toutes les interactions
          3. TrafficParticipant - L’interface Colleague que tous les participants au trafic
5.16. LE PATTERN MEDIATOR                                                                  353

            implémentent
         4. Car et TrafficLight - Les classes concrètes Colleague qui communiquent via
            le Mediator
   Le pattern Mediator est particulièrement adapté dans ce contexte car :
      — Il centralise la logique de communication complexe entre les voitures et les
        feux de circulation
      — Il évite que les voitures et les feux ne se communiquent directement entre
        eux
      — Il facilite l’ajout de nouvelles règles de trafic ou de nouveaux types de parti-
        cipants
   Dans cet exemple, le médiateur :
      — Suit les voitures à chaque intersection
      — Vérifie si une voiture peut traverser une intersection en fonction des feux
      — Implémente des règles de priorité basiques (priorité à droite)
      — Notifie les voitures lorsque les feux changent
   Vous pouvez étendre ce système en ajoutant :
      — D’autres types de participants (piétons, vélos, etc.)
      — Des règles de trafic plus complexes
      — Des statistiques sur les embouteillages
      — Des algorithmes d’optimisation du trafic
   Avez-vous des questions ou souhaitez-vous des modifications spécifiques à cette
   implémentation ?



5.16.6     Conclusion
    Le pattern Mediator est une excellente solution pour gérer des interac-
tions complexes tout en réduisant le couplage entre objets. On peut trouver
différentes mise en oeuvre de Mediator, fonctionnant avec des évènements
asynchrones, avec un broker, avec un bus de commandes (les messages sont
des commandes), sous forme de stateful mediator.
  — Il améliore l’organisation du code en centralisant la logique de com-
    munication.
  — Il permet d’ajouter facilement de nouveaux objets sans modifier le sys-
    tème existant.
354                           CHAPITRE 5. LES PATRONS DE CONCEPTION
  — Avec l’IA et les LLM, il devient plus simple de réécrire du code com-
    plexe avec Mediator et d’automatiser la génération des classes néces-
    saires.


5.17       Le pattern Memento
   Dans certaines applications, il est essentiel de pouvoir restaurer un état
antérieur d’un objet, notamment pour permettre :
  — L’annulation (Undo/Redo) d’actions dans une interface utilisateur ou
    un éditeur de texte.
  — La gestion des états successifs dans un jeu vidéo ou une simulation.
  — La reprise après une panne dans un système critique.
    Le pattern Memento permet de capturer l’état interne d’un objet, de le
stocker sans enfreindre l’encapsulation, puis de le restaurer plus tard si né-
cessaire.

5.17.1      Problème posé et justification du Memento
    Imaginons un éditeur de texte où l’utilisateur peut écrire, supprimer du
texte et revenir en arrière (Undo). Une implémentation naïve de l’Undo pour-
rait stocker chaque version du texte dans une liste, mais cela enfreint l’en-
capsulation et ne permet pas toujours de restaurer correctement d’autres
propriétés de l’objet (ex. mise en forme, curseur).
    Le pattern Memento apporte la solution suivante : L’éditeur (Originator)
capture son état sous forme d’un Memento. Les états sont stockés dans un
Caretaker (gestionnaire d’historique). Lorsque l’utilisateur annule (Undo),
l’éditeur récupère son dernier état sauvegardé.

5.17.2      Implémentation du Memento
      L’implémentation suit plusieurs étapes (figure 5.18) :
  — Définir une classe Memento pour encapsuler l’état de l’Originator.
  — Créer un Originator qui crée et restaure des Memento.
5.17. LE PATTERN MEMENTO                                                 355
    — Créer un Caretaker qui gère la liste des Memento et contrôle Undo/-
      Redo.




            FIGURE 5.18 – Diagramme UML du pattern Memento

     Définition de la classe Memento
public class Memento {
    private final String state ;

      public Memento ( String state ) {
          this . state = state ;
      }

      public String getState () {
          return state ;
      }
}

     Implémentation de l’Originator (Objet dont l’état est sauvegardé)
public class EditeurTexte {
    private String contenu ;

      public void setTexte ( String texte ) {
          this . contenu = texte ;
356                           CHAPITRE 5. LES PATRONS DE CONCEPTION
             System . out . println ( " Texte actuel : " + contenu )
                ;
       }

       public Memento sauvegarder () {
           System . out . println ( " Sauvegarde de l ’ état ... " ) ;
           return new Memento ( contenu ) ;
       }

       public void restaurer ( Memento memento ) {
           this . contenu = memento . getState () ;
           System . out . println ( " Restauration de l ’ état : "
              + contenu ) ;
       }
}

    Implémentation du Caretaker (Gestionnaire d’historique des Memen-
tos)
import java . util . Stack ;

public class Ges ti on na ire Hi st ori qu e {
    private Stack < Memento > historique = new Stack < >() ;

       public void sauvegarder ( Memento memento ) {
           historique . push ( memento ) ;
       }

       public Memento annuler () {
           if (! historique . isEmpty () ) {
               return historique . pop () ;
           }
           return null ;
       }
}

      Utilisation du Memento dans le client
public class Application {
    public static void main ( String [] args ) {
        EditeurTexte editeur = new EditeurTexte () ;
5.17. LE PATTERN MEMENTO                                                 357
            Ges ti on nai re Hi st ori qu e historique = new
                Ges ti on na ire Hi st ori qu e () ;

            editeur . setTexte ( " Première version . " ) ;
            historique . sauvegarder ( editeur . sauvegarder () ) ;

            editeur . setTexte ( " Deuxième version . " ) ;
            historique . sauvegarder ( editeur . sauvegarder () ) ;

            editeur . setTexte ( " Troisième version . " ) ;

            System . out . println ( " \ nAnnulation ... " ) ;
            editeur . restaurer ( historique . annuler () ) ;

            System . out . println ( " \ nAnnulation ... " ) ;
            editeur . restaurer ( historique . annuler () ) ;
       }
}

     Sortie console :
Texte actuel : Première version .
Sauvegarde de l ’ état ...
Texte actuel : Deuxième version .
Sauvegarde de l ’ état ...
Texte actuel : Troisième version .

Annulation ...
Restauration de l ’ état : Deuxième version .

Annulation ...
Restauration de l ’ état : Première version .


5.17.3     Avantages du Memento
    — Encapsulation respectée : L’état de l’objet est sauvegardé sans exposer
      ses détails internes.
    — Undo/Redo efficace : Permet de revenir à un état précédent en toute
      simplicité.
358                                CHAPITRE 5. LES PATRONS DE CONCEPTION
  — Séparation des préoccupations : Originator gère son état, Caretaker
    gère l’historique.
  — Flexibilité : Peut être appliqué à des objets complexes (ex. état d’un
    jeu, configuration d’un logiciel).


5.17.4      Problèmes et controverses du Memento
     Le pattern peut entraîner une surcharge en mémoire s’il y a trop de sau-
vegardes. Chaque sauvegarde stocke un instantané complet de l’objet, ce qui
peut consommer beaucoup de mémoire. On peut toujours limiter le nombre
de Memento (ex. ne stocker que les 10 derniers états).
     Le pattern est difficile à appliquer aux objets volumineux. Si un objet
contient de nombreuses dépendances, la capture d’état devient coûteuse.
Il reste possible d’utiliser une approche différentielle (sauvegarder unique-
ment les changements).


5.17.5      Comment les LLM peuvent aider avec Memento ?
Détection des structures Undo/Redo mal conçues Un LLM peut analy-
ser un projet et repérer un Undo basé sur une liste modifiable au lieu d’un
objet encapsulé, suggérant une refactorisation avec Memento.


Génération automatique d’un système de Memento Un LLM peut géné-
rer :
  — Une classe Memento encapsulant l’état.
  — Une classe Originator qui sauvegarde et restaure ses états.
  — Un Caretaker qui gère un historique des Memento.

      Prompt :

      Je développe un logiciel de dessin où l’utilisateur peut annuler ses modifications
      (Undo/Redo). Peux-tu proposer une implémentation en Java avec le pattern Me-
      mento ?
5.17. LE PATTERN MEMENTO                                                                    359
   Resultat :
   Absolument ! Le pattern Memento est parfait pour implémenter un système Un-
   do/Redo dans votre logiciel de dessin. Il permet de sauvegarder et de restaurer l’état
   de votre dessin à différents moments.
   Voici une proposition d’implémentation en Java :
       1. Classe Memento (l’instantané de l’état du dessin) :


          public class MementoDessin {
              private EtatDessin etat ;

                 public MementoDessin ( EtatDessin etat ) {
                     this . etat = etat ;
                 }

                 public EtatDessin getEtatSauvegarde () {
                     return etat ;
                 }
          }

          La classe MementoDessin encapsule l’état du dessin à un moment donné.
          Elle ne dévoile pas les détails internes de l’état.
       2. Classe Originateur (le dessin) :

          public class Dessin {
              private EtatDessin etat ;

                 public void modifier ( Forme forme ) {
                     // Logique pour modifier le dessin
                     etat . ajouterForme ( forme ) ;
                 }

                 public MementoDessin sauvegarderEtat () {
                     return new MementoDessin ( etat . clone ()
                        ) ; // Clonage pour éviter les
                        modifications externes
                 }
360                            CHAPITRE 5. LES PATRONS DE CONCEPTION

               public void restaurerEtat ( MementoDessin
                  memento ) {
                   this . etat = memento . getEtatSauvegarde
                      () ;
               }
         }

         La classe Dessin est l’origine des changements d’état. Elle crée des objets
         MementoDessin pour sauvegarder son état et utilise ces objets pour restau-
         rer son état.
      3. Classe Gardien (l’historique des états) :
         public class HistoriqueDessin {
             private List < MementoDessin > mementos =
                new ArrayList < >() ;
             private int etatCourant = -1;

               public void sauvegarderEtat ( MementoDessin
                   memento ) {
                   mementos . add ( memento ) ;
                   etatCourant ++;
               }

               public MementoDessin annuler () {
                   if ( etatCourant > 0) {
                        etatCourant - -;
                        return mementos . get ( etatCourant ) ;
                   }
                   return null ;
               }

               public MementoDessin refaire () {
                   if ( etatCourant < mementos . size () -
                      1) {
                        etatCourant ++;
                        return mementos . get ( etatCourant ) ;
                   }
                   return null ;
               }
5.17. LE PATTERN MEMENTO                                                                361

        }

        La classe HistoriqueDessin gère l’historique des états du dessin. Elle permet
        de sauvegarder les états, d’annuler et de refaire les modifications.
        Utilisation :
        public class Main {
            public static void main ( String [] args ) {
                Dessin dessin = new Dessin () ;
                HistoriqueDessin historique = new
                   HistoriqueDessin () ;

                      // Modifications du dessin
                      dessin . modifier ( new Cercle () ) ;
                      historique . sauvegarderEtat ( dessin .
                         sauvegarderEtat () ) ;

                      dessin . modifier ( new Rectangle () ) ;
                      historique . sauvegarderEtat ( dessin .
                         sauvegarderEtat () ) ;

                      // Annulation d ’ une modification
                      dessin . restaurerEtat ( historique .
                         annuler () ) ;

                      // Refaire une modification
                      dessin . restaurerEtat ( historique .
                         refaire () ) ;
               }
        }


   Avantages du pattern Memento :
     — Encapsulation : L’état interne du dessin est encapsulé dans les objets Me-
       mentoDessin, ce qui protège son intégrité.
     — Gestion centralisée de l’historique : La classe HistoriqueDessin centralise la
       gestion de l’historique, ce qui facilite l’annulation et la répétition.
     — Flexibilité : Vous pouvez facilement ajouter de nouvelles fonctionnalités à
       votre dessin sans modifier les classes MementoDessin et HistoriqueDessin.
362                                CHAPITRE 5. LES PATRONS DE CONCEPTION

         — Remarques importantes :
      Les classes EtatDessin et Forme sont des exemples simples. Vous devrez les adap-
      ter à votre contexte spécifique. Le clonage de l’état dans la méthode sauvegarde-
      rEtat() est crucial pour éviter les modifications externes. Vous pouvez adapter la
      classe HistoriqueDessin pour gérer une taille maximale d’historique ou d’autres
      fonctionnalités spécifiques.



5.17.6      Conclusion
    Le pattern Memento est un outil puissant pour gérer l’évolution d’un état
et permettre de revenir en arrière. Il est indispensable dans les éditeurs de
texte, jeux vidéo et systèmes critiques nécessitant une restauration fiable.

  — Il permet une gestion propre de l’état, en respectant l’encapsulation.
  — Il est particulièrement utile pour Undo/Redo et systèmes transaction-
    nels.
  — Avec l’IA et les LLM, il devient plus simple d’intégrer un historique ro-
    buste et d’optimiser la gestion des états.


5.18        Le pattern Visitor
    Dans un système où plusieurs objets de types différents doivent être trai-
tés de manière spécifique sans modifier leur structure, le pattern Visitor est
une solution élégante. Ce pattern permet de séparer les algorithmes des ob-
jets sur lesquels ils opèrent, en déportant la logique de traitement dans une
classe externe (Visitor) qui "visite" les objets pour appliquer son comporte-
ment. Voilà quelques cas d’usage typiques :

  — Parcours d’une structure complexe (ex. arbres syntaxiques, documents
    XML, fichiers JSON).
  — Ajout de nouveaux traitements sans modifier les classes existantes.
  — Séparation des responsabilités entre la structure des données et les
    opérations qui les manipulent.
5.18. LE PATTERN VISITOR                                               363
5.18.1   Problème posé et justification du Visitor
    Imaginons une application qui gère différents types de documents (Texte,
Image, PDF). Chaque document peut être imprimé, converti en PDF, ou com-
pressé. Une approche naïve consisterait à ajouter ces méthodes dans chaque
classe :
public class DocumentTexte {
    public void imprimer () { /* ... */ }
    public void convertirPDF () { /* ... */ }
}

public class DocumentImage {
    public void imprimer () { /* ... */ }
    public void convertirPDF () { /* ... */ }
}

   Les problèmes sont les suivant :
  — couplage fort : Chaque classe doit connaître toutes les opérations.
  — difficulté à ajouter de nouvelles opérations : Pour ajouter une com-
    pression, il faut modifier toutes les classes.
  — violation du principe Ouvert/Fermé (OCP) : Les classes doivent être
    modifiées à chaque nouvelle opération.
   Avec le pattern Visitor, on déplace les opérations dans un objet externe
(Visitor). Chaque type de document accepte un Visitor, qui applique la
bonne logique.

5.18.2   Implémentation du pattern Visitor
   L’implémentation suit plusieurs étapes (figure 5.19) :
  — Définir une interface Element que chaque type d’objet va implémen-
    ter.
  — Définir une interface Visitor qui regroupe les différentes opérations.
  — Créer des classes concrètes (ConcreteVisitor) qui implémentent le
    traitement spécifique.
  — Permettre à chaque Element d’être "visité" par un Visitor.
364                 CHAPITRE 5. LES PATRONS DE CONCEPTION




      FIGURE 5.19 – Diagramme UML du pattern Visitor
5.18. LE PATTERN VISITOR                                                365
    Définition de l’interface Element (éléments visitables)
public interface Document {
    void accept ( Visitor visitor ) ;
}

    Implémentation des documents (ConcreteElement)
public class DocumentTexte implements Document {
    private String contenu = " Contenu texte " ;

     @Override
     public void accept ( Visitor visitor ) {
         visitor . visitDocumentTexte ( this ) ;
     }

     public String getContenu () {
         return contenu ;
     }
}

public class DocumentImage implements Document {
    private String cheminFichier = " image . jpg " ;

     @Override
     public void accept ( Visitor visitor ) {
         visitor . visitDocumentImage ( this ) ;
     }

     public String getCheminFichier () {
         return cheminFichier ;
     }
}

    Définition de l’interface Visitor (opérations possibles sur les documents)
public interface Visitor {
    void visitDocumentTexte ( DocumentTexte doc ) ;
    void visitDocumentImage ( DocumentImage doc ) ;
}

    Implémentation des visiteurs (ConcreteVisitor)
366                           CHAPITRE 5. LES PATRONS DE CONCEPTION

public class ImpressionVisitor implements Visitor {
    @Override
    public void visitDocumentTexte ( DocumentTexte doc ) {
        System . out . println ( " Impression du texte : " +
           doc . getContenu () ) ;
    }

       @Override
       public void visitDocumentImage ( DocumentImage doc ) {
           System . out . println ( " Impression de l ’ image : " +
               doc . getCheminFichier () ) ;
       }
}

public class ConversionPDFVisitor implements Visitor {
    @Override
    public void visitDocumentTexte ( DocumentTexte doc ) {
        System . out . println ( " Conversion du texte en PDF
           ... " ) ;
    }

       @Override
       public void visitDocumentImage ( DocumentImage doc ) {
           System . out . println ( " Conversion de l ’ image en
              PDF ... " ) ;
       }
}

      Utilisation du Visitor dans le client
import java . util . Arrays ;
import java . util . List ;

public class Application {
    public static void main ( String [] args ) {
        List < Document > documents = Arrays . asList ( new
           DocumentTexte () , new DocumentImage () ) ;

             Visitor impression = new ImpressionVisitor () ;
             Visitor conversionPDF = new
5.18. LE PATTERN VISITOR                                                 367
                 ConversionPDFVisitor () ;

            System . out . println ( " === Impression des
               documents === " ) ;
            for ( Document doc : documents ) {
                doc . accept ( impression ) ;
            }

            System . out . println ( " \ n === Conversion des
               documents en PDF === " ) ;
            for ( Document doc : documents ) {
                doc . accept ( conversionPDF ) ;
            }
       }
}


     Sortie console :

=== Impression des documents ===
Impression du texte : Contenu texte
Impression de l ’ image : image . jpg

=== Conversion des documents en PDF ===
Conversion du texte en PDF ...
Conversion de l ’ image en PDF ...




5.18.3     Avantages du pattern Visitor

    — Ajout facile de nouvelles opérations : ajouter un nouveau Visitor ne
      nécessite pas de modifier les classes existantes.

    — Séparation des préoccupations : Visitor contient la logique métier,
      et Element se concentre sur ses données.

    — Facilite le traitement des structures complexes : Idéal pour les arbres
      syntaxiques, documents, bases de données.
368                               CHAPITRE 5. LES PATRONS DE CONCEPTION
5.18.4      Problèmes et controverses du Visitor
    Il peut être difficile à étendre avec de nouveaux types d’éléments. Ajouter
un nouveau Document nécessite de modifier tous les Visitor existants. Il
est cependant possible d’utiliser le double dispatch pour éviter de modifier
tous les visiteurs. La mise en oeuvre du pattern peut aussi rendre le code plus
complexe que nécessaire Si l’application ne change pas souvent, il peut être
plus simple de stocker directement les méthodes dans chaque Element.


5.18.5      Comment les LLM peuvent aider avec Visitor ?
Détection de longues structures if-else pour appliquer des traitements
différents Un LLM peut analyser un projet et repérer des if-else appliquant
des traitements spécifiques à chaque classe, suggérant une refactorisation
avec Visitor.


5.18.6      Génération automatique d’un système basé sur Visitor
      Un LLM peut générer :
  — Une interface Visitor définissant les méthodes.
  — Plusieurs visiteurs (ConcreteVisitor) pour divers traitements.
  — Une interface Element avec ses implémentations (ConcreteElement).

      Prompt :

      J’ai une application qui gère des formes (Cercle, Rectangle). Chaque forme peut
      être dessinée, exportée en SVG ou sérialisée en JSON. Peux-tu utiliser le pattern
      Visitor en Java pour gérer ces traitements ?


      Le résultat pour ce prompt se trouve en annexe F.


5.18.7      Conclusion
   Le pattern Visitor est une excellente solution pour séparer les opérations
des objets sur lesquels elles s’appliquent.
5.19. LE PATTERN INTERPRETER                                                 369
  — Il permet d’ajouter des traitements facilement sans modifier la struc-
    ture des objets.
  — Il est idéal pour les traitements sur des collections hétérogènes (ex.
    fichiers, formes, composants UI).
  — Avec l’IA et les LLM, il devient plus simple d’analyser un projet et de
    suggérer son refactoring en Visitor.


5.19     Le pattern Interpreter
   Dans certaines applications, il est nécessaire de traduire et d’évaluer des
expressions en fonction d’une syntaxe définie. Le pattern Interpreter est conçu
pour analyser, interpréter et exécuter des expressions sous forme d’un lan-
gage spécifique (DSL Domain Specific Language).
   Ce pattern permet de :
  — Représenter une grammaire sous forme d’un ensemble de classes.
  — Faciliter l’évaluation et la manipulation d’expressions structurées.
  — Éviter l’utilisation excessive de if-else pour parser et exécuter une
    logique de calcul.

5.19.1    Problème posé et justification du Interpreter
    Exemple : Une mini-calculatrice pour expressions arithmétiques
    Imaginons un programme capable d’évaluer des expressions comme :
    (5 + 3) − 2
    Une implémentation naïve pourrait utiliser un switch ou des if-else, mais
cela ne serait pas extensible pour ajouter d’autres opérateurs (*, /, sin, etc.).
    Avec le pattern Interpreter :
  — on modélise chaque type d’expression (Addition, Soustraction, Nombre)
    sous forme de classes.
  — Un Context stocke les variables et valeurs associées.
  — Chaque expression implémente une méthode interpreter(Context)
    pour renvoyer un résultat.
370                           CHAPITRE 5. LES PATRONS DE CONCEPTION




            FIGURE 5.20 – Diagramme UML du pattern Interpreter


5.19.2      Implémentation du pattern Interpreter
      L’implémentation suit plusieurs étapes (figure 5.20) :
  — définir une interface Expression qui représente toutes les expressions
    possibles.
  — créer des classes concrètes (ConcreteExpression) pour chaque type
    d’opération (ex. Nombre, Addition, Soustraction).
  — utiliser un Context qui stocke des variables et les valeurs associées.
      Définition de l’interface Expression (expression interprétable)
public interface Expression {
    int interpreter () ;
}

      Implémentation des expressions (ConcreteExpression)
public class Nombre implements Expression {
    private int valeur ;

        public Nombre ( int valeur ) {
5.19. LE PATTERN INTERPRETER                           371
         this . valeur = valeur ;
    }

    @Override
    public int interpreter () {
        return valeur ;
    }
}

public class Addition implements Expression {
    private Expression gauche , droite ;

    public Addition ( Expression gauche , Expression
       droite ) {
        this . gauche = gauche ;
        this . droite = droite ;
    }

    @Override
    public int interpreter () {
        return gauche . interpreter () + droite .
           interpreter () ;
    }
}

public class Soustraction implements Expression {
    private Expression gauche , droite ;

    public Soustraction ( Expression gauche , Expression
       droite ) {
        this . gauche = gauche ;
        this . droite = droite ;
    }

    @Override
    public int interpreter () {
        return gauche . interpreter () - droite .
           interpreter () ;
    }
}
372                            CHAPITRE 5. LES PATRONS DE CONCEPTION


      Utilisation du Interpreter dans le client
public class Application {
    public static void main ( String [] args ) {
        // Expression : (5 + 3) - 2
        Expression expression = new Soustraction (
            new Addition ( new Nombre (5) , new Nombre (3) ) ,
            new Nombre (2)
        );

             System . out . println ( " Résultat : " + expression .
                interpreter () ) ; // 6
       }
}

      Sortie console :
Résultat : 6



5.19.3      Avantages du pattern Interpreter
    — Modularité et extensibilité : ajouter un nouvel opérateur (Multiplication,
      Division) ne casse pas le code existant.
    — Respect du principe Ouvert/Fermé (OCP) : la grammaire peut évoluer
      sans modifier les anciennes classes.
    — Facilite la gestion des langages spécifiques (DSL) : idéal pour interpré-
      ter expressions SQL, formules mathématiques, règles métier.


5.19.4      Problèmes et controverses du pattern Interpreter
   Il peut y avoir des problèmes de surcharge mémoire et de performance.
Chaque expression est un objet, ce qui peut devenir coûteux si la structure
devient très grande. On peut optimiser avec un arbre de syntaxe abstraite
(AST). Le pattern est difficile à appliquer aux langages complexes. Si le lan-
gage est trop avancé, il vaut mieux utiliser un parser dédié (ex. ANTLR, YACC).
5.19. LE PATTERN INTERPRETER                                                           373
5.19.5    Comment les LLM peuvent aider avec le pattern Interpre-
          ter ?
Détection des expressions mal structurées Un LLM peut analyser un pro-
jet et détecter des évaluations d’expressions réalisées avec de longs if-else,
suggérant une refactorisation avec Interpreter.

Génération automatique d’un DSL avec Interpreter Un LLM peut géné-
rer :
   — Une interface Expression.
   — Plusieurs classes ConcreteExpression (Addition, Soustraction, Multi-
      plication).
   — Une construction dynamique d’expressions à partir d’une chaîne d’en-
      trée.
   —
    Prompt :

    Je développe un moteur de règles où les utilisateurs définissent des expressions
    booléennes comme (A ou B) ET NON C. Peux-tu utiliser le pattern Interpreter en
    Java pour analyser et exécuter ces expressions ?


   Le résultat pour ce prompt dont le code est très long est disponible en
annexe E

5.19.6    Variantes du pattern Interpreter
    il est possible de mettre en oeuvre de nombreuses variantes du pattern
Interpreter.

Interpreter avec gestion de variables Ajout d’un Context stockant les va-
leurs des variables (x = 5, y = 3). Utilisation d’un dictionnaire (Map) pour éva-
luer dynamiquement les variables.

Interpreter optimisé avec AST (Abstract Syntax Tree) Construction d’un
arbre de syntaxe permettant d’évaluer une expression plus efficacement.
374                          CHAPITRE 5. LES PATRONS DE CONCEPTION
Combinaison avec le pattern Visitor Si les expressions sont complexes,
Visitor peut être utilisé pour traduire ou optimiser une expression.


5.19.7    Conclusion
   Le pattern Interpreter est un excellent choix pour analyser et exécuter
des expressions structurées dans un langage défini.

  — Il est utile pour les moteurs de règles, DSL, et calculatrices embar-
    quées.
  — Il respecte les principes SOLID, facilitant l’extension du langage.
  — Avec l’IA et les LLM, il devient plus simple de créer des interpréteurs
    robustes et performants.


5.20     Le pattern Flyweight
    Dans certaines applications, il est crucial d’optimiser l’utilisation de la
mémoire lorsque de nombreux objets partagent des données similaires. Le
pattern Flyweight permet de réduire la duplication des objets en partageant
les parties immuables d’un objet entre plusieurs instances.
    Ce pattern est particulièrement utile lorsque :
  — Un grand nombre d’objets similaires doivent être instanciés.
  — Certains attributs sont identiques entre plusieurs objets et peuvent
    être partagés.
  — L’optimisation de la mémoire est une priorité (ex. jeux vidéo, éditeurs
    graphiques, traitement de texte).


5.20.1    Problème posé et justification du Flyweight
    Dans un éditeur de texte, chaque caractère (lettre, chiffre, symbole) est
affiché des milliers de fois dans un document. Une implémentation naïve
stockerait chaque caractère comme un objet distinct, ce qui consommerait
énormément de mémoire :
5.20. LE PATTERN FLYWEIGHT                                              375

public class Caractere {
    private char valeur ;
    private String police ;
    private int taille ;
}

   Cela pose plusieurs problèmes :
  — une multiplication des objets identiques : chaque lettre "A" est recréée
    des milliers de fois.
  — un gaspillage de mémoire : chaque instance stocke les mêmes pro-
    priétés (police, taille).
  — des performances réduites : beaucoup d’objets inutiles créés.
   Solution avec Flyweight :
  — séparer les données immuables (police, taille) des données spécifiques
    (position, couleur).
  — stocker les objets partagés (Flyweight) dans une Factory pour éviter
    les doublons.

5.20.2   Implémentation du pattern Flyweight
   L’implémentation suit plusieurs étapes (figure 5.21) :
  — Définir une interface Flyweight qui contient les méthodes communes
    aux objets partagés.
  — Créer une ConcreteFlyweight qui représente l’objet partagé.
  — Utiliser une FlyweightFactory qui gère la création et le stockage des
    objets partagés.
  — Séparer l’état interne (partagé) et l’état externe (unique à chaque ins-
    tance).
   Définition de l’interface Flyweight
public interface CaractereFlyweight {
    void afficher ( int positionX , int positionY ) ;
}
376                         CHAPITRE 5. LES PATRONS DE CONCEPTION




            FIGURE 5.21 – Diagramme UML du pattern Flyweight


      Implémentation du ConcreteFlyweight (objet partagé)
public class CaractereConcret implements
   CaractereFlyweight {
    private final char valeur ;
    private final String police ;
    private final int taille ;

       public CaractereConcret ( char valeur , String police ,
           int taille ) {
           this . valeur = valeur ;
           this . police = police ;
           this . taille = taille ;
       }

       @Override
       public void afficher ( int positionX , int positionY )
          {
            System . out . println ( " Caractère ’" + valeur + " ’
               affiché en ( " + positionX + " , " +
               positionY +
                                     " ) - Police : " + police + " ,
                                          Taille : " + taille ) ;
       }
}

      Implémentation de la FlyweightFactory (gestion des objets partagés)
5.20. LE PATTERN FLYWEIGHT                                   377
import java . util . HashMap ;
import java . util . Map ;

public class FlyweightFactory {
    private static final Map < String , CaractereFlyweight
       > pool = new HashMap < >() ;

     public static CaractereFlyweight getCaractere ( char
        valeur , String police , int taille ) {
         String cle = valeur + " _ " + police + " _ " +
            taille ;
         if (! pool . containsKey ( cle ) ) {
             pool . put ( cle , new CaractereConcret ( valeur ,
                 police , taille ) ) ;
             System . out . println ( " Création d ’ un nouveau
                 Flyweight : " + cle ) ;
         }
         return pool . get ( cle ) ;
     }
}

    Utilisation du Flyweight dans le client
public class Application {
    public static void main ( String [] args ) {
        CaractereFlyweight c1 = FlyweightFactory .
           getCaractere ( ’A ’ , " Arial " , 12) ;
        CaractereFlyweight c2 = FlyweightFactory .
           getCaractere ( ’A ’ , " Arial " , 12) ;
        CaractereFlyweight c3 = FlyweightFactory .
           getCaractere ( ’B ’ , " Arial " , 12) ;

           c1 . afficher (10 , 20) ;
           c2 . afficher (15 , 25) ;
           c3 . afficher (30 , 40) ;
     }
}

    Sortie console :
Création d ’ ’ un nouveau Flyweight : A_Arial_12
378                          CHAPITRE 5. LES PATRONS DE CONCEPTION
Caractère ’A ’ affiché          en (10 , 20) - Police : Arial ,
   Taille : 12
Caractère ’A ’ affiché          en (15 , 25) - Police : Arial ,
   Taille : 12
Création d ’ un nouveau         Flyweight : B_Arial_12
Caractère ’B ’ affiché          en (30 , 40) - Police : Arial ,
   Taille : 12

   Note : Seul deux objets sont créés (𝐴_𝐴𝑟𝑖𝑎𝑙_12𝑒𝑡𝐵_𝐴𝑟𝑖𝑎𝑙_12), mais ils
sont utilisés plusieurs fois.


5.20.3    Avantages du pattern Flyweight
  — Réduction de l’utilisation mémoire : Les objets partagés évitent une
    duplication excessive.
  — Amélioration des performances : Moins d’objets en mémoire = moins
    de gestion du Garbage Collector.
  — Encapsulation des données immuables : Favorise la séparation entre
    état partagé et état externe.


5.20.4    Problèmes et controverses du Flyweight
     La mise en oeuvre du pattern peut entraîner un complexité accrue dans
la gestion des états externes. Comme les objets partagés ne contiennent que
l’état immuable, il faut stocker l’état externe séparément. Il est toujours pos-
sible d’utiliser un wrapper externe pour gérer l’état variable.
     La solution n’est pas adaptée aux objets avec beaucoup d’état mutable.
Si trop d’attributs changent entre chaque instance, Flyweight ne sert plus à
grand-chose. On peut toujours utiliser Prototype ou Factory dans ces cas-là.


5.20.5    Comment les LLM peuvent aider avec Flyweight ?
Détection des objets créés en boucle inutilement Un LLM peut analy-
ser un projet et repérer des objets créés en grande quantité, suggérant une
refactorisation avec Flyweight.
5.20. LE PATTERN FLYWEIGHT                                                                379
Génération automatique d’un système Flyweight Un LLM peut générer :
  — Une Factory qui gère un cache des objets partagés.
  — Un Flyweight encapsulant l’état interne.
  — Un client utilisant le Flyweight pour optimiser la mémoire.
   Prompt :

   J’ai un jeu où des milliers de soldats ont la même apparence (Modèle 3D, Textures).
   Peux-tu optimiser la gestion mémoire avec Flyweight en Java ?


   Resultat :
   Gemini 2.0 Flash : Absolument ! Le pattern Flyweight est parfait pour optimiser
   la gestion de la mémoire lorsque vous avez un grand nombre d’objets similaires,
   comme vos soldats dans le jeu. Voici comment vous pouvez l’implémenter en Java :


   Comprendre le pattern Flyweight
   Le pattern Flyweight sépare les propriétés d’un objet en deux catégories :
      — État intrinsèque : les propriétés qui sont partagées entre tous les objets (par
        exemple, le modèle 3D et les textures du soldat).
      — État extrinsèque : les propriétés qui sont uniques à chaque objet (par
        exemple, la position et l’orientation du soldat dans le jeu).
   L’idée est de stocker l’état intrinsèque une seule fois et de le partager entre tous
   les objets, tandis que l’état extrinsèque est stocké individuellement pour chaque
   objet.


   Implémentation en Java
   Voici un exemple d’implémentation en Java pour votre jeu de soldats :

   // État intrinsèque ( Flyweight )
   class ModeleSoldat {
       private String modele3D ;
       private String textures ;

          public ModeleSoldat ( String modele3D , String
             textures ) {
380                      CHAPITRE 5. LES PATRONS DE CONCEPTION

              this . modele3D = modele3D ;
              this . textures = textures ;
          }

          public void afficher ( int x , int y , int
             orientation ) {
              System . out . println ( " Affichage du soldat
                 avec modèle " + modele3D + " , textures
                  " + textures +
                        " à la position ( " + x + " , " + y
                              + " ) et orientation " +
                             orientation ) ;
          }
      }

      // Fabrique de Flyweight
      class FabriqueModeleSoldat {
          private static Map < String , ModeleSoldat >
             modeles = new HashMap < >() ;

          public static ModeleSoldat getModele ( String
             modele3D , String textures ) {
              String cle = modele3D + textures ;
              if (! modeles . containsKey ( cle ) ) {
                  modeles . put ( cle , new ModeleSoldat (
                      modele3D , textures ) ) ;
              }
              return modeles . get ( cle ) ;
          }
      }

      // Soldat ( Utilisateur de Flyweight )
      class Soldat {
          private ModeleSoldat modele ;
          private int x ;
          private int y ;
          private int orientation ;
5.20. LE PATTERN FLYWEIGHT                                                                    381

          public Soldat ( String modele3D , String
             textures , int x , int y , int orientation ) {
              this . modele = FabriqueModeleSoldat .
                 getModele ( modele3D , textures ) ;
              this . x = x ;
              this . y = y ;
              this . orientation = orientation ;
          }

          public void afficher () {
              modele . afficher (x , y , orientation ) ;
          }
   }

   // Exemple d ’ utilisation
   public class Main {
       public static void main ( String [] args ) {
           Soldat soldat1 = new Soldat (" modele1 " , "
              textures1 " , 10 , 20 , 90) ;
           Soldat soldat2 = new Soldat (" modele1 " , "
              textures1 " , 30 , 40 , 180) ;
           Soldat soldat3 = new Soldat (" modele2 " , "
              textures2 " , 50 , 60 , 270) ;

                 soldat1 . afficher () ;
                 soldat2 . afficher () ;
                 soldat3 . afficher () ;
          }
   }


   Explications
   ModeleSoldat : représente l’état intrinsèque partagé (modèle 3D et textures). Fa-
   briqueModeleSoldat : gère la création et le partage des objets ModeleSoldat. Elle
   utilise une Map pour stocker les instances existantes et les réutiliser. Soldat : repré-
   sente un soldat individuel. Il stocke l’état extrinsèque (position et orientation) et
   utilise un ModeleSoldat partagé.
382                                 CHAPITRE 5. LES PATRONS DE CONCEPTION

      Avantages
      Réduction de la consommation de mémoire : en partageant l’état intrinsèque, vous
      économisez considérablement de la mémoire, surtout avec des milliers de soldats.
      Amélioration des performances : moins d’objets en mémoire signifie une meilleure
      performance globale du jeu. Conseils supplémentaires
      Identifiez clairement l’état intrinsèque et extrinsèque de vos objets. Utilisez une fa-
      brique pour gérer la création et le partage des Flyweights. Soyez attentif à la thread
      safety si votre jeu est multithreadé. En utilisant le pattern Flyweight, vous pouvez
      optimiser efficacement la gestion de la mémoire dans votre jeu et améliorer ses
      performances.



5.20.6       Conclusion
  Le pattern Flyweight est une technique puissante pour réduire l’empreinte
mémoire dans les systèmes nécessitant beaucoup d’objets similaires.

  — Il est idéal pour les jeux, éditeurs graphiques, moteurs de rendu et do-
    cuments volumineux.
  — Il améliore les performances en réduisant la création d’instances in-
    utiles.
  — Avec l’IA et les LLM, il devient plus simple d’identifier les endroits où
    ce pattern peut être appliqué.


5.21        Le pattern Proxy
    Dans certaines situations, il est nécessaire de contrôler l’accès à un objet,
d’optimiser son utilisation ou encore d’ajouter des fonctionnalités sans mo-
difier directement son code. Le pattern Proxy permet d’interposer un objet
intermédiaire (le Proxy) entre le client et l’objet réel.
    Le Proxy agit comme un substitut qui décide s’il faut :
  — créer l’objet réel à la demande (Lazy Loading).
  — contrôler l’accès à l’objet (ex. vérification de permissions).
  — optimiser l’utilisation des ressources (ex. mise en cache).
5.21. LE PATTERN PROXY                                                  383
5.21.1     Problème posé et justification du Proxy
   Exemple : Chargement d’images haute résolution
   Imaginons une application affichant des images très lourdes (ex. dans
une galerie). Une approche naïve chargerait toutes les images en mémoire
immédiatement, ce qui peut être inefficace :
public class Image {
    private String fichier ;

       public Image ( String fichier ) {
           this . fichier = fichier ;
           chargerImage () ;
       }

       private void chargerImage () {
           System . out . println ( " Chargement de l ’ image : " +
               fichier ) ;
       }

       public void afficher () {
           System . out . println ( " Affichage de l ’ image : " +
              fichier ) ;
       }
}

     Les problèmes sont les suivants :
    — gaspillage de mémoire : toutes les images sont chargées en mémoire,
      même si elles ne sont jamais affichées.
    — performances dégradées : le temps de chargement initial est trop long.
    — pas de contrôle d’accès : une image est chargée même si l’utilisateur
      n’a pas les droits.
     Avec un Proxy on peut :

    — créer un ProxyImage qui ne charge l’image réelle qu’au premier affi-
      chage (Lazy Loading).
    — interposer un proxy pour vérifier l’accès avant de charger une image.
384                           CHAPITRE 5. LES PATRONS DE CONCEPTION
5.21.2      Implémentation du pattern Proxy
      L’implémentation suit plusieurs étapes (figure 5.6) :
  — Définir une interface Sujet pour les objets pouvant être représentés
    par un Proxy.
  — Créer un RealSubject (objet réel manipulé par le client).
  — Créer un Proxy qui contrôle l’accès au RealSubject.




               FIGURE 5.22 – Diagramme UML du pattern Proxy

      Définition de l’interface Sujet
public interface Image {
    void afficher () ;
}

      Implémentation de l’Image réelle (RealSubject)
public class ImageReelle implements Image {
5.21. LE PATTERN PROXY                                             385
      private String fichier ;

     public ImageReelle ( String fichier ) {
         this . fichier = fichier ;
         chargerImage () ;
     }

     private void chargerImage () {
         System . out . println ( " Chargement de l ’ image : " +
             fichier ) ;
     }

     @Override
     public void afficher () {
         System . out . println ( " Affichage de l ’ image : " +
            fichier ) ;
     }
}

   Implémentation du Proxy (contrôle l’accès et le chargement Lazy Loa-
ding)
public class ProxyImage implements Image {
    private ImageReelle imageReelle ;
    private String fichier ;

     public ProxyImage ( String fichier ) {
         this . fichier = fichier ;
     }

     @Override
     public void afficher () {
         if ( imageReelle == null ) {
              imageReelle = new ImageReelle ( fichier ) ;
         }
         imageReelle . afficher () ;
     }
}

    Utilisation du Proxy dans le client
386                          CHAPITRE 5. LES PATRONS DE CONCEPTION

public class Application {
    public static void main ( String [] args ) {
        Image image1 = new ProxyImage ( " photo1 . jpg " ) ;
        Image image2 = new ProxyImage ( " photo2 . jpg " ) ;

             // L image est chargée uniquement quand elle
                est affichée
             image1 . afficher () ;
             System . out . println ( " Image déjà chargée ,
                deuxième affichage sans rechargement ... " ) ;
             image1 . afficher () ;

             // Une nouvelle image est demandée
             image2 . afficher () ;
       }
}

      Sortie console :
Chargement de l image : photo1 . jpg
Affichage de l image : photo1 . jpg
Image déjà chargée , deuxième affichage sans
   rechargement ...
Affichage de l image : photo1 . jpg
Chargement de l image : photo2 . jpg
Affichage de l image : photo2 . jpg

    Note : L’image "photo1.jpg" est chargée une seule fois, même si elle est
affichée plusieurs fois.

5.21.3      Avantages du pattern Proxy
    — Optimisation des ressources : L’objet réel est créé uniquement en cas
      de besoin (Lazy Loading).
    — Contrôle d’accès : Le Proxy peut restreindre l’accès à certaines fonc-
      tionnalités.
    — Amélioration des performances : Évite le chargement immédiat d’ob-
      jets volumineux.
5.21. LE PATTERN PROXY                                                                    387
  — Transparence pour le client : Le client ne voit aucune différence entre
    l’objet réel et le Proxy.

5.21.4    Problèmes et controverses du pattern Proxy
    L’utilisation du pattern introduit une indirection et peut ajouter une la-
tence. Si le Proxy retarde trop la création de l’objet réel, le premier accès peut
être plus lent. Cela peut aussi rendre le code plus complexe. L’ajout d’un
Proxy ajoute une couche d’indirection qui peut compliquer le suivi du code.
L’utilisation du proxy n’est pas toujours nécessaire. Si l’objet réel est léger,
un Proxy n’apporte aucun avantage.

5.21.5    Comment les LLM peuvent aider avec Proxy ?
Détection des objets créés inutilement en boucle Un LLM peut analy-
ser un projet et repérer des objets créés trop fréquemment, suggérant une
optimisation avec Proxy.

Génération automatique d’un Proxy pour sécuriser l’accès Un LLM peut
générer :
  — Un Proxy sécurisé vérifiant les permissions avant d’autoriser l’accès.
  — Un Proxy optimisé pour éviter les chargements inutiles (Lazy Loading).

    Prompt :

    Je développe une API où certaines requêtes nécessitent une authentification. Peux-
    tu proposer un Proxy qui vérifie les permissions avant d’autoriser l’accès aux res-
    sources ?


    Le résultat se trouve en annexe G

5.21.6    Variantes du pattern Proxy
   1. Virtual Proxy : Création d’un objet à la demande (Lazy Loading).
   2. Protection Proxy : Vérifie les permissions avant d’accéder à un objet.
388                           CHAPITRE 5. LES PATRONS DE CONCEPTION
   3. Remote Proxy : Utilisé pour accéder à un objet distant (ex. appel à une
      API).
   4. Cache Proxy : Stocke en mémoire les résultats pour éviter des accès
      coûteux.

5.21.7     Conclusion
   Le pattern Proxy est une solution efficace pour contrôler l’accès et opti-
miser la gestion des objets coûteux.
  — Il améliore les performances grâce au chargement différé (Lazy Loa-
    ding).
  — Il permet de sécuriser l’accès aux ressources en intégrant des vérifica-
    tions de permissions.
  — Avec l’IA et les LLM, il devient plus simple de générer des Proxys adap-
    tés aux besoins spécifiques.


5.22       Le pattern Bridge
    Dans certains systèmes, il est nécessaire de découpler une abstraction de
son implémentation afin de les faire évoluer indépendamment. Le pattern
Bridge permet cette séparation en remplaçant l’héritage par la composition,
ce qui améliore la flexibilité et la maintenabilité. Ce pattern est particulière-
ment utile lorsque :
  — une abstraction a plusieurs implémentations possibles (ex. affichage
    sur écran vs impression).
  — on veut éviter une explosion des sous-classes dans un système exten-
    sible.
  — les fonctionnalités doivent être indépendantes des détails d’implémen-
    tation.

5.22.1     Problème posé et justification du Bridge
      Imaginons une application de dessin où l’on peut :
5.22. LE PATTERN BRIDGE                                                   389
  — dessiner des formes (Cercle, Rectangle).
  — les afficher en 2D (Vectoriel) ou en 3D (Rasterisé).
    Une implémentation naïve utiliserait l’héritage, créant ainsi une multi-
plication des classes :
public class CercleVectoriel { /* Code pour dessiner un
    cercle en vectoriel */ }
public class CercleRaster { /* Code pour dessiner un
   cercle en raster */ }
public class RectangleVectoriel { /* Code pour dessiner
    un rectangle en vectoriel */ }
public class RectangleRaster { /* Code pour dessiner un
    rectangle en raster */ }

    Les problèmes sont les suivants : on peut avoir une explosion des sous-
classes. Si on ajoute un nouveau type de forme ou un nouveau mode de
rendu, il faut créer toutes les combinaisons possibles. La maintenance de-
vient plus difficile. Modifier une fonctionnalité nécessite de modifier toutes
les sous-classes concernées. Le pattern Bridge apporte une solution en
  — séparant la hiérarchie des formes (Cercle, Rectangle) de la hiérarchie
    des rendus (Vectoriel, Raster).
  — utilisant la composition au lieu de l’héritage : Une forme contient un
    mode de rendu au lieu d’étendre une classe spécifique.


5.22.2   Implémentation du pattern Bridge
   L’implémentation suit plusieurs étapes (figure 5.23) :
  — Définir une interface Implementor qui contient l’implémentation des
    détails (ex. rendu graphique).
  — Créer des ConcreteImplementor qui définissent différentes variantes
    d’implémentation (ex. Vectoriel, Raster).
  — Créer une Abstraction qui contient une référence à un Implementor.
  — Créer des RefinedAbstraction qui ajoutent des fonctionnalités spé-
    cifiques.
390                CHAPITRE 5. LES PATRONS DE CONCEPTION




      FIGURE 5.23 – Diagramme UML du pattern Bridge
5.22. LE PATTERN BRIDGE                                               391
   Définition de l’interface RenduImplementor (Bridge entre abstraction et
implémentation)
public interface RenduImplementor {
    void dessinerForme ( String forme ) ;
}

   Implémentation des ConcreteImplementor (différentes façons d’affi-
cher une forme)
public class RenduVectoriel implements RenduImplementor
    {
    @Override
    public void dessinerForme ( String forme ) {
        System . out . println ( " Dessin de la forme " +
           forme + " en mode vectoriel . " ) ;
    }
}

public class RenduRaster implements RenduImplementor {
    @Override
    public void dessinerForme ( String forme ) {
        System . out . println ( " Dessin de la forme " +
           forme + " en mode rasterisé . " ) ;
    }
}

    Implémentation de Forme (Abstraction du Bridge)
public abstract class Forme {
    protected RenduImplementor rendu ;

     public Forme ( RenduImplementor rendu ) {
         this . rendu = rendu ;
     }

     public abstract void dessiner () ;
}

    Implémentation des formes concrètes (RefinedAbstraction)
public class Cercle extends Forme {
392                            CHAPITRE 5. LES PATRONS DE CONCEPTION
       public Cercle ( RenduImplementor rendu ) {
           super ( rendu ) ;
       }

       @Override
       public void dessiner () {
           rendu . dessinerForme ( " Cercle " ) ;
       }
}

public class Rectangle extends Forme {
    public Rectangle ( RenduImplementor rendu ) {
        super ( rendu ) ;
    }

       @Override
       public void dessiner () {
           rendu . dessinerForme ( " Rectangle " ) ;
       }
}

      Utilisation du Bridge dans le client
public class Application {
    public static void main ( String [] args ) {
        RenduImplementor renduVectoriel = new
           RenduVectoriel () ;
        RenduImplementor renduRaster = new RenduRaster
           () ;

             Forme cercle1 = new Cercle ( renduVectoriel ) ;
             Forme rectangle1 = new Rectangle ( renduRaster ) ;

             cercle1 . dessiner () ;
             rectangle1 . dessiner () ;
       }
}

      Sortie console :
Dessin de la forme Cercle en mode vectoriel .
5.22. LE PATTERN BRIDGE                                                  393
Dessin de la forme Rectangle en mode rasterisé .

   La même abstraction (Cercle, Rectangle) peut être associée à diffé-
rentes implémentations (Vectoriel, Raster) sans modifier leur code.
   Le pattern Bridge présente les avantages suivants :

  — un découplage entre abstraction et implémentation : Permet d’évo-
    luer indépendamment.
  — une réduction du nombre de sous-classes : Plus besoin de créer une
    classe pour chaque combinaison possible.
  — le respect du principe Ouvert/Fermé (OCP) : Ajout facile de nouvelles
    formes ou nouvelles méthodes de rendu.
  — une meilleure réutilisabilité : Une implémentation peut être utilisée
    avec plusieurs abstractions.


5.22.3   Problèmes et controverses du pattern Bridge
    La complexité peut être accrue pour les petits systèmes. Si le projet est
simple, ajouter un Bridge n’apporte pas de bénéfice et complique le code.
Il peut entraîner une surcharge s’il y a trop de combinaisons possibles. Une
implémentation excessive peut multiplier les classes sans gain réel.


5.22.4   Comment les LLM peuvent aider avec le pattern Bridge ?
Détection des classes dupliquées inutilement Un LLM peut analyser un
projet et détecter les classes ayant des combinaisons inutiles, suggérant une
refactorisation avec Bridge.


Génération automatique d’une structure Bridge         Un LLM peut générer :
  — Une interface Implementor pour encapsuler les détails d’implémen-
    tation.
  — Une classe Abstraction qui contient un Implementor.
  — Des variantes ConcreteImplementor pour différentes implémentations.
394                                CHAPITRE 5. LES PATRONS DE CONCEPTION
      Prompt :

      Je développe un jeu avec plusieurs types d’armes (Épée, Arc). Chaque arme peut
      être en Bois, Acier ou Magique. Peux-tu utiliser le pattern Bridge pour gérer ces
      combinaisons en Java ?



      Resultat :
      Gemini 2.0 Flash : Absolument ! Le pattern Bridge est idéal pour gérer les combi-
      naisons d’armes avec différents matériaux dans votre jeu. Il permet de découpler
      l’abstraction (l’arme) de son implémentation (le matériau), ce qui facilite l’ajout
      de nouvelles armes ou de nouveaux matériaux sans modifier les autres parties du
      code.
      Voici comment vous pouvez implémenter le pattern Bridge en Java pour votre jeu :
      Définir l’interface de l’implémentation (Matériau)


      // Interface de l ’ implémentation ( Matériau )
      interface Materiau {
          String getNom () ;
          int getDegats () ;
          String getEffetSpeciale () ;
      }

      // Implémentations concrètes ( Bois , Acier ,
         Magique )
      class Bois implements Materiau {
          public String getNom () { return " Bois "; }
          public int getDegats () { return 5; }
          public String getEffetSpeciale () { return "
             Aucun "; }
      }

      class Acier implements Materiau {
          public String getNom () { return " Acier "; }
          public int getDegats () { return 10; }
          public String getEffetSpeciale () { return "
             Perforation "; }
      }
5.22. LE PATTERN BRIDGE                                          395


   class Magique implements Materiau {
       public String getNom () { return " Magique "; }
       public int getDegats () { return 15; }
       public String getEffetSpeciale () { return "
          Feu "; }
   }
   2. Définir l’abstraction (Arme)


   // Abstraction ( Arme )
   abstract class Arme {
       protected Materiau materiau ;

         public Arme ( Materiau materiau ) {
             this . materiau = materiau ;
         }

          public abstract void utiliser () ;
   }

   // Abstractions raffinées ( Épée , Arc )
   class Epee extends Arme {
       public Epee ( Materiau materiau ) {
           super ( materiau ) ;
       }

         public void utiliser () {
             System . out . println ( " Épée en " + materiau .
                getNom () + " : " + materiau . getDegats
                () + " dégâts , effet : " + materiau .
                getEffetSpeciale () ) ;
         }
   }

   class Arc extends Arme {
       public Arc ( Materiau materiau ) {
           super ( materiau ) ;
396                                 CHAPITRE 5. LES PATRONS DE CONCEPTION

             }

             public void utiliser () {
                 System . out . println ( " Arc en " + materiau .
                    getNom () + " : " + materiau . getDegats
                    () + " dégâts , effet : " + materiau .
                    getEffetSpeciale () ) ;
             }
      }
      Exemple d’utilisation


      public class Main {
          public static void main ( String [] args ) {
              Materiau bois = new Bois () ;
              Materiau acier = new Acier () ;
              Materiau magique = new Magique () ;

                     Arme epeeBois = new Epee ( bois ) ;
                     Arme arcAcier = new Arc ( acier ) ;
                     Arme epeeMagique = new Epee ( magique ) ;

                     epeeBois . utiliser () ;
                     arcAcier . utiliser () ;
                     epeeMagique . utiliser () ;
             }
      }
      Explications
          — Materiau : l’interface de l’implémentation qui définit les opérations liées au
            matériau de l’arme.
          — Bois, Acier, Magique : les implémentations concrètes de Materiau.
          — Arme : l’abstraction qui définit les opérations communes à toutes les armes.
          — Epee, Arc : les abstractions raffinées qui définissent les opérations spéci-
            fiques à chaque type d’arme.
      Le constructeur de Arme prend une instance de Materiau, ce qui permet de lier une
      arme à un matériau spécifique.
      Avantages du pattern Bridge
5.23. LE PATTERN COMPOSITE                                                             397

       — Séparation de l’abstraction et de l’implémentation : les deux hiérarchies
         peuvent évoluer indépendamment.
       — Flexibilité : vous pouvez ajouter de nouveaux types d’armes ou de matériaux
         sans modifier le code existant.
       — Réduction de la complexité : le code est plus facile à maintenir et à com-
         prendre.
   En utilisant le pattern Bridge, vous pouvez gérer efficacement les combinaisons
   d’armes et de matériaux dans votre jeu, et le rendre plus flexible et évolutif.



5.22.5    Conclusion
    Le pattern Bridge est idéal pour découpler abstraction et implémenta-
tion, rendant le système plus modulaire et extensible.
  — Il permet d’éviter une explosion des sous-classes en favorisant la com-
    position plutôt que l’héritage.
  — Il est utile pour les moteurs graphiques, les systèmes de rendu, et les
    structures flexibles.
  — Avec l’IA et les LLM, il devient plus simple d’analyser et refactoriser un
    projet en utilisant Bridge efficacement.


5.23     Le pattern Composite
    Dans certains systèmes, il est nécessaire de manipuler des objets indi-
viduels et des collections d’objets de manière uniforme. Le pattern Compo-
site permet d’organiser une hiérarchie d’objets de manière récursive, où un
groupe d’objets peut être traité de la même manière qu’un objet unique.
    Ce pattern est particulièrement utile lorsque :
  — les objets doivent être organisés en arborescence (ex. système de fi-
    chiers, scène graphique).
  — on veut traiter un ensemble d’éléments comme un seul (ex. commandes
    groupées, UI).
  — on veut simplifier l’interaction avec des structures complexes en ex-
    posant une interface unique.
398                           CHAPITRE 5. LES PATRONS DE CONCEPTION
5.23.1      Problème posé et justification du Composite
      Imaginons une application qui gère des fichiers et des dossiers :
  — Un fichier est une unité de stockage.
  — Un dossier peut contenir des fichiers et d’autres dossiers.
Une implémentation naïve nécessiterait deux types de gestion distincts, obli-
geant le code à gérer des objets différents séparément :
public class Fichier {
    private String nom ;
    public void afficher () { System . out . println ( "
       Fichier : " + nom ) ; }
}

public class Dossier {
    private String nom ;
    private List < Fichier > fichiers ;
    public void afficher () { /* Parcourt tous les
       fichiers */ }
}

     Le code est complexe à maintenir. Chaque traitement doit différencier fi-
chiers et dossiers. Il est difficile d’ajouter des nouvelles fonctionnalités. Chaque
modification nécessite d’adapter toutes les classes. Il n’y a pas de gestion
uniforme. Il est impossible de traiter fichiers et dossiers avec une même in-
terface.
     La solution avec le pattern Composite est de créer une interface Composant
que les fichiers et dossiers implémentent. Les fichiers sont des feuilles (Leaf)
et les dossiers sont des nuds (Composite). Un dossier peut contenir d’autres
Composant, qu’ils soient fichiers ou dossiers.

5.23.2      Implémentation du Composite
      L’implémentation suit plusieurs étapes (figure 5.24) :
  — Définir une interface Component commune aux objets individuels et
    aux conteneurs.
  — Créer des Leaf (objets simples) qui n’ont pas de sous-éléments.
5.23. LE PATTERN COMPOSITE                                            399
  — Créer des Composite (conteneurs) qui peuvent contenir des Component.
  — Utiliser une structure récursive permettant d’ajouter et manipuler des
    éléments dynamiquement.




    FIGURE 5.24 – Diagramme UML générique du pattern Composite

   Définition de l’interface Component
import java . util . List ;

public interface Composant {
    void afficher () ;
}

   Implémentation des fichiers (Leaf)
public class Fichier implements Composant {
    private String nom ;

     public Fichier ( String nom ) {
         this . nom = nom ;
     }

     @Override
400                           CHAPITRE 5. LES PATRONS DE CONCEPTION
       public void afficher () {
           System . out . println ( " Fichier : " + nom ) ;
       }
}

      Implémentation des dossiers (Composite)
import java . util . ArrayList ;
import java . util . List ;

public class Dossier implements Composant {
    private String nom ;
    private List < Composant > enfants = new ArrayList < >()
       ;

       public Dossier ( String nom ) {
           this . nom = nom ;
       }

       public void ajouter ( Composant composant ) {
           enfants . add ( composant ) ;
       }

       public void retirer ( Composant composant ) {
           enfants . remove ( composant ) ;
       }

       @Override
       public void afficher () {
           System . out . println ( " Dossier : " + nom ) ;
           for ( Composant composant : enfants ) {
               composant . afficher () ;
           }
       }
}

      Utilisation du Composite dans le client
public class Application {
    public static void main ( String [] args ) {
        Dossier racine = new Dossier ( " Racine " ) ;
5.23. LE PATTERN COMPOSITE                                                401
            Dossier dossierImages = new Dossier ( " Images " ) ;
            Dossier dossierDocuments = new Dossier ( "
               Documents " ) ;

            Fichier image1 = new Fichier ( " photo1 . jpg " ) ;
            Fichier image2 = new Fichier ( " photo2 . png " ) ;
            Fichier document1 = new Fichier ( " doc1 . pdf " ) ;

            dossierImages . ajouter ( image1 ) ;
            dossierImages . ajouter ( image2 ) ;
            dossierDocuments . ajouter ( document1 ) ;

            racine . ajouter ( dossierImages ) ;
            racine . ajouter ( dossierDocuments ) ;

            // Affichage de la structure
            racine . afficher () ;
      }
}

     Sortie console :
Dossier     :   Racine
Dossier     :   Images
Fichier     :   photo1 . jpg
Fichier     :   photo2 . png
Dossier     :   Documents
Fichier     :   doc1 . pdf

    Les fichiers et dossiers sont traités de manière uniforme grâce à l’inter-
face Composant.

5.23.3     Avantages du pattern Composite
    — Uniformisation des traitements : permet de gérer fichiers et dossiers
      avec une seule interface.
    — Hiérarchie flexible et extensible : ajout de nouveaux éléments sans
      modifier le code existant.
    — Encapsulation du comportement récursif : le Dossier peut contenir
      d’autres dossiers et les traiter automatiquement.
402                               CHAPITRE 5. LES PATRONS DE CONCEPTION
  — Facilite la manipulation des structures complexes (ex. arbres de me-
    nus, documents, GUI).

5.23.4      Problèmes et controverses du pattern Composite
    La structure peut être trop générique. Elle abstrait trop certaines rela-
tions, ce qui peut rendre les traitements spécifiques plus compliqués. Il peut
y avoir surcharge si la structure est trop profonde. Une récursion excessive
peut dégrader les performances dans des structures complexes.

5.23.5      Comment les LLM peuvent aider avec Composite ?
Détection des structures hiérarchiques mal conçues Un LLM peut ana-
lyser un projet et repérer les structures répétitives où if-else différencie fi-
chiers et dossiers, suggérant une refactorisation avec Composite.

Génération automatique d’un Composite Un LLM peut générer :
  — Une interface Component pour encapsuler les traitements.
  — Des Leaf pour les objets individuels et Composite pour les conteneurs.
  — Une structure récursive pour parcourir et manipuler les objets dyna-
    miquement.
      Prompt :

      Je développe une interface utilisateur avec des boutons et des panneaux contenant
      d’autres composants UI. Peux-tu utiliser le pattern Composite pour structurer ces
      éléments en Java ?


      Resultat :
      Gelini 2.0 Flash : Absolument ! Le pattern Composite est parfaitement adapté pour
      structurer une interface utilisateur (UI) avec des boutons et des panneaux conte-
      nant d’autres composants. Il vous permet de traiter les composants individuels et
      les groupes de composants de manière uniforme.
      Voici comment vous pouvez implémenter le pattern Composite en Java pour votre
      UI :
5.23. LE PATTERN COMPOSITE                                     403

   Définir l’interface Component

   // Interface Component
   interface Component {
       void afficher () ;
   }

   Implémenter les composants Leaf (Bouton)

   // Composant Leaf ( Bouton )
   class Bouton implements Component {
       private String nom ;

         public Bouton ( String nom ) {
             this . nom = nom ;
         }

         public void afficher () {
             System . out . println ( " Bouton : " + nom ) ;
         }
   }

   Implémenter le composant Composite (Panneau)

   // Composant Composite ( Panneau )
   class Panneau implements Component {
       private List < Component > composants = new
          ArrayList < >() ;
       private String nom ;

         public Panneau ( String nom ) {
             this . nom = nom ;
         }

         public void ajouter ( Component composant ) {
             composants . add ( composant ) ;
         }

         public void supprimer ( Component composant ) {
             composants . remove ( composant ) ;
404                           CHAPITRE 5. LES PATRONS DE CONCEPTION

            }

            public void afficher () {
                System . out . println ( " Panneau : " + nom ) ;
                for ( Component composant : composants ) {
                    composant . afficher () ;
                }
            }
      }

      Exemple d’utilisation

      // Exemple d utilisation
      public class Main {
          public static void main ( String [] args ) {
              Bouton bouton1 = new Bouton ( " Valider " ) ;
              Bouton bouton2 = new Bouton ( " Annuler " ) ;
              Bouton bouton3 = new Bouton ( " Options " ) ;

                   Panneau panneau1 = new Panneau ( " Panneau
                      Principal " ) ;
                   panneau1 . ajouter ( bouton1 ) ;
                   panneau1 . ajouter ( bouton2 ) ;

                   Panneau panneau2 = new Panneau ( " Panneau
                      Paramètres " ) ;
                   panneau2 . ajouter ( bouton3 ) ;

                   Panneau panneauPrincipal = new Panneau ( "
                      Interface Utilisateur " ) ;
                   panneauPrincipal . ajouter ( panneau1 ) ;
                   panneauPrincipal . ajouter ( panneau2 ) ;

                   panneauPrincipal . afficher () ;
            }
      }
5.24. LE PATTERN TEMPLATE METHOD                                                                405

    Explications
       — Component : l’interface qui définit les opérations communes à tous les
         composants (feuilles et composites).
       — Bouton : un composant feuille qui implémente l’interface Component.
       — Panneau : un composant composite qui implémente l’interface Com-
         ponent et peut contenir d’autres composants.
       — ajouter() et supprimer() : les méthodes pour gérer les composants enfants
         dans un panneau.


    Avantages du pattern Composite
       — Uniformité : les clients peuvent traiter les objets individuels et les composi-
         tions d’objets de manière uniforme.
       — Simplicité : le code client est simplifié car il n’a pas besoin de faire la distinc-
         tion entre les feuilles et les composites.
       — Extensibilité : vous pouvez facilement ajouter de nouveaux types de com-
         posants sans modifier le code client existant.
    En utilisant le pattern Composite, vous pouvez structurer efficacement votre UI
    en Java, en créant des hiérarchies complexes de composants tout en gardant votre
    code simple et flexible.



5.23.6    Conclusion
    Le pattern Composite est idéal pour modéliser des structures hiérarchiques,
en rendant le code plus modulaire et flexible.
  — Il permet de gérer un groupe d’objets comme un seul objet.
  — Il est parfait pour les systèmes de fichiers, menus, scènes graphiques,
    interfaces utilisateur.
  — Avec l’IA et les LLM, il devient plus simple d’identifier les structures
    nécessitant un Composite et d’automatiser leur création.


5.24      Le pattern Template Method
    Dans certains cas, plusieurs algorithmes ont une structure similaire mais
diffèrent par certains détails. Le pattern Template Method permet de défi-
406                         CHAPITRE 5. LES PATRONS DE CONCEPTION
nir le squelette d’un algorithme dans une classe parent tout en laissant cer-
taines étapes être implémentées par les sous-classes. Ce pattern est particu-
lièrement utile lorsque :
  — on veut éviter la duplication de code dans des classes similaires.
  — on veut imposer une structure commune tout en permettant des va-
    riations.
  — on veut faciliter l’extension sans modifier la classe principale.

5.24.1   Problème posé et justification du Template Method
   Imaginons une application qui génère des rapports sous différents for-
mats (PDF, CSV). Tous les rapports suivent les mêmes étapes :
  — récupérer les données.
  — générer le contenu.
  — sauvegarder dans un format spécifique.
   Une implémentation naïve dupliquerait la structure du traitement dans
chaque classe :
public class RapportPDF {
    public void genererRapport () {
        System . out . println ( " Récupération des données ...
           ");
        System . out . println ( " Génération du contenu ... " ) ;
        System . out . println ( " Sauvegarde en PDF . " ) ;
    }
}

public class RapportCSV {
    public void genererRapport () {
        System . out . println ( " Récupération des données ...
           ");
        System . out . println ( " Génération du contenu ... " ) ;
        System . out . println ( " Sauvegarde en CSV . " ) ;
    }
}
5.24. LE PATTERN TEMPLATE METHOD                                              407
    Dans ce cas une partie du code est dupliqué. RapportPDF et RapportCSV
répètent les mêmes étapes. Il peut être également difficile d’ajouter une nou-
velle étape. Si l’on doit modifier le processus, il faut mettre à jour toutes les
classes. Il n’y a pas de structure claire. Le flux du traitement est dispersé dans
plusieurs classes.
    Le pattern Template Method propose de créer une classe Rapport avec la
structure générale du traitement (Template Method). Les sous-classes im-
plémentent uniquement les étapes spécifiques (RapportPDF, RapportCSV).

5.24.2     Implémentation du Template Method
    L’implémentation suit plusieurs étapes :
  — définir une classe Template avec la structure de l’algorithme.
  — implémenter des méthodes abstraites pour les étapes spécifiques.
  — créer des sous-classes (ConcreteClass) qui fournissent les implémen-
    tations spécifiques.




         FIGURE 5.25 – Diagramme UML du pattern Template Method

    Définition de la classe Template (structure de l’algorithme)
public abstract class Rapport {
408                         CHAPITRE 5. LES PATRONS DE CONCEPTION


       // Méthode Template définissant la structure de l ’
          algorithme
       public final void genererRapport () {
           recupererDonnees () ;
           genererContenu () ;
           sauvegarder () ;
       }

       // Étapes spécifiques à       définir par les sous -
          classes
       protected abstract void       recupererDonnees () ;
       protected abstract void       genererContenu () ;
       protected abstract void       sauvegarder () ;
}

      Implémentation des sous-classes (ConcreteClass)
public class RapportPDF extends Rapport {
    @Override
    protected void recupererDonnees () {
        System . out . println ( " Récupération des données
           pour le rapport PDF . " ) ;
    }

       @Override
       protected void genererContenu () {
           System . out . println ( " Génération du contenu au
              format PDF . " ) ;
       }

       @Override
       protected void sauvegarder () {
           System . out . println ( " Sauvegarde du rapport en
              PDF . " ) ;
       }
}

public class RapportCSV extends Rapport {
    @Override
    protected void recupererDonnees () {
5.24. LE PATTERN TEMPLATE METHOD                                 409
           System . out . println ( " Récupération des données
              pour le rapport CSV . " ) ;
     }

     @Override
     protected void genererContenu () {
         System . out . println ( " Génération du contenu au
            format CSV . " ) ;
     }

     @Override
     protected void sauvegarder () {
         System . out . println ( " Sauvegarde du rapport en
            CSV . " ) ;
     }
}

    Utilisation du Template Method dans le client
public class Application {
    public static void main ( String [] args ) {
        Rapport rapportPDF = new RapportPDF () ;
        Rapport rapportCSV = new RapportCSV () ;

           System . out . println ( " === Génération du rapport
              PDF === " ) ;
           rapportPDF . genererRapport () ;

           System . out . println ( " \ n === Génération du rapport
               CSV === " ) ;
           rapportCSV . genererRapport () ;
     }
}

    Sortie console :
=== Génération du rapport PDF ===
Récupération des données pour le rapport PDF .
Génération du contenu au format PDF .
Sauvegarde du rapport en PDF .
410                           CHAPITRE 5. LES PATRONS DE CONCEPTION
=== Génération du rapport CSV ===
Récupération des données pour le rapport CSV .
Génération du contenu au format CSV .
Sauvegarde du rapport en CSV .

   Le squelette de l’algorithme est défini une seule fois et les sous-classes
implémentent uniquement les parties spécifiques.

5.24.3    Avantages du pattern Template Method
  — évite la duplication de code : La structure de l’algorithme est factorisée
    dans une seule classe.
  — facilite l’ajout de variantes : Les nouvelles implémentations héritent
    du comportement standard.
  — renforce la cohérence : Tous les objets suivent le même processus.
  — respect du principe Ouvert/Fermé (OCP) : On peut ajouter de nou-
    veaux comportements sans modifier la classe parent.

5.24.4    Problèmes et controverses du pattern Template Method
    Le système peut être rendu rigide si le pattern est mal utilisé. Si trop
d’étapes sont fixes, cela limite la flexibilité des sous-classes. Cela peut conduire
à un couplage fort. Si la classe parent change trop souvent, toutes les sous-
classes doivent être mises à jour.

5.24.5    Comment les LLM peuvent aider avec pattern Template
          Method ?
Détection des algorithmes dupliqués Un LLM peut analyser un projet
et repérer des structures répétitives dans différentes classes, suggérant une
refactorisation avec Template Method.

Génération automatique d’un Template Method Un LLM peut générer :
  — Une classe AbstractClass définissant l’algorithme de base.
  — Plusieurs ConcreteClass qui remplissent les étapes spécifiques.
5.24. LE PATTERN TEMPLATE METHOD                                                          411
 — Une méthode templateMethod() encapsulant la logique commune.

   Prompt :

   Je génère des documents Word et Excel avec les mêmes étapes (charger données :
   générer contenu : exporter). Peux-tu proposer une implémentation en Java avec
   Template Method ?



   Resultat :
   Gemini 2.5 Flash
   Je vais vous aider à implémenter le design pattern Template Method en Java pour
   la génération de documents Word et Excel. Ce pattern est idéal car il permet de
   définir le squelette d’un algorithme dans une superclasse, laissant les sous-classes
   redéfinir certaines étapes sans modifier la structure générale de l’algorithme.


   Implémentation du Pattern Template Method
   pour la Génération de Documents
   Voici l’implémentation du pattern Template Method en Java pour la génération de
   documents Word et Excel.

          Listing 5.1 – DocumentGenerator.java (Classe Abstraite)
   public abstract class DocumentGenerator {

         // Méthode template définissant le squelette
            de l ’ algorithme
         public final void generateDocument () {
             System . out . println (" Début de la
                 génération du document .") ;
             loadData () ;
             generateContent () ;
             exportDocument () ;
             System . out . println (" Fin de la génération
                 du document .") ;
         }
412                          CHAPITRE 5. LES PATRONS DE CONCEPTION

            // Étapes abstraites qui seront implémentées
               par les sous - classes
            protected abstract void loadData () ;
            protected abstract void generateContent () ;
            protected abstract void exportDocument () ;

            // Vous pouvez ajouter des " hook methods "
               avec des implémentations par défaut si
               nécessaire
            // Par exemple , pour des étapes optionnelles
            // protected void customizeExport () {
            //     // Implémentation par défaut vide
            // }
      }


          Listing 5.2 – WordDocumentGenerator.java (Classe Concrète)
      public class Word Docum entG ener ator extends
         DocumentGenerator {

            @Override
            protected void loadData () {
                System . out . println ( " Chargement des
                   données spécifiques pour le document
                   Word . " ) ;
                // Logique de chargement de données Word
                   ( ex : depuis une base de données , un
                   fichier XML )
            }

            @Override
            protected void generateContent () {
                System . out . println ( " Génération du contenu
                     pour le document Word . " ) ;
                // Logique de génération de contenu Word
                   ( ex : insertion de texte , images ,
                   tableaux )
            }
5.24. LE PATTERN TEMPLATE METHOD                                     413


         @Override
         protected void exportDocument () {
             System . out . println ( " Exportation du
                document Word au format . docx . " ) ;
             // Logique d ’ exportation Word ( ex : Apache
                 POI pour . docx )
         }
   }


       Listing 5.3 – ExcelDocumentGenerator.java (Classe Concrète)
   public class Exc el Do cum en tG en era to r extends
      DocumentGenerator {

         @Override
         protected void loadData () {
             System . out . println ( " Chargement des
                données spécifiques pour le document
                Excel . " ) ;
             // Logique de chargement de données Excel
                 ( ex : depuis un CSV , une autre feuille
                 Excel )
         }

         @Override
         protected void generateContent () {
             System . out . println ( " Génération du contenu
                 pour le document Excel . " ) ;
             // Logique de génération de contenu Excel
                 ( ex : création de feuilles , cellules ,
                formules )
         }

         @Override
         protected void exportDocument () {
             System . out . println ( " Exportation du
                document Excel au format . xlsx . " ) ;
414                                 CHAPITRE 5. LES PATRONS DE CONCEPTION

                    // Logique d ’ exportation Excel ( ex :
                       Apache POI pour . xlsx )
             }
      }


                   Listing 5.4 – Main.java (Exemple d’Utilisation)
      public class Main {
          public static void main ( String [] args ) {
              System . out . println ( " --- Génération d ’ un
                 document Word ---" ) ;
              DocumentGenerator wordGenerator = new
                 WordD ocum entG enera tor () ;
              wordGenerator . generateDocument () ;

                    System . out . println ( " \n - - - Génération d ’ un
                        document Excel ---" ) ;
                    DocumentGenerator excelGenerator = new
                       Exc el Do cu men tG en era to r () ;
                    excelGenerator . generateDocument () ;
             }
      }



      Explication de l’implémentation
          — DocumentGenerator (Classe Abstraite) : C’est la classe template qui défi-
            nit le squelette de l’algorithme. La méthode generateDocument() est la mé-
            thode template finale (final) qui contient la séquence d’étapes communes
            à tous les types de documents (loadData, generateContent, exportDocu-
            ment). Le fait qu’elle soit final empêche les sous-classes de modifier cet
            ordre. Les méthodes loadData(), generateContent(), et exportDocument()
            sont déclarées abstract. Cela force les sous-classes à fournir leur propre im-
            plémentation spécifique à chaque type de document.
          — WordDocumentGenerator        et    ExcelDocumentGenerator       (Classes
            Concrètes) : Ces classes étendent DocumentGenerator et implémentent
            les méthodes abstraites, fournissant la logique spécifique pour la géné-
            ration de documents Word et Excel, respectivement. Elles ne se soucient
5.25. CONCLUSION GÉNÉRALE SUR LES DESIGN PATTERNS                                        415

           pas de l’ordre d’exécution des étapes, car cela est géré par la méthode
           generateDocument() de la superclasse.
       — Main (Exemple d’Utilisation) : Montre comment instancier les générateurs
         spécifiques et appeler la méthode generateDocument(). Le client interagit
         uniquement avec la méthode template, sans connaître les détails d’implé-
         mentation spécifiques à chaque type de document.
    Cette approche rend votre code plus facile à maintenir et à étendre. Si vous de-
    viez ajouter un nouveau type de document (par exemple, PDF), il suffirait de créer
    une nouvelle sous-classe qui implémente les méthodes abstraites, sans modifier le
    code existant.



5.24.6    Conclusion
    Le pattern Template Method est une solution élégante pour éviter la du-
plication de code et garantir une structure commune à plusieurs algorithmes.
  — Il est idéal pour les traitements répétitifs, les systèmes de reporting, et
    les pipelines de données.
  — Il simplifie la maintenance et l’extension des comportements.
  — Avec l’IA et les LLM, il devient plus simple de détecter des algorithmes
    similaires et d’automatiser leur refactorisation avec Template Method.


5.25      Conclusion Générale sur les Design Patterns
    Les design patterns jouent un rôle fondamental dans la conception logi-
cielle moderne. Ils constituent un ensemble de solutions éprouvées aux pro-
blèmes récurrents rencontrés dans le développement d’applications orien-
tées objet. Loin d’être de simples recettes toutes faites, ils permettent aux
développeurs de structurer leur code de manière plus claire, modulaire et
maintenable, tout en facilitant la communication entre les membres d’une
équipe. Pourtant, comme toute approche méthodologique, leur utilisation
doit être réfléchie et adaptée au contexte du projet. L’émergence des Large
Language Models apporte une nouvelle perspective sur leur application, ren-
dant leur adoption plus fluide et aidant à éviter les pièges liés à leur mauvaise
implémentation.
416                          CHAPITRE 5. LES PATRONS DE CONCEPTION
5.25.1    L’importance des Design Patterns dans la conception lo-
          gicielle
     L’une des principales forces des design patterns est qu’ils permettent de
réduire la complexité du développement logiciel. En définissant des struc-
tures réutilisables et bien identifiées, ils encouragent un code plus modu-
laire, moins couplé et donc plus facile à maintenir. Un projet bien conçu avec
des patterns appropriés sera naturellement plus évolutif, puisqu’il sera pos-
sible d’ajouter de nouvelles fonctionnalités sans modifier le coeur du sys-
tème.
     Un autre aspect essentiel des design patterns est leur rôle de langage
commun entre développeurs. Lorsque deux ingénieurs discutent d’une ar-
chitecture logicielle et mentionnent l’utilisation d’un pattern tel que Fac-
tory Method, Observer ou Decorator, ils comprennent immédiatement l’in-
tention derrière cette conception. Cette standardisation de la terminologie
permet de raccourcir les discussions techniques et d’améliorer la lisibilité
du code pour ceux qui le reprennent par la suite.
     Enfin, les design patterns sont particulièrement utiles lorsqu’un projet
nécessite une interopérabilité entre plusieurs systèmes ou lorsqu’il s’appuie
sur des bibliothèques tierces qui n’ont pas été conçues pour s’intégrer na-
tivement. Un Adapter peut ainsi permettre d’unifier différentes interfaces
sans modifier leur implémentation originale, tandis qu’un Facade simplifie
l’utilisation de composants complexes en exposant une interface plus intui-
tive.

5.25.2    Les limites et pièges des Design Patterns
     Bien qu’ils soient un formidable outil pour concevoir des architectures
solides, les design patterns ne sont pas exempts de limites. L’un des premiers
écueils réside dans leur surutilisation. Il est tentant, lorsqu’on apprend ces
concepts, d’essayer de les appliquer partout, même lorsque le problème ne
le justifie pas. Or, un pattern introduit inutilement peut alourdir la structure
du projet, le rendant plus complexe et moins lisible qu’un simple bloc de
code direct.
     Une autre difficulté vient du fait que certains patterns peuvent rendre
le code plus difficile à comprendre, en particulier pour des développeurs
5.25. CONCLUSION GÉNÉRALE SUR LES DESIGN PATTERNS                          417
moins expérimentés. Par exemple, un Memento ou un Mediator bien appli-
qué peuvent améliorer la flexibilité d’un programme, mais ils peuvent aussi
introduire une couche d’indirection supplémentaire qui rend plus difficile
la compréhension du flux d’exécution. Il est donc crucial d’évaluer si l’utili-
sation d’un pattern simplifie réellement le développement ou si elle ne fait
que masquer un problème sous-jacent dans la conception du projet.
    Par ailleurs, certains patterns peuvent entraîner un surcoût en termes
de performances s’ils sont utilisés de manière inappropriée. Le Flyweight,
par exemple, est conçu pour optimiser l’utilisation de la mémoire, mais si
le partage d’objets est mal géré, cela peut entraîner des fuites mémoire ou
des erreurs de synchronisation en environnement concurrentiel. De même,
un Singleton mal implémenté peut générer des problèmes de performance
dans un contexte multithreadé, nécessitant l’ajout de mécanismes de syn-
chronisation coûteux.
    L’une des erreurs courantes est également de considérer les design pat-
terns comme une fin en soi, plutôt que comme un moyen d’améliorer la
conception. Certains développeurs tombent dans le piège de vouloir appli-
quer systématiquement un pattern dès qu’un problème se présente, au lieu
de se demander si une solution plus simple ne serait pas plus appropriée.
L’approche pragmatique consiste à toujours chercher la solution la plus li-
sible, la plus maintenable et la plus performante, qu’elle repose ou non sur
un pattern formel.


5.25.3    L’apport des LLM dans l’usage des Design Patterns
    L’arrivée des LLM (Large Language Models) comme ChatGPT, Gemini,
Claude ou Copilot apporte une nouvelle dimension à l’adoption et à l’utili-
sation des design patterns dans le développement logiciel. Ces modèles per-
mettent aux développeurs de gagner du temps en automatisant certaines
tâches répétitives et en suggérant des solutions adaptées à leurs besoins.
    L’un des premiers bénéfices des LLM est leur capacité à détecter les struc-
tures inappropriées ou sous-optimisées dans un projet. Par exemple, un mo-
dèle d’IA peut analyser un fichier de code source et identifier des cas où
un pattern comme Strategy ou Command pourrait être utilisé à la place de
longues structures if-else. Cette capacité d’analyse permet de prévenir les
418                          CHAPITRE 5. LES PATRONS DE CONCEPTION
erreurs de conception et d’orienter les développeurs vers des solutions plus
robustes.
     Un autre avantage significatif est la génération automatique de code basé
sur des patterns bien établis. Lorsqu’un développeur souhaite intégrer un
Observer, un Builder ou un State Pattern dans son projet, un LLM peut lui
fournir un exemple de code bien structuré, avec les classes et interfaces né-
cessaires, ainsi que des explications détaillées sur son fonctionnement. Cette
approche réduit le temps d’apprentissage et d’implémentation, tout en as-
surant que les bonnes pratiques sont respectées.
     L’IA est également un excellent outil pour refactoriser du code existant
afin de mieux tirer parti des design patterns. Plutôt que de passer en revue
manuellement une base de code pour identifier les endroits où un pattern
pourrait être bénéfique, un modèle d’IA peut analyser et proposer une re-
structuration intelligente, en générant les classes et interfaces nécessaires à
la mise en place du pattern choisi.
     Enfin, les LLM facilitent la documentation et la transmission des connais-
sances sur les design patterns. Ils peuvent non seulement expliquer un pat-
tern en détail, mais aussi fournir des analogies et des cas d’usage concrets
adaptés au contexte du projet. Cette capacité est particulièrement utile pour
les équipes de développement, qui peuvent s’appuyer sur l’IA pour amélio-
rer leur compréhension des concepts de conception logicielle et leur appli-
cation pratique. Conclusion : Vers une utilisation raisonnée et efficace des
Design Patterns
     Les design patterns constituent un socle fondamental du génie logiciel,
permettant de structurer les applications de manière claire, extensible et
maintenable. Leur utilisation judicieuse apporte de nombreux bénéfices,
notamment en termes de modularité, réutilisabilité et séparation des pré-
occupations. Cependant, il est essentiel de les employer avec discernement,
en veillant à ce qu’ils simplifient réellement le développement au lieu de
l’alourdir.
     L’émergence des LLM et des outils d’IA ouvre de nouvelles perspectives
pour l’intégration et l’apprentissage des design patterns. Grâce à leur capa-
cité d’analyse et de génération automatique, ces modèles permettent d’opti-
miser la conception des logiciels, d’accélérer le développement et de faciliter
la maintenance du code.
5.25. CONCLUSION GÉNÉRALE SUR LES DESIGN PATTERNS                          419
     Cependant, malgré leur potentiel, les LLM ne remplacent pas l’expérience
et le jugement humain. Ils sont avant tout des assistants, et il revient aux dé-
veloppeurs de décider quand et comment appliquer un pattern en fonction
du contexte. Une approche équilibrée consiste à comprendre en profondeur
les concepts, à utiliser l’IA comme un outil de support, et à toujours privilé-
gier la clarté, la simplicité et la maintenabilité du code.
     Dans un monde où le développement logiciel évolue rapidement, les
design patterns restent une boussole précieuse pour concevoir des appli-
cations robustes et évolutives. Avec l’appui des LLM, ils deviennent encore
plus accessibles, offrant aux développeurs de nouvelles façons de créer du
code de qualité tout en optimisant leur productivité.
420   CHAPITRE 5. LES PATRONS DE CONCEPTION
Chapitre 6

Conclusion Générale :
L’Analyse et la Conception
Logicielle à l’Ère des LLM

     L’évolution des technologies logicielles n’a jamais été aussi rapide que
ces dernières années. La conception et l’analyse des logiciels, qui étaient au-
trefois des disciplines strictement humaines fondées sur des méthodologies
formelles et une expérience accumulée, sont aujourd’hui profondément im-
pactées par l’intelligence artificielle et, en particulier, par les Large Language
Models (LLM). Ces modèles, capables de traiter et générer du code, de pro-
poser des architectures, d’automatiser la documentation et même d’identi-
fier des erreurs conceptuelles, redéfinissent les pratiques traditionnelles de
l’ingénierie logicielle.
    Dans cet ouvrage, nous avons exploré les principes fondamentaux de
l’analyse et de la conception logicielle, en mettant en lumière l’importance
de méthodologies rigoureuses, de principes bien établis comme SOLID et
GRASP, ainsi que des design patterns permettant de structurer un code main-
tenable et évolutif. L’intégration des LLM dans ces processus représente une
révolution, mais une révolution qui doit être comprise et maîtrisée pour en
tirer les meilleurs bénéfices sans tomber dans les pièges d’une automatisa-
tion excessive.


                                       421
422                                  CHAPITRE 6. CONCLUSION GÉNÉRALE
6.1     L’Essence de l’Analyse et de la Conception Logi-
        cielle

    L’analyse et la conception logicielle reposent sur une compréhension ap-
profondie des besoins métiers, une structuration claire des responsabilités
et une modélisation efficace des interactions entre les composants d’un sys-
tème.


6.1.1   L’Analyse comme Pilier Fondamental

    L’analyse est la première étape incontournable du développement logi-
ciel. Elle permet de décomposer le problème, d’identifier les exigences fonc-
tionnelles et non fonctionnelles, et de structurer les entités et leurs relations.
Sans une analyse bien menée, la conception risque d’être biaisée, inefficace
ou trop rigide pour évoluer. Les techniques traditionnelles comme les cas
d’utilisation, ou encore les diagrammes de séquence et de classes jouent
un rôle essentiel dans la compréhension et la formalisation des besoins.
Elles garantissent que l’équipe de développement, les parties prenantes et
les clients partagent une vision commune du système à concevoir.


6.1.2   La Conception comme Garantie d’Évolutivité

    Si l’analyse permet de définir quoi faire, la conception répond à la ques-
tion du comment. Elle s’appuie sur des principes bien définis qui assurent
la cohésion et la flexibilité du système. Nous avons détaillé dans ce livre les
principes SOLID, qui favorisent la modularité, la responsabilité unique et
l’ouverture aux extensions sans modifier le code existant, et les principes
GRASP, qui aident à distribuer intelligemment les responsabilités entre les
objets.
    Ces méthodologies, bien qu’éprouvées, sont souvent mises à l’épreuve
par les défis modernes du développement logiciel : des cycles de livraison
plus courts, des architectures de plus en plus distribuées, et des besoins mé-
tiers en perpétuelle évolution.
6.2. L’IMPACT DES LLM SUR L’ANALYSE ET LA CONCEPTION                      423
6.2     L’Impact des LLM sur l’Analyse et la Conception
   Avec l’arrivée des Large Language Models, l’ingénierie logicielle entre
dans une ère où les machines peuvent aider à penser, structurer et auto-
matiser certaines tâches conceptuelles. Mais jusqu’où peut aller cette aide ?


6.2.1   Une Assistance Précieuse dans la Modélisation et la Docu-
        mentation
     Les LLM sont aujourd’hui capables de générer des diagrammes UML à
partir d’une simple description textuelle, de produire des cas d’utilisation
détaillés, et même d’identifier les entités et relations clés d’un domaine mé-
tier. Ces fonctionnalités permettent un gain de temps considérable, en par-
ticulier dans les phases exploratoires où il faut rapidement structurer une
première vision du système.
     La documentation, souvent négligée dans les projets en raison de son as-
pect chronophage, bénéficie également de ces modèles. Un LLM peut ana-
lyser un projet existant, en extraire les concepts clés et générer une docu-
mentation claire et lisible, facilitant ainsi l’onboarding des nouveaux déve-
loppeurs et réduisant la dette technique liée au manque d’informations sur
l’architecture du système.


6.2.2   L’Optimisation de la Conception et la Détection des Ano-
        malies
    Les principes SOLID et GRASP sont souvent bien connus des architectes
logiciels expérimentés, mais leur application peut être inconsistante dans
des bases de code complexes. Les LLM offrent une capacité d’analyse avan-
cée, capable de détecter des violations de ces principes, comme un couplage
excessif, une cohésion trop faible ou encore des classes qui enfreignent le
principe de responsabilité unique.
    Ils peuvent aussi suggérer des refactorisations basées sur les design pat-
terns, en proposant par exemple d’appliquer Strategy au lieu d’une succes-
sion de conditions if-else, ou d’utiliser Factory Method pour séparer la créa-
tion d’objets de leur utilisation.
424                                  CHAPITRE 6. CONCLUSION GÉNÉRALE
6.2.3   Les Limites des LLM dans la Conception
    Bien que leur potentiel soit immense, les LLM ne remplacent pas l’expé-
rience et l’intuition des ingénieurs logiciels. Il est essentiel de garder en tête
que ces modèles sont prédictifs et ne disposent pas d’une compréhension
réelle des contraintes métiers et des enjeux à long terme d’un projet.
    Ils peuvent, par exemple, suggérer des solutions inadaptées parce qu’ils
se basent sur des patterns génériques sans prendre en compte le contexte
précis. De même, ils peuvent manquer de créativité dans la résolution de
problèmes spécifiques qui ne correspondent pas à des schémas connus dans
leur corpus d’apprentissage.
    Un autre défi est l’automatisation aveugle. Si un développeur se repose
entièrement sur un LLM pour concevoir son architecture, il risque de perdre
la maîtrise de son propre code et de générer une dette technique invisible
qui apparaîtra seulement lorsque des évolutions seront nécessaires.


6.3     Vers une Approche Hybride : L’Ingénieur Augmenté
    L’avenir de l’ingénierie logicielle ne repose pas sur le remplacement des
concepteurs par l’IA, mais plutôt sur une collaboration intelligente entre les
humains et les modèles d’IA. Un ingénieur logiciel doté de compétences so-
lides en analyse et conception, et qui sait utiliser les LLM comme un assis-
tant plutôt que comme un substitut, sera plus efficace, plus rapide et plus
précis dans son travail.


6.3.1   L’Humain au Coeur de la Conception
    Les décisions architecturales ne peuvent pas être purement algorithmiques.
Elles impliquent des compromis, des choix stratégiques et une anticipation
des évolutions futures du projet. Un LLM peut aider à structurer ces choix,
mais c’est toujours le concepteur qui doit valider, adapter et contextualiser
les solutions proposées.
    Les LLM doivent être vus comme un outil permettant d’améliorer l’ingé-
nierie logicielle, et non comme une entité autonome prenant des décisions.
L’ingénieur doit rester critique face aux suggestions et ne pas hésiter à chal-
6.4. UNE NOUVELLE ÈRE POUR L’INGÉNIERIE LOGICIELLE                               425
lenger les propositions d’un modèle pour s’assurer qu’elles sont réellement
adaptées au besoin.

6.3.2    Une Synergie entre Intelligence Artificielle et Conception
         Logicielle
     Dans les années à venir, la conception logicielle continuera d’évoluer
sous l’influence des avancées en IA. On peut imaginer des LLM encore plus
performants, capables de générer des architectures évolutives, d’analyser en
profondeur des bases de code massives et de proposer des solutions adap-
tées aux contraintes métiers spécifiques.
     Cette évolution nécessitera cependant une responsabilisation accrue des
développeurs accompagnée d’une montée en compétences plus rapide. Ils
devront s’assurer que ces outils sont utilisés de manière éthique, réfléchie et
contrôlée. L’objectif ultime reste de créer des logiciels de qualité, durables et
maintenables, et l’intelligence humaine avec toutes ses dimensions restera
l’élément clé dans cette équation.


6.4     Une Nouvelle Ère pour l’Ingénierie Logicielle
    L’analyse et la conception logicielle sont au coeur de la réussite des pro-
jets informatiques, et leur importance ne fait que croître à mesure que les
systèmes deviennent plus complexes et interconnectés. Les LLM offrent une
opportunité inédite d’optimiser ces processus, en accélérant la génération
de modèles, en détectant les incohérences et en améliorant la documenta-
tion.
    Mais au-delà de leur puissance, ils rappellent un principe fondamental
de l’ingénierie logicielle : un bon outil n’est utile que s’il est utilisé intelligem-
ment. L’avenir appartient à ceux qui sauront tirer parti des avancées techno-
logiques tout en conservant un esprit critique et une maîtrise approfondie
des principes fondamentaux de la conception logicielle.
426   CHAPITRE 6. CONCLUSION GÉNÉRALE
Annexe A

Exemple d’analyse

A.1     Exemple d’une séquence d’interview complète
A.1.1   Contexte du projet
    Une entreprise souhaite développer une nouvelle application de gestion
de tâches destinée à ses employés. Actuellement, les collaborateurs utilisent
plusieurs outils différents, ce qui complique la coordination et le suivi des
projets. L’objectif est de concevoir une plateforme unique, intuitive et colla-
borative.

A.1.2   Préparation de l’interview
   Avant de mener l’entretien, l’analyste a :
  — Identifié les utilisateurs finaux comme partie prenante clé du projet.
  — Défini les objectifs de l’interview :
        — Identifier les fonctionnalités essentielles de la nouvelle applica-
          tion.
        — Comprendre les frustrations des utilisateurs avec les outils ac-
          tuels.
        — Recueillir des idées d’amélioration.
  — Rédigé un guide d’entretien structuré.


                                     427
428                                     ANNEXE A. EXEMPLE D’ANALYSE
A.1.3   Guide d’entretien
   L’entretien est semi-structuré, combinant des questions ouvertes et des
questions plus ciblées.
  1. Introduction
        — Présentation du projet et de l’objectif de l’entretien.
        — Assurer à l’interviewé que ses réponses seront utilisées pour amé-
          liorer son expérience de travail.
  2. Expérience avec les outils actuels
        — Quels outils utilisez-vous actuellement pour gérer vos tâches ?
        — Quels sont les principaux problèmes que vous rencontrez avec
          ces outils ?
        — Pouvez-vous me décrire un scénario typique où vous utilisez ces
          outils ?
  3. Besoins et attentes pour la nouvelle application
        — Quelles fonctionnalités trouvez-vous essentielles dans un outil
          de gestion de tâches ?
        — Quels aspects de votre travail pourraient être optimisés avec un
          nouvel outil ?
        — Existe-t-il des fonctionnalités spécifiques que vous aimeriez voir
          implémentées ?
  4. Contraintes et préférences
        — Avez-vous des contraintes techniques (accès mobile, intégration
          avec d’autres logiciels) ?
        — Préférez-vous une interface simplifiée ou un outil avec des fonc-
          tionnalités avancées ?
  5. Clôture et validation
        — Y a-t-il des points que nous n’avons pas abordés et qui vous semblent
          importants ?
        — Seriez-vous disponible pour tester une version préliminaire de
          l’application ?
A.1. EXEMPLE D’UNE SÉQUENCE D’INTERVIEW COMPLÈTE                               429
A.1.4     Déroulement de l’entretien (transcription fictive)

        Analyste : Merci de prendre le temps de répondre à cet entre-
        tien. Nous développons une nouvelle application de gestion de
        tâches et nous aimerions comprendre vos besoins et attentes.
        Utilisateur : Bien sûr, je travaille actuellement sur plusieurs pro-
        jets en parallèle, donc un bon outil de gestion serait très utile.
        Analyste : Quels outils utilisez-vous actuellement pour organi-
        ser votre travail ?
        Utilisateur : J’utilise principalement Trello, mais certains col-
        lègues préfèrent Asana ou Notion, donc on passe souvent d’un
        outil à l’autre.
        Analyste : Cela doit rendre la collaboration difficile. Quels pro-
        blèmes rencontrez-vous avec ces outils ?
        Utilisateur : Oui, surtout pour suivre l’avancement des tâches.
        Parfois, une tâche est marquée comme terminée dans Trello, mais
        pas dans Asana. On perd du temps à tout synchroniser.
        Analyste : Je vois. Idéalement, quelles fonctionnalités aimeriez-
        vous avoir dans un outil unique ?
        Utilisateur : Un tableau de bord clair avec toutes les tâches et
        leur statut. Une intégration avec nos mails serait aussi pratique
        pour convertir automatiquement un e-mail en tâche.
        Analyste : Intéressant ! Concernant l’accès à l’application, avez-
        vous une préférence pour un usage sur mobile ou uniquement
        sur ordinateur ?
        Utilisateur : Le mobile serait un vrai plus, surtout pour suivre
        l’évolution des tâches en déplacement.
        Analyste : Merci pour vos réponses. Pour terminer, seriez-vous
        intéressé à tester une version bêta de l’application lorsque nous
        aurons un prototype fonctionnel ?
        Utilisateur : Oui, bien sûr. J’aimerais voir comment ça fonctionne
        et donner mon avis.
430                                        ANNEXE A. EXEMPLE D’ANALYSE
A.1.5   Exploitation des résultats

    Après l’interview, l’analyste rédige une synthèse des besoins et priorise
les exigences.
    Synthèse des exigences recueillies

  — Problème principal : Trop d’outils de gestion différents, ce qui com-
    plique le suivi des tâches.
  — Besoins fonctionnels :

        — Unification des outils dans une seule plateforme.
        — Synchronisation des tâches en temps réel entre utilisateurs.
        — Conversion automatique des e-mails en tâches.
        — Accès mobile pour suivre les tâches en déplacement.

  — Contraintes techniques :

        — Interface claire et intuitive (éviter un logiciel trop complexe).
        — Intégration avec les outils existants (emails, calendrier).

  — Prochaines étapes :

        — Valider ces exigences auprès d’autres utilisateurs pour identifier
          les tendances communes.
        — Prioriser les fonctionnalités essentielles.
        — Commencer une phase de prototypage.


A.1.6   Conclusion

    Cet entretien a permis de mettre en évidence les frustrations des utili-
sateurs avec les outils actuels et d’identifier des fonctionnalités clés pour la
nouvelle application. La prochaine étape consistera à valider ces exigences
avec d’autres parties prenantes et à les formaliser dans le cahier des charges
du projet.
A.2. EXEMPLE D’INTERVIEW COMPLÈTE                                            431
A.2     Exemple d’une interview complète Gestion des
        plannings en caserne de pompiers
A.2.1    Contexte du projet
    Une caserne de pompiers souhaite moderniser son système de gestion
des plannings. Actuellement, les plannings sont gérés via un tableur Excel et
une ardoise physique dans la salle de repos. Ce système entraîne des erreurs
de planning, des oublis et des conflits d’affectation. L’objectif est de dévelop-
per une application permettant une gestion automatisée des plannings,
des astreintes et des interventions.

A.2.2    Préparation de l’interview
   Avant de mener l’entretien, l’analyste a :
  — Identifié l’officier responsable des plannings comme utilisateur clé du
    futur système.
  — Défini les objectifs de l’interview :
        — Comprendre les processus actuels de gestion des plannings.
        — Identifier les problèmes récurrents avec le système existant.
        — Recueillir les besoins et attentes pour une solution numérique.
  — Préparé un guide d’entretien structuré.

A.2.3    Guide d’entretien
   L’entretien est semi-structuré et aborde les thématiques suivantes :
   1. Introduction
        — Présentation du projet et de l’objectif de l’entretien.
        — Assurer à l’interviewé que ses réponses seront confidentielles et
          exploitées pour améliorer le service.
   2. Méthodes actuelles de gestion des plannings
        — Comment sont actuellement organisés les plannings de la ca-
          serne ?
432                                           ANNEXE A. EXEMPLE D’ANALYSE
         — Quels sont les outils utilisés pour gérer les rotations et les as-
           treintes ?
         — Quels types de problèmes rencontrez-vous avec ce système ?
  3. Besoins et attentes pour le nouvel outil
         — Quelles fonctionnalités trouvez-vous essentielles dans un logi-
           ciel de gestion des plannings ?
         — Quels gains de temps attendez-vous d’un tel système ?
         — Le système devrait-il être accessible via une application mobile ?
  4. Contraintes spécifiques
         — Le logiciel doit-il prendre en compte des règles spécifiques de ro-
           tation des équipes ?
         — Comment gérer les absences imprévues et leur remplacement ?
         — Quelles autres intégrations seraient utiles (ex. : lien avec un logi-
           ciel d’alerte d’intervention) ?
  5. Clôture et validation
         — Y a-t-il des aspects que nous n’avons pas abordés mais qui vous
           semblent essentiels ?
         — Seriez-vous intéressé par une phase de test d’un prototype ?

A.2.4     Déroulement de l’entretien (transcription fictive)
        Analyste : Bonjour Capitaine, merci d’avoir accepté cet entre-
        tien. Nous travaillons sur un projet visant à améliorer la gestion
        des plannings dans les casernes de pompiers et nous aimerions
        comprendre vos besoins.
        Officier : Bonjour, pas de problème. C’est vrai que notre gestion
        actuelle des plannings est compliquée, alors une solution nu-
        mérique pourrait être utile.
        Analyste : Pouvez-vous nous expliquer comment sont actuelle-
        ment organisés les plannings dans votre caserne ?
        Officier : Nous utilisons principalement un tableau Excel pour
        planifier les rotations, les astreintes et les jours de repos. Mais il
A.2. EXEMPLE D’INTERVIEW COMPLÈTE                                           433
      y a aussi une ardoise dans la salle de repos pour noter les ajus-
      tements de dernière minute.
      Analyste : Quels sont les principaux problèmes que vous ren-
      contrez avec ce système ?
      Officier : L’actualisation des plannings est manuelle et sujette
      aux erreurs. Parfois, un pompier en astreinte est indisponible,
      mais l’information n’est pas mise à jour à temps. Résultat, lors
      d’une alerte, on se retrouve avec un sous-effectif imprévu.
      Analyste : Quels aspects du planning nécessiteraient une meilleure
      automatisation ?
      Officier : Il faudrait un système qui gère automatiquement les
      affectations en fonction des disponibilités et qui envoie des no-
      tifications aux pompiers en cas de changement.
      Analyste : Pensez-vous qu’un accès mobile serait utile ?
      Officier : Oui, cela permettrait aux pompiers de consulter leur
      planning en temps réel et de signaler rapidement une indispo-
      nibilité.
      Analyste : Avez-vous des règles spécifiques à respecter dans la
      répartition des équipes ?
      Officier : Oui, les équipes doivent être équilibrées en fonction
      des compétences. Par exemple, on ne peut pas avoir une équipe
      sans conducteur habilité ou sans infirmier.
      Analyste : Un dernier point, aimeriez-vous que le logiciel puisse
      s’intégrer à d’autres systèmes existants ?
      Officier : Oui, ce serait idéal s’il pouvait être lié à notre système
      d’alerte pour déclencher automatiquement des notifications en
      cas d’urgence.
      Analyste : Merci beaucoup pour votre temps et vos réponses.
      Nous vous tiendrons informé des prochaines étapes du projet.
      Officier : Avec plaisir, j’ai hâte de voir ce que vous allez proposer !
    Exploitation des résultats
    Après l’interview, l’analyste rédige une synthèse des besoins et priorise
les exigences.
434                                        ANNEXE A. EXEMPLE D’ANALYSE
A.2.5     Synthèse des exigences recueillies
     — Problème principal : Gestion manuelle des plannings entraînant des
       erreurs et des conflits d’affectation.
     — Besoins fonctionnels :
         — Automatisation des affectations selon les disponibilités.
         — Gestion des absences et remplacement en temps réel.
         — Notifications automatiques aux pompiers lors des changements
           de planning.
         — Accès mobile pour consultation rapide des plannings.
     — Contraintes techniques :
         — Intégration avec le système d’alerte d’intervention.
         — Interface intuitive et facile d’accès pour le personnel.
         — Gestion des compétences dans l’affectation des équipes.

A.2.6     Conclusion
     Cet entretien a permis d’identifier les difficultés rencontrées avec les ou-
tils actuels et les fonctionnalités essentielles du futur logiciel. La prochaine
étape consistera à valider ces exigences avec d’autres responsables et utili-
sateurs avant d’entamer la phase de conception.

A.2.7     Interview avec un pompier Gestion des plannings en ca-
          serne
   Contexte de l’interview
   L’objectif de cet entretien est de recueillir les besoins d’un pompier concer-
nant la gestion des plannings en caserne. Actuellement, les plannings sont
gérés via un tableur Excel et un tableau blanc dans la salle de repos, ce qui
entraîne des erreurs, des oublis et un manque de visibilité.
   Déroulement de l’entretien
A:      Bonjour Commandant, merci de me recevoir. J’aimerais en sa-
        voir plus sur votre gestion des plannings, histoire qu’on puisse
        vous proposer quelque chose qui vous facilite vraiment la tâche.
A.2. EXEMPLE D’INTERVIEW COMPLÈTE                                            435
C:   Bonjour ! Ah oui, ce serait pas du luxe, parce qu’actuellement
     c’est le bazar. On a un tableau Excel qui fait le job, mais dès qu’il
     y a un changement de dernière minute, c’est la galère.
A:   Comment ça se passe concrètement quand il y a un change-
     ment ?
C:   Ben, imagine, un pompier tombe malade Il m’appelle, et là je
     dois trouver un remplaçant. Donc je prends mon téléphone, je
     checke dans mon tableau qui est dispo, j’appelle, j’attends une
     réponse, et souvent ça prend du temps. Résultat, parfois on se
     retrouve en sous-effectif à un moment critique.
A:   Donc idéalement, l’application devrait gérer ce genre d’imprévu
     toute seule, proposer automatiquement un remplaçant ?
C:   Oui, exactement ! Si elle pouvait faire ça, franchement, on ga-
     gnerait un temps fou.
A:   Et au niveau des horaires, comment ça fonctionne ?
C:   On est sur un système de gardes de 24 heures. Un pompier tra-
     vaille 24 heures d’affilée, puis il a 48 heures de repos. C’est notre
     base, mais après, y’a des variations. On a aussi des équipes spé-
     cialisées, comme les plongeurs, l’équipe GRIMP Ceux-là doivent
     être toujours disponibles en cas d’alerte.
A:   Donc si je comprends bien, l’application devrait automatiser la
     planification des gardes en respectant ces cycles et en s’assurant
     qu’il y ait toujours des spécialistes de chaque catégorie ?
C:   Oui, et qu’elle prévienne si on fait une erreur. Par exemple, si par
     accident je mets un pompier deux jours de suite, ou si j’oublie de
     mettre un plongeur dans l’équipe de garde, ce serait bien que
     l’application me le signale.
A:   On revient aux absences : aujourd’hui, un pompier vous appelle
     directement ?
C:   Oui, ou il m’envoie un message. Mais parfois, c’est au dernier
     moment, et ça complique tout.
A:   Donc, si l’application permettait aux pompiers de déclarer leur
     absence en ligne, ça simplifierait la gestion ?
C:   Oui, à condition que ça prévienne directement le chef de garde.
     Et encore mieux, si l’appli pouvait proposer automatiquement
436                                     ANNEXE A. EXEMPLE D’ANALYSE
      un remplaçant en fonction des disponibilités et du quota d’heures,
      ce serait parfait.
A:    Ça éviterait les allers-retours, en gros.
C:    C’est ça ! Parce que quand tu dois appeler trois ou quatre per-
      sonnes avant de trouver quelqu’un, ça devient vite infernal.
A:    Aujourd’hui, comment les pompiers sont-ils informés de leurs
      plannings ?
C:    On affiche ça sur un tableau à la caserne, et on envoie parfois
      des SMS. Mais honnêtement, y’en a toujours un qui dit qu’il n’a
      pas vu ou qu’il a oublié
A:    Donc des notifications automatiques sur leur téléphone ou par
      e-mail, ce serait utile ?
C:    Oh oui, et pas juste pour le planning, mais aussi pour les chan-
      gements de dernière minute. Si un gars est remplacé, il faut que
      tout le monde le sache, pas juste lui.
A:    Donc une sorte de messagerie interne aussi ?
C:    Oui, mais un truc simple. On n’a pas besoin d’un réseau social,
      juste un moyen clair et rapide pour communiquer entre nous.
A:    Qui doit pouvoir modifier quoi dans l’application ?
C:    Bonne question. Chaque pompier doit voir son propre planning,
      mais il ne doit pas pouvoir changer ses gardes lui-même. Il peut
      juste faire une demande d’échange qui sera validée par le chef
      de garde.
A:    Et le chef de garde, lui, peut modifier le planning ?
C:    Oui, mais pas n’importe comment. Il peut juste valider ou refu-
      ser les demandes de changement, pas modifier les gardes prin-
      cipales. Ça, c’est le rôle du commandement.
A:    Donc on a trois niveaux d’accès :
      Pompiers → Consultation de leur planning, demande de chan-
      gement.
      Chefs de garde → Validation des demandes, gestion des rempla-
      cements.
      Commandement → Modification globale des plannings.
C:    Exactement.
A:    Y’a-t-il des règles à respecter en termes de temps de travail ?
A.2. EXEMPLE D’INTERVIEW COMPLÈTE                                             437
C:      Ah oui, on a des limites très strictes. Un pompier ne peut pas dé-
        passer 48 heures de travail par semaine, et il doit avoir 11 heures
        de repos minimum entre deux services.
A:      Donc l’application doit empêcher la création d’un planning non
        conforme ?
C:      Oui, elle doit refuser une modification qui dépasse ces limites.
        Ça éviterait bien des erreurs.
A:      Avant qu’on termine, y a-t-il d’autres éléments que vous auriez
        aimé mentionner ?
C:      Hmm Oui, j’y pense ! Est-ce que l’application pourrait générer
        automatiquement des rapports sur les heures travaillées par pom-
        pier, pour qu’on puisse les envoyer à l’administration sans tout
        recalculer à la main ?
A:      Bonne idée ! Un tableau de bord qui récapitule les heures effec-
        tuées par pompier, avec export au format PDF ou Excel, ça pour-
        rait simplifier votre suivi.
C:      Exactement. Et aussi, si l’application pouvait prévoir les besoins
        en effectifs pour les gros événements (ex. feux d’artifice du 14
        juillet), ça nous aiderait beaucoup en amont.
A:      Très bon point ! On peut ajouter une gestion des événements ex-
        ceptionnels, avec une estimation automatique du personnel né-
        cessaire.
C:      Ah ben là, on aurait vraiment un outil complet !


A.2.8     Synthèse des résultats de l’interview
      Problèmes identifiés
     — Manque de centralisation des plannings (tableau physique, fichiers
       Excel dispersés).
     — Absences non signalées à temps, entraînant des sous-effectifs impré-
       vus.
     — Difficulté à gérer les remplacements rapidement.
     — Aucune notification automatique en cas de changement de planning.
438                                        ANNEXE A. EXEMPLE D’ANALYSE
  — Règles d’affectation non formalisées, ce qui peut entraîner une équipe
    déséquilibrée.
      Besoins fonctionnels prioritaires
  — Accès mobile au planning avec mises à jour en temps réel.
  — Système de notification automatique pour avertir des changements.
  — Gestion des absences et remplacements en temps réel.
  — Interface intuitive pour signaler ses disponibilités à l’avance.
  — Gestion des compétences et des rôles dans l’affectation des équipes.
      Contraintes spécifiques
  — Doit fonctionner sur des appareils mobiles et ordinateurs.
  — Doit respecter les règles de rotation et d’affectation des équipes.
  — Intégration possible avec le système d’alerte d’intervention.
      Prochaines étapes
  — Valider ces exigences auprès d’autres pompiers pour confirmer leur
    pertinence.
  — Structurer ces besoins en user stories et cas d’utilisation UML.
  — Proposer une maquette ou un prototype pour recueillir des premiers
    retours.

A.2.9     Conclusion
    L’entretien a mis en lumière des frustrations claires avec le système ac-
tuel et des besoins bien définis pour la future solution. Les priorités incluent
l’accès mobile au planning, un système de notification automatique, et
une gestion intelligente des absences et compétences. Ces éléments ser-
viront de base pour formaliser les exigences fonctionnelles du projet.


A.3      Exemple de Questionnaire : Amélioration de la Ges-
         tion des Plannings des Pompiers
    Dans le cadre du développement d’une nouvelle application de gestion
des plannings pour les casernes de pompiers, nous souhaitons recueillir vos
A.3. EXEMPLE DE QUESTIONNAIRE                                             439
besoins et attentes. Ce questionnaire prend environ 5 minutes à remplir et
vos réponses resteront confidentielles.
Merci pour votre participation !

A.3.1   Informations générales
   1. Depuis combien de temps êtes-vous pompier ?
   n Moins de 1 an
   n 1 à 5 ans
   n 5 à 10 ans
   n Plus de 10 ans
   2. Quelle est votre principale fonction en caserne ?
   n Pompier d’intervention
   n Officier / Responsable de garde
   n Conducteur de véhicule
   n Autre :
   3. À quelle fréquence consultez-vous votre planning ?
   n Tous les jours
   n Plusieurs fois par semaine
   n Une fois par semaine
   n Rarement

A.3.2   Expérience avec les outils actuels
    4. Quels outils utilisez-vous actuellement pour consulter votre planning ?
(Plusieurs réponses possibles)
   n Tableau blanc en caserne
   n Tableur Excel ou Google Sheets
   n Application mobile dédiée
   n Papier imprimé
440                                       ANNEXE A. EXEMPLE D’ANALYSE
  n Autre :
      5. Avez-vous déjà rencontré des erreurs dans votre planning ?
  n Oui, fréquemment
  n Oui, parfois
  n Non, jamais
   6. Si oui, quel type d’erreur avez-vous rencontré ? (Plusieurs réponses
possibles)
  n Absence non signalée d’un collègue
  n Modification du planning non communiquée
  n Affectation incorrecte des équipes
  n Conflit entre astreintes et disponibilités
  n Autre :

A.3.3     Besoins et attentes pour un nouvel outil
    7. Quelles fonctionnalités vous semblent essentielles dans un nouveau
système de gestion des plannings ? (Cochez les plus importantes)
  n Accès mobile au planning
  n Notifications en cas de changement
  n Possibilité de déclarer ses indisponibilités
  n Gestion automatique des remplacements
  n Consultation des historiques de modifications
  n Autre :
      8. Comment préférez-vous accéder à votre planning ?
  n Application mobile
  n Interface web
  n Affichage en caserne uniquement
  n Autre :
   9. Souhaiteriez-vous recevoir une notification automatique lors d’un chan-
gement de planning ?
A.3. EXEMPLE DE QUESTIONNAIRE                                              441
   n Oui, par SMS
   n Oui, par notification mobile
   n Oui, par e-mail
   n Non, ce n’est pas nécessaire
   10. Avez-vous déjà eu des difficultés à être informé d’un changement de
planning à temps ?
   n Oui, souvent
   n Oui, parfois
   n Non, jamais


A.3.4   Contraintes et validation
    11. Y a-t-il des règles spécifiques que l’outil devrait prendre en compte ?
(Plusieurs réponses possibles)
   n Respect des compétences (ex. : un chef d’agrès par équipe)
   n Gestion des astreintes en fonction des disponibilités
   n Rotation équilibrée des équipes
   n Intégration avec le système d’alerte d’intervention
   n Autre :
   12. Avez-vous des suggestions ou remarques supplémentaires ?

   13. Seriez-vous intéressé pour tester un prototype du nouvel outil ?
   n Oui
   n Non


Merci pour votre participation !
   Vos réponses seront analysées afin de concevoir un outil qui réponde réel-
lement aux besoins des pompiers en caserne.
442                                      ANNEXE A. EXEMPLE D’ANALYSE
A.3.5   Analyse des réponses
    Ce document contient un ensemble de réponses simulées au question-
naire distribué auprès des pompiers, visant à analyser les besoins en matière
de gestion des plannings.

Données collectées

 Question                Réponses
                          Profil du répondant
 Depuis combien de 2 pompiers : Moins de 1 an
 temps êtes-vous pom- 3 pompiers : 1 à 5 ans
 pier ?                  3 pompiers : 5 à 10 ans
                         2 pompiers : Plus de 10 ans
 Quelle est votre prin- 6 pompiers : Pompier d’intervention
 cipale fonction en ca- 2 pompiers : Officier / Responsable de garde
 serne ?                 1 pompier : Conducteur de véhicule
                         1 pompier : Autre (spécialiste matériel)
 À quelle fréquence 5 pompiers : Tous les jours
 consultez-vous votre 4 pompiers : Plusieurs fois par semaine
 planning ?              1 pompier : Une fois par semaine
                    Expérience avec les outils actuels
 Quels outils utilisez- 5 pompiers : Tableau blanc en caserne
 vous      actuellement 3 pompiers : Tableur Excel
 pour consulter votre 2 pompiers : Application mobile
 planning ?
 Avez-vous déjà rencon- 6 pompiers : Oui, fréquemment
 tré des erreurs dans 3 pompiers : Oui, parfois
 votre planning ?        1 pompier : Non, jamais
 Si oui, quel type d’er- 4 pompiers : Absence non signalée d’un collègue
 reur avez-vous rencon- 5 pompiers : Modification du planning non com-
 tré ?                   muniquée
                         3 pompiers : Affectation incorrecte des équipes
                         2 pompiers : Conflit entre astreintes et disponibi-
                         lités
A.3. EXEMPLE DE QUESTIONNAIRE                                          443

                  Besoins et attentes pour un nouvel outil
 Quelles fonctionnalités 8 pompiers : Accès mobile au planning
 vous semblent essen- 7 pompiers : Notifications en cas de changement
 tielles ?                 5 pompiers : Possibilité de déclarer ses indisponi-
                           bilités
                           6 pompiers : Gestion automatique des remplace-
                           ments
                           4 pompiers : Consultation des historiques de mo-
                           difications
 Comment        préférez- 6 pompiers : Application mobile
 vous accéder à votre 3 pompiers : Interface web
 planning ?                1 pompier : Affichage en caserne uniquement
 Souhaiteriez-vous         4 pompiers : Oui, par SMS
 recevoir une notifica- 5 pompiers : Oui, par notification mobile
 tion automatique lors 1 pompier : Oui, par e-mail
 d’un changement de
 planning ?
 Avez-vous déjà eu 7 pompiers : Oui, souvent
 des difficultés à être 2 pompiers : Oui, parfois
 informé d’un change- 1 pompier : Non, jamais
 ment de planning à
 temps ?
                         Contraintes et validation
 Y a-t-il des règles spé- 6 pompiers : Respect des compétences dans
 cifiques que l’outil l’équipe
 devrait prendre en 8 pompiers : Gestion des astreintes selon disponi-
 compte ?                  bilités
                           5 pompiers : Rotation équilibrée des équipes
                           4 pompiers : Intégration avec le système d’alerte
                           d’intervention
444                                       ANNEXE A. EXEMPLE D’ANALYSE

 Avez-vous des sugges-       - "Il faut un système pour signaler une absence fa-
 tions ou remarques          cilement."
 supplémentaires ?           - "L’outil doit être très simple d’utilisation, pas be-
                             soin de fonctions complexes."
                             - "Un rappel automatique pour valider son plan-
                             ning serait utile."
                             - "Si possible, synchroniser avec notre calendrier
                             personnel serait pratique."
 Seriez-vous intéressé       9 pompiers : Oui
 pour tester un proto-       1 pompier : Non
 type du nouvel outil ?


A.3.6   Résumé des tendances observées
  — La majorité des pompiers consulte leur planning tous les jours.
  — 80% des répondants ont rencontré des erreurs de planning, surtout
    liées à des absences non signalées et des modifications non commu-
    niquées.
  — Les fonctionnalités les plus demandées :
        — Accès mobile au planning (80%)
        — Notifications automatiques en cas de changement (70%)
        — Gestion des remplacements (60%)
  — La plupart des pompiers préfèrent une application mobile (60%).
  — Tous les répondants souhaitent que l’outil prenne en compte les
    disponibilités et compétences des équipes.

A.3.7   Conclusion
    Ces réponses montrent un fort besoin de numérisation des plannings,
avec un accent sur l’accessibilité mobile, les notifications automatiques et
la gestion des absences. Ces éléments seront intégrés à la phase de formali-
sation des exigences du projet.
Annexe B

Exemples de cahier des
charges générés

   A partir des besoins identifiés à partir de l’analyse de l’entretien, voici le
cahier des charges généré par les différents LLM


B.1     Claude Sonnet 2.7
      # Cahier des Charges : Application de Gestion des Plannings de Gar

## 1. Présentation du projet

### 1.1 Contexte
Le Service Départemental d’Incendie et de Secours (SDIS) souhaite se d

### 1.2 Objectifs
- Automatiser la planification des gardes en respectant les contrainte
- Faciliter la gestion des imprévus et des remplacements
- Améliorer la communication des plannings et de leurs modifications
- Garantir le respect des règles de temps de travail
- Générer des rapports statistiques pour l’administration
- Gérer les événements exceptionnels nécessitant des effectifs supplém


                                      445
446       ANNEXE B. EXEMPLES DE CAHIER DES CHARGES GÉNÉRÉS


### 1.3 Périmètre
L’application concernera l’ensemble des personnels opérationnels du SDI

## 2. Spécifications fonctionnelles

### 2.1 Gestion des utilisateurs et des accès

#### 2.1.1 Profils utilisateurs
- **Pompiers** : consultation du planning, déclaration d’absence, deman
- **Chefs de garde** : validation des demandes, gestion des remplacemen
- **Commandement** : modification globale du planning, validation final
- **Administrateurs** : gestion des droits d’accès, paramétrage de l’ap

#### 2.1.2 Gestion des droits
- Système de droits granulaires selon le profil utilisateur
- Respect de la hiérarchie des validations
- Traçabilité des actions effectuées par les utilisateurs

### 2.2 Planification des gardes

#### 2.2.1 Création et gestion des plannings
- Planification automatique respectant les cycles de garde (24h de trav
- Prise en compte des spécialités requises (plongeurs, GRIMP, etc.)
- Visualisation du planning sous différentes formes (journalier, hebdom
- Filtrage du planning par caserne, équipe, spécialité

#### 2.2.2 Vérification et validation
- Contrôle automatique du respect des règles de temps de travail (48h m
- Alerte en cas de non-conformité
- Workflow de validation à plusieurs niveaux (chef de garde, commandeme

### 2.3 Gestion des imprévus

#### 2.3.1 Déclaration d’absence
B.1. CLAUDE SONNET 2.7                                    447
- Interface permettant aux pompiers de déclarer une absence de dernièr
- Catégorisation des absences (maladie, accident, raison personnelle,
- Notification automatique aux responsables concernés

#### 2.3.2 Gestion des remplacements
- Proposition automatique de remplaçants en fonction de leur disponibi
- Filtrage des remplaçants potentiels selon des critères paramétrables
- Notification aux remplaçants proposés et suivi des réponses

### 2.4 Communication

#### 2.4.1 Notifications
- Envoi automatique de notifications lors de la publication du plannin
- Alertes en cas de modification du planning
- Choix des canaux de communication par utilisateur (e-mail, SMS, noti

#### 2.4.2 Messagerie interne
- Système de messagerie interne pour les échanges concernant les plann
- Conservation de l’historique des échanges pour traçabilité

### 2.5 Respect des règles de temps de travail

#### 2.5.1 Paramétrage des règles
- Interface d’administration pour définir les règles de temps de trava
- Prise en compte des spécificités liées aux différents statuts (profe

#### 2.5.2 Contrôle et alerte
- Vérification automatique du respect des règles lors de la création o
- Blocage des planifications non conformes
- Tableau de bord des temps de travail par agent

### 2.6 Génération de rapports

#### 2.6.1 Rapports standards
- Heures travaillées par pompier sur une période donnée
448       ANNEXE B. EXEMPLES DE CAHIER DES CHARGES GÉNÉRÉS
- Taux d’occupation des effectifs
- Statistiques sur les absences et remplacements

#### 2.6.2 Exports
- Export des rapports en format PDF
- Export des données en format Excel pour traitement externe
- Planification d’envois automatiques de rapports (hebdomadaires, mensu

### 2.7 Gestion des événements exceptionnels

#### 2.7.1 Création d’événements
- Interface de création d’événements exceptionnels avec définition de l
- Estimation automatique du personnel nécessaire basée sur des modèles

#### 2.7.2 Affectation du personnel
- Système d’appel à volontaires pour les événements exceptionnels
- Gestion des réponses et validation des affectations
- Intégration au planning général

## 3. Spécifications techniques

### 3.1 Architecture

#### 3.1.1 Type d’application
- Application web responsive accessible depuis navigateur (desktop et m
- Application mobile native pour iOS et Android (pour les notifications

#### 3.1.2 Architecture technique
- Architecture N-tiers sécurisée
- Base de données relationnelle
- API RESTful pour l’interconnexion avec d’autres systèmes

### 3.2 Sécurité

#### 3.2.1 Authentification
B.1. CLAUDE SONNET 2.7                                    449
- Authentification forte (mot de passe complexe, double authentificati
- Gestion des sessions et déconnexion automatique

#### 3.2.2 Protection des données
- Chiffrement des données sensibles
- Conformité RGPD
- Journalisation des accès et actions

### 3.3 Performance et disponibilité

#### 3.3.1 Temps de réponse
- Temps de réponse inférieur à 2 secondes pour les opérations courante
- Optimisation des requêtes de planification automatique

#### 3.3.2 Disponibilité
- Disponibilité 24/7 avec un taux de 99,9%
- Mécanismes de sauvegarde et de reprise après incident

### 3.4 Intégration

#### 3.4.1 Interfaces avec les systèmes existants
- Intégration avec le système de gestion du personnel
- Intégration avec le système de gestion des interventions
- Connexion avec les systèmes de notification (e-mail, SMS)

#### 3.4.2 Import/Export
- Import des données initiales (personnel, qualifications, spécialités
- API pour l’extraction des données par d’autres applications

## 4. Contraintes et exigences

### 4.1 Contraintes légales et réglementaires
- Respect des directives européennes sur le temps de travail
- Conformité avec le droit du travail français
- Respect des règlements internes du SDIS
450       ANNEXE B. EXEMPLES DE CAHIER DES CHARGES GÉNÉRÉS


### 4.2 Exigences d’ergonomie
- Interface intuitive adaptée aux différents profils d’utilisateurs
- Formation minimale requise pour la prise en main
- Accessibilité pour les personnes en situation de handicap

### 4.3 Exigences de maintenance
- Documentation technique complète
- Procédures de mise à jour et de maintenance
- Support technique réactif

## 5. Livrables

### 5.1 Documentation
- Spécifications détaillées
- Manuel utilisateur
- Documentation technique
- Plan de tests

### 5.2 Logiciel
- Code source commenté
- Application déployée et configurée
- Scripts de déploiement et de sauvegarde

### 5.3 Formation
- Support de formation pour les différents profils d’utilisateurs
- Sessions de formation pour les administrateurs et les utilisateurs cl

## 6. Planning et jalons

### 6.1 Phases du projet
- Phase 1 : Analyse détaillée et conception (4 semaines)
- Phase 2 : Développement du socle (8 semaines)
- Phase 3 : Développement des fonctionnalités avancées (12 semaines)
- Phase 4 : Tests et recette (4 semaines)
B.1. CLAUDE SONNET 2.7                                    451
- Phase 5 : Déploiement et formation (4 semaines)

### 6.2 Jalons clés
- J1 : Validation des spécifications détaillées
- J2 : Livraison du prototype fonctionnel
- J3 : Validation des développements du socle
- J4 : Recette utilisateur
- J5 : Mise en production

## 7. Modalités de validation

### 7.1 Critères d’acceptation
- Respect des fonctionnalités décrites dans ce cahier des charges
- Performance conforme aux exigences
- Ergonomie validée par un panel d’utilisateurs représentatifs

### 7.2 Procédure de recette
- Tests unitaires et d’intégration
- Tests de charge et de performance
- Validation fonctionnelle par les utilisateurs finaux

## 8. Conditions de maintenance et d’évolution

### 8.1 Garantie et support
- Garantie de 12 mois après la mise en production
- Support technique 5j/7 avec une réponse sous 4 heures ouvrées

### 8.2 Évolutions futures
- Processus de gestion des demandes d’évolution
- Roadmap prévisionnelle des fonctionnalités futures

## 9. Annexes

### 9.1 Glossaire
- SDIS : Service Départemental d’Incendie et de Secours
452         ANNEXE B. EXEMPLES DE CAHIER DES CHARGES GÉNÉRÉS
- GRIMP : Groupe de Reconnaissance et d’Intervention en Milieu Périlleu
- [Autres termes spécifiques au domaine]

### 9.2 Références
- Réglementation sur le temps de travail des pompiers
- Organisation hiérarchique du SDIS
- [Autres documents de référence]


B.2     Gemini 2.0 Flash
      Absolument ! Voici un cahier des charges détaillé basé sur la descr

**1. Introduction**

* **1.1. Contexte :**
    * Le service de pompiers nécessite une application de gestion des p
    * Les contraintes actuelles (affichage, SMS) entraînent des problèm
* **1.2. Objectifs :**
    * Développer une application web et/ou mobile permettant une gestio
    * Améliorer la communication et la réactivité en cas d’imprévus.
    * Garantir le respect des règles de temps de travail et des qualifi

**2. Fonctionnalités détaillées**

* **2.1. Gestion des imprévus :**
    * Déclaration en ligne des absences par les pompiers.
    * Proposition automatique de remplaçants en fonction des disponibil
    * Gestion des absences de dernière minute avec notification immédia
    * Gestion d’une liste de disponibilité par pompier.
* **2.2. Planification des gardes :**
    * Automatisation de la création des plannings en respectant les cyc
    * Gestion des équipes spécialisées (plongeurs, GRIMP) avec vérifica
    * Visualisation des plannings par jour, semaine, mois.
    * Prise en compte des formations des pompiers pour l’assignation de
* **2.3. Validation et contrôle :**
B.2. GEMINI 2.0 FLASH                                    453
    * Mise en place de règles de validation pour prévenir les erreurs
    * Vérification automatique du respect des règles de temps de trava
    * Système d’alertes en cas de non-conformité.
    * Journalisation des modifications de planning.
* **2.4. Communication :**
    * Notifications automatiques par e-mail et/ou notifications push s
    * Système de messagerie intégré pour faciliter la communication in
    * Possibilité de diffuser des annonces importantes.
    * Synchronisation de l’application avec d’autre outils de communic
* **2.5. Gestion des rôles et des accès :**
    * Différents niveaux d’accès :
        * Pompiers : consultation du planning, demande de changement.
        * Chefs de garde : validation des demandes, gestion des rempla
        * Commandement : modification globale du planning, gestion des
    * Gestion des droits d’accès en fonction des rôles.
    * Gestion des mots de passe et de la sécurité des données.
* **2.6. Respect des règles de temps de travail :**
    * Blocage des créneaux horaires non conformes aux règles de temps
    * Calcul automatique des heures travaillées par pompier.
    * Rappels automatiques pour les temps de repos obligatoires.
* **2.7. Génération de rapports :**
    * Génération automatique de rapports sur les heures travaillées pa
    * Exportation des rapports au format PDF et/ou Excel.
    * Personnalisation des rapports (période, équipe, etc.).
* **2.8. Gestion des événements exceptionnels :**
    * Planification des besoins en effectifs pour les événements impor
    * Estimation automatique du personnel nécessaire en fonction du ty
    * Gestion des demandes de renfort.

**3. Exigences techniques**

* **3.1. Plateforme :**
    * Application web responsive (adaptée aux ordinateurs, tablettes e
    * Option d’application mobile (iOS et Android) si nécessaire.
* **3.2. Sécurité :**
454       ANNEXE B. EXEMPLES DE CAHIER DES CHARGES GÉNÉRÉS
    * Authentification sécurisée des utilisateurs.
    * Protection des données sensibles (RGPD).
    * Sauvegarde régulière des données.
* **3.3. Performance :**
    * Temps de chargement rapide.
    * Disponibilité 24/7.
    * Capacité à gérer un grand nombre d’utilisateurs.
* **3.4. Intégration :**
    * Possibilité d’intégrer l’application avec d’autres systèmes (gest
    * API pour les échanges de données avec d’autres applications.

**4. Contraintes**

* **4.1. Budget :**
    * À définir en fonction des fonctionnalités et des exigences techni
* **4.2. Délai :**
    * À définir en fonction de la complexité du projet.
* **4.3. Formation :**
    * Prévoir une formation pour les utilisateurs de l’application.

**5. Critères de réception**

* **5.1. Fonctionnalités :**
    * Toutes les fonctionnalités décrites dans le cahier des charges do
* **5.2. Performance :**
    * L’application doit respecter les exigences de performance (temps
* **5.3. Sécurité :**
    * L’application doit respecter les normes de sécurité en vigueur.
* **5.4. Ergonomie :**
    * L’application doit être facile à utiliser par tous les utilisateu

**6. Maintenance et support**

* **6.1. Maintenance corrective :**
    * Correction des bugs et des erreurs.
B.3. CHATGPT 4O                                            455
* **6.2. Maintenance évolutive :**
    * Ajout de nouvelles fonctionnalités.
* **6.3. Support technique :**
    * Assistance aux utilisateurs.

Ce cahier des charges constitue une base solide pour le développement



B.3     ChatGPT 4o
      ### **Cahier des charges pour une application de gestion des garde

---

## **1. Présentation du projet**
### **1.1 Contexte**
Le commandant des pompiers souhaite mettre en place une solution logic

### **1.2 Objectifs du projet**
Lapplication vise à :
- Assurer une planification efficace des gardes.
- Gérer les absences de dernière minute et proposer des remplaçants qu
- Garantir la conformité avec les réglementations du temps de travail.
- Faciliter la communication interne via des notifications automatisée
- Gérer les rôles et niveaux daccès des utilisateurs.
- Fournir des rapports sur les heures travaillées.
- Prendre en compte les événements exceptionnels nécessitant une adapt

---

## **2. Périmètre fonctionnel**
### **2.1 Gestion des imprévus**
- Déclaration en ligne des absences des pompiers.
- Notification automatique aux responsables pour validation.
- Proposition automatique de remplaçants en fonction des qualification
456       ANNEXE B. EXEMPLES DE CAHIER DES CHARGES GÉNÉRÉS
- Interface pour validation manuelle des remplacements.

### **2.2 Planification des gardes**
- Configuration des cycles de garde standards (ex : 24h travail / 48h r
- Assigner les spécialistes requis (plongeurs, GRIMP).
- Vérification automatique des règles de compatibilité des gardes.

### **2.3 Validation et contrôle**
- Blocage automatique des erreurs de planification (ex : un pompier ass
- Vérification des contraintes légales (ex : 48h max/semaine, 11h de re
- Interface de validation pour les chefs de garde et le commandement.

### **2.4 Communication**
- Affichage des plannings en ligne.
- Notifications par e-mail et application mobile en cas de modification
- Possibilité pour les pompiers de consulter et demander des modificati

### **2.5 Gestion des rôles et accès**
- **Pompiers** : consultation du planning, déclaration d’absence, deman
- **Chefs de garde** : validation des demandes, gestion des remplacemen
- **Commandement** : modification globale du planning et gestion des rô

### **2.6 Respect des règles du temps de travail**
- Vérification des règles légales avant toute validation.
- Alertes en cas de dépassement des limites autorisées.
- Historisation des modifications pour contrôle.

### **2.7 Génération de rapports**
- Suivi des heures travaillées par pompier.
- Exportation des rapports en **PDF** et **Excel**.
- Génération automatique de synthèses mensuelles.

### **2.8 Gestion des événements exceptionnels**
- Création dévénements spéciaux avec estimation du personnel nécessaire
- Assignation manuelle et automatique des effectifs.
B.3. CHATGPT 4O                                          457
- Notifications spécifiques aux concernés.

---

## **3. Périmètre technique**
### **3.1 Architecture logicielle**
- **Backend** : API RESTful développée en **Node.js / Spring Boot**.
- **Frontend** : Application web responsive en **React / Angular**.
- **Base de données** : **PostgreSQL / MongoDB** pour stockage des don
- **Authentification** : OAuth2, gestion des rôles via JWT.

### **3.2 Exigences de performance**
- Capacité à gérer plusieurs casernes et plusieurs centaines dutilisat
- Temps de réponse inférieur à 1s pour les requêtes courantes.
- Mécanismes de **caching** pour optimiser l’accès aux plannings.

### **3.3 Sécurité**
- Gestion des accès avec **RBAC (Role-Based Access Control)**.
- Stockage sécurisé des informations personnelles.
- Conformité **RGPD** et chiffrement des données sensibles.

---

## **4. Exigences non fonctionnelles**
### **4.1 Ergonomie**
- Interface intuitive accessible sur **ordinateur, tablette et smartph
- Mode sombre et clair pour le confort des utilisateurs.

### **4.2 Fiabilité et disponibilité**
- Disponibilité garantie à **99,9%**.
- Sauvegarde automatique toutes les **24h**.
- Architecture tolérante aux pannes avec **réplication des données**.

### **4.3 Maintenabilité et évolutivité**
- Modularité du code pour faciliter les mises à jour.
458       ANNEXE B. EXEMPLES DE CAHIER DES CHARGES GÉNÉRÉS
- Documentation complète pour les développeurs.
- API ouverte pour intégration avec dautres systèmes.

---

## **5. Livrables attendus**
- Spécifications détaillées de lapplication.
- Maquettes UX/UI des interfaces.
- Code source avec documentation technique.
- Tests automatisés et plans de test.
- Environnement de déploiement cloud.

---

## **6. Planning prévisionnel**
| Phase              | Durée estimée | Description |
|--------------------|--------------|-------------|
| **Analyse des besoins** | 2 semaines | Recueil des exigences, rédacti
| **Conception** | 4 semaines | Maquettage, architecture logicielle, ch
| **Développement** | 10 semaines | Implémentation des fonctionnalités.
| **Tests & validation** | 3 semaines | Tests unitaires, fonctionnels,
| **Déploiement & formation** | 2 semaines | Mise en production, docume

---

## **7. Contraintes et risques**
### **7.1 Contraintes**
- Respect des réglementations sur le temps de travail.
- Interopérabilité avec dautres systèmes existants (ex : logiciels RH).
- Acceptabilité par les utilisateurs finaux (simplicité dusage).

### **7.2 Risques**
- Résistance au changement de la part des utilisateurs.
- Complexité des règles de planification nécessitant des ajustements.
- Gestion des pics de charge (ex : période estivale avec absences multi
B.3. CHATGPT 4O                                          459


---

## **8. Budget estimé**
| Poste de dépense | Coût estimé |
|-----------------|------------|
| Développement logiciel | 60 000 |
| Hébergement & maintenance (1 an) | 10 000 |
| Formation & support utilisateur | 5 000 |
| Total prévisionnel | **75 000 ** |

---

## **9. Conclusion**
Ce projet vise à moderniser la gestion des plannings des pompiers en a

---

Ce cahier des charges est **complet et structuré**, il couvre les aspe
460   ANNEXE B. EXEMPLES DE CAHIER DES CHARGES GÉNÉRÉS
Annexe C

Rappels sur UML

C.1     Origine et importance d’UML
     Le langage de modélisation unifié (Unified Modeling Language, UML)
a été créé dans les années 1990 par Grady Booch, Ivar Jacobson et James
Rumbaugh, connus sous le nom des ń Trois Amigos ż. Son objectif princi-
pal est de fournir un langage commun permettant aux ingénieurs logiciels
et aux équipes de développement de modéliser clairement, simplement et
précisément des systèmes complexes. UML facilite la communication entre
les différents intervenants d’un projet logiciel (développeurs, chefs de pro-
jet, clients) en offrant une représentation visuelle commune et standardisée
des concepts.


C.2     Présentation des diagrammes UML
    UML propose différents types de diagrammes permettant de représen-
ter divers aspects d’un système logiciel. On peut les regrouper en deux grandes
catégories :


C.2.1   Diagrammes structurels
   Ils permettent de décrire la structure statique du système.


                                    461
462                                           ANNEXE C. RAPPELS SUR UML
  — Diagramme de classes : représente les classes d’un système, leurs at-
    tributs, opérations, et relations.
  — Diagramme d’objets : instance spécifique d’un diagramme de classes
    à un moment donné.
  — Diagramme de composants : décrit l’organisation physique et modu-
    laire d’un système.
  — Diagramme de déploiement : représente l’architecture matérielle du
    système.
  — Diagramme de packages : regroupe logiquement les éléments du sys-
    tème (classes, composants).
    généralement utilisés pour spécifier l’architecture technique d’une ap-
    plication.

C.2.2     Diagrammes comportementaux
      Ils décrivent la dynamique et l’évolution temporelle d’un système.
  — Diagramme de cas d’utilisation : représente les fonctionnalités du
    système du point de vue des utilisateurs.
  — Diagramme de séquence : montre les interactions temporelles entre
    objets pour une fonction précise.
  — Diagramme de collaboration (ou communication) : décrit les inter-
    actions entre objets selon une perspective d’organisation.
  — Diagramme d’état-transition : représente les états possibles d’un ob-
    jet et ses transitions.
  — Diagramme d’activités : modélise les flux de contrôle et de données
    dans les processus métier ou techniques.


C.3      Les diagrammes de classes
    Le diagramme de classes est l’un des principaux outils UML, permet-
tant de modéliser les structures statiques d’un système logiciel en représen-
tant les classes, leurs attributs, leurs méthodes, ainsi que les relations qui les
lient.
C.3. LES DIAGRAMMES DE CLASSES                                           463
C.3.1   Notations des classes
  Une classe est représentée par un rectangle divisé en trois comparti-
ments :
  — Nom de la classe : situé dans le premier compartiment.
  — Attributs : dans le deuxième compartiment, avec visibilité (privée -,
    publique +, protégée #).
  — Méthodes (opérations) : dans le troisième compartiment, également
    avec visibilité.

C.3.2   Types de relations
   Les relations principales utilisées dans un diagramme de classes sont :
  — Héritage (généralisation/spécialisation) : une classe hérite des at-
    tributs et méthodes d’une autre classe.
  — Association : une connexion entre des classes indépendantes, peut
    être bidirectionnelle ou unidirectionnelle, avec cardinalité précisant
    combien d’instances participent à la relation.
  — Agrégation : une relation faible ń contient ż où les objets restent in-
    dépendants (losange vide côté conteneur).
  — Composition : une relation forte ń contient ż où les objets sont dé-
    pendants, c’est-à-dire liés au cycle de vie de leur conteneur (losange
    plein côté conteneur).
  — Dépendance : indique qu’une classe utilise ou dépend d’une autre
    classe (flèche en pointillé).
  — Réalisation (implantation) : indique qu’une classe implémente une
    interface abstraite ou un contrat (flèche en pointillé avec pointe creuse).

C.3.3   Exemples avec PlantUML
@startuml
interface Vehicule {
  +demarrer()
  +arreter()
464                             ANNEXE C. RAPPELS SUR UML




      FIGURE C.1 – Exemple de diagramme de classe
C.3. LES DIAGRAMMES DE CLASSES                       465
}

class Voiture {
  - modele : String
  - immatriculation : String
  + demarrer()
}

class Moteur {
  - puissance : Integer
  + activer()
}

class Personne {
  - nom : String
  - age : Integer
}

class Employe {
  - salaire : Double
  + travailler()
}

class Entreprise {
  - nom : String
  + embaucher(e : Employe)
}

Vehicule <|.. Voiture : réalisation (implantation)

Voiture "1" *-- "1" Moteur : composition
Employe --|> Personne : héritage
Employe "0..*" o-- "1" Entreprise : agrégation
Employe ..> Voiture : dépendance
Personne "1" -- "0..*" Voiture : association
466                                        ANNEXE C. RAPPELS SUR UML
@enduml

     subsectionCommentaires sur l’exemple Cet exemple présente clairement
les types de relations principales :
  — La classe Employe hérite de la classe Personne.
  — La classe Voiture implémente l’interface abstraite Vehicule, ce qui re-
    présente une implantation (réalisation).
  — La classe Voiture a une relation de composition avec la classe Moteur,
    montrant que le moteur est indissociable du cycle de vie de la voiture.
  — La classe Entreprise entretient une agrégation avec la classe Employe :
    les employés existent indépendamment de l’entreprise.
  — La classe Employe dépend de la classe Voiture, indiquant une utilisa-
    tion temporaire.
  — Une association simple existe entre Personne et Voiture, indiquant
    que chaque personne peut posséder plusieurs voitures.
    Cette représentation exhaustive permet une compréhension claire des
possibilités offertes par le diagramme de classes UML dans le contexte logi-
ciel.

C.3.4   Exemple : Diagramme de cas d’utilisation
@startuml
Acteur Utilisateur
Utilisateur --> (Se connecter)
Utilisateur --> (Consulter profil)
Utilisateur --> (Déconnexion)
@enduml
Annexe D

Exemple GRASP

## ** Principe de Créateur (Creator)**
### **Contexte** : Qui doit être responsable de la création des objets
### **Solution** : ‘GardeFactory‘ est chargée de la création, évitant

‘‘‘plantuml
@startuml
class Garde {
  + date: Date
  + duree: int
}

class GardeFactory {
  + creerGarde(date: Date, duree: int): Garde
}

class GardeService {
  - factory: GardeFactory
  + planifierGarde(date: Date, duree: int)
}

GardeFactory --> Garde : "crée"


                            467
468                                 ANNEXE D. EXEMPLE GRASP
GardeService --> GardeFactory : "utilise pour créer"
@enduml
‘‘‘

 **Avantage** : ‘GardeService‘ n’a pas besoin de savoir comment ‘Garde‘

---

## ** Principe d’Expert en Information (Information Expert)**
### **Contexte** : Qui doit calculer le nombre total d’heures travaillé
### **Solution** : ‘Pompier‘ est l’expert naturel, car il possède la li

‘‘‘plantuml
@startuml
class Pompier {
  + id: int
  + nom: String
  + gardes: List<Garde>
  + getHeuresTravaillees(): int
}

class Garde {
  + id: int
  + duree: int
}

Pompier --> Garde : "possède"
@enduml
‘‘‘

 **Avantage** : ‘Pompier‘ encapsule ses propres données et évite un cou

---

## ** Principe de Contrôleur (Controller)**
                                                          469
### **Contexte** : Qui doit gérer les interactions entre l’interface u
### **Solution** : ‘GardeController‘ reçoit les requêtes et délègue la

‘‘‘plantuml
@startuml
class GardeController {
  + assignerPompier(idPompier, idGarde)
}

class GardeService {
  + assignerPompier(Pompier, Garde)
}

class UI {
  + demanderAffectation(pompier, garde)
}

UI --> GardeController : "envoie requête"
GardeController --> GardeService : "délègue traitement"
@enduml
‘‘‘

**Avantage** : Séparation nette entre **interface utilisateur** et **

---

## ** Principe de Faible Couplage (Low Coupling)**
### **Contexte** : ‘GardeService‘ ne doit pas dépendre directement de
### **Solution** : Une interface ‘NotificationHandler‘ permet de décou

‘‘‘plantuml
@startuml
interface NotificationHandler {
  + envoyerNotification(pompier, garde)
}
470                                   ANNEXE D. EXEMPLE GRASP


class EmailNotificationService implements NotificationHandler {
  + envoyerNotification(pompier, garde)
}

class GardeService {
  - notificationHandler: NotificationHandler
  + assignerPompier(pompier, garde)
}

GardeService --> NotificationHandler : "utilise abstraction"
NotificationHandler <|.. EmailNotificationService
@enduml
‘‘‘

 **Avantage** : ‘GardeService‘ peut fonctionner avec différentes implém

---

## ** Principe de Haute Cohésion (High Cohesion)**
### **Contexte** : ‘GardeService‘ ne doit pas gérer les notifications,
### **Solution** : Séparer ces responsabilités dans des classes dédiées

‘‘‘plantuml
@startuml
class GardeService {
  + assignerPompier(pompier, garde)
}

class NotificationService {
  + envoyerNotification(pompier, garde)
}

class ReglementationService {
  + verifierDisponibilite(pompier, garde)
                                                         471
}

class GardeRepository {
  + sauvegarderGarde(garde)
}

GardeService --> ReglementationService : "vérifie les règles"
GardeService --> NotificationService : "envoie notification"
GardeService --> GardeRepository : "persiste en base"
@enduml
‘‘‘

**Avantage** : Chaque classe se concentre sur une responsabilité uniq

---

## ** Principe de Polymorphisme (Polymorphism)**
### **Contexte** : ‘GardeService‘ ne doit pas gérer directement les rè
### **Solution** : Définir une classe ‘Pompier‘ abstraite et utiliser

‘‘‘plantuml
@startuml
abstract class Pompier {
  + estDisponible(dureeGarde): boolean
}

class PompierVolontaire extends Pompier {
  + estDisponible(dureeGarde): boolean
}

class PompierProfessionnel extends Pompier {
  + estDisponible(dureeGarde): boolean
}

class GardeService {
472                                     ANNEXE D. EXEMPLE GRASP
    + assignerPompier(pompier, garde)
}

GardeService --> Pompier : "appelle méthode polymorphique"
Pompier <|-- PompierVolontaire
Pompier <|-- PompierProfessionnel
@enduml
‘‘‘

 **Avantage** : ‘GardeService‘ peut affecter différents types de pompie

---

## ** Principe de Fabrication Pure (Pure Fabrication)**
### **Contexte** : ‘Garde‘ ne doit pas gérer la persistance.
### **Solution** : Création d’un ‘GardeRepository‘.

‘‘‘plantuml
@startuml
class Garde {
  + ajouterPompier(pompier)
}

class GardeRepository {
  + sauvegarder(garde)
}

Garde --> GardeRepository : "délègue la persistance à"
@enduml
‘‘‘

 **Avantage** : ‘Garde‘ reste une classe métier pure et délègue la pers

---
                                                         473
## ** Principe d’Indirection (Indirection)**
### **Contexte** : ‘GardeService‘ ne doit pas être couplé à ‘Notificat
### **Solution** : ‘NotificationMediator‘ fait l’intermédiaire.

‘‘‘plantuml
@startuml
interface NotificationHandler {
  + envoyerNotification(pompier, garde)
}

class NotificationMediator {
  + ajouterHandler(handler)
  + notifier(pompier, garde)
}

class GardeService {
  + assignerPompier(pompier, garde)
}

GardeService --> NotificationMediator : "délègue les notifications"
NotificationMediator --> NotificationHandler : "utilise abstraction"
@enduml
‘‘‘

**Avantage** : ‘GardeService‘ est découplé du système de notification

---

## ** Principe de Protection contre les Variations (Protected Variatio
### **Contexte** : ‘GardeService‘ doit être protégé contre les changem
### **Solution** : Utilisation d’une abstraction ‘PaiementHandler‘.

‘‘‘plantuml
@startuml
interface PaiementHandler {
474                                   ANNEXE D. EXEMPLE GRASP
    + effectuerPaiement(pompier, montant)
}

class PayPalPaiementService implements PaiementHandler {
  + effectuerPaiement(pompier, montant)
}

class GardeService {
  + payerPompier(pompier, montant)
}

GardeService --> PaiementHandler : "utilise abstraction"
PaiementHandler <|.. PayPalPaiementService
@enduml
‘‘‘

 **Avantage** : ‘GardeService‘ peut fonctionner avec **différentes impl

---

 **Ces diagrammes couvrent-ils bien tous les principes GRASP ? Veux-
tu ajouter d’autres illustrations avant de conclure ?**
Annexe E

Le pattern Interpreter généré

 Prompt :

 Je développe un moteur de règles où les utilisateurs définissent des expressions
 booléennes comme (A ou B) ET NON C. Peux-tu utiliser le pattern Interpreter en
 Java pour analyser et exécuter ces expressions ?


 Resultat :
 Absolument ! Le pattern Interpreter est parfait pour analyser et exécuter des expres-
 sions booléennes complexes. Voici comment vous pouvez l’implémenter en Java :

 Définir l’interface Expression Cette interface représente une expression
 booléenne et définit une méthode evaluer pour évaluer l’expression :

 interface Expression {
     boolean evaluer ( Contexte contexte ) ;
 }


 Implémenter les expressions terminales Les expressions terminales
 sont les expressions les plus simples, comme les variables booléennes (A, B, C) :

 class Variable implements Expression {
     private String nom ;




                                         475
476                           ANNEXE E. LE PATTERN INTERPRETER GÉNÉRÉ


            public Variable ( String nom ) {
                this . nom = nom ;
            }

            @Override
            public boolean evaluer ( Contexte contexte ) {
                return contexte . getVariable ( nom ) ;
            }
      }


      Implémenter les expressions non-terminales Les expressions non-
      terminales sont les expressions composées, comme les opérations logiques (ET,
      OU, NON) :
      class Et implements Expression {
          private Expression gauche ;
          private Expression droite ;

            public Et ( Expression gauche , Expression
               droite ) {
                this . gauche = gauche ;
                this . droite = droite ;
            }

            @Override
            public boolean evaluer ( Contexte contexte ) {
                return gauche . evaluer ( contexte ) && droite
                   . evaluer ( contexte ) ;
            }
      }

      class Ou implements Expression {
          private Expression gauche ;
          private Expression droite ;

            public Ou ( Expression gauche , Expression
               droite ) {
                                                                               477

               this . gauche = gauche ;
               this . droite = droite ;
      }

      @Override
      public boolean evaluer ( Contexte contexte ) {
          return gauche . evaluer ( contexte ) || droite
             . evaluer ( contexte ) ;
      }
}

class Non implements Expression {
    private Expression expression ;

      public Non ( Expression expression ) {
          this . expression = expression ;
      }

      @Override
      public boolean evaluer ( Contexte contexte ) {
          return ! expression . evaluer ( contexte ) ;
      }
}


Créer la classe Contexte La classe Contexte stocke les valeurs des variables
booléennes :

class Contexte {
    private Map < String , Boolean > variables = new
       HashMap < >() ;

      public void setVariable ( String nom , boolean
         valeur ) {
          variables . put ( nom , valeur ) ;
      }

      public boolean getVariable ( String nom ) {
478                             ANNEXE E. LE PATTERN INTERPRETER GÉNÉRÉ

                   return variables . getOrDefault ( nom , false )
                      ;
            }
      }


      Construire l’arbre d’interprétation Vous pouvez construire l’arbre d’in-
      terprétation à partir d’une expression booléenne donnée. Par exemple, pour l’ex-
      pression (A ou B) ET NON C :

      Expression expression = new Et (
          new Ou ( new Variable ( " A " ) , new Variable ( " B " ) ) ,
          new Non ( new Variable ( " C " ) )
      );


      Évaluer l’expression Pour évaluer l’expression, vous créez un contexte avec
      les valeurs des variables et appelez la méthode evaluer :

      Contexte contexte = new Contexte () ;
      contexte . setVariable ( " A " , true ) ;
      contexte . setVariable ( " B " , false ) ;
      contexte . setVariable ( " C " , true ) ;

      boolean resultat = expression . evaluer ( contexte ) ;
      System . out . println ( resultat ) ; // Affiche false


      Ajouter un analyseur syntaxique (Parser) Pour rendre votre moteur
      de règles plus convivial, vous pouvez ajouter un analyseur syntaxique (parser) pour
      convertir une chaîne de caractères représentant une expression booléenne en un
      arbre d’interprétation. Il existe de nombreux outils pour cela, comme ANTLR ou
      JavaCC.
      Exemple complet avec un analyseur syntaxique simplifié
      Voici un exemple simplifié d’analyseur syntaxique qui prend en charge les expres-
      sions booléennes avec des parenthèses, ET, OU et NON :

      // ... ( classes Expression , Variable , Et , Ou , Non
         , Contexte )
                                                      479

class Analyseur {
    private String expression ;
    private int index ;

    public Analyseur ( String expression ) {
        this . expression = expression ;
    }

    public Expression analyser () {
        index = 0;
        return analyserOu () ;
    }

    private Expression analyserOu () {
        Expression gauche = analyserEt () ;
        while ( index < expression . length () &&
           expression . charAt ( index ) == ’| ’) {
            index ++;
            Expression droite = analyserEt () ;
            gauche = new Ou ( gauche , droite ) ;
        }
        return gauche ;
    }

    private Expression analyserEt () {
        Expression gauche = analyserNon () ;
        while ( index < expression . length () &&
           expression . charAt ( index ) == ’& ’) {
            index ++;
            Expression droite = analyserNon () ;
            gauche = new Et ( gauche , droite ) ;
        }
        return gauche ;
    }

    private Expression analyserNon () {
        if ( index < expression . length () &&
           expression . charAt ( index ) == ’! ’) {
480                          ANNEXE E. LE PATTERN INTERPRETER GÉNÉRÉ

                       index ++;
                       return new Non ( analyserNon () ) ;
                }
                return a n a l y s e r V a r i a b l e O u P a r e n t h e s e s () ;
           }

           private Expression
              a n a l y s e r V a r i a b l e O u P a r e n t h e s e s () {
               if ( index < expression . length () &&
                      expression . charAt ( index ) == ’( ’) {
                       index ++;
                       Expression expression = analyserOu () ;
                       index ++; // Passer la parenthèse
                              fermante
                       return expression ;
               }
               if ( index < expression . length () &&
                      Character . isLetter ( expression . charAt (
                      index ) ) ) {
                       char variable = expression . charAt (
                              index ) ;
                       index ++;
                       return new Variable ( String . valueOf (
                              variable ) ) ;
               }
               return null ; // Gérer les erreurs de
                      syntaxe
           }
      }


      Utilisation de l’analyseur syntaxique
      String expressionString = " ( A | B ) &! C " ;
      Analyseur analyseur = new Analyseur (
         expressionString ) ;
      Expression expression = analyseur . analyser () ;

      Contexte contexte = new Contexte () ;
                                                                                         481

contexte . setVariable ( " A " , true ) ;
contexte . setVariable ( " B " , false ) ;
contexte . setVariable ( " C " , true ) ;

boolean resultat = expression . evaluer ( contexte ) ;
System . out . println ( resultat ) ; // Affiche false

N’oubliez pas que cet analyseur syntaxique est simplifié et ne gère pas toutes les er-
reurs possibles. Pour un moteur de règles robuste, vous devrez utiliser un analyseur
syntaxique plus complet.
482   ANNEXE E. LE PATTERN INTERPRETER GÉNÉRÉ
Annexe F

Reponse au prompt sur le
Visitor

 Resultat :
 Claude 2.7 Je vais vous proposer une implémentation du pattern Visitor pour gérer
 les différentes opérations sur vos formes géométriques.

 // Interface Shape ( Element )
 public interface Shape {
     void accept ( ShapeVisitor visitor ) ;
 }

 // Implémentation concrète Circle (
    ConcreteElement )
 public class Circle implements Shape {
     private double radius ;
     private double x ;
     private double y ;

       public Circle ( double x , double y , double
          radius ) {
           this . x = x ;
           this . y = y ;
           this . radius = radius ;




                                       483
484                   ANNEXE F. REPONSE AU PROMPT SUR LE VISITOR

          }

          @Override
          public void accept ( ShapeVisitor visitor ) {
              visitor . visit ( this ) ;
          }

          // Getters
          public double getRadius () {
              return radius ;
          }

          public double getX () {
              return x ;
          }

          public double getY () {
              return y ;
          }
      }

      // Implémentation concrète Rectangle (
         ConcreteElement )
      public class Rectangle implements Shape {
          private double x ;
          private double y ;
          private double width ;
          private double height ;

          public Rectangle ( double x , double y , double
             width , double height ) {
              this . x = x ;
              this . y = y ;
              this . width = width ;
              this . height = height ;
          }

          @Override
                                                             485

    public void accept ( ShapeVisitor visitor ) {
        visitor . visit ( this ) ;
    }

    // Getters
    public double getX () {
        return x ;
    }

    public double getY () {
        return y ;
    }

    public double getWidth () {
        return width ;
    }

    public double getHeight () {
        return height ;
    }
}

// Interface Visitor
public interface ShapeVisitor {
    void visit ( Circle circle ) ;
    void visit ( Rectangle rectangle ) ;
}

// Implémentation concrète pour le dessin (
   ConcreteVisitor )
public class DrawVisitor implements ShapeVisitor
   {

    @Override
    public void visit ( Circle circle ) {
        System . out . println ( " Dessin d ’ un cercle de
            rayon " + circle . getRadius () +
                                 " à la position ( " +
486                   ANNEXE F. REPONSE AU PROMPT SUR LE VISITOR

                                    circle . getX () + " ,
                                    " + circle . getY () +
                                     ")");
              // Implémentation concrète du dessin d un
                  cercle
          }

          @Override
          public void visit ( Rectangle rectangle ) {
              System . out . println ( " Dessin d ’ un rectangle
                  de dimensions " + rectangle . getWidth
                 () + " x " + rectangle . getHeight () +
                                       " à la position ( " +
                                           rectangle . getX () +
                                           " , " + rectangle .
                                           getY () + " ) " ) ;
              // Implémentation concrète du dessin d un
                  rectangle
          }
      }

      // Implémentation concrète pour l export SVG (
         ConcreteVisitor )
      public class SVGExportVisitor implements
         ShapeVisitor {
          private StringBuilder svgBuilder ;

          public SVGExportVisitor () {
              this . svgBuilder = new StringBuilder () ;
              this . svgBuilder . append ( " <? xml version
                 =\"1.0\" encoding =\" UTF -8\" standalone
                 =\" no \"? >\ n " ) ;
              this . svgBuilder . append ( " < svg xmlns =\" http
                 :// www . w3 . org /2000/ svg \" version
                 =\"1.1\" >\ n " ) ;
          }

          @Override
                                                     487

public void visit ( Circle circle ) {
    svgBuilder . append ( String . format ( " <
       circle cx =\"%.2 f \" cy =\"%.2 f \" r =\"%.2
       f \" fill =\" none \" stroke =\" black \" / >\
       n",
                                            circle .
                                               getX ()
                                               ,
                                               circle
                                               . getY
                                               () ,
                                               circle
                                               .
                                               getRadius
                                               () ) ) ;
}

@Override
public void visit ( Rectangle rectangle ) {
    svgBuilder . append ( String . format ( " < rect
       x =\"%.2 f \" y =\"%.2 f \" width =\"%.2 f \"
       height =\"%.2 f \" fill =\" none \" stroke
       =\" black \" / >\ n " ,
                                            rectangle
                                               . getX
                                               () ,
                                               rectangle
                                               . getY
                                               () ,
                                               rectangle
                                               .
                                               getWidth
                                               () ,
                                               rectangle
                                               .
                                               getHeight
                                               () ) ) ;
}
488                     ANNEXE F. REPONSE AU PROMPT SUR LE VISITOR


           public String getSVG () {
               return svgBuilder . toString () + " </ svg > " ;
           }
      }

      // Implémentation concrète pour la sérialisation
         JSON ( ConcreteVisitor )
      public class JS O N S er i a l iz a t i on V i s it o r implements
         ShapeVisitor {
          private StringBuilder jsonBuilder ;

           public J S O N Se r i a li z a t io n V i si t o r () {
               this . jsonBuilder = new StringBuilder () ;
               this . jsonBuilder . append ( " [\ n " ) ;
           }

           @Override
           public void visit ( Circle circle ) {
               if ( jsonBuilder . length () > 2) {
                    jsonBuilder . append ( " ,\ n " ) ;
               }
               jsonBuilder . append ( String . format ( " {\ n
                      \" type \": \" circle \" ,\ n      \" x \":
                  %.2 f ,\ n    \" y \": %.2 f ,\ n     \" radius
                  \": %.2 f \ n } " ,
                                                        circle .
                                                            getX ()
                                                            ,
                                                            circle
                                                            . getY
                                                            () ,
                                                            circle
                                                            .
                                                            getRadius
                                                            () ) ) ;
           }
                                                               489

    @Override
    public void visit ( Rectangle rectangle ) {
        if ( jsonBuilder . length () > 2) {
             jsonBuilder . append ( " ,\ n " ) ;
        }
        jsonBuilder . append ( String . format ( " {\ n
               \" type \": \" rectangle \" ,\ n     \" x
           \": %.2 f ,\ n     \" y \": %.2 f ,\ n   \"
           width \": %.2 f ,\ n      \" height \": %.2 f \ n
              }",
        rectangle . getX () , rectangle . getY () ,
        rectangle . getWidth () ,
        rectangle . getHeight () ) ) ;
    }

    public String getJSON () {
        return jsonBuilder . toString () + " \ n ] " ;
    }
}

// Classe pour gestion des formes
public class ShapeManager {
    private List < Shape > shapes = new ArrayList
       < >() ;

    public void addShape ( Shape shape ) {
        shapes . add ( shape ) ;
    }

    public void drawShapes () {
        ShapeVisitor drawVisitor = new
           DrawVisitor () ;
        for ( Shape shape : shapes ) {
            shape . accept ( drawVisitor ) ;
        }
    }

    public String exportToSVG () {
490                    ANNEXE F. REPONSE AU PROMPT SUR LE VISITOR

               SVGExportVisitor svgVisitor = new
                  SVGExportVisitor () ;
               for ( Shape shape : shapes ) {
                   shape . accept ( svgVisitor ) ;
               }
               return svgVisitor . getSVG () ;
          }

          public String serializeToJSON () {
              JS O N S er i a l iz a t i on V i s i to r jsonVisitor =
                   new JS O N S er i a l iz a t i o nV i s i to r () ;
              for ( Shape shape : shapes ) {
                     shape . accept ( jsonVisitor ) ;
              }
              return jsonVisitor . getJSON () ;
          }
      }

      // Exemple d utilisation
      public class Main {
          public static void main ( String [] args ) {
              // Création du gestionnaire de formes
              ShapeManager shapeManager = new
                 ShapeManager () ;

               // Ajout de quelques formes
               shapeManager . addShape ( new Circle (100 ,
                  100 , 50) ) ;
               shapeManager . addShape ( new Rectangle (200 ,
                  200 , 150 , 80) ) ;
               shapeManager . addShape ( new Circle (300 ,
                  150 , 25) ) ;

               // Dessin des formes
               System . out . println ( " === Dessin des formes
                   === " ) ;
               shapeManager . drawShapes () ;
                                                                                   491

              // Export SVG
              System . out . println ( " \ n === Export SVG === "
                 );
              String svg = shapeManager . exportToSVG () ;
              System . out . println ( svg ) ;

              // Sérialisation JSON
              System . out . println ( " \ n === Sérialisation
                 JSON === " ) ;
              String json = shapeManager .
                 serializeToJSON () ;
              System . out . println ( json ) ;
       }
}

Voici une implémentation du pattern Visitor pour gérer les opérations de dessin,
export SVG et sérialisation JSON sur vos formes géométriques.


Structure du code
    1. Interface Shape - Représente l’élément visitable qui accepte un visiteur
    2. Classes concrètes (Circle, Rectangle) - Implémentent l’interface Shape
    3. Interface ShapeVisitor - Définit les méthodes pour visiter chaque type de
       forme
    4. Visiteurs concrets :
           — DrawVisitor - Gère le dessin des formes
           — SVGExportVisitor - Gère l’export en format SVG
           — JSONSerializationVisitor - Gère la sérialisation en JSON
    5. ShapeManager - Gère une collection de formes et applique les différents
       visiteurs


Avantages de cette approche
    — Séparation des préoccupations : Chaque opération (dessin, export SVG, sé-
      rialisation JSON) est encapsulée dans son propre visiteur, ce qui rend le
      code plus modulaire.
    — Extensibilité :
492                         ANNEXE F. REPONSE AU PROMPT SUR LE VISITOR

               — Pour ajouter une nouvelle opération (par exemple, export en PNG), il
                 suffit de créer un nouveau visiteur sans modifier les classes de formes
                 existantes.
               — Pour ajouter un nouveau type de forme (par exemple, Triangle), il
                 faut :
               — Créer la classe Triangle qui implémente Shape
               — Ajouter une méthode visit(Triangle) à l’interface ShapeVisitor
               — Implémenter cette méthode dans chaque visiteur concret
         — Double dispatch : Le pattern Visitor permet de sélectionner la bonne mé-
           thode à exécuter en fonction à la fois du type de forme et du type d’opéra-
           tion.
         — Centralisation de la logique métier : Chaque visiteur centralise la logique
           liée à une opération spécifique, facilitant la maintenance.
      Vous pouvez facilement étendre ce système en ajoutant d’autres formes ou d’autres
      opérations selon vos besoins.
Annexe G

Le pattern proxy généré

 Resultat :
 e vais vous proposer une implémentation du pattern Proxy pour gérer l’authentifi-
 cation et les vérifications de permissions dans votre API.


 // Interface pour les ressources API
 public interface ApiResource {
     String getData ( String resourceId , String
        authToken ) throws UnauthorizedException ,
        ForbiddenException ;
     void updateData ( String resourceId , String
        data , String authToken ) throws
        UnauthorizedException , ForbiddenException ;
     void deleteData ( String resourceId , String
        authToken ) throws UnauthorizedException ,
        ForbiddenException ;
 }

 // Implémentation réelle des ressources API
 public class RealApiResource implements
    ApiResource {

       @Override




                                       493
494                           ANNEXE G. LE PATTERN PROXY GÉNÉRÉ

          public String getData ( String resourceId ,
             String authToken ) {
              // Logique métier pour récupérer les
                 données
              System . out . println ( " Récupération des
                 données pour la ressource : " +
                 resourceId ) ;
              return " Données pour la ressource " +
                 resourceId ;
          }

          @Override
          public void updateData ( String resourceId ,
             String data , String authToken ) {
              // Logique métier pour mettre à jour les
                 données
              System . out . println ( " Mise à jour des
                 données pour la ressource : " +
                 resourceId ) ;
              System . out . println ( " Nouvelles données : "
                 + data ) ;
          }

          @Override
          public void deleteData ( String resourceId ,
             String authToken ) {
              // Logique métier pour supprimer les
                 données
              System . out . println ( " Suppression des
                 données pour la ressource : " +
                 resourceId ) ;
          }
      }

      // Exceptions personnalisées
      public class Unau thori zedE xcep tion extends
         Exception {
          public Unau thor ized Exce ption ( String message )
                                                                495

        {
            super ( message ) ;
    }
}

public class ForbiddenException extends Exception
    {
    public ForbiddenException ( String message ) {
        super ( message ) ;
    }
}

// Service d authentification
public class Auth entic atio nSer vice {

    // Dans un cas réel , cela serait stocké dans
       une base de données ou un service externe
    private Map < String , User > tokenToUserMap =
       new HashMap < >() ;

    public Aut henti cati onSe rvice () {
        // Données de test pour l exemple
        tokenToUserMap . put ( " token123 " , new User ( "
           user1 " , Arrays . asList ( " READ " ) ) ) ;
        tokenToUserMap . put ( " token456 " , new User ( "
           user2 " , Arrays . asList ( " READ " , " WRITE " ,
            " DELETE " ) ) ) ;
        tokenToUserMap . put ( " token789 " , new User ( "
           admin " , Arrays . asList ( " READ " , " WRITE " ,
            " DELETE " , " ADMIN " ) ) ) ;
    }

    public User authenticateByToken ( String
       authToken ) {
        if ( authToken == null || ! tokenToUserMap .
           containsKey ( authToken ) ) {
             return null ;
        }
496                          ANNEXE G. LE PATTERN PROXY GÉNÉRÉ

              return tokenToUserMap . get ( authToken ) ;
          }
      }

      // Classe User
      public class User {
          private String username ;
          private List < String > permissions ;

          public User ( String username , List < String >
             permissions ) {
              this . username = username ;
              this . permissions = permissions ;
          }

          public String getUsername () {
              return username ;
          }

          public List < String > getPermissions () {
              return permissions ;
          }

          public boolean hasPermission ( String
             permission ) {
              return permissions . contains ( permission ) ;
          }
      }

      // Service de gestion des permissions
      public class PermissionService {

          // Map des permissions requises pour chaque
             action
          private Map < String , String >
             actionPermissionMap = new HashMap < >() ;

          public PermissionService () {
                                                              497

         // Configuration des permissions requises
             pour chaque action
         actionPermissionMap . put ( " GET " , " READ " ) ;
         actionPermissionMap . put ( " UPDATE " , " WRITE "
            );
         actionPermissionMap . put ( " DELETE " , " DELETE
            ");
    }

    public boolean hasPermission ( User user ,
       String action , String resourceId ) {
        if ( user == null ) {
             return false ;
        }

         String requiredPermission =
            actionPermissionMap . get ( action ) ;

         // Vérifier si l utilisateur a la
            permission requise
         return user . hasPermission (
            requiredPermission ) ;
    }
}

// Proxy sécurisé pour les ressources API
public class Sec ur eA piR es ou rc ePr ox y implements
   ApiResource {

    private RealApiResource realApiResource ;
    private Aut hent icati onSe rvic e authService ;
    private PermissionService permissionService ;

    public Se cu re Ap iRe so ur ce Pro xy () {
        this . realApiResource = new
           RealApiResource () ;
        this . authService = new
           Authe ntic atio nSer vice () ;
498                      ANNEXE G. LE PATTERN PROXY GÉNÉRÉ

          this . permissionService = new
             PermissionService () ;
      }

      @Override
      public String getData ( String resourceId ,
         String authToken ) throws
         UnauthorizedException , ForbiddenException
         {
           // Authentification
           User user = authService .
              authenticateByToken ( authToken ) ;
           if ( user == null ) {
                throw new U nauth oriz edEx cept ion ( "
                   Token d authentification invalide
                   ou expiré " ) ;
          }

          // Vérification des permissions
          if (! permissionService . hasPermission ( user
             , " GET " , resourceId ) ) {
              throw new ForbiddenException ( " Vous n
                  avez pas les permissions
                  nécessaires pour accéder à cette
                  ressource " ) ;
          }

          // Journalisation
          System . out . println ( " AUDIT : Utilisateur "
             + user . getUsername () + " accède à la
             ressource " + resourceId ) ;

          // Délégation à l objet réel
          return realApiResource . getData ( resourceId
             , authToken ) ;
      }

      @Override
                                                       499

public void updateData ( String resourceId ,
   String data , String authToken ) throws
   UnauthorizedException , ForbiddenException
   {
     // Authentification
     User user = authService .
        authenticateByToken ( authToken ) ;
     if ( user == null ) {
          throw new U naut horiz edEx cept ion ( "
             Token d ’ authentification invalide
             ou expiré " ) ;
    }

    // Vérification des permissions
    if (! permissionServic e . hasPermission ( user
       , " UPDATE " , resourceId ) ) {
        throw new ForbiddenException ( " Vous n ’
            avez pas les permissions
            nécessaires pour modifier cette
            ressource " ) ;
    }

    // Journalisation
    System . out . println ( " AUDIT : Utilisateur "
       + user . getUsername () + " modifie la
       ressource " + resourceId ) ;

    // Délégation à l objet réel
    realApiResource . updateData ( resourceId ,
       data , authToken ) ;
}

@Override
public void deleteData ( String resourceId ,
   String authToken ) throws
   UnauthorizedException , ForbiddenException
   {
     // Authentification
500                          ANNEXE G. LE PATTERN PROXY GÉNÉRÉ

              User user = authService .
                 authenticateByToken ( authToken ) ;
              if ( user == null ) {
                   throw new U nauth oriz edEx cept ion ( "
                      Token d ’ authentification invalide
                      ou expiré " ) ;
              }

              // Vérification des permissions
              if (! permissionService . hasPermission ( user
                 , " DELETE " , resourceId ) ) {
                  throw new ForbiddenException ( " Vous n ’
                      avez pas les permissions
                      nécessaires pour supprimer cette
                      ressource " ) ;
              }

              // Journalisation
              System . out . println ( " AUDIT : Utilisateur "
                 + user . getUsername () + " supprime la
                 ressource " + resourceId ) ;

              // Délégation à l objet réel
              realApiResource . deleteData ( resourceId ,
                 authToken ) ;
          }
      }

      // Exemple d utilisation du proxy
      public class Main {
          public static void main ( String [] args ) {
              ApiResource apiResource = new
                 Sec ur eA pi Res ou rc ePr ox y () ;

              try {
                  // Utilisateur avec permission de
                     lecture uniquement
                  System . out . println ( " \ n === Test
                                                 501

   utilisateur avec permission READ
   === " ) ;
String userData = apiResource . getData
   ( " resource123 " , " token123 " ) ;
System . out . println ( " Données reçues : "
     + userData ) ;

// Test de mise à jour avec
   permissions insuffisantes
try {
    System . out . println ( " \ n === Test de
        mise à jour sans permissions
       === " ) ;
    apiResource . updateData ( "
       resource123 " , " Nouvelles
       données " , " token123 " ) ;
} catch ( ForbiddenException e ) {
    System . out . println ( " Erreur
       attendue : " + e . getMessage () ) ;
}

// Utilisateur avec toutes les
   permissions
System . out . println ( " \ n === Test
   utilisateur avec toutes les
   permissions === " ) ;
apiResource . getData ( " resource456 " , "
   token456 " ) ;
apiResource . updateData ( " resource456 " ,
    " Données mises à jour " , " token456
   ");
apiResource . deleteData ( " resource456 " ,
    " token456 " ) ;

// Test avec token invalide
try {
    System . out . println ( " \ n === Test
       avec token invalide === " ) ;
502                                      ANNEXE G. LE PATTERN PROXY GÉNÉRÉ

                              apiResource . getData ( " resource123 "
                                 , " tokenInvalide " ) ;
                          } catch ( U naut horiz edEx cept ion e ) {
                              System . out . println ( " Erreur
                                 attendue : " + e . getMessage () ) ;
                          }

                   } catch ( Exception e ) {
                       e . printStackTrace () ;
                   }
            }
      }

      Voici une implémentation du pattern Proxy qui gère l’authentification et les vérifi-
      cations de permissions pour votre API.


      Structure de l’implémentation
          1. Interface ApiResource - Définit les opérations de base que les clients
             peuvent effectuer sur les ressources
          2. RealApiResource - Implémentation réelle des fonctionnalités d’API sans sé-
             curité
          3. SecureApiResourceProxy - Proxy qui intercepte les appels pour vérifier l’au-
             thentification et les permissions
          4. Services annexes :
                — AuthenticationService - Valide les tokens d’authentification
                — PermissionService - Vérifie si un utilisateur a les permissions néces-
                  saires
                — User - Représente un utilisateur avec ses permissions


      Fonctionnalités clés du proxy
          1. Contrôle d’accès :
                — Vérifie la validité du token d’authentification
                — Vérifie les permissions de l’utilisateur pour l’action demandée
                — Rejette les accès non autorisés avec des exceptions appropriées
          2. Journalisation - Enregistre toutes les opérations avec les informations sur
             l’utilisateur
                                                                                     503

   3. Gestion des erreurs :
         — ‘UnauthorizedException‘ pour les problèmes d’authentification
         — ‘ForbiddenException‘ pour les problèmes de permissions


Avantages de cette approche
   1. Séparation des préoccupations - La logique d’authentification et d’autori-
      sation est isolée de la logique métier
   2. Transparence - Le client interagit avec le proxy exactement comme il le fe-
      rait avec l’objet réel
   3. Sécurité en couches - Authentification puis vérification des permissions
   4. Extensibilité :
         — Facile d’ajouter de nouvelles règles de sécurité sans modifier l’API
           existante
         — Possibilité d’ajouter d’autres fonctionnalités comme la mise en cache
           ou la limitation de débit


Pour étendre ce système
   1. Cache - Ajouter une mise en cache des résultats pour améliorer les perfor-
      mances
   2. Rate Limiting - Limiter le nombre de requêtes par utilisateur dans un inter-
      valle de temps
   3. JWT Authentication - Remplacer le système de token simple par des JWT
   4. Permissions basées sur les ressources - Ajouter des vérifications de permis-
      sions spécifiques aux ressources
   5. Logging avancé - Intégrer avec un système de logging plus complet
Cette implémentation constitue une base solide que vous pouvez adapter à vos
besoins spécifiques.
504   ANNEXE G. LE PATTERN PROXY GÉNÉRÉ
Annexe H

Exemple de génération du
pattern template method

 Resultat :
 Claude 2.7 : Je vais vous proposer une implémentation du pattern Template Me-
 thod pour votre générateur de documents Word et Excel.



 // Classe abstraite définissant le squelette de l
     algorithme
 public abstract class DocumentGenerator {

       // Template method - définit le squelette de
          l algorithme
       public final void generateDocument ( String
          dataSource , String outputPath ) {
           // 1. Charger les données
           Object data = loadData ( dataSource ) ;

              // 2. Générer le contenu du document
              Object document = generateContent ( data ) ;

              // 3. Exporter le document




                                     505
506                                ANNEXE H. TEMPLATE METHOD

              exportDocument ( document , outputPath ) ;

              // 4. Opérations de nettoyage ( facultatif
                 )
              cleanup () ;

              System . out . println ( " Document généré avec
                 succès : " + outputPath ) ;
          }

          // Étapes abstraites - doivent être
             implémentées par les sous - classes
          protected abstract Object loadData ( String
             dataSource ) ;
          protected abstract Object generateContent (
             Object data ) ;
          protected abstract void exportDocument ( Object
              document , String outputPath ) ;

          // Hook method ( optionnel ) - peut être
             surchargé par les sous - classes
          protected void cleanup () {
              // Implémentation par défaut vide
          }
      }

      // Classe concrète pour la génération de
         documents Word
      public class Word Docum entG ener ator extends
         DocumentGenerator {

          @Override
          protected Object loadData ( String dataSource )
             {
               System . out . println ( " Chargement des
                  données depuis " + dataSource + " pour
                   document Word " ) ;
               // Ici , vous implémenteriez la logique
                                                        507

       réelle de chargement des données
    // Par exemple , chargement depuis une
       base de données , un fichier CSV , etc .
    return new HashMap < String , Object >() ; //
       Simulation de données chargées
}

@Override
protected Object generateContent ( Object data )
    {
    System . out . println ( " Génération du contenu
        du document Word " ) ;
    // Ici , vous utiliseriez une bibliothèque
        comme Apache POI pour créer le
       document Word
    // Par exemple : XWPFDocument doc = new
       XWPFDocument () ;

    // Simulons un document Word pour cet
       exemple
    return " Document Word généré " ;
}

@Override
protected void exportDocument ( Object document
   , String outputPath ) {
    System . out . println ( " Exportation du
       document Word vers " + outputPath ) ;
    // Ici , vous enregistreriez le document
       sur le disque
    // Par exemple :
    // FileOutputStream out = new
       FileOutputStream ( outputPath ) ;
    // (( XWPFDocument ) document ) . write ( out ) ;
    // out . close () ;
}

@Override
508                                   ANNEXE H. TEMPLATE METHOD

          protected void cleanup () {
              System . out . println ( " Nettoyage des
                 ressources temporaires du document
                 Word " ) ;
              // Libération des ressources spécifiques
                 au document Word
          }
      }

      // Classe concrète pour la génération de
         documents Excel
      public class Exc el Do cu men tG en er ato r extends
         DocumentGenerator {

          @Override
          protected Object loadData ( String dataSource )
             {
               System . out . println ( " Chargement des
                  données depuis " + dataSource + " pour
                   document Excel " ) ;
               // Logique spécifique pour charger les
                  données pour Excel
               // Pourrait inclure un formatage ou un
                  filtrage spécifique
               return new ArrayList < List < Object > >() ; //
                  Simulation de données tabulaires
          }

          @Override
          protected Object generateContent ( Object data )
              {
              System . out . println ( " Génération du contenu
                  du document Excel " ) ;
              // Ici , vous utiliseriez une bibliothèque
                  comme Apache POI pour créer le
                 document Excel
              // Par exemple : Workbook workbook = new
                 XSSFWorkbook () ;
                                                            509


        // Simulons un document Excel pour cet
           exemple
        return " Document Excel généré " ;
    }

    @Override
    protected void exportDocument ( Object document
       , String outputPath ) {
        System . out . println ( " Exportation du
           document Excel vers " + outputPath ) ;
        // Ici , vous enregistreriez le classeur
           Excel sur le disque
        // Par exemple :
        // FileOutputStream fileOut = new
           FileOutputStream ( outputPath ) ;
        // (( Workbook ) document ) . write ( fileOut ) ;
        // fileOut . close () ;
    }

    @Override
    protected void cleanup () {
        System . out . println ( " Nettoyage des
           ressources temporaires du document
           Excel " ) ;
        // Libération des ressources spécifiques
           au document Excel
    }
}

// Classe concrète pour la génération de
   documents PDF
public class PdfDocumentGenerator extends
   DocumentGenerator {

    @Override
    protected Object loadData ( String dataSource )
       {
510                                  ANNEXE H. TEMPLATE METHOD

               System . out . println ( " Chargement des
                  données depuis " + dataSource + " pour
                   document PDF " ) ;
               // Logique spécifique pour charger les
                  données pour PDF
               return new HashMap < String , Object >() ;
               // Simulation de données chargées
          }

          @Override
          protected Object generateContent ( Object data )
              {
              System . out . println ( " Génération du contenu
                  du document PDF " ) ;
              // Ici , vous utiliseriez une bibliothèque
                  comme iText pour créer le document
                 PDF

               // Simulation d un document PDF pour cet
                  exemple
               return " Document PDF généré " ;
          }

          @Override
          protected void exportDocument ( Object document
             , String outputPath ) {
              System . out . println ( " Exportation du
                 document PDF vers " + outputPath ) ;
              // Ici , vous enregistreriez le document
                 PDF sur le disque
          }
      }

      // Exemple d utilisation avec Factory Method pour
          créer le générateur approprié
      public class Do c u m en t G e ne r a t or F a c to r y {

          public static DocumentGenerator
                                                                           511

        createGenerator ( String documentType ) {
         switch ( documentType . toLowerCase () ) {
             case " word " :
                  return new Wor dDoc umen tGen erato r
                     () ;
             case " excel " :
                  return new E xc elD oc um en tGe ne ra tor
                     () ;
             case " pdf " :
                  return new PdfDocumentGenerator ()
                     ;
             default :
                  throw new
                     Il l e g al A r g um e n t Ex c e p ti o n ( " Type
                       de document non pris en
                     charge : " + documentType ) ;
         }
    }
}

// Démonstration
public class Main {
    public static void main ( String [] args ) {
        // Générer un document Word
        DocumentGenerator wordGenerator =
           Do c u m en t G e ne r a t or F a c to r y .
           createGenerator ( " word " ) ;
        wordGenerator . generateDocument ( " data . json
           " , " rapport . docx " ) ;

         System . out . println ( " \n
            - - - - - - - - - - - - - - - - - - - - - - - - - -\ n " ) ;

         // Générer un document Excel
         DocumentGenerator excelGenerator =
            Do c u m en t G e ne r a t or F a c to r y .
            createGenerator ( " excel " ) ;
         excelGenerator . generateDocument ( " data .
512                                                ANNEXE H. TEMPLATE METHOD

                       json " , " rapport . xlsx " ) ;

                 System . out . println ( " \n
                    - - - - - - - - - - - - - - - - - - - - - - - - - -\ n " ) ;

                 // Générer un document PDF
                 DocumentGenerator pdfGenerator =
                    Do c u m en t G e ne r a t or F a c to r y .
                    createGenerator ( " pdf " ) ;
                 pdfGenerator . generateDocument ( " data . json "
                    , " rapport . pdf " ) ;
           }
      }

      // Extension possible : une classe de base pour la
           configuration
      public abstract class
         C o n f i g u r a b l e D o c u m e n t G e n e r a t o r extends
         DocumentGenerator {
          protected Map < String , Object > configuration ;

           public C o n f i g u r a b l e D o c u m e n t G e n e r a t o r () {
               this . configuration = new HashMap < >() ;
               in i t D ef a u l tC o n f ig u r a t io n () ;
           }

           // Initialisation des paramètres par défaut
           protected abstract void
              in i t D ef a u l tC o n f ig u r a t io n () ;

           // Méthode pour définir la configuration
           public void setConfiguration ( Map < String ,
              Object > configuration ) {
               this . configuration . putAll ( configuration ) ;
           }

           // Méthode pour définir un paramètre
              individuel
                                                                        513

     public void setConfigParameter ( String key ,
        Object value ) {
         this . configuration . put ( key , value ) ;
     }

     // Méthode pour récupérer un paramètre avec
        une valeur par défaut
     protected <T > T getConfigParameter ( String key
        , T defaultValue ) {
         if ( configuration . containsKey ( key ) ) {
              return ( T ) configuration . get ( key ) ;
         }
         return defaultValue ;
     }
}

// Exemple d implémentation pour Word avec
   configuration
public class Co n f i g u r a b l e W o r d G e n e r a t o r extends
   ConfigurableDocumentGenerator {

     @Override
     protected void i n it D e f au l t C on f i g ur a t i on () {
         configuration . put ( " template " , "
            default_template . docx " ) ;
         configuration . put ( " fontName " , " Arial " ) ;
         configuration . put ( " fontSize " , 12) ;
         configuration . put ( " includeHeader " , true ) ;
         configuration . put ( " includeFooter " , true ) ;
     }

      @Override
      protected Object loadData ( String dataSource )
         {
           String template = getConfigParameter ( "
              template " , " default_template . docx " ) ;
           System . out . println ( " Chargement des
              données depuis " + dataSource + " avec
514                                                ANNEXE H. TEMPLATE METHOD

                        le template " + template ) ;
                    return new HashMap < String , Object >() ;
             }

             @Override
             protected Object generateContent ( Object data )
                 {
                 String fontName = getConfigParameter ( "
                    fontName " , " Arial " ) ;
                 int fontSize = getConfigParameter ( "
                    fontSize " , 12) ;
                 System . out . println ( " Génération du contenu
                     Word avec police " + fontName + "
                    taille " + fontSize ) ;
                 return " Document Word configuré " ;
             }

             @Override
             protected void exportDocument ( Object document
                , String outputPath ) {
                 boolean includeHeader =
                    getConfigParameter ( " includeHeader " ,
                    true ) ;
                 boolean includeFooter =
                    getConfigParameter ( " includeFooter " ,
                    true ) ;
                 System . out . println ( " Exportation du
                    document Word vers " + outputPath +
                                          " ( En - tête : " +
                                              includeHeader + " ,
                                              Pied de page : " +
                                              includeFooter + " ) "
                                              );
             }
      }

      Voici une implémentation du pattern Template Method pour votre générateur de
      documents Word et Excel, qui respecte les trois étapes que vous avez définies : char-
                                                                                      515

ger les données, générer le contenu et exporter.


Structure principale
    1. Classe abstraite ‘DocumentGenerator‘
          — Définit la méthode template ‘generateDocument()‘ qui orchestre le
            flux de travail
          — Déclare les méthodes abstraites pour les étapes essentielles que les
            sous-classes doivent implémenter
          — Fournit une "hook method" (‘cleanup()‘) optionnelle que les sous-
            classes peuvent surcharger
    2. Classes concrètes de générateur
          — ‘WordDocumentGenerator‘ pour les documents Word
          — ‘ExcelDocumentGenerator‘ pour les documents Excel
          — ‘PdfDocumentGenerator‘ comme exemple d’extension
    3. Pattern Factory ‘DocumentGeneratorFactory‘ - Crée le bon type de généra-
       teur selon le format demandé


Avantages de cette implémentation
    1. Réutilisation du code - La séquence des étapes est définie une seule fois
       dans la classe abstraite
    2. Extensibilité - Facile d’ajouter de nouveaux types de documents (comme
       PDF dans l’exemple)
    3. Inversion de contrôle - La classe de base contrôle le flux, les sous-classes
       définissent uniquement les détails spécifiques
    4. Flexibilité - Les "hook methods" permettent des personnalisations option-
       nelles


Extension avec configuration
J’ai également ajouté une version plus avancée utilisant une approche configu-
rable :
   — ‘ConfigurableDocumentGenerator‘ - Une extension de la classe de base qui
     permet de paramétrer le comportement
   — ‘ConfigurableWordGenerator‘ - Exemple d’implémentation configurable
     pour Word
   —
516                                             ANNEXE H. TEMPLATE METHOD

      Cette approche configurable permet de :
         — Définir des paramètres par défaut
         — Personnaliser le comportement sans modifier le code
         — Réutiliser le même générateur avec différentes configurations
         —


      Intégration avec des bibliothèques réelles
      Pour implémenter ce code dans un environnement de production, vous devriez :
         1. Ajouter les dépendances nécessaires :
               — Apache POI pour Word (XWPF) et Excel (XSSF)
               — iText pour les documents PDF
         2. Remplacer les simulations par du code fonctionnel :
               — Chargement réel des données depuis diverses sources
               — Création et manipulation des documents avec les API appropriées
               — Gestion des exceptions et des erreurs


      Exemple d’utilisation

      // Configuration personnalisée pour Word
      Co n f i g u r a b l e W o r d G e n e r a t o r wordGen = new
           C on f i g u r a b l e W o r d G e n e r a t o r () ;
      wordGen . setConfigParameter ( " template " , "
           mon_template . docx " ) ;
      wordGen . setConfigParameter ( " fontSize " , 14) ;
      wordGen . generateDocument ( " donnees . json " , "
           rapport_final . docx " ) ;

      Ce pattern Template Method vous permet d’avoir une structure cohérente pour
      tous vos générateurs de documents, tout en permettant des comportements spé-
      cifiques pour chaque type de document.
Bibliographie

[1] Jeanette Wing Barbara Liskov.   A behavioral notion of subty-
    ping. ACM Transactions on Programming Languages and Systems,
    16(6):1811–1841, 1988.
[2] B. W. Boehm. A spiral model of software development and enhance-
    ment. Computer, 21(5):61–72, May 1988. Conference Name : Com-
    puter KerkoCite.ItemAlsoKnownAs : 10.1109/2.59 2339240:965GRXPK
    2405685:A29EGW7U.
[3] Barry W. Boehm. Software Engineering Economics. Prentice Hall, 1981.
[4] Grady Booch, James Rumbaugh, and Ivar Jacobson. The Unified Mode-
    ling Language User Guide. Addison-Wesley, 2005.
[5] Oliver Campion-Awwad, Alexander Hayton, Leila Smith, and Mark
    Vuaran. The national programme for it in the nhs : A case history. Tech-
    nical report, MPhil Public Policy 2014, University of Cambridge, 2014.
[6] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova.
    Bert : Pre-training of deep bidirectional transformers for language un-
    derstanding. arXiv preprint arXiv:1810.04805, 2018.
[7] Edsger W. Dijkstra. Notes on structured programming. Technological
    University Eindhoven, 1972.
[8] Eric Evans. Domain-Driven Design : Tackling Complexity in the Heart
    of Software. Addison-Wesley, 2004.
[9] Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides. De-
    sign Patterns : Elements of Reusable Object-Oriented Software. Addison-
    Wesley, 1994.


                                   517
518                                                       BIBLIOGRAPHIE
[10] The Standish Group. The chaos report. 1995. Available in various public
     analyses.
[11] IEEE. IEEE Standard Glossary of Software Engineering Terminology.
     IEEE, 1990.
[12] IEEE. Ieee recommended practice for software requirements specifi-
     cations. Technical report, IEEE Computer Society, 1998.
[13] Craig Larman. Applying UML and Patterns : An Introduction to Object-
     Oriented Analysis and Design and Iterative Development. Prentice Hall,
     2004.
[14] Yuhang Li, Zhiqiang Sun, and Zhenchang Xing. Automatically genera-
     ting uml models from natural language descriptions. IEEE Transactions
     on Software Engineering, 2022.
[15] Robert C. Martin. Design Principles and Design Patterns. Object Men-
     tor, 2000.
[16] Robert C. Martin. Clean Code : A Handbook of Agile Software Crafts-
     manship. Prentice Hall, 2008.
[17] Alistair Mavin and Paul Wilkinson. Using ai for requirements analysis :
     Opportunities and challenges. Requirements Engineering, 2022.
[18] Bertrand Meyer. Object-oriented software construction. Prentice Hall,
     1988.
[19] Peter Naur and Brian Randell. Software Engineering : Report of a confe-
     rence sponsored by the NATO Science Committee, Garmisch, Germany,
     7-11 Oct. 1968, Brussels, Scientific Affairs Division, NATO. 1969.
[20] Sam Newman. Building Microservices : Designing Fine-Grained Sys-
     tems. O’Reilly Media, 2015.
[21] OpenAI. Gpt-4 technical report, 2023. URL : https://openai.com/
     research/gpt-4.
[22] Project Management Institute (PMI). Pulse of the profession 2017.
     Technical report, 2017.
[23] Klaus Pohl. Requirements Engineering : Fundamentals, Principles, and
     Techniques. Springer, 2010.
BIBLIOGRAPHIE                                                           519
[24] Bruce R. Maxim Roger S. Pressman. Software Engineering : A Practitio-
     ner’s Approach. McGraw-Hill, 2019.
[25] Winston W. Royce. Managing the development of large software sys-
     tems. Proceedings of IEEE WESCON, pages 1–9, 1970. Originally publi-
     shed in Proceedings of IEEE WESCON, reprinted in 1987 in the Procee-
     dings of the 9th International Conference on Software Engineering.
[26] Suman Sarkar, Luke MacLeod, Matthew Shinn, and Michael Ernst.
     Large language models are underutilized in code review. arXiv preprint
     arXiv:2301.11332, 2023.
[27] Ian Sommerville. Software Engineering. Pearson, 10th edition, 2015.
[28] Priyan Vaithilingam, Tianyi Zhang, and Elena L. Glassman. Expecta-
     tion vs. experience : Evaluating the usability of code generation tools
     powered by large language models. In Extended Abstracts of the 2022
     CHI Conference on Human Factors in Computing Systems, CHI EA ’22,
     New York, NY, USA, 2022. Association for Computing Machinery.
[29] Karl E. Wiegers and Joy Beatty. Software Requirements. Microsoft Press,
     3rd edition, 2013.
[30] Tom Zan, Jacopo Soldani, and Thomas Zimmermann. Can chatgpt
     write good requirements ? arXiv preprint arXiv:2303.12345, 2023.
