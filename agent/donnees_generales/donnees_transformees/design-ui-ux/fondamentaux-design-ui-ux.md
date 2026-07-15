# Design UI et UX : Fondamentaux

## Introduction au Design UI et UX

L'UX (User Experience) design concerne l'expérience globale d'un utilisateur lors de l'interaction avec un produit, service ou système. L'UI (User Interface) design se focalise sur l'aspect visuel et l'interaction directe. Les deux disciplines sont complémentaires et indissociables.

## Les 10 Lois Fondamentales de l'UX (d'après Jon Yablonski)

### 1. Loi de Jakob
Les utilisateurs passent la plupart de leur temps sur d'autres sites. Ils préfèrent que votre site fonctionne comme tous les autres qu'ils connaissent déjà.
- Application : respecter les conventions établies (icône loupe pour recherche, panier en haut à droite)
- Bénéfice : courbe d'apprentissage nulle, navigation intuitive

### 2. Loi de Fitts
Le temps pour atteindre une cible est fonction de la distance et de la taille de la cible.
- Application : boutons d'action importants grands et placés dans les zones faciles d'accès
- Formule : T = a + b × log2(D / W + 1) où D = distance, W = largeur
- Points clés : cibles tactiles minimales 44×44px, boutons primaires en bas d'écran sur mobile

### 3. Loi de Hick
Le temps de décision augmente avec le nombre et la complexité des choix.
- Application : limiter le nombre d'options, catégoriser, utiliser la progressive disclosure
- Règle : 5-7 options maximum par écran, sinon regrouper

### 4. Loi de Miller
La mémoire de travail humaine peut retenir 7±2 éléments à la fois.
- Application : grouper les informations en chunks de 3-5 éléments
- Navigation : 5-7 items de menu maximum

### 5. Loi de Postel
Soyez libéral dans ce que vous acceptez, conservateur dans ce que vous produisez.
- Application : tolérance aux variations d'entrée utilisateur (casse, formats)
- Robuste face aux erreurs, feedback précis

### 6. Effet Peak-End
Les utilisateurs jugent une expérience principalement sur son pic émotionnel et sa fin.
- Application : moments de delight, fin d'inscription/achat fluide et satisfaisante

### 7. Effet Esthétique-Utilisabilité
Les designs esthétiques sont perçus comme plus faciles à utiliser.
- Application : investir dans le design visuel améliore la perception d'utilisabilité
- Attention : l'esthétique ne remplace pas la fonctionnalité, mais la complète

### 8. Effet von Restorff (Isolation)
Les éléments distinctifs sont mieux mémorisés.
- Application : mettre en avant l'action principale (CTA), utiliser des contrastes

### 9. Loi de Tesler (Conservation de la Complexité)
Tout processus a une complexité incompressible qu'il faut assigner à quelqu'un.
- Application : simplifier l'interface pour l'utilisateur en déplaçant la complexité vers le système

### 10. Seuil de Doherty
La productivité augmente quand l'ordinateur répond en moins de 400ms.
- Application : feedback immédiat pour toute action utilisateur, optimiser les temps de chargement

## Principes de Design d'Interaction (d'après Jenifer Tidwell)

### Les 12 Patterns d'Interaction Fondamentaux

1. **Safe Exploration** : permettre à l'utilisateur d'explorer sans conséquence (bouton Annuler, Undo)
2. **Instant Gratification** : montrer les résultats immédiatement (live preview, autocomplete)
3. **Satisficing** : les utilisateurs choisissent la première solution acceptable (conception pour le scan plutôt que la lecture)
4. **Changes in Midstream** : permettre de changer de cap en cours de tâche
5. **Deferred Choices** : reporter les décisions complexes à plus tard
6. **Incremental Construction** : construire par étapes avec feedback à chaque étape
7. **Habituation** : les utilisateurs deviennent aveugles aux éléments répétés
8. **Spatial Stability** : les éléments ne doivent pas bouger sans prévenir
9. **Keyboard-Only** : tout doit être accessible au clavier
10. **Social Proof** : montrer ce que les autres font (témoignages, notation)
11. **Personalization** : adapter l'expérience à chaque utilisateur
12. **Forgiveness** : minimiser les conséquences des erreurs

