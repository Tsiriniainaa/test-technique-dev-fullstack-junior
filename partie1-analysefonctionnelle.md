## I - APPROCHE GLOBALE

## 1 - Décomposition du problème

    L'approche adoptée pour résoudre le problème est la suivante :

    -   L'application commence par analyser l'image fournie par le client :

        -   Lecture de l'image
        -   Identification des couleurs
        -   Séparation des zones par couleur
        -   Calcul de la surface occupée par chaque couleur

    -   Une fois les surfaces connues, l'application calcule la longueur de
        fil nécessaire pour chaque couleur.

    -   Ensuite, le temps estimé de broderie est calculé à partir des
        surfaces (exemple : 15 cm² → 15 minutes).

    -   Le coût est ensuite estimé selon des paramètres définis (prix du fil
        au mètre, coût du temps machine, etc.).

    -   Enfin, l'application affiche une visualisation des résultats afin
        d'aider le client à prendre une décision.


## 2 - Vision d'ensemble des principales briques

    - Import de l'image

        - Le client importe une image (PNG, JPG...). L'application vérifie le
        format et la validité du fichier.

    - Analyse des couleurs

        - L'application lit les pixels de l'image et regroupe les pixels par
        couleur.

    - Calcul des surfaces

        - Les pixels sont convertis en surface réelle à partir d'une échelle
        définie (en fonction de la résolution de l'image).

    - Calcul métier

        - A partir des surfaces, l'application calcule : - La quantité de fil
        nécessaire - Le temps estimé - Le coût estimé

    - Restitution des résultats

        - Les résultats sont affichés sous forme de tableau, graphique ou export
        PDF selon le choix du client.

----------------------------------------------------------------------------
----------------------------------------------------------------------------

## II - MODELE DE DONNÉES

## 1 - RÉPRESENTATION DE DONNÉES

    - Image de broderie ( 
        id -> type : int , role : Identifiant unique
        imagebase64  -> type : text , role : Contenu encodé de l’image
        largeur_px -> type : int , role : Largeur en pixels
        hauteur_px -> type : int, role : Hauteur en pixels
    )

    - Couleur (
        id -> type : int , role : Identifiant unique
        code_couleur -> type : string , role : Code du couleur correspondant
        nom_couleur -> type : string , role : Nom du couleur correspondant
        nombres_pixels -> type : int , role : Nombre de pixels du couleur correspondant
    )

    - Surface_couleur (
        id -> type : int , role : Identifiant unique
        couleur_id -> type : int , role : Référence à la couleur
        surface_cm2 -> type : float, role : Surface réelle
        longueur_fil_estime -> type : float , role : Longueur de fil estime
        temps_estime -> type : float , role : Temps estime
        cout_estime -> type : float , role : cout estime
    )

    - Configuration (
        id -> type : int , role : Identifiant unique
        type_fil -> type : string , role : Type du fil
        densite_points -> type: float, role : Points par cm²
        prix_fil_metre -> type: float, role : Prix par metre
        tarif_minute -> type: float, role : Prix par minute
    )


## 2 - RELATION ET REGLES DE METIER

    - Relations entre entites :

            Image_broderie (1) ----- (N) Couleur

            Couleur (1) ----- (1) Surface_couleur

            Image_broderie (1) ----- (1) Configuration
    
    - Règles métier / Validations:
        - Validation du code couleur (PostgreSQL) :
            CHECK (code_couleur \~ '\^#\[0-9A-Fa-f\]{6}\$')
        
        - Surface doit être > 0 (PostgreSQL) :
            CHECK (surface_cm2 > 0)

----------------------------------------------------------------------------
----------------------------------------------------------------------------

## III - OBSTACLES POTENTIELS ET RISQUES
    - Qualité des images fournies :
        - Les images importées peuvent être floues, compressées ou de mauvaise qualité, ce qui peut compliquer l’analyse correcte des pixels et la détection des couleurs.    
        - Pistes de résolution :
            - Appliquer des techniques de prétraitement d’image (filtrage, amélioration du contraste, ...)
            - Imposer une taille minimale ou une qualité minimale pour les images importées
            - Refuser automatiquement les images dont la qualité est insuffisante
    
    - Variabilité de la résolution des images :
        - Les images peuvent avoir des résolutions différentes. Il est donc nécessaire de prendre en compte ou de normaliser cette résolution afin d’effectuer une conversion correcte entre pixels et surface réelle.
        - Pistes de résolution :
            - Redimensionner les images vers une résolution standard avant l’analyse.

    - Identification des couleurs proches :
        - Certaines couleurs peuvent être très similaires. L’algorithme doit être capable de regrouper ou distinguer correctement ces couleurs afin d’éviter une mauvaise estimation des surfaces.
        - Pistes de résolution :
            - Limiter le nombre de couleurs finales utilisées pour la broderie

    - Calcul et classification des pixels par couleur :
        - L’analyse de tous les pixels de l’image peut être coûteuse en calcul et doit être réalisée avec précision afin de déterminer correctement la répartition des couleurs.
        - Pistes de résolution :
            - Optimiser les algorithmes de parcours des pixels

    - Précision du calcul des surfaces :
        - La conversion des pixels en surface réelle doit être suffisamment précise pour garantir une estimation fiable de la quantité de fil, du temps et du coût de la broderie.
        - Pistes de résolution :
            - Tester le système avec plusieurs images de référence