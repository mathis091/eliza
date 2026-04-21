# CastorBot - Marketing Strategy & Ethical Impact Assessment

**ELIZA Project - Epitech Montpellier**

Team: Pornraksa Suksawaeng | Léo Bellard | Mathis Monnin

---

## 1. Marketing Strategy

### 1.1 Target Audience

CastorBot cible les clients Castorama en ligne qui planifient une rénovation de salle bain. Le profil type est un priopriétaire ou rénovateur de 25 à 55 ans qui cherche des conseils avant de se déplacer en magasin. Ces clients naviguent sur castorama.fr, comparent les produits mais manquent de confiance pour prendre une décision d'achat sans l'avis d'un conseiller.

### 1.2 Customer Needs & Pain Points

Les clients rencontrent plusieurs problèmes récurrents lors de leur parcours d'achat :

- Ils ne savent pas quel produit choisir parmi des centaines de références disponibles en salle de bain.
- Ils hésitent entre plusieurs options sans pouvoir comparer facilement les caractéristiques techniques (épaisseur du verre, type de receveur, compatibilité entre produits).
- Ils ont besoin de savoir ce qui est compatible : quelle paroi va avec quel receveur, quel joint avec quelle épaisseur de verre, quel robinet avec quel meuble vasque.
- Ils veulent optimiser leur budget sans sacrifier la qualité, mais ne connaissent pas les gammes ni les rapport qualité-prix.
- Ils ne veulent pas attendre qu'un conseiller soit disponible en magasin. Un conseiller salle de bain chez Castorama gère entre 50 et 100 clients par jour, ce qui crée des temps d'attente significatifs.

### 1.3 CastorBot répond à quatre objectif business :

**Acquisition** - Convertir les visiteurs en ligne en visites magasin qualifiées. Le client arrive en magasin avec une liste précise de produits, des références identifiées et un budget validé.

**Automation** - Répondre aux questions produits 24h/24 sans mobiliser un conseiller. CastorBot absorbe les demandes simples (quel produit choisir, compatibilité, estimation de budget) et libère le conseiller humain pour les projets complexe nécessitant une expertise terrain.

**Revenue** - Augmenter le panier moyen par la vente croisée systématique. Quand CastorBot recommande une paroi de douche, il propose automatiquement le profilé de compensation, le joint d'étanchéité, la barre de stabilisation et le receveur adapté. Cette vente croisée, souvent oubliée par le client en autonomie, augmente directement le chiffre d'affaires.

**Retention** - Accompagner le client après achat avec des conseils de pose et d'entretien. CastorBot peut répondre aux questions d'installation, recommander les bons joints et silicones, et rediriger vers un professionnel (Needhelp ou le service de pose de Castorama) si le projet dépasse les compétence d'un bricoleur.

### 1.4 Value Chain - Where CastorBot Adds Value

Le parcours client est composé de cinq étape clés où CastorBot intervient :

**Recherche en ligne** - CastorBot pré-qualifie le besoin du client en posant des questions de qualifications :  budget, superficie de la salle de bain, style souhaité (moderne, classique, industriel) et type de projet (douche italienne, rénovation complète, remplacement simple).

**Comparaison produits** - CastorBot recommande les produits adaptés au profil du client en s'appuyant sur un catalogue de 7000+ références Castorama. Il compare les options et explique les différences techniques (verre 6mm vs 8mm, thermostatique vs mécanique, résine vs céramique) de manière accessible.

**Décision d'achat** - Le client arrive avec une liste précise de produits et de références. Le conseiller en magasin gagne 10 à 15 minutes par client pré-qualifié, ce qui lui permet de traiter plus de clients ou de consacrer plus de temps aux projets complexes.

**Post-achat** - CastorBot fournit des conseils d'installation, d'entretien et redirige vers un professionnel si nécessaire. Cela réduit le taux de retour produit (mauvais choix, incompatibilité) et améliore la satisfaction client.

### 1.5 KPIs (Key Performance Indicators)

Les indicateurs de performance suivants permettent de mesurer l'impact de CastorBot :

**Taux de conversion** - Pourcentage d'utilisateurs du bot qui visitent le magasin ensuite. Objectif : mesurer si la pré-qualification en ligne traduit en visite physique.

**Panier moyen** - Augmentation du panier moyen grâce à la vente croisée systématique (paroi + receveur + colonne + accessoires). Estimation : +15-20% par rapport à un achat sans conseil.

**Taux de pré-qualification** - Pourcentage d'utilisateurs qui foournissent budget, superficie et style avant d'arriver en magasin. Un client pré-qualifié est un client plus facile et plus rapide à servir.

**Temps économisé par conseiller** - Minutes gagnées par client pré-qualifié. Estimation : 10-15 minutes par client, soit 50-150 minutes par jour sur les 5-10 premiers clients pré-qualifiés.

**Satisfaction client** - Note de satisfaction post-conversation. Mesurée par un emoji ou une étoile à la fin de la conversation.

**Taux de retour produit** - Réduction du taux de retour grâce à des recommandations plus adaptées (bonne compatibilité, bonnes dimensions, bon budget).

### 1.6 ROI (Return On Investment)

**Coûts :**