## Architecture de l'Information (d'après Jesse James Garrett)

### Les 5 Plans de l'Expérience Utilisateur

1. **Stratégie** (Strategy) : besoins des utilisateurs, objectifs du produit
2. **Périmètre** (Scope) : spécifications fonctionnelles, contenu requis
3. **Structure** (Structure) : architecture de l'information, design d'interaction
4. **Squelette** (Skeleton) : design d'interface, navigation, wireframes
5. **Surface** (Surface) : design visuel final, typographie, couleurs

### Principes d'Architecture d'Information

- Organisation hiérarchique : catégories mutuellement exclusives, collectivement exhaustives
- Navigation globale, locale, contextuelle et complémentaire (sitemap, breadcrumbs)
- Système d'étiquetage : cohérent, compréhensible, utilisant le vocabulaire de l'utilisateur
- Recherche : tolérante aux fautes, avec autocomplétion et filtres

## Design Centré Utilisateur (UCD) (d'après Don Norman)

### Les 7 Principes du Design Universel

1. **Affordance** : la perception des actions possibles (bouton qui semble cliquable)
2. **Signifiant** : indicateur visuel de l'affordance (ombre, relief, couleur)
3. **Mapping** : relation naturelle entre contrôle et action (haut pour augmenter)
4. **Feedback** : information immédiate sur le résultat d'une action
5. **Constraints** : limitation des actions possibles pour guider l'utilisateur
6. **Consistency** : cohérence interne et externe
7. **Discoverability** : possibilité de découvrir les fonctionnalités par exploration

### Les 3 Niveaux de Traitement (Norman)

