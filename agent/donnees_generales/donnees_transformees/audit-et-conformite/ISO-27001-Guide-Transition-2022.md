---
titre: ISO-27001-Guide-Transition-2022
categorie: audit-et-conformite
source: ISO-27001-Guide-Transition-2022.pdf
taille: 796 Ko
Pages:           16
convertis_le: 2026-07-15 03:07:05
---

SÉCURITÉ DE L’INFORMATION
 Guide de transition ISO/IEC 27001



L’ESSENTIEL
DE LA VERSION
2022
    SOMMAIRE

    INTRODUCTION.......................................................................... 3
    LE CALENDRIER DE TRANSITION. ........................................ 4
    SYNTHÈSE DE LA NOUVELLE ANNEXE A............................ 5
    PRINCIPALES ÉVOLUTIONS : LES 11 NOUVELLES
    MESURES DE SÉCURITÉ. ........................................................ 8


    LES AUTRES ÉVOLUTIONS....................................................10
    SIMPLIFICATION DES MESURES EXISTANTES.................10
    LES ÉVOLUTIONS DANS LE CORPS DE LA NORME. ......12
    PRÉPAREZ VOTRE TRANSITION...........................................13




           Remerciements : nous tenons à remercier toutes les personnes ayant contribué, de près
           ou de loin, à l’élaboration de ce guide.
           Date de publication : janvier 2023.




2
                                                                                                          L’essentiel de L’ISO/IEC 27001




    INTRODUCTION
        La norme ISO/IEC 27001 est la référence internationale pour organiser la sécurité de l’in-
        formation au sein d’un organisme. Elle définit une méthodologie pour identifier les cyber-
        menaces, maîtriser les risques associés et mettre en place les mesures de protection
        appropriées afin d’assurer la confidentialité, la disponibilité et l’intégrité des informations.

        Le nombre de certificats ISO/IEC 27001 a progressé de +55% en France en 2021 par
        rapport à 2020, pour atteindre 606 selon l’ISO Survey publiée fin septembre 2022 qui
        rassemble les chiffres déclarés par tous les organismes d’accréditation (en France le
        COFRAC).



                                    NOMBRE DE CERTIFICATS ISO 27001
               60 000                                                                                                     600

               55 000                                                                                                     550

               50 000                                                                                                     500



