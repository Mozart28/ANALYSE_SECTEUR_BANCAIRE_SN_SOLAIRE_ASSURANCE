    # ── Structure & Opérationnel ─────────────────────────────────────────────
    "str-reseau-evol": {
        "titre":      "Évolution réseau & personnel",
        "mesure":     "Nombre d'agences et effectif total du groupe sélectionné, année par année.",
        "lire":       "Barres = agences (axe gauche). Courbe = effectif (axe droit). Un réseau qui croît sans effectif proportionnel gagne en productivité.",
        "surveiller": "Une baisse simultanée agences + effectif signale une restructuration ou une contraction stratégique du groupe.",
    },
    "str-comptes-groupe": {
        "titre":      "Volume de comptes par groupe bancaire",
        "mesure":     "Nombre total de comptes clients (en millions) détenus par chaque groupe bancaire pour l'année sélectionnée.",
        "lire":       "Barres horizontales triées par volume. Le pourcentage indique la part de marché comptes de chaque groupe.",
        "surveiller": "Un groupe Régional ou Local avec une part comptes > part bilan indique une clientèle de détail forte mais des bilans modestes.",
    },
    "str-capitalisation": {
        "titre":      "Capitalisation : Continentaux vs Régionaux",
        "mesure":     "Ratio Fonds Propres / Total Bilan (%) par groupe bancaire, sur la période 2015–2022. Mesure l'adéquation des fonds propres.",
        "lire":       "Courbes par groupe. La ligne rouge = seuil BCEAO 8%. Tout groupe sous ce seuil est en infraction réglementaire.",
        "surveiller": "Une convergence vers le seuil minimum (8%) des groupes régionaux indique une fragilisation progressive de leur capitalisation.",
    },
    "str-emploi": {
        "titre":      "Évolution de l'EMPLOI sectoriel",
        "mesure":     "EMPLOI = total des crédits accordés à la clientèle (en milliards FCFA). RESSOURCES = total des dépôts collectés.",
        "lire":       "La surface sous la courbe EMPLOI = volume de crédit octroyé. L'écart EMPLOI / RESSOURCES mesure le taux de transformation.",
        "surveiller": "Un taux de transformation (EMPLOI/RESSOURCES) > 90% est un signal de tension sur la liquidité sectorielle.",
    },
    "str-productivite": {
        "titre":      "Productivité du personnel",
        "mesure":     "COMPTE/EFFECTIF : nombre de comptes gérés par employé. BILAN/EFFECTIF : volume de bilan géré par employé (en millions FCFA).",
        "lire":       "Barres horizontales par banque. La ligne verticale = médiane sectorielle. Les banques à droite sont au-dessus de la moyenne.",
        "surveiller": "Une banque avec un ratio BILAN/EFFECTIF élevé mais un COMPTE/EFFECTIF faible opère sur des grands comptes corporate plutôt que retail.",
    },
    "str-scatter-agences": {
        "titre":      "Corrélation Agences vs Bilan",
        "mesure":     "Relation entre le nombre d'agences physiques et le total du bilan de chaque banque. La droite = régression linéaire.",
        "lire":       "Les points au-dessus de la droite ont un bilan supérieur à ce que prédit leur réseau (efficacité élevée). En-dessous = sous-performance relative.",
        "surveiller": "Un R² élevé (> 0.7) confirme que le réseau physique reste un déterminant fort du volume d'activité au Sénégal.",
    },