1. **Visceral** : réaction instinctive et immédiate (apparence, premier coup d'œil - 50ms)
2. **Behavioral** : plaisir et efficacité d'utilisation (feedback, contrôle)
3. **Reflective** : signification, valeur personnelle, image de marque

### Don't Make Me Think (d'après Steve Krug)

- Principe n°1 : ne pas faire réfléchir l'utilisateur
- Chaque élément doit être évident : pas de devinette, pas de marque-page mental
- La Loi de Krug : les utilisateurs ne lisent pas, ils scannent
- Design pour le scan : titres hiérarchisés, listes à puces, mots-clés en gras
- Règle du 3 clics (mythe) : ce qui compte c'est la clarté, pas le nombre de clics
- Tests utilisateurs : un test avec 3 utilisateurs vaut mieux qu'aucun test

## Design d'Interaction Perceptif (d'après Stefan Kovalik)

### Les 5 Couches de la Perception

1. **Cognitive Load** (Krug) : charge mentale, simplicité et clarté
2. **Aesthetic Judgment** (50ms) : jugement esthétique instantané
3. **Processing Fluency** : fluidité cognitive, familiarité, symétrie, contraste
4. **Emotional Response** : réponse émotionnelle (confiance, plaisir, frustration)
5. **Somatic Markers** : marqueurs somatiques (associations corporelles et émotionnelles)

### Méthodologie Perception-First

- 26 heuristiques de design perceptif
- 7 exemples calibrés
- Évaluation par analyse de corpus (score 18-92/100)
- Principes : open source, licence CC BY-SA 4.0 + MIT
- Éviter les dark patterns : ne pas exploiter les biais cognitifs

## Méthodes de Recherche UX

### Recherche Qualitative

- **Interviews** : semi-structurées, 5-8 utilisateurs par segment
- **Focus Groups** : 6-10 participants, exploration de concepts
- **Études de terrain** : observation en contexte réel
- **Diary Studies** : journal d'utilisation sur plusieurs jours
- **Card Sorting** : organisation d'information par les utilisateurs

### Recherche Quantitative

- **Sondages et questionnaires** : à large échelle (n > 100)
- **Tests A/B** : comparaison de deux versions
- **Analytics** : Google Analytics, Hotjar, Mixpanel
- **Heatmaps et click tracking** : visualisation du comportement
- **Tree Testing** : test de l'architecture d'information

### Tests d'Utilisabilité

- 5 utilisateurs suffisent pour détecter 85% des problèmes (Nielsen)
- Think-aloud protocol : verbalisation simultanée
- Mesure : taux de succès, temps sur tâche, erreurs, satisfaction (SUS, NPS)
- Formats : modéré (en personne ou à distance), non modéré (UserTesting, Maze)

## Wireframes, Prototypes et Mockups

- **Low-fidelity** (wireframes, croquis) : rapide, itératif, idéal pour tester la structure
- **Mid-fidelity** (wireframes détaillés) : structure + hiérarchie visuelle
- **High-fidelity** (mockups, prototypes interactifs) : design final, testable
- Outils : Figma, Sketch, Adobe XD, Balsamiq, Axure, Framer
- Prototypage : Figma Prototype, InVision, Marvel, Principle

## Design Systems

### Composants d'un Design System

- **Design Tokens** : couleurs, typographie, espacements (variables CSS/JSON)
- **Component Library** : UI components réutilisables (React, Vue, Angular)
- **Pattern Library** : patterns d'interaction documentés
- **Style Guide** : règles d'utilisation, guidelines d'accessibilité
- **Iconography** : jeux d'icônes cohérents
- **Voice & Tone** : guide d'écriture, microcopy

### Design Systems Célèbres

- Material Design (Google)
- Human Interface Guidelines (Apple)
- Fluent Design (Microsoft)
- Carbon Design (IBM)
- Polaris (Shopify)
- Lightning (Salesforce)
- Primer (GitHub)

## Accessibilité (a11y) et Design Inclusif

- WCAG 2.2 (Web Content Accessibility Guidelines) : niveaux A, AA, AAA
- Contrast ratio minimum : 4.5:1 pour le texte normal, 3:1 pour le grand texte
- Navigation au clavier : focus visible, ordre logique
- Lecteurs d'écran : rôles ARIA, alternatives textuelles
- Color-blindness : ne pas utiliser la couleur comme seul vecteur d'information
- Mobile : cibles tactiles 44×44px minimum, gestes accessibles

## Méthodologies Agile et UX

- **Sprint Design** (Google) : 5 jours - comprendre, diverger, converger, prototyper, tester
- **Lean UX** : build-measure-learn, MVP, feedback continu
- **Design Thinking** : empathie, définition, idéation, prototypage, test
- **Dual Track Agile** : discovery (UX research) + delivery (développement)
- **Design Sprints** : résolution de problèmes complexes en 4-5 jours

## Métriques UX

- **SUS (System Usability Scale)** : questionnaire standardisé en 10 items, score 0-100
- **NPS (Net Promoter Score)** : recommandation, score -100 à +100
- **CSAT (Customer Satisfaction)** : satisfaction immédiate après interaction
- **Taux de conversion** : objectif mesurable
- **Tâche accomplie / erreur** : efficacité
- **Temps sur tâche** : efficience
- **UX-Lite** : questionnaire court validé scientifiquement

## Références et Lectures Supplémentaires

### Ouvrages Fondamentaux
- Don Norman - The Design of Everyday Things (2013)
- Steve Krug - Don't Make Me Think (2006/2014)
- Jesse James Garrett - The Elements of User Experience (2011)
- Jenifer Tidwell - Designing Interfaces, 3rd Ed. (2020)
- Jon Yablonski - Laws of UX (2020)
- Stefan Kovalik - Make Me Think (2025)
- Joel Parker Henderson - Comprehensive UI/UX Design Guide (2024)
- Sharanpreet Kaur - Ultimate UI/UX Design for Professionals (2024)
- UXPin - Web UI Design Best Practices
- Reaktor - Interaction Design Academy Handbook (2025)
