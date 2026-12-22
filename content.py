# -*- coding: utf-8 -*-
"""Contenu du site. Les prix viennent de data/prix.json (relevé daté)."""

SITE = {
    "name": "Outils Maroc",
    "tagline": "Perceuses et outillage : guides d'achat, prix relevés, mode d'emploi",
    "domain": "outils.tmbtpstudio.com",
    "base": "https://outils.tmbtpstudio.com",
    "email": "hello@tmbtpstudio.com",
}

PAGES = []

# ---------------------------------------------------------------- ACCUEIL
PAGES.append(dict(
    slug="index.html",
    path="/",
    kicker="Guides d'achat",
    title="Perceuse au Maroc : laquelle acheter selon vos murs et votre budget (2026)",
    h1="Choisir une perceuse au Maroc sans payer pour ce dont vous n'avez pas besoin",
    description="Quelle perceuse acheter au Maroc : percussion filaire, visseuse sans fil ou perceuse d'atelier, avec des prix relevés en dirhams chez les revendeurs marocains en décembre 2026.",
    date="22 décembre 2026",
    read="6 min",
    meta=False,
    body="""
<p class="lede">La plupart des perceuses vendues au Maroc savent percer le béton. Le problème n'est presque jamais là. Il est dans le choix entre une machine filaire à percussion, une visseuse sans fil et un modèle d'atelier, et dans le budget qu'on met dans des fonctions qu'on n'utilisera jamais. Cette page tranche ces trois cas avec des prix datés, en dirhams.</p>

<div class="cards">
  <div class="card"><h3>Vous percez vos murs, en appartement</h3><p>Béton, brique, carrelage, quelques étagères et un miroir. Une perceuse filaire à percussion de 600 à 750 W suffit, de 299 à 450 DH chez les revendeurs marocains.</p></div>
  <div class="card"><h3>Vous vissez et vous bricolez du bois</h3><p>Meubles, plinthes, petites réparations, parfois un trou dans le plâtre. Une visseuse-perceuse sans fil 12 V fait le travail, de 619 à 1 049 DH.</p></div>
  <div class="card"><h3>Vous percez souvent, ou gros</h3><p>Chantier, atelier, gros diamètres, usage quotidien. Là seulement une machine professionnelle ou une perceuse à colonne se justifie, à partir de 1 989 DH.</p></div>
</div>

<h2>La question à se poser avant le budget</h2>
<p>Deux informations décident de tout : la nature de vos murs et la fréquence de vos travaux. Un mur en béton banché ne se perce pas comme une cloison de briques creuses, et une machine achetée pour trois trous par an n'a pas besoin d'être professionnelle.</p>

{prix_categories}

<h2>Les guides</h2>
<div class="cards">
  <div class="card"><h3><a href="/guides/quelle-perceuse-acheter-maroc.html">Quelle perceuse choisir</a></h3><p>Puissance, mandrin, percussion, filaire ou batterie : ce qui compte vraiment, et ce que vous pouvez ignorer.</p></div>
  <div class="card"><h3><a href="/guides/prix-perceuses-maroc.html">Prix relevés au Maroc</a></h3><p>Vingt-trois lignes, leur prix en dirhams, l'enseigne et la date du relevé. Sans prix inventés.</p></div>
  <div class="card"><h3><a href="/guides/perceuse-a-percussion-ou-visseuse.html">Percussion ou visseuse</a></h3><p>La décision en trois cas, et le piège de l'outil unique qui fait tout mal.</p></div>
  <div class="card"><h3><a href="/guides/percer-mur-beton-chevilles.html">Percer un mur en béton</a></h3><p>Le geste, le foret, la cheville. Ce qui casse un carreau ou fait éclater une brique creuse.</p></div>
  <div class="card"><h3><a href="/guides/accessoires-perceuse-indispensables.html">Les accessoires utiles</a></h3><p>Forets, chevilles, butée de profondeur : ce qu'il faut ajouter, et ce que les coffrets de 100 pièces vous font payer pour rien.</p></div>
</div>

<h2>Dernier relevé de prix</h2>
<p>Notre relevé le plus récent date du <strong>{releve}</strong>. Il couvre 21 machines (14 filaires à percussion, 3 sans fil, 4 d'atelier) et 2 accessoires, chez Bricoma, Marjane Mall, Caballus et Electromall. Les promotions changent vite : une fiche peut bouger d'un jour à l'autre, c'est pourquoi chaque ligne porte sa date.</p>
<p><a href="/guides/prix-perceuses-maroc.html">Voir le relevé complet</a></p>

<h2>Comment nous travaillons</h2>
<ul>
  <li><strong>Prix datés.</strong> Chaque montant vient d'une page publique de revendeur marocain, lue à la date indiquée. Nous n'affichons aucun prix que nous n'avons pas vu.</li>
  <li><strong>Pas de classement payant.</strong> Aucun commerçant ne paie pour figurer ici, et aucun modèle n'est mis en avant contre rémunération.</li>
  <li><strong>Liens.</strong> Les liens renvoient vers les pages des revendeurs dont nous citons les prix. Aucune commission ne nous est versée aujourd'hui.</li>
</ul>
"""))