Monde entier
               45 000                                                                                                     450

               40 000                                                                                                     400   France

               35 000                                                                                                     350

               30 000                                                                        Monde entier                 300
                                                                                             France
               25 000                                                                                                     250

               20 000                                                                                                     200
                            2018                2019                        2020                       2021




        L’étude sur les organismes certifiés ISO/IEC 27001 lancée par AFNOR CERTIFICATION en
        2019 avait montré que pour 62% d’entre eux, la certification ISO/IEC 27001 était une
        contrainte imposée dans un appel d’offres.

        Depuis 2019 les incitations des donneurs d’ordres se sont intensifiées. Plusieurs lois et règle-
        mentations imposant la certification ISO/IEC 27001 ou de façon plus large la mise en œuvre
        de mesures de cybersécurité sont entrées en application (décret Hébergeurs de données de
        santé, règlement RGPD, règlement n°155 du WP29 de la Commission économique pour
        l’Europe des Nations unies (UNECE)). D’autres textes règlementaires sectoriels sont en cours
        d’élaboration et seront publiés prochainement.

        Face à cette demande en forte croissance, la version 2022 de l’ISO/IEC 27001 s’actualise.
        Elle prend en considération les nouveaux contextes des organisations (développement du
        télétravail suite à la crise covid, développement des services cloud, etc.) et impose notam-
        ment la mise en œuvre de nouvelles mesures de sécurité.

        Les organismes déjà certifiés selon la NF EN ISO/IEC 27001:2017 vont devoir transiter vers
        la version 2022 de la norme. Plus que jamais, AFNOR Certification et ses auditeurs sont à
        vos côtés pour vous aider à vous engager aussi sereinement que possible dans la
        transition.



                                       © Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.


                  AFNOR Certification - GUIDE DE TRANSITION - Points clés de la version 2022 de l’ISO/IEC 27001                                                  3
                                  LE CALENDRIER
                                   DE TRANSITION
                                   La note de transition du COFRAC révisée le 20 mars 2023, en adéquation avec la 2e version
                                   du document IAF MD 26 publiée le 15 février 2023 par l’International Accreditation Forum
                                   (association internationale des organismes d’accréditation, dont fait partie le COFRAC),
                                   définit les grandes étapes de la transition vers la version 2022 de l’ISO/IEC 27001 :
                                        la période de transition est de trois ans. Elle débute le 31 octobre 2022 et se termine le
                                         31 octobre 2025 ;
                                        à partir du 30 avril 2024, il ne sera plus possible pour les organismes de certification
                                         d’émettre de nouveaux certificats sur la base de la version 2017 de la norme NF EN
                                         ISO/IEC 27001 dans le cadre d’une certification initiale ou d’un renouvellement de
                                         certification ;
                                        les organismes avec un certificat en lien avec la version 2017 de la NF EN ISO/IEC 27001
                                         auront jusqu’au 31 octobre 2025 pour passer à la version 2022 de l’ISO/IEC 27001. La
                                         transition peut être effectuée lors d’un audit de suivi ou de renouvellement, ou même
                                         lors d’un audit complémentaire réalisé en dehors du cycle classique d’audit.


                  25 octobre 2022                  31 octobre 2022                30 avril 2024                                 31 octobre 2025
                  Publication de la norme          Début de la période            Il n’est plus possible de demander une        Tous les certificats existants
                  ISO/IEC 27001:2022               de transition                  certification initiale ou un renouvellement   doivent avoir transité sur la version
                                                                                  selon l’ancienne version de l’ISO/IEC 27001   2022 de l’ISO/IEC 27001


                                    2022                                     2023                                      2024                     2025


                                   Les audits de transition doivent inclure, sans s’y limiter, les éléments suivants :
                                        la mise à jour de la déclaration d’applicabilité (DDA) ;
                                        le cas échéant, la mise à jour du plan de gestion des risques ;
                                        la mise en œuvre et l’efficacité des mesures de sécurité de l’information nouvelles
                                         ou modifiées.


                                   Cas particulier des hébergeurs de données de santé
                                   certifiés HDS :
                                   Tant que les référentiels HDS n’ont pas été révisés, les hébergeurs de données de santé sont
                                   tenus par la loi d’être certifiés sur la version 2017 de la NF EN ISO/IEC 27001.
                                   Pour ceux qui souhaitent migrer au plus tôt sans attendre la révision des référentiels HDS,
                                   il est possible de réaliser un audit combiné qui prend en compte toutes les exigences des
                                   deux versions de la norme : version 2017 et version 2022.

                                   À la suite de cet audit, deux certificats distincts coexisteront :
                                        un certificat accrédité selon la version 2017 ;
                                        un certificat selon la version 2022 qui sera non-accrédité tant que la transition vers cette
                                         norme par l’organisme de certification n’aura pas été actée par le COFRAC.


© Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.



4
                                                                                                           L’essentiel de L’ISO/IEC 27001




        SYNTHÈSE DE LA
         NOUVELLE ANNEXE A
        Les changements majeurs de la nouvelle version de l’ISO/IEC 27001:2022 concernent
        les mesures de sécurité de l’Annexe A.



                   DANS LA VERSION 2017                                      DANS LA VERSION 2022

Nombre             114 mesures                                               93 mesures :
de mesures                                                                   • 82 mesures reprenant de façon
de l’Annexe A                                                                   synthétique le contenu des 114 mesures
                                                                                de l’ancienne version avec quelques
                                                                                légères variations
                                                                             • 11 nouvelles mesures prenant en compte
                                                                                le contexte actuel des entreprises
                                                                                (utilisation du cloud, préparation des outils
                                                                                numériques pour la continuité d’activité, …)
Chapitrage         14 chapitres liés à des thématiques                       4 chapitres liés à la nature des mesures :
de l’Annexe A      opérationnelles :                                         • A.5 : Mesures de sécurité organisationnelles
                   • A.9 : Contrôle d’accès                                 • A.6 : Mesures de sécurité applicables
                   • A.11 : Sécurité physique et                               aux personnes
                      environnementale                                       • A.7 : Mesures de sécurité physique
                   • A.13 : Sécurité des communications                     • A.8 : Mesures de sécurité technologiques
                   • A.15 : Relations avec les fournisseurs
                   • A.16 : Gestion des incidents liés à la
                      sécurité de l’information
                   •…
Précision          L’Annexe A fait environ 12 pages.                         L’Annexe A a été réduite à 7 pages
des mesures        Certaines mesures intègrent des précisions                en simplifiant de façon optimale certaines
                   pour aider à cerner leur signification.                   mesures.




        La lecture de la norme ISO/IEC 27002:2022 (guide de bonnes pratiques pour mettre en
        œuvre l’ISO/IEC 27001) est fortement recommandée et essentielle pour organiser au mieux
        le suivi de l’application des mesures de sécurité de la version 2022 de l’ISO/IEC 27001.

        En particulier l’ISO/IEC 27002 associe à chaque mesure de sécurité de l’ISO/IEC
        27001 cinq types d’attributs pour les identifier :

           type de mesure (préventive, détective, corrective) ;
           propriété de sécurité de l’information (confidentialité, intégrité, disponibilité) ;
           concept de cybersécurité (identifier, protéger, détecter, répondre, rétablir) ;
           capacité opérationnelle (voir dans la suite du chapitre) ;
           domaine de sécurité (gouvernance et écosystème, protection, défense, résilience).




                                          © Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.



                AFNOR Certification - GUIDE DE TRANSITION - Points clés de la version 2022 de l’ISO/IEC 27001                                                       5
                                   Il est ainsi possible en sélectionnant l’attribut adéquat, de distinguer toutes les mesures
                                   préventives de toutes les mesures correctives ou d’identifier toutes les mesures en lien
                                   avec une thématique (par exemple la gestion des accès).



                                   Pour ceux qui seraient déroutés par le nouveau chapitrage de l’Annexe A, l’ancien chapi-
                                   trage est disponible en consultant l’ISO/IEC 27002 au travers de l’attribut « capacités
                                   opérationnelles ». Cet attribut reprend les thématiques des chapitres de l’ancienne
                                   Annexe A en les améliorant (en particulier l’ancien chapitre A.12 « sécurité liée à l’exploi-
                                   tation » a été divisé car trop générique). Cet attribut permet d’assurer la continuité entre la
                                   nouvelle et l’ancienne version de l’ISO/IEC 27001.

                                   Attention, certaines mesures sont dorénavant associées à plusieurs thématiques, permet-
                                   tant un suivi plus souple et efficace.




                                     CHAPITRES DE L’ANNEXE A                                                ATTRIBUT « CAPACITÉS
                                     DE LA VERSION 2017 DE LA NF                                            OPÉRATIONNELLES » DE LA
                                     EN ISO/IEC 27001                                                       VERSION 2022 DE L’ISO/IEC 27002
                                     • A.5 Politiques de sécurité                                          Gouvernance
                                        de l’information
                                                                                                            Sécurité des ressources humaines
                                     • A.6 Organisation de la sécurité de
                                        l’information                                                       Gestion des actifs
                                     • A.7 Sécurité des ressources humaines                                Protection des informations
                                     • A.8 Gestion des actifs                                              Gestion des accès et des identités
                                     • A.9 Contrôle d’accès                                                Configuration sécurisée
                                     • A.10 Cryptographie                                                  Sécurité physique
                                     • A.11 Sécurité physique et                                           Sécurité des systèmes et des réseaux
                                        environnementale
                                     • A.12 Sécurité liée à l’exploitation                                 Gestion des menaces et des
                                                                                                            vulnérabilités
                                     • A.13 Sécurité des communications                                    Sécurité des applications
                                     • A.14 Acquisition, développement et                                  Relations avec les fournisseurs
                                        maintenance des systèmes
                                        d’information                                                       Gestion des évènements de sécurité
                                     • A.15 Relations avec les fournisseurs                                de l'information
                                                                                                            Continuité
                                     • A.16 Gestion des incidents liés à la
                                        sécurité de l’information                                           Réglementation et conformité
                                     • A.17 Aspects de la sécurité de                                      Assurance de sécurité de l'information
                                        l’information dans la gestion de la
                                        continuité de l’activité
                                     • A.18 Conformité




© Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.



6
                                                                                                       L’essentiel de L’ISO/IEC 27001




                         RÉPARTITION DES MESURES DE SÉCURITÉ PAR THÉMATIQUE

                                             Assurance de sécurité
                                              de l'information 2%

          Réglementation et conformité 4%                             Gouvernance 6%
                                                                                        Sécurité des ressources
                      Continuité 4%                                                     humaines 4%
        Gestion des évènements
 de sécurité de l'information 7%
                                                                                                 Gestion des actifs 12%
                 Relations
