# P1\_3\_A01

## Tables des matières

- [Concept et but de ce projet](#concept-et-but-de-ce-projet)

- [Différentes fonctionnalités](#différentes-fonctionnalités)

- [Utilisation](#utilisation)

- [Pré-requis](#pré-requis)

- [Installation](#installation)

## Concept et but de ce projet
Ce projet consiste sur la création d'un appareil qui peut apporter une aide pour les parents d'un nouveau-né. Ce dernier s'appelle Be:Bi et il comporte différentes fonctions qui mettent en valeur les différents périphériques d'un micro:bit. 

Le Be:Bi est capable d'évaluer l'[état d'éveil](#état-déveil) de votre enfant, garder un [compte du lait](#compteur-de-lait) que vous lui avez donné et [plus](#différentes-fonctionnalités).

## Différentes fonctionnalités

### État d'éveil
Le Be:Bi est capable d'évaluer l'état d'éveil d'un bébé par ses différentes fonctions de détéction inclus dans le Be:Bi enfant. Trois états d'éveil différents peuvent vous être communiqué sur l'écran LED du Be:Bi parent :

- Bébé agité
- Bébé très agité
- Bébé révéillé

D'autres détécteurs transmettront des messages différents en fonction de activités qui occurent. (Plus de détails dans leurs description respectives.)

### Compteur de lait
Il dispose aussi d'un compteur de lait simple. À l'aide des boutons et le logo doré du micro:bit, vous êtes capable de regarder la valeur totale de lait consommé enregistré, la modifier en augmentant ou diminuant la valeur et la réinitialiser.

Lors du lancement du Be:Bi la valeur "0" est automatiquement attribué.

### Système de sécurité
Le Be:Bi comporte aussi un système de sécurité personnalisé pour la connexion entre les deux micro:bit et la communication. On utilise un chiffrage vigenère modifié pour transmettre tout type de données pour éviter qu'une personne qui décide de se connecter dans le même réseau de communication pour essayer d'intercepter les messages.

D'autrepart, on utilise un Nonce pour éviter les attaques par rejeu, où un utilisateur pourrait envoyer plusieurs fois une même commande dans le but de surcharger une des machines. Lorsque une des machines voit un nonce répété, il ignora le message collé avec.

### Comptines
Le Be:Bi est aussi capable de jouer une comptine pour tenter de calmer l'enfant agité. Celle-ci est lancé automatiquement lorsque son état d'éveil est "Agité" ou "Très agité".

### Détécteurs différents 
#### Détéction de mouvement
Le détécteur de mouvement transmettra au parent différents état de mouvement de l'enfant au Be:Bi parent.

Lorsque l'appareil rencontre un grand mouvement une première fois, il envoie un simple message "Bébé agité". Si l'appareil le rencontre une deuxième fois, alors le message "éveillé" est envoyé.

Si le Be:Bi fini par tomber et ne sais plus capter le mouvement du bébé. un message est transmis au parent pour le communiquer.

#### Détéction de lumière
Le Be:Bi est capable de capter la luminosité autour de lui. Ceci peut être utile pour alerter le parent que la lumière de la pièce de l'enfant est toujours allumée ou qu'elle s'est allumée

#### Détéction sonore
L'appareil est équipé de microphones capable de capter le son de la pièce, si un son assez fort est capté alors une alerte est lancé sur l'appareil parent pour lui avertir que le bébé est en train de pleurer.

#### Détéction de températures
Finalement, l'appareil est capable de transmettre un message si la temperature où se retrouve le bébé devient trop haute ou trop basse. Un message correspondant à la situation est envoyé au Be:Bi parent.

## Utilisation
La connexion entre les deux Be:Bi se fait automatiquent, pour cette étape vous n'avez rien à faire.

Pour accéder au compteur de lait, appuyez sur A. Le numéro 0 sera affiché, vous pouvez maintenant utiliser les boutons pour modifier la valeur. A enlève 1 à la valeur et B rajoute 1 à la valeur. Pour valider votre valeur, touchez le logo doré. Ceci l'ajoutera au compteur final.

Pour réinitialiser la valeur enregistré vous pouvez appuyer sur B, deux options vous seront présentés. Le bouton A annulera la réinitialisation tandis que le bouton B mettra le compte à 0.

Il est possible de consulter la valeur du compteur lorsque vous n'êtes pas dans un des deux menus mentionnés précédemment. Appuyez sur le logo doré et la valeur vous sera affichée.

Pour les détécteurs, tout se fait automatiquement. Les messages seront envoyés au Be:Bi parent en fonction des circonstences que le Be:Bi enfant rencontre.

## Pré-requis

- Un outil informatique pour injecter les deux fichiers .py à travers <a href="https://python.microbit.org/v/3">Micro:bit Python Editor</a> ou en téléversant un fichier .hex dans le drive du micro:bit dans votre explorateur de fichier
- Deux micro:bits
- Un cable USB A vers micro B
- De préference une batterie pour pouvoir utiliser les micro:bits sans qu'ils soient branchés

## Installation
Il suffit des les allumer et injecter les deux fichiers .py qui vous sont présentés dans les deux micro:bits.

Pour le faire vous pouvez soit injecter le code dans un format .hex dans le drive du micro:bit ou à travers un site comme <a href="https://python.microbit.org/v/3">Micro:bit Python Editor</a>

Le choix du Be:Bi parent et enfant vous est libre.