# ---------------------------------------------------------------- GUIDE 1
PAGES.append(dict(
    slug="quelle-perceuse-acheter-maroc.html",
    path="/guides/quelle-perceuse-acheter-maroc.html",
    kicker="Guide d'achat",
    title="Quelle perceuse acheter au Maroc ? Le guide par usage (2026)",
    h1="Quelle perceuse acheter au Maroc : la décision par usage",
    description="Puissance, mandrin, percussion, filaire ou sans fil : comment choisir une perceuse pour un appartement marocain, avec les prix relevés chez Bricoma, Marjane Mall et les autres.",
    date="22 décembre 2026",
    read="9 min",
    body="""
<p class="lede">Une perceuse s'achète pour un geste précis, pas pour une fiche technique. Ce guide part donc de ce que vous allez percer : un mur en béton, une cloison de briques creuses, du carrelage, du bois ou du métal. Chaque cas a une réponse, et elle coûte entre 299 et 2 000 DH au Maroc selon la machine.</p>

<h2>1. Ce que « percussion » veut dire, et pourquoi ça change tout</h2>
<p>Une perceuse à percussion contient deux plateaux crantés qui se heurtent en tournant. Ce martèlement casse la surface du béton avant que le foret n'enlève la matière. Sans lui, un foret à béton tourne, chauffe, et n'avance pas.</p>
<p>Trois conséquences pratiques :</p>
<ul>
  <li>La percussion sert au <strong>béton, à la brique pleine et au parpaing</strong>. Elle ne sert à rien dans le bois, le métal ou le plâtre, où elle abîme le travail et le foret.</li>
  <li>Sur une perceuse correcte, la percussion se désactive. Si vous ne pouvez pas la couper, la machine n'est pas faite pour un usage mixte.</li>
  <li>Le carrelage se perce <strong>sans percussion</strong>, avec un foret adapté, sinon le carreau se fend. On traverse le carreau doucement, puis on reprend la percussion dans le mur derrière.</li>
</ul>

<h2>2. Filaire ou sans fil</h2>
<p>Le filaire ne tombe jamais en panne de batterie, coûte moins cher à puissance égale, et tourne plus vite dans le béton. C'est le choix par défaut pour un appartement.</p>
<p>Le sans fil se justifie quand vous travaillez loin d'une prise, en hauteur, ou quand vous vissez beaucoup : monter un meuble, poser des plinthes, fixer des tableaux. Une visseuse 12 V tient dans une main et pèse moins d'un kilo, ce qui change la journée quand on a cinquante vis à poser.</p>
<p>Ce qu'il faut savoir sur les batteries : elles se paient à part, et une marque garde son format de batterie d'une machine à l'autre. Choisir une marque, c'est choisir un format pour les années suivantes. Une deuxième batterie coûte souvent le tiers du prix de la machine.</p>

<h2>3. La puissance, le mandrin, et ce qu'on peut ignorer</h2>
<p><strong>La puissance (watts)</strong> donne une idée de la réserve de couple. Entre 550 et 800 W, on couvre tout le perçage domestique dans le béton. Au-delà de 1 000 W, on entre dans le matériel de chantier, plus lourd, plus cher, et inutile pour trois trous par an.</p>
<p><strong>Le mandrin</strong> est le nez qui serre le foret. Un mandrin de 13 mm accepte les forets jusqu'à 13 mm, ce qui suffit pour une cheville de 8 ou 10 mm. Les petits modèles rotatifs à 10 mm suffisent pour le bois et le métal, pas pour le béton.</p>
<p><strong>Ce qu'on peut ignorer</strong> dans une fiche produit : le nombre de tours par minute en pointe, les accessoires en pagaille, la couleur. Ce qui compte à l'usage : la poignée auxiliaire (elle se visse sur le côté et sert dans le béton), la butée de profondeur, la clé de mandrin ou un mandrin autobloquant, et la longueur du cordon.</p>

<h2>4. Les quatre familles vendues au Maroc</h2>
<h3>Perceuse filaire à percussion, 550 à 800 W</h3>
<p>C'est la machine de l'appartement. Chez les revendeurs marocains, les modèles Crown, Ingco, Makute et Black+Decker se situent entre 299 et 507 DH, et les Bosch entre 409 et 2 789 DH selon la gamme. Une Crown 600 W à 355 DH ou une Ingco 680 W à 449 DH perce le béton d'un mur d'appartement sans difficulté.</p>
<h3>Perceuse rotative simple, 400 à 550 W</h3>
<p>Sans percussion, donc limitée au bois, au métal et aux cloisons légères. Moins chère, plus légère. Elle ne remplace pas une percussion si vous avez du béton à percer, même une seule fois.</p>
<h3>Visseuse-perceuse sans fil, 12 V</h3>
<p>Le bon outil pour le vissage et les petits perçages. Elle perce le bois, le plâtre et la brique tendre, beaucoup moins bien le béton. Comptez 619 à 1 049 DH pour une machine de marque avec deux batteries.</p>
<h3>Perceuse à colonne</h3>
<p>Fixée sur un établi, elle sert à percer droit et répété : métal, bois, pièces d'atelier. À partir de 1 850 DH au Maroc. Aucun usage domestique ne la justifie.</p>

<h2>5. Les murs marocains, en pratique</h2>
<p>Dans un immeuble récent, les murs porteurs sont en béton banché : durs, homogènes, et la percussion est obligatoire. Les cloisons intérieures sont souvent en briques creuses de 8 ou 12 trous : là, un foret à béton perce trop large et la cheville ne tient pas, il faut une cheville adaptée au creux et une perceuse qui ne force pas.</p>
<p>Les salles de bain et les cuisines sont carrelées : le premier centimètre se perce sans percussion, avec un foret à carrelage, sinon le carreau part en éclats. Le mur derrière se perce normalement.</p>

<h2>6. Combien prévoir, tout compris</h2>
<p>Le prix de la machine n'est pas le budget complet. Il faut ajouter les forets, les chevilles, et parfois une rallonge. Un jeu de cinq forets à béton coûte 30 DH chez Bricoma, un foret seul 12 DH. Comptez 100 à 200 DH de consommables pour démarrer proprement.</p>
<p>Un budget réaliste pour équiper un appartement : 400 à 600 DH pour la perceuse à percussion, les forets et les chevilles. Un budget pour quelqu'un qui bricole souvent : 900 à 1 200 DH, avec une visseuse sans fil en plus.</p>

<h2>7. Avant de payer, cinq vérifications</h2>
<ol>
  <li>La machine a-t-elle un variateur de vitesse et une position percussion débrayable ?</li>
  <li>Le mandrin est-il en 13 mm, et serré à la clé ou autobloquant ?</li>
  <li>La poignée auxiliaire est-elle fournie ?</li>
  <li>Quelle garantie, et où se fait le service après-vente au Maroc ?</li>
  <li>Le prix affiché est-il celui du jour ? Les promotions changent vite, et une remise de 10 à 44 % sur ces machines est courante.</li>
</ol>

<div class="note">
<strong>Notre règle</strong>
Aucun prix de cette page n'est estimé. Chaque montant vient d'une fiche de revendeur marocain lue le 22 décembre 2026, et la date est indiquée sur la page de relevé.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 2
PAGES.append(dict(
    slug="prix-perceuses-maroc.html",
    path="/guides/prix-perceuses-maroc.html",
    kicker="Relevé de prix",
    title="Prix des perceuses au Maroc : relevé daté de décembre 2026",
    h1="Prix des perceuses au Maroc, relevé du 22 décembre 2026",
    description="Vingt-trois lignes et accessoires avec leur prix en dirhams, l'enseigne et la date du relevé : Bricoma, Marjane Mall, Caballus, Electromall.",
    date="22 décembre 2026",
    read="5 min",
    body="""
<p class="lede">Ce relevé a été fait le 22 décembre 2026 sur les fiches publiques de quatre revendeurs marocains. Il ne prétend pas être exhaustif : il donne des points de repère réels, avec l'enseigne et la date, pour situer une machine avant de commander. Les prix barrés sont ceux affichés avant remise sur la même fiche.</p>

{prix_table}

<h2>Ce que disent ces chiffres</h2>
<p><strong>De 299 à 450 DH</strong>, on trouve des perceuses à percussion filaires de 600 à 850 W de marques d'outillage courantes (Ingco, Crown, Makute, VITO). C'est le segment qui équipe la majorité des appartements, et il n'y a pas de mauvaise surprise à en attendre pour percer du béton : la puissance est là, la finition est plus simple, le service après-vente dépend de l'enseigne.</p>
<p><strong>De 400 à 800 DH</strong>, on trouve les mêmes machines en marque Bosch, avec un réseau de pièces détachées plus large et un prix qui double. C'est un choix de durabilité, pas de puissance : une Bosch GSB 600 à 409 DH et une Crown 600 W à 355 DH percent le même béton le premier jour.</p>
<p><strong>À partir de 1 989 DH</strong>, on entre dans le matériel professionnel (Bosch GSB 18-2 RE, GSB 24-2 RE), et au-delà de 1 850 DH dans les perceuses à colonne, qui n'ont pas d'usage domestique.</p>
<p><strong>Le sans fil se paie.</strong> La visseuse Bosch GO est à 619 DH, une visseuse-perceuse 12 V à deux batteries dépasse 1 000 DH. Le prix affiché comprend les batteries et le chargeur, ce qui explique l'écart avec une filaire.</p>

<h2>Promotions : ce qu'il faut vérifier</h2>
<p>Trois des machines relevées affichent une remise importante le jour du relevé : la VITO VIBE850 à 450 DH au lieu de 799 DH, l'Ingco de Marjane Mall à 449 DH au lieu de 499 DH, la Crown CT10128 à 355 DH au lieu de 405 DH. Ces remises sont réelles sur la fiche, mais elles ne durent pas. Avant de commander :</p>
<ul>
  <li>Vérifiez que la fiche affiche toujours le même prix au moment du paiement.</li>
  <li>Regardez si le produit est en stock, et où : Bricoma indique un retrait à Ain Sebaâ, Marjane Mall livre, d'autres enseignes vendent en ligne uniquement.</li>
  <li>Demandez la facture. Elle est indispensable pour la garantie.</li>
</ul>

<h2>Ce que le prix ne dit pas</h2>
<p>Une perceuse filaire à 299 DH et une à 449 DH percent toutes les deux le béton. Ce qui change : la qualité du mandrin, le bruit, la tenue en main, la disponibilité des pièces (charbon, interrupteur, cordon) et le service après-vente. Pour un usage de quelques trous par an, l'écart ne se justifie pas toujours. Pour un usage mensuel, une marque dont les pièces se trouvent au Maroc fait la différence au bout de trois ans.</p>

<h2>Les consommables à ajouter au budget</h2>
<p>Un foret à béton de 7 mm coûte 12 DH et un jeu de cinq forets 30 DH chez Bricoma. Il faut aussi des chevilles adaptées à vos murs : cheville à expansion pour le béton plein, cheville pour matériau creux pour la brique. Ces montants sont modestes, mais ils s'ajoutent au premier achat, et il vaut mieux les prévoir que de percer avec un foret bois dans du béton.</p>

<div class="note">
<strong>Comment lire ce tableau</strong>
Chaque ligne porte l'enseigne et la date du relevé. Un prix sans date ne vaut rien : il peut avoir changé de 30 % en une semaine, surtout en période de promotion. Si une fiche ne correspond plus, la date vous dit de quand datait l'information.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 3
PAGES.append(dict(
    slug="perceuse-a-percussion-ou-visseuse.html",
    path="/guides/perceuse-a-percussion-ou-visseuse.html",
    kicker="Décision",
    title="Perceuse à percussion ou visseuse ? Comment trancher",
    h1="Perceuse à percussion ou visseuse : la décision en trois cas",
    description="Faut-il acheter une perceuse à percussion filaire ou une visseuse sans fil ? Les trois cas qui décident, le budget de chaque option et le piège de l'outil unique.",
    date="22 décembre 2026",
    read="7 min",
    body="""
<p class="lede">Les deux machines se ressemblent en rayon et ne font pas le même travail. Une perceuse à percussion attaque le béton avec un martèlement. Une visseuse sans fil serre des vis avec un couple contrôlé et perce le bois. Choisir la mauvaise, c'est soit un mur qui résiste, soit des vis qui foirent. Voici comment trancher sans acheter les deux par précaution.</p>

<h2>Cas 1 : vos travaux sont des trous dans les murs</h2>
<p>Étagères, miroir, tringle à rideau, meuble suspendu, fixation d'un meuble de salle de bain. Vous percez du béton ou de la brique, une dizaine de fois par an, et vous vissez ensuite des chevilles.</p>
<p><strong>La bonne machine : une perceuse filaire à percussion de 600 à 750 W, mandrin 13 mm.</strong> Elle perce, et elle visse aussi, lentement mais suffisamment pour une cheville. Les modèles relevés au Maroc vont de 299 à 507 DH selon la marque, et une Bosch GSB 600 est à 409 DH.</p>
<p>Ce que vous perdez : la liberté de mouvement et la vitesse de vissage. Ce que vous gagnez : un couple constant dans le béton, aucun problème de batterie, et le prix le plus bas.</p>

<h2>Cas 2 : vos travaux sont du montage et du bois</h2>
<p>Meubles en kit, plinthes, clayettes, petites réparations, un trou dans du plâtre ou du médium. Vous vissez beaucoup plus que vous ne percez, et souvent loin d'une prise.</p>
<p><strong>La bonne machine : une visseuse-perceuse sans fil 12 V.</strong> Deux batteries, un mandrin 10 mm, un réglage de couple pour ne pas marquer le bois. Au Maroc, comptez 619 DH pour une visseuse compacte et 1 049 DH pour une perceuse-visseuse 12 V de marque avec deux batteries.</p>
<p>Ce que vous perdez : la capacité dans le béton. Une 12 V perce la brique tendre et le plâtre, pas un mur porteur. Ce que vous gagnez : la vitesse de vissage, le poids, et l'absence de cordon.</p>

<h2>Cas 3 : vous faites les deux, souvent</h2>
<p>C'est le cas le plus fréquent, et c'est là que les vendeurs proposent une perceuse-visseuse à percussion sans fil 18 V, censée tout faire. Elle fait effectivement les deux, mais avec deux limites : dans le béton, une 18 V à percussion reste moins efficace qu'une filaire de 700 W, et son poids en hauteur fatigue le poignet.</p>
<p><strong>La solution honnête : deux machines complémentaires, achetées dans cet ordre.</strong> D'abord la perceuse filaire à percussion, qui règle le problème des murs. Ensuite, quand le budget le permet, la visseuse 12 V pour le montage. Total : environ 1 000 DH, soit le prix d'une seule perceuse-visseuse 18 V de marque, pour deux outils qui font chacun leur travail correctement.</p>

<h2>Le piège de l'outil unique</h2>
<p>Une perceuse à percussion utilisée en mode percussion sur du bois arrache les fibres. Une visseuse sans fil utilisée pour percer un mur en béton chauffe, patine et n'avance pas. Une perceuse rotative sans percussion, vendue moins cher, ne percera jamais un mur porteur, même avec le bon foret.</p>
<p>La question à poser avant d'acheter n'est donc pas « quelle est la meilleure perceuse », mais « quel est le matériau que je vais rencontrer le plus souvent ». Béton et brique : filaire à percussion. Bois et vissage : sans fil. Les deux à égalité : deux machines, ou une perceuse-visseuse 18 V en acceptant le compromis.</p>

<h2>Ce que ça change dans le magasin</h2>
<ul>
  <li>Demandez à tenir la machine en main. Une filaire de 700 W pèse autour de 2 kg, une 18 V avec sa batterie souvent plus.</li>
  <li>Vérifiez que la percussion se coupe. Sur les modèles d'entrée de gamme, un simple bouton suffit, mais il doit exister.</li>
  <li>Regardez le mandrin : 13 mm pour percer le béton, 10 mm suffisent pour le bois et le métal.</li>
  <li>Pour le sans fil, regardez le prix de la batterie seule avant de choisir la marque. C'est elle qui décidera de vos achats suivants.</li>
</ul>

<div class="note">
<strong>Le calcul en une ligne</strong>
Perceuse filaire à percussion 600 W (355 DH) plus forets et chevilles (environ 60 DH) : 415 DH pour régler les murs. Visseuse 12 V (619 DH) pour le montage. Les deux ensemble coûtent moins qu'une perceuse-visseuse 18 V de marque, et chaque outil reste dans son domaine.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 4
PAGES.append(dict(
    slug="percer-mur-beton-chevilles.html",
    path="/guides/percer-mur-beton-chevilles.html",
    kicker="Mode d'emploi",
    title="Percer un mur en béton : la méthode et le choix des chevilles",
    h1="Percer un mur en béton sans le massacrer : méthode et chevilles",
    description="Comment percer un mur en béton ou en brique creuse au Maroc : choix du foret, profondeur, poussière, sécurité, et quelle cheville utiliser selon le mur.",
    date="22 décembre 2026",
    read="8 min",
    body="""
<p class="lede">Un trou raté dans un mur d'appartement coûte plus cher qu'une perceuse : carreau fendu, cheville qui tourne dans le vide, câble touché. La différence entre un trou propre et un trou raté tient à cinq décisions, toutes prises avant de presser la gâchette.</p>

<h2>1. Avant tout : ce qu'il y a derrière le mur</h2>
<p>Coupez le courant du circuit concerné si vous percez près d'une prise, d'un interrupteur ou d'une applique. Ne percez jamais juste au-dessus ou juste en dessous d'un interrupteur : les gaines montent verticalement dans la plupart des installations.</p>
<p>Évitez les zones horizontales au-dessus des portes et des fenêtres : c'est là que passent les linteaux et les chaînages, et percer dedans affaiblit la structure. Pour un meuble lourd, un détecteur de métaux et de câbles coûte moins cher qu'une réparation.</p>

<div class="warn">
<strong>Sécurité</strong>
Lunettes obligatoires : un éclat de béton dans l'œil ne se rattrape pas. Masque si vous percez au plafond. Et si vous percez un mur mitoyen, prévenez le voisin avant, pas après.
</div>

<h2>2. Le bon foret</h2>
<p>Le foret à béton a une plaquette de carbure au bout et deux rainures larges qui évacuent la poussière. Un foret à bois ou à métal dans du béton chauffe, s'émousse et ne perce pas. Pour un mur d'appartement, un foret à béton de 6 ou 8 mm couvre la majorité des fixations.</p>
<p>Le diamètre du foret doit correspondre au diamètre de la cheville, pas au diamètre de la vis. Une cheville de 8 mm demande un foret de 8 mm, et une vis de 5 mm. C'est l'erreur la plus courante : percer plus large « pour être sûr » rend la cheville inutile.</p>
<p>Pour le carrelage, foret à carrelage, sans percussion, jusqu'à traverser le carreau.</p>

<h2>3. Le geste, étape par étape</h2>
<ol class="steps">
  <li><strong>Marquez le point.</strong> Un coup de pointeau ou un morceau de ruban adhésif, pour que le foret ne glisse pas au démarrage.</li>
  <li><strong>Réglez la profondeur.</strong> Un morceau de ruban sur le foret, à la longueur de la cheville plus 5 mm. On voit ainsi quand s'arrêter.</li>
  <li><strong>Démarrez lentement.</strong> Vitesse basse, percussion enclenchée, foret perpendiculaire au mur. La perceuse doit rester dans l'axe : un foret incliné casse ou élargit le trou.</li>
  <li><strong>Laissez le foret travailler.</strong> Une pression modérée suffit. Si vous devez pousser fort, le foret est émoussé ou la percussion est coupée.</li>
  <li><strong>Sortez le foret régulièrement</strong> pour évacuer la poussière. Un trou plein de poussière empêche la cheville de tenir.</li>
  <li><strong>Nettoyez le trou.</strong> Soufflez ou aspirez. Une cheville posée dans la poussière ne serre rien.</li>
  <li><strong>Enfoncez la cheville</strong> à ras du mur, puis vissez sans forcer jusqu'à ce que la fixation soit ferme.</li>
</ol>

<h2>4. Quelle cheville pour quel mur</h2>
<p>C'est ici que la plupart des fixations échouent, et ce n'est pas une question de perceuse.</p>
<ul>
  <li><strong>Béton plein, mur porteur :</strong> cheville à expansion (nylon ou métal). Elle s'écarte en serrant et prend appui dans la matière.</li>
  <li><strong>Brique creuse, cloison :</strong> cheville pour matériau creux, avec ailettes ou expansion longue qui s'appuie derrière la paroi. Une cheville à expansion classique tourne dans le vide dans une brique creuse.</li>
  <li><strong>Placoplâtre :</strong> cheville à bascule ou à expansion spécifique plaque. Rien d'autre ne tient.</li>
  <li><strong>Charge lourde</strong> (meuble suspendu, chauffe-eau) : la fixation doit atteindre le béton derrière, ou être doublée. Une cheville dans une cloison creuse ne porte pas un meuble de cuisine.</li>
</ul>
<p>Le diamètre de la vis doit correspondre à celui de la cheville, et la longueur doit traverser l'objet fixé plus la longueur de la cheville. Une vis trop courte ne serre pas.</p>

<h2>5. Les cinq erreurs qui coûtent un mur</h2>
<ol>
  <li>Percer en percussion sur du carrelage : le carreau se fend. Traversez sans percussion, puis reprenez derrière.</li>
  <li>Percer trop large : la cheville tourne. Reprenez avec une cheville plus grosse ou une cheville chimique, pas avec du mastic.</li>
  <li>Foret émoussé : il chauffe, bleuit, et n'avance plus. Un foret à béton s'use vite dans le béton armé.</li>
  <li>Machine sans percussion dans un mur porteur : le foret tourne pendant dix minutes et fait un trou noirci.</li>
  <li>Percer près d'un bord de brique creuse : la paroi éclate. Décalez de quelques centimètres.</li>
</ol>

<h2>6. Ce qu'il faut dans la boîte</h2>
<p>Un jeu de forets à béton (30 DH pour cinq pièces chez Bricoma), un foret à carrelage si vous avez du carrelage, un assortiment de chevilles des deux types, un mètre, un crayon, du ruban adhésif, et un aspirateur ou une bouteille percée pour la poussière. Avec cela, la perceuse la moins chère du rayon fait du bon travail.</p>

<div class="note">
<strong>Si la perceuse n'avance pas</strong>
Dans le béton, c'est presque toujours l'un de ces trois points : percussion coupée, foret à bois au lieu d'un foret à béton, ou foret émoussé. Vérifiez-les avant de pousser plus fort : forcer casse le foret et chauffe la machine.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 5
PAGES.append(dict(
    slug="accessoires-perceuse-indispensables.html",
    path="/guides/accessoires-perceuse-indispensables.html",
    kicker="Accessoires",
    title="Les accessoires de perceuse vraiment utiles (et ceux qu'on paie pour rien)",
    h1="Les accessoires de perceuse qui servent vraiment",
    description="Forets, chevilles, butée de profondeur, niveau : la liste courte des accessoires utiles avec leur prix relevé au Maroc, et ce que les coffrets de 100 pièces font payer pour rien.",
    date="22 décembre 2026",
    read="7 min",
    body="""
<p class="lede">Une perceuse seule ne perce rien : il lui faut un foret du bon matériau, une cheville du bon type et deux ou trois bricoles qui évitent de tout recommencer. La bonne nouvelle, c'est que la liste est courte et bon marché. La mauvaise, c'est que les coffrets de 100 pièces vendus en grande surface la remplacent par du volume inutile.</p>

<h2>1. Les forets, par matériau</h2>
<p>Il faut un foret par matériau, et ils ne s'empruntent pas l'un à l'autre.</p>
<ul>
  <li><strong>Foret à béton :</strong> plaquette carbure, rainures larges. Indispensable pour tout mur en béton ou en brique pleine. Un foret de 7 mm coûte 12 DH chez Bricoma, un jeu de cinq 30 DH.</li>
  <li><strong>Foret à bois :</strong> pointe centrale, goujures larges. Pour les chevilles bois, les charnières, les trous de passage de câbles.</li>
  <li><strong>Foret à métal :</strong> acier rapide, angle vif. Pour le fer, l'aluminium, les profilés.</li>
  <li><strong>Foret à carrelage :</strong> pointe en forme de lance, à utiliser sans percussion.</li>
</ul>
<p>Deux tailles de foret à béton couvrent la majorité des besoins domestiques : 6 et 8 mm. Le 6 mm pour les petites fixations, le 8 mm pour les chevilles standard.</p>

<h2>2. Les chevilles, par type de mur</h2>
<p>Le rayon chevilles est plus important que le rayon perceuses, parce que c'est là que se joue la tenue de ce que vous fixez.</p>
<ul>
  <li><strong>Cheville à expansion</strong> pour le béton plein et la brique pleine.</li>
  <li><strong>Cheville pour matériau creux</strong> (à ailettes) pour la brique creuse et les cloisons légères.</li>
  <li><strong>Cheville à bascule</strong> pour le placoplâtre.</li>
</ul>
<p>Achetez un assortiment des deux premières familles en petit format plutôt qu'un sachet de 200 chevilles identiques : vos murs ne sont pas tous du même type, et un sachet de 100 chevilles inadaptées ne sert à rien.</p>

<h2>3. Ce qui évite de recommencer</h2>
<ul>
  <li><strong>La butée de profondeur</strong> (ou un morceau de ruban sur le foret) : elle empêche de percer trop profond et de traverser une cloison.</li>
  <li><strong>Un niveau à bulle</strong> : pour une étagère ou un meuble suspendu, deux trous à la même hauteur valent mieux qu'un œil exercé.</li>
  <li><strong>Un crayon et du ruban de masquage</strong> : marquer le point évite que le foret glisse au démarrage.</li>
  <li><strong>Une pointeau ou un clou</strong> : pour marquer le béton avant de percer.</li>
  <li><strong>Une rallonge électrique</strong> : une perceuse filaire a un cordon court, et les prises sont rarement là où est le mur.</li>
</ul>

<h2>4. La protection, souvent oubliée</h2>
<p>Des lunettes de protection, systématiquement : la poussière de béton et les éclats vont vite. Un masque quand vous percez au-dessus de la tête. Des gants pour manipuler les forets, qui coupent. Ce sont les seuls accessoires dont l'absence se paie cher.</p>

<h2>5. Ce que les coffrets de 100 pièces font payer</h2>
<p>On trouve des perceuses livrées avec « 98 accessoires » : la Crown CK10 à 796 DH en est un exemple chez Bricoma, contre 355 DH pour la même marque sans le coffret. Le coffret contient des forets de tailles rares, des embouts de vissage en double, et des pièces que la plupart des acheteurs n'ouvriront jamais.</p>
<p>Le calcul est simple : pour 440 DH d'écart, vous payez surtout du volume. Un jeu de cinq forets à béton coûte 30 DH, un assortiment de chevilles une cinquantaine de dirhams, et une boîte d'embouts de vissage une trentaine. La différence finance la perceuse suivante, ou une visseuse.</p>
<p>Cela ne veut pas dire que ces coffrets sont mauvais : si vous partez de zéro et que vous voulez tout dans une seule boîte, c'est pratique. Mais il faut le savoir avant de payer.</p>

<h2>6. La liste courte, avec les prix</h2>
<table>
<caption>Prix relevés le 22 décembre 2026 chez Bricoma. D'autres enseignes vendent les mêmes familles de produits.</caption>
<thead><tr><th>À avoir</th><th>Pourquoi</th><th class="num">Prix indicatif</th></tr></thead>
<tbody>
<tr><td>Forets à béton 6 et 8 mm</td><td>Tout perçage dans le béton et la brique pleine</td><td class="num">12 DH l'unité, 30 DH le jeu de 5</td></tr>
<tr><td>Foret à carrelage</td><td>Traverser un carreau sans le fendre</td><td class="num">quelques dirhams</td></tr>
<tr><td>Chevilles à expansion + chevilles creuses</td><td>Un type par mur, sinon ça tourne</td><td class="num">assortiment, une cinquantaine de DH</td></tr>
<tr><td>Butée de profondeur ou ruban</td><td>Ne pas percer trop profond</td><td class="num">fournie avec la plupart des perceuses</td></tr>
<tr><td>Niveau à bulle</td><td>Deux trous à la même hauteur</td><td class="num">selon modèle</td></tr>
<tr><td>Lunettes de protection</td><td>Poussière et éclats</td><td class="num">selon modèle</td></tr>
</tbody>
</table>

<div class="note">
<strong>Le vrai budget de départ</strong>
Perceuse à percussion (355 DH) + jeu de forets à béton (30 DH) + assortiment de chevilles + lunettes : autour de 450 DH pour percer et fixer proprement dans un appartement. Le reste est du confort.
</div>
"""))

# ---------------------------------------------------------------- À PROPOS
PAGES.append(dict(
    slug="a-propos.html",
    path="/a-propos.html",
    kicker="À propos",
    title="À propos d'Outils Maroc",
    h1="À propos d'Outils Maroc",
    description="Qui publie Outils Maroc, comment les prix sont relevés, et pourquoi aucun commerçant ne paie pour figurer dans nos pages.",
    date="22 décembre 2026",
    read="2 min",
    meta=False,
    body="""
<p class="lede">Outils Maroc est un site indépendant publié par TMBTP Studio, au Maroc. Il explique comment choisir et utiliser l'outillage vendu dans le pays, avec des prix relevés en dirhams et datés.</p>

<h2>Pourquoi ce site</h2>
<p>Les fiches produit des revendeurs marocains disent la puissance et le prix. Elles ne disent pas si une perceuse de 600 W suffit pour un mur porteur, ni pourquoi une cheville tourne dans une brique creuse. Ces pages répondent à ces questions, dans l'ordre où elles se posent : choisir, comparer les prix, comprendre, utiliser.</p>

<h2>Comment les prix sont relevés</h2>
<ul>
  <li>Chaque prix vient d'une page publique de revendeur marocain, lue à la date indiquée sur la ligne.</li>
  <li>Nous ne publions pas de prix estimé, ni de fourchette « à partir de » sans source.</li>
  <li>Les remises affichées par un revendeur sont reprises telles quelles, avec le prix barré d'origine.</li>
  <li>Un prix peut changer le lendemain : la date du relevé est là pour que vous sachiez de quand date l'information.</li>
</ul>

<h2>Indépendance</h2>
<p>Aucun commerçant ne paie pour figurer dans nos pages, et aucun classement n'est vendu. Les liens sortants renvoient vers les fiches des revendeurs dont nous citons les prix. Aujourd'hui, aucune commission ne nous est versée sur ces liens ; si cela change, la mention sera mise à jour sur chaque page concernée, et le pied de page le dira clairement.</p>

<h2>Corrections</h2>
<p>Si un prix, un modèle ou une information technique est faux ou périmé, écrivez-nous : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>. Nous corrigeons et nous indiquons la date de la correction.</p>
"""))

# ---------------------------------------------------------------- CONTACT
PAGES.append(dict(
    slug="contact.html",
    path="/contact.html",
    kicker="Contact",
    title="Contacter Outils Maroc",
    h1="Contacter Outils Maroc",
    description="Écrire à la rédaction d'Outils Maroc : questions sur un guide, correction d'un prix, suggestion de sujet.",
    date="22 décembre 2026",
    read="1 min",
    meta=False,
    body="""
<p class="lede">Une seule adresse pour tout : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<h2>Ce à quoi nous répondons</h2>
<ul>
  <li>Une erreur de prix ou une fiche qui a changé.</li>
  <li>Une question sur un guide, un modèle cité, une méthode.</li>
  <li>Une suggestion de sujet à traiter.</li>
</ul>

<h2>Ce que nous ne faisons pas</h2>
<ul>
  <li>Nous ne vendons pas d'outillage et nous ne prenons pas de commandes.</li>
  <li>Nous ne réparons pas de machines et nous n'assurons pas de service après-vente : adressez-vous au revendeur ou au fabricant.</li>
  <li>Nous ne donnons pas de conseil sur une installation électrique ou structurelle : pour cela, un professionnel sur place.</li>
</ul>

<p class="small">Délai de réponse habituel : quelques jours ouvrés.</p>
"""))

# ---------------------------------------------------------------- CONFIDENTIALITÉ
PAGES.append(dict(
    slug="confidentialite.html",
    path="/confidentialite.html",
    kicker="Confidentialité",
    title="Confidentialité et cookies — Outils Maroc",
    h1="Confidentialité et cookies",
    description="Quelles données ce site collecte, quels cookies il utilise, ce qu'il en est de la publicité et des liens vers les revendeurs.",
    date="22 décembre 2026",
    read="3 min",
    meta=False,
    body="""
<p class="lede">Ce site est un site de contenu statique. Il n'a pas de compte utilisateur, pas de formulaire, pas de newsletter, et il ne vous demande aucune donnée personnelle pour être lu.</p>

<h2>Qui est responsable</h2>
<p>Le site outils.tmbtpstudio.com est publié par TMBTP Studio. Pour toute question relative à ces données : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<h2>Données techniques</h2>
<p>Le site est hébergé par GitHub Pages. Comme tout hébergeur, celui-ci reçoit les requêtes nécessaires à l'affichage des pages (adresse IP, type de navigateur, page demandée) et les conserve selon sa propre politique de confidentialité. Nous n'avons pas accès à ces journaux pour identifier des visiteurs.</p>

<h2>Cookies</h2>
<p>Aujourd'hui, ce site ne pose pas de cookie publicitaire ni de cookie de mesure d'audience, et n'utilise pas d'outil d'analyse tiers. Si cela change, cette page sera mise à jour avant la mise en service, avec la liste des cookies et la façon de les refuser.</p>

<h2>Publicité</h2>
<p>Ce site n'affiche pas de publicité à ce jour. S'il en affiche à l'avenir, ce sera très probablement via Google AdSense, et voici ce qu'il faudra savoir :</p>
<ul>
  <li>Google et ses partenaires utilisent des cookies pour diffuser des annonces en fonction de vos visites antérieures sur ce site ou sur d'autres sites.</li>
  <li>La publicité personnalisée peut être désactivée dans les <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">paramètres des annonces Google</a>.</li>
  <li>Vous pouvez aussi gérer les cookies des annonceurs partenaires via <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a>.</li>
  <li>Les annonces non personnalisées restent possibles, mais elles sont moins rémunératrices pour l'éditeur ; elles ne changent rien à votre lecture des guides.</li>
</ul>

<h2>Liens vers les revendeurs</h2>
<p>Nos pages citent des prix relevés sur des sites de revendeurs marocains et renvoient vers leurs fiches. Une fois sur ces sites, ce sont leurs politiques de confidentialité et leurs cookies qui s'appliquent. Nous n'avons aucun accès aux données que vous y saisissez.</p>

<h2>Affiliation</h2>
<p>Aujourd'hui, aucun lien de ce site ne nous verse de commission. Si un programme d'affiliation est mis en place, les pages concernées le mentionneront explicitement, et le pied de page aussi. Cette mention ne changera pas nos relevés de prix : un modèle n'entre pas dans un guide parce qu'il rapporte.</p>

<h2>Vos droits</h2>
<p>Nous ne détenons pas de fichier de visiteurs. Pour toute demande liée à des données qui nous auraient été transmises par courriel, écrivez à <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<p class="small">Dernière mise à jour : 22 décembre 2026.</p>
"""))