avec les fournisseurs 4%

              Sécurité                                                                              Protection
 des applications 9%                                                                                des informations 11%

         Gestion des menaces
      et des vulnérabilités 2%
                                                                                                Gestion des accès
                                                                                                et des identités 7%
              Sécurité des systèmes
                et des réseaux 12%                                                   Configuration sécurisée 4%

                                               Sécurité physique 12%




                                      © Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.



       AFNOR Certification - GUIDE DE TRANSITION - Points clés de la version 2022 de l’ISO/IEC 27001                                                            7
                                  PRINCIPALES ÉVOLUTIONS :
                                   LES 11 NOUVELLES
                                   MESURES DE SÉCURITÉ
                                   L’évolution principale de l’ISO/IEC 27001:2022 concerne l’intégration de 11 nouvelles
                                   mesures de sécurité dans l’Annexe A qui regroupe le socle minimal des mesures de sécu-
                                   rité à considérer dans le système de management de la sécurité de l’information.
                                   Ces 11 nouvelles mesures de sécurité sont à intégrer dans la Déclaration d’Applicabilité.

                                   Elles viennent compléter l’ancien socle de mesures en prenant en compte le contexte
                                   actuel de la cybersécurité et des cybermenaces : application de nouvelles règlementations
                                   sur la protection des données personnelles, transformation numérique des organismes,
                                   intensification des cyberattaques, préparation aux crises sanitaires, etc.

                                   La plupart de ces mesures sont déjà connues voire appliquées totalement ou partiellement
                                   par les organismes certifiés ISO/IEC 27001 et sont également mentionnées dans d’autres
                                   textes de références comme le guide d’hygiène informatique de l’Agence nationale de la
                                   sécurité des systèmes d’information (ANSSI) ou le Cybersecurity Framework du National
                                   Institute of Standard and Technology (NIST).

                                   Les niveaux d’impacts indiqués sont approximatifs et peuvent varier dans chaque orga-
                                   nisme en fonction de l’existant et du contexte.




© Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.



8
                                                                                                                L’essentiel de L’ISO/IEC 27001



N°     INTITULÉ             THÉMATIQUE(S)             INTÉGRATION DANS LE SYSTÈME                                                             IMPACT
                            RATTACHÉE(S)              DE MANAGEMENT EXISTANT
                                                      Complète la mesure existante sur les contacts avec
                            Gestion
       Renseignement                                  les groupes d'intérêts spécialisés en vue notamment
5.7                         des menaces et                                                                                                    MAJEUR
       sur les menaces                                de mieux se préparer contre les logiciels malveillants
                            des vulnérabilités
                                                      et les cyberattaques.
                                                      Renforce les mesures existantes sur la maîtrise
     Sécurité de                                      des fournisseurs pour les services cloud. Il n’est plus
     l'information dans Relation avec                 seulement question pour ces prestataires de définir
5.23                                                                                                          MAJEUR
     l'utilisation des  les fournisseurs              une méthode d’évaluation du service, il faut maintenant
     services cloud                                   également établir des procédures pour l’acquisition,
                                                      le suivi et la fin du service.
     Préparation des
                                                      Complète la mesure existante sur la continuité
     technologies de
                                                      de la sécurité de l'information et l’étend à la continuité
     l'information et de
                                                      d’activité. Étant donné la transformation numérique
5.30 la communication Continuité                                                                                                              MOYEN
                                                      des entreprises, maintenir un niveau d’activité
     (TIC) pour la
                                                      acceptable dépend fortement des TIC et de leur
     continuité
                                                      préparation.
     d'activité
                                                      Complète les mesures existantes liées à la sécurisation
       Surveillance de la
7.4                         Sécurité physique         des bureaux et des salles en imposant une surveillance                                  MINEUR
       sécurité physique
                                                      continue (alarme, vidéosurveillance, etc.).
                                                      Complète les mesures en lien avec la gestion
                                                      des actifs, des accès, des vulnérabilités
       Gestion des          Configuration             et des changements en imposant une gestion
8.9                                                                                                                                           MAJEUR
       configurations       sécurisée                 des configurations (actifs, relations entre les actifs,
                                                      adressages, configurations par défaut, accès
                                                      à privilèges, etc.).
                            Protection                Complète principalement la mesure existante en lien
     Suppression            de l'information /        avec le respect du RGPD pour ce qui concerne le