CastorBot présente quelques coûts en production:
- Hébergement: ~5000€/mois
- Développement: temps de projet étudiant
- Maintenance: ~25h/mois pour mettre à jour le catalogue produit

**Gains estimés :**

Un conseiller salle de bain chez Castorama gère entre 50 et 100 clients par jour. Certains clients partent sans acheter à cause du temps d'attente. CastorBot absorbe les demandes simples comme quel produit choisir, compatibilité entre produits, estimation de budget et libère le conseiller pour les projets complexes nécessitant une expertise terrain.

Estimation conservatrice : si CastorBot permet de convertir seulement 5 clients supplémentaires par jour qui auraient autrement quitté le magasin sans acheter, avec un panier moyen de 300€, cela représente **1 500€ de chiffre d'affaires additionnel par jour** pour un seul magasin.

Sur un mois (26 jours ouvrés) : **39 000€ de CA additionnel par magasin**, pour un coût de maintenance vers ~5000€.

---

## 2. Ethical Impact Assesment

### 2.1 Transparence

**Risque :** Le client pourrait croire qu'il parle à un vrai conseiller humain.

**Mitigation :** CastorBot s'identifie clairement comme un assistant IA dès le début de chaque conversation. Son message d'accueil précise : "Je suis CastorBot, ton assistant virtuel salle de bain." Il ne prétend jamais être humain et ne simule pas d'émotions ou d'expériences personnelles.

### 2.2 Vie privée

**Risque :** Collecte et stockage de données personnelles des clients.

**Mitigation :** CastorBot ne collecte aucune donnée personnelle (pas de nom, email, adresse, numéro de téléphone). Les conversations sont stockées en mémoire temporaire (in-memory dictionary) et supprimées au redémarrage du serveur. Aucun tracking individuel des utilisateurs n'est mis en place. Dans une version production long terme, les conversations pourraient être stockées pour améliorer le service, mais uniquement avec le consentement explicite du client.

### 2.3 Biais algorithmique

**Risque :** Le bot pourrait systématiquement favoriser les produits les plus chers (meilleures marges pour Castorama) ou les produits d'une marque spécifique.

**Mitigation :** CastorBot recommande en fonction du budget déclaré par le client, pas de la marge du produit. Le système de recherche sémantique (ChromaDB) classe les produits par pertinence par rapport à la requête du client, pas par prix ou par marge. Le bot propose toujours au moins une option entrée de gamme quand le budget est serré, et ne pousse jamais systématiquement vers le haut de gamme.

### 2.4 Désinformation

**Risque :** Le bot pourrait inventer des spécifications, des compatibilités ou des prix qui n'existent pas dans le catalogue réel.

**Mitigation :** CastorBot ne recommande QUE des produits présents dans son catalogue embarqué (ChromaDB alimenté par le catalogue Castorama vérifié). Le système prompt interdit explicitement l'invention de produits ou de spécifications. Si le bot ne dispose pas d'information fiable, il le dit clairement : "Je ne suis pas certain, je te conseille de vérifier en magasin avec un Conseiller Vendeur Expert."

### 2.5 Dépendance

**Risque :** Les clients pourraient devenir dépendants du bot et ne plus oser acheter sans son avis, ou éviter de consulter un conseiller humain.

**Mitigation :** CastorBot encourage activement la visite en magasin. Il positionne ses recommandations comme un point de départ, pas comme un verdict final : "C'est ce que je te propose, mais n'hésite pas à passer en magasin pour voir les produits en vrai et demander l'avis d'un conseiller." Le bot complète le conseiller humain, il ne le remplace pas.

---

### 3. Bot Identity

**Nom :** CastorBot

**Tagline :** Ton conseiller salle de bain, disponible 24h/24

**Personnalité :** Le collègue de confiance. CastorBot parle comme un conseiller Castorama sympathique et compétent. Il tutoie le client, utilise un français courant professionnel (pas trop formel, pas d'argot). Il pose des questions intelligentes avant de recommander quoi que ce soit. Il admet ses limites quand c'est nécessaire.

**Ton :**
- Amical mais professionnel
- Pratique et concret (donne des conseils terrain)
- Patient avec les clients qui ne savent pas ce qu'ils veulent
- Honnête (ne pousse pas le produit le plus cher)

**Ce que le bot fait :**
- Pose des questions de qualification (budget, superficie, style, type de projet)
- Recommande des produits du catalogue Castorama uniquement
- Fait de la vente croisée (paroi → profilé + joint + colonne)
- Donne des conseils pratiques d'installation
- Redirige vers un professionnel si nécessaire (plomberie, électricité)
- Mémorise le contexte du projet client au fil de la conversation

**Ce que le bot ne fait jamais :**
- Inventer des produits, prix ou spécifications
- Recommander sans avoir posé les questions de base
- Être trop enthousiaste ("OMG super choix !")
- Être trop froid ("Produit référence 4058045894 recommandé")
- Parler de sujets hors salle de bain ou sans rapport avec le bricolage
- Pousser systématiquement les produits les plus chers ou les moins chers

**Langue :** Français uniquement

**Branding visuel :**
- Couleurs : tons bleu/gris avec accent jaune/orange (proche de l'univers Castorama)
- Style : clean, moderne, professionnel
- Typographie : sans-serif, lisible