8.10                                                                                                                                          MINEUR
     des informations       Conformité et             respect des durées de conservation des données
                            légalité                  personnelles.
                                                      Complète les mesures existantes en lien avec
     Masquage               Protection                l'utilisation du chiffrement et le respect du RGPD et
8.11                                                                                                                                          MINEUR
     des données            de l'information          comprend l’utilisation de différentes techniques
                                                      (anonymisation, pseudonymisation, masquage, etc.).
                                                      Complète les mesures existantes en lien avec le
     Prévention contre                                contrôle d'accès et la classification des données.
                            Protection
8.12 les fuites de                                    Les actions de préventions peuvent impliquer une                                        MAJEUR
                            de l'information
     données                                          surveillance de certains canaux de communication et
                                                      un blocage de certaines actions des utilisateurs.
                                                      Complète les mesures existantes sur la journalisation
                            Gestion des
                                                      et la protection contre les malwares en imposant une
       Surveillance         évènements
8.16                                                  surveillance continue des comportements et des                                          MAJEUR
       des activités        de sécurité de
                                                      activités (accès, utilisation des ressources,
                            l'information
                                                      comportement typique de malware,…).
                                                      Complète notamment la mesure existante sur la
                            Sécurité
                                                      protection contre les malwares en imposant un filtrage
8.23 Filtrage web           des systèmes                                                                                                      MINEUR
                                                      web pour se prémunir notamment contre les sites web
                            et des réseaux
                                                      avec un contenu malveillant.
                            Sécurité des
                            applications /            Complète la mesure liée aux principes d’ingénierie
8.28 Codage sécurisé        Sécurité des              de la cybersécurité pendant les développements                                          MOYEN
                            systèmes                  logiciels en renforçant la sécurité du codage.
                            et des réseaux




                                               © Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.



                 AFNOR Certification - GUIDE DE TRANSITION - Points clés de la version 2022 de l’ISO/IEC 27001                                                           9
                                   LES AUTRES ÉVOLUTIONS

                                   SIMPLIFICATION
                                    DES MESURES EXISTANTES
                                   Outre les 11 nouvelles mesures de sécurité, les 93 mesures de l’ISO/IEC 27001:2022
                                   intègrent également 82 mesures qui résultent de réécritures et fusions des mesures exis-
                                   tantes issues de la version 2017.

                                   Bien que toutes les mesures existantes aient été considérées et réintégrées à la nouvelle
                                   version de la norme, de nombreuses simplifications ont été réalisées et certains détails qui
                                   permettaient aux néophytes de mieux cerner la signification des mesures ont été suppri-
                                   més. Ces détails sur la signification des mesures et bien d’autres précisions relatives à la
                                   mise en œuvre des mesures sont mentionnés dans l’ISO/IEC 27002 (guide de bonnes
                                   pratiques sur la mise en œuvre de l’ISO/IEC 27001).

                                   Une synthèse des quelques évolutions notables présentes dans les 82 mesures de l’ISO/
                                   IEC 27001:2022 issues de mesures existantes est disponible ci-contre. Ces évolutions ont
                                   un impact mineur.




© Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.



10
                                                                                                              L’essentiel de L’ISO/IEC 27001




MESURE DE    INTITULÉ               MESURE(S)                                  ANALYSE DE L’ÉVOLUTION
LA VERSION                          CORRESPONDANTES
2022                                DANS LA VERSION 2017
                                                                               La mesure liée aux enregistrements et
             Gestion des                                                       désinscriptions des utilisateurs est étoffée pour
5.16                                09.2.1
             identités                                                         prendre en compte le cycle de vie des identités
                                                                               incluant notamment les entités non-humaines.
                                                                               Les mesures liées à la continuité de la sécurité de
                                                                               l’information ont été beaucoup simplifiées. Seule la
             Sécurité de
                                                                               planification de la continuité de la sécurité est
5.29         l’information durant   17.1.1, 17.1.2, 17.1.3
                                                                               clairement mentionnée. Néanmoins les actions de
             les perturbations
                                                                               surveillance et d’amélioration en lien avec cette
                                                                               planification sont traitées dans l’ISO/IEC 27002.
                                                                               La mesure liée au processus disciplinaire concerne
             Processus
6.4                                 07.2.3                                     dorénavant les parties intéressées pertinentes en
             disciplinaire
                                                                               plus du personnel.
             Périmètres de                                                     Des périmètres de sécurité doivent également être définis
7.1                                 11.1.1
             sécurité physique                                                 pour les zones contenant des informations non sensibles.
                                                                               Simplification et suppression de la précision du contrôle
7.2          Entrée physique        11.1.2, 11.1.6                             à mettre en œuvre pour les zones de livraisons. Cette
                                                                               précision est toujours incluse dans l’ISO/IEC 27002.
                                                                               Les mesures liées à la protection des appareils
             Terminaux finaux                                                  mobiles et aux matériels laissés sans surveillance
8.1                                 06.2.1, 11.2.8
             des utilisateurs                                                  sont étoffées pour considérer la protection complète
                                                                               de tous les terminaux dont les postes de travail.
                                                                               Extension de la mesure existante aux outils de
             Accès au code
8.4                                 09.4.5                                     développement et aux librairies logiciels en
             source
                                                                               supplément du code source.
             Tests de sécurité                                                 Par mesure de simplification, les tests de sécurité
8.29         et acceptation lors 14.2.8, 14.2.9                                et de conformité sont tous considérés comme des
             des développements                                                tests de sécurité.
                                                                               Les mesures en lien avec les changements du
                                                                               système d’information ont été synthétisées. Les
             Gestion des            12.1.2, 14.2.2, 14.2.3,                    précisions concernant les progiciels et les systèmes
8.32
             changements            14.2.4                                     d’exploitation ont été supprimées.
                                                                               Cette mesure est à considérer en lien avec la mesure
                                                                               sur la gestion des configurations.




                                             © Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.



              AFNOR Certification - GUIDE DE TRANSITION - Points clés de la version 2022 de l’ISO/IEC 27001                                                         11
                                  LES ÉVOLUTIONS DANS
                                   LE CORPS DE LA NORME
                                   Le corps de la norme (chapitre 4 à 10) compte quelques modifications et reformulations
                                   qui auront un impact mineur voire nul pour les organismes déjà certifiés.

                                   Les évolutions suivantes méritent d’être soulignées :




                                     CHAPITRE DE L’ISO/                        ANALYSE DE L’ÉVOLUTION
                                     IEC 27001:2022
                                     6.3 Planification                         Il est dorénavant mentionné que les changements
                                     des changements                           dans le SMSI doivent être réalisés de manière planifiée.
                                                                               L’approche processus dans est renforcée et mise en avant
                                                                               dans les chapitres 4.4 et 8.1, en adéquation avec les autres
                                     8.1 Planification et
                                                                               normes de système de management. Il est également
                                     contrôle opérationnels
                                                                               mentionné que des critères doivent être établis pour
                                                                               maîtriser les processus.
                                                                               La revue de direction doit intégrer un nouveau sujet :
                                     9.3 Revue de direction                    les changements liés aux besoins et attentes de parties
                                                                               intéressées pertinents pour le SMSI.




© Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.



12
                                                                                            L’essentiel de L’ISO/IEC 27001




PRÉPAREZ VOTRE
 TRANSITION
       01 Se procurer la norme ISO/IEC 27001
       et si possible la norme ISO/IEC 27002
       La norme ISO/IEC 27001:2022 Système de management de la sécurité de
       l’information – Exigences et la norme ISO/IEC 27002:2022 Mesures de sécurité
       (guide de bonnes pratiques pour mettre en œuvre l’ISO/IEC 27001) sont
       disponibles sur www.boutique.afnor.org.
       Il est préférable de se procurer les transcriptions en normes françaises des
       normes internationales: les normes NF EN ISO/IEC 27001 de janvier 2023 et
       NF EN ISO/IEC 27002 de novembre 2022.



       02 S’informer sur les nouveautés introduites
       par l’ISO/IEC 27001
       Vous souhaitez en savoir plus sur cette norme et appréhender ses impacts sur
       votre démarche actuelle ?
          Assistez à l’une de nos web-conférences (une heure – gratuit) ou visionner
           son replay : https://afnor.zoom.us/rec/share/XqTcrz7x-Y7_mmL-
           ZeHJu6XLpfwzeTO-7uC-YPLPGQ8w0jer0UUjvgwjJrfR2whis.
           nb57y0mljmY85EBY

          Faites le point en une heure avec nos experts sur les grands impacts de
           cette révision et posez-leur toutes vos questions : certification@afnor.org



       03 Se former aux exigences de la norme ISO/IEC
       27001
       AFNOR Compétences propose des formations pour vous aider à mieux
       appréhender les points-clés de l’ISO/IEC 27001:2022 :
          ISO/IEC 27001 – Comprendre le référentiel : https://competences.afnor.org/
           formations/iso-27001


          Auditeur ICA ISO/IEC 27001 : https://competences.afnor.org/formations/
          auditeur-ica-iso-27001-devenir-auditeur-de-systeme-de-management-
          de-la-securite-de-linformation


          Lead Implementer ISO/IEC 27001 : https://competences.afnor.org/forma-
           tions/lead-implementer-iso-27001




                           © Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.



AFNOR Certification - GUIDE DE TRANSITION - Points clés de la version 2022 de l’ISO/IEC 27001                                                     13
                                                     04 Se positionner par rapport à l’ISO/IEC
                                                     27001:2022
                                                     AFNOR Certification propose des prestations intermédiaires pour vous
                                                     accompagner dans votre mise en conformité ISO/IEC 27001:2022 :
                                                          Visite d’évaluation : https://certification.afnor.org/qualite/
                                                           visite-d-evaluation

                                                     Demandez un exercice à blanc au moment qui vous convient le mieux avant
                                                     votre audit de certification, pour une préparation optimale et sécurisante.
                                                     Réalisée par un auditeur compétent, elle vous apporte une vision claire sur vos
                                                     points forts et vos axes d’amélioration en vue de la certification.

                                                     Cette prestation convient aux certifiés qui sont en transition et également aux
                                                     non-certifiés qui souhaitent s’engager dans une démarche de certification.
                                                          Focus Cybersécurité (pour les non-certifiés ISO/IEC 27001) : https://certifi-
                                                           cation.afnor.org/numerique/focus-cybersecurite

                                                     Pour les organismes qui initient leur mise en conformité ISO/IEC 27001, nous
                                                     mettons à disposition une grille d’auto-évaluation focalisée sur les points clés
                                                     de l’ISO/IEC 27001 en 44 questions, avec remise d’un rapport complet et per-
                                                     sonnalisé. Il est également possible pour les organismes de faire évaluer son
                                                     auto-évaluation par un auditeur compétent.



                                                     05 Déterminer le bon moment pour passer à l’ISO/
                                                     IEC 27001:2022
                                                     Au vu des évolutions de l’ISO/IEC 27001:2022, les organismes devront adapter
                                                     leur SMSI en prenant notamment en compte les 11 nouvelles mesures de
                                                     sécurité. Parmi la documentation charnière du SMSI, la déclaration d’applica-
                                                     bilité (DDA) et le plan de traitement des risques devront être revus.

                                                     Une fois que leur SMSI aura intégré les évolutions de l’ISO/IEC 27001:2022,
                                                     plusieurs possibilités s’offrent aux organismes certifiés pour réaliser leur audit
                                                     de transition :
                                                          Réaliser la transition pendant leur prochain audit de renouvellement. Dans
                                                           ce cas, l’audit des évolutions sera réalisé sans allongement de la durée
                                                           d’audit classiquement prévue.
                                                          Réaliser la transition pendant leur prochain audit de suivi. Dans ce cas, il
                                                           sera nécessaire d’augmenter la durée d’audit prévue. L’organisme certifié
                                                           devra prendre contact en ce sens avec le commercial en charge de son
                                                           dossier pour gérer les modalités contractuelles.
                                                          Réaliser un audit complémentaire hors cycle classique de certification pour
                                                           transiter au plus tôt. L’organisme certifié devra prendre contact en ce sens
                                                           avec le commercial en charge de son dossier pour gérer les modalités
                                                           contractuelles.




© Toute reproduction intégrale ou partielle, faite en dehors d’une autorisation expresse d’AFNOR Certification, est illicite.



14
                                                                                                PEFC/10-31-1427




                                                                                               S2212006 Groupe AFNOR – Septembre 2024 _Graphisme : gayacom@orange.fr
Retrouvez les solutions AFNOR Certification sur :


     certification.afnor.org
    Retrouvez les offres du Groupe AFNOR :


           www.afnor.org
               Contactez-nous :


       01 41 62 80 11
    certification@afnor.org




                 11 rue Francis de Pressensé - 93571 La Plaine Saint-Denis cedex - France
                                   Tél. : +33 (0)1 41 62 80 11 - Fax. : +33 (0)1 49 17 90 00
