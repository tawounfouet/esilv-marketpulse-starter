# ESILV IF5 - Comprendre et utiliser un environnement virtuel Python avec `venv` et `pip`

**Module :** A4 Ingénierie Financière - Python, Git, Linux  
**Projet :** MarketPulse  
**Public :** étudiants débutants, Windows / macOS / GitHub Codespaces  
**Niveau :** CORE pour `venv` et `pip` ; OPTIONAL pour les autres gestionnaires  
**Version :** 1.0 - 9 décembre 2026  
**Statut :** guide pédagogique. Les commandes doivent être exécutées par chaque étudiant sur son environnement ; ce document ne constitue pas une attestation de réussite individuelle.

> **Idée essentielle :** Python exécute le code, `venv` isole l'environnement de chaque projet, `pip` installe les bibliothèques nécessaires et `requirements.txt` aide à reconstruire cet environnement sur un autre ordinateur.

## Objectifs d'apprentissage

À la fin de ce parcours, l'étudiant doit être capable de :

1. expliquer pourquoi deux projets Python ne doivent pas nécessairement partager les mêmes packages ;
2. distinguer Python, `venv`, `pip` et `requirements.txt` ;
3. créer un dossier `.venv/` et sélectionner le bon interpréteur ;
4. installer, examiner et tester un package **sans** `requirements.txt` ;
5. installer ensuite les dépendances décrites **dans** `requirements.txt` ;
6. reconstituer un environnement après un nouveau clone Git ;
7. diagnostiquer les erreurs courantes sans modifier au hasard sa configuration système.

**Point de départ MarketPulse :** les TD01/TD02 fonctionnent avec la bibliothèque standard. Le `requirements.txt` actuel du Starter est volontairement composé de commentaires : il ne prescrit encore aucun package externe. On n'installe `yfinance` qu'au moment du TD08 et `dash` / `plotly` lorsqu'ils sont réellement nécessaires.

## 1. Pourquoi isoler un projet Python ?

Imaginons deux projets :

- **Projet A, MarketPulse** : il a besoin d'une version de `yfinance` vérifiée pour un TD ;
- **Projet B, autre application** : il exige une autre combinaison de bibliothèques et de versions.

Si tous les packages sont installés dans le même Python global, installer ou mettre à jour une bibliothèque pour B risque de changer le comportement de A. Le problème est plus subtil qu'une commande qui échoue : un code peut fonctionner aujourd'hui et casser après une mise à jour faite pour un autre projet.

Un environnement virtuel fournit **un ensemble de packages propre au projet**, construit à partir d'une installation de Python existante. Il limite les interférences entre projets et facilite le diagnostic.

```text
Machine personnelle / Codespace
|
+-- Python de base (installation Python 3)
|
+-- Projet MarketPulse/
|   +-- src/
|   +-- requirements.txt   (liste des dépendances déclarées)
|   +-- .venv/             (Python et packages propres à MarketPulse)
|
+-- Projet B/
    +-- .venv/             (autres packages, autres versions)
```

### Ce que `venv` fait, et ce qu'il ne fait pas

- **Il isole les dépendances Python et les commandes associées** au projet. Les installations réalisées avec le `pip` de l'environnement restent dans cet environnement dans le cas habituel.
- **Il n'est pas une machine virtuelle** : il ne crée ni nouveau système d'exploitation, ni noyau Linux, ni conteneur Docker.
- **Il n'est pas une protection de sécurité** contre du code Python malveillant. Le programme conserve les permissions de l'utilisateur.
- **Il n'est pas un dépôt de sauvegarde**. Le code se conserve avec Git ; les packages se réinstallent à partir de la liste des dépendances.
- **Il n'impose pas une version de Python** : `venv` est créé avec le Python qui exécute `python -m venv`. Il faut donc vérifier ce Python **avant** la création.

**Modèle mental professionnel :** le code est la recette, `requirements.txt` est la liste des ingrédients, `pip` est le fournisseur, `.venv/` est le plan de travail propre à cette recette. On ne transporte généralement pas tout le plan de travail entre machines.

## 2. Les différentes solutions, et notre choix

| Solution | Rôle principal | Pourquoi ne pas l'imposer dans ce TD ? |
| --- | --- | --- |
| **`venv` + `pip`** | Environnement virtuel Python et installation des packages | **Choix CORE :** inclus dans la bibliothèque standard, simple, transparent, commandes pédagogiques |
| `virtualenv` | Créer des environnements virtuels, avec des fonctionnalités supplémentaires | Outil tiers à installer, inutile pour nos besoins de départ |
| `conda` / `mamba` | Gérer environnements et packages, y compris non Python | Plus large et plus lourd à introduire pour ce parcours |
| `poetry` / `pipenv` | Organiser dépendances, environnement et packaging | Apportent d'autres concepts avant que `venv` et `pip` soient compris |
| `uv` | Outils Python rapides pour environnements et dépendances | Alternative intéressante à explorer après le CORE, sans changer l'outil commun du groupe |
| `pipx` | Installer des applications CLI Python isolées | N'est pas notre parcours pour les dépendances d'une application MarketPulse |
| Docker / Codespaces | Fournir un environnement système ou conteneurisé | Peut héberger `venv` mais ne remplace pas l'explication des dépendances Python |

**Pourquoi `venv` ?** Il fait partie de Python depuis longtemps, fonctionne sous Windows, macOS et Linux, ne nécessite pas l'apprentissage d'un gestionnaire tiers et expose clairement le lien **interpréteur -> environnement -> pip -> packages -> exécution**. Sur certaines distributions Ubuntu/Debian, un paquet système additionnel tel que `python3-venv` peut être requis ; dans Codespaces, demander l'aide de l'enseignant si l'image ne le fournit pas.

**Notre convention :** un dossier **`.venv/` à la racine de chaque projet**. Le point initial est une convention courante et permet à VS Code de le reconnaître. L'utilisation d'un autre nom est techniquement possible, mais compliquerait les consignes collectives.

## 3. Identifier la machine, le terminal et le Python de départ

**Ne pas mélanger PowerShell et Git Bash :** deux terminaux Windows peuvent avoir des commandes d'activation différentes. Un Codespace exécute Python dans un environnement Linux distant, même si on y accède depuis Windows.

| Environnement | Terminal à utiliser | Python de départ | Création du `.venv` |
| --- | --- | --- | --- |
| Codespaces / Linux | Bash | `python3` | `python3 -m venv .venv` |
| macOS Intel / Apple Silicon | Terminal zsh | `python3` | `python3 -m venv .venv` |
| Windows | PowerShell | `py -3` (si disponible) | `py -3 -m venv .venv` |
| Windows | Git Bash | `py -3` ou `python` validé | `py -3 -m venv .venv` ou `python -m venv .venv` |

**Toujours commencer à la racine du dépôt**, là où se trouvent `src/`, `data/` et `requirements.txt`.

Codespaces / Linux / macOS :

```bash
pwd
python3 --version
python3 -m pip --version
```

Windows PowerShell :

```powershell
Get-Location
py -3 --version
py -3 -m pip --version
```

Windows Git Bash :

```bash
pwd
py -3 --version
# Si le lanceur py est indisponible, vérifier : python --version
```

**Résultat attendu :** un Python 3 valide, compatible avec la séance, et un dossier de projet correct. Si une commande est introuvable, consulter le [guide d'installation complet](GUIDE_ENVIRONNEMENT_CODESPACES_VSCODE_LOCAL.md) avant de poursuivre.

## 4. Créer le `.venv`

### 4.1. Codespaces, Linux ou macOS (Bash / zsh)

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip --version
```

### 4.2. Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip --version
```

### 4.3. Windows Git Bash

```bash
py -3 -m venv .venv
source .venv/Scripts/activate
python --version
python -m pip --version
```

Si `py` n'est pas reconnu dans Git Bash **et** que `python --version` confirme Python 3, remplacer uniquement la commande de création par `python -m venv .venv`.

### 4.4. Ce qui vient d'être créé

Dans `.venv/`, on trouve notamment :

- `pyvenv.cfg` : informations sur le Python de base ;
- `bin/` sur macOS/Linux ou `Scripts/` sur Windows : interpréteur, `pip` et scripts d'activation ;
- les répertoires où sont installés les packages tiers.

La commande `source .../activate`, ou `Activate.ps1`, ajuste temporairement le `PATH` du terminal afin que `python` et `pip` pointent vers cet environnement. **L'activation est une commodité, pas une obligation technique.**

### 4.5. Vérifier l'interpréteur plutôt que se fier uniquement à `(.venv)`

Après activation, sur **tous les systèmes** :

```bash
python -c "import sys; print('Python:', sys.executable); print('Dans un venv:', sys.prefix != sys.base_prefix)"
python -m pip --version
```

Sur PowerShell, les deux commandes ci-dessus fonctionnent également.

**Résultat attendu :** `Dans un venv: True` et un interpréteur appartenant à `.venv`. Un terminal affichant `(.venv)` ne suffit pas si VS Code lance malgré tout un autre interpréteur.

### 4.6. Utiliser `.venv` sans l'activer

Pratique lorsque PowerShell bloque l'activation ou pour automatiser un script :

Codespaces, Linux ou macOS :

```bash
.venv/bin/python -m pip --version
.venv/bin/python src/main.py
```

Windows PowerShell :

```powershell
.\.venv\Scripts\python.exe -m pip --version
.\.venv\Scripts\python.exe src/main.py
```

Windows Git Bash :

```bash
.venv/Scripts/python.exe -m pip --version
.venv/Scripts/python.exe src/main.py
```

**Ne pas désactiver la politique de sécurité PowerShell sur un poste administré** pour forcer un script d'activation. La commande directe avec l'interpréteur du `.venv` est une alternative.

## 5. Étape A : utiliser `pip` SANS `requirements.txt`

### 5.1. D'abord vérifier que Python fonctionne sans package externe

Les premiers TD MarketPulse utilisent `csv`, `json` et `pathlib`, qui appartiennent à la bibliothèque standard. Ils ne nécessitent pas de `pip install`.

```bash
python -c "import csv, json, pathlib; print('Bibliotheque standard : OK')"
python src/main.py
```

**Si `src/main.py` fonctionne : ne pas installer de packages par habitude.** L'environnement peut être parfaitement fonctionnel avec zéro dépendance externe.

### 5.2. Comprendre les commandes `pip`

**Exemple à réaliser seulement au TD08, lorsque `yfinance` est utile et que le réseau est autorisé :**

```bash
python -m pip install yfinance
python -m pip show yfinance
python -m pip list
python -m pip check
python -c "import yfinance; print('Import yfinance : OK')"
```

Ce que l'on observe :

1. `python -m pip install yfinance` demande au **pip du Python actif** d'installer un package et ses dépendances.
2. `show` indique notamment le nom et la version du package.
3. `list` montre les packages installés, y compris les dépendances indirectes.
4. `check` recherche certaines incompatibilités de dépendances.
5. `import` teste effectivement que Python sait charger le module.

**Pourquoi `python -m pip` plutôt que `pip` tout seul ?** La commande lie explicitement le gestionnaire à **l'interpréteur `python` choisi**. Elle limite les erreurs fréquentes du type : « `pip` a installé le package, mais mon programme ne le trouve pas ».

Le **nom du package à installer** et celui du **module à importer** peuvent différer ; pour `yfinance` ils coïncident. Ne pas généraliser cette coïncidence à toutes les bibliothèques.

**Important :** un import réussi ne prouve **pas** qu'une connexion Yahoo Finance a fonctionné. Une récupération de données distante est un test distinct, soumis à la disponibilité réelle du fournisseur.

### 5.3. Installer un package de manière contrôlée

```bash
python -m pip install NOM_DU_PACKAGE
python -m pip show NOM_DU_PACKAGE
```

`NOM_DU_PACKAGE` est une **notation explicative** : remplacer par une dépendance réellement nécessaire, et ne jamais exécuter littéralement cette commande. Éviter les installations globales, `sudo pip install`, `pip install --user` dans le `.venv`, et les installations au hasard pour « résoudre » un import.

### 5.4. Quand cette méthode devient insuffisante

Deux étudiants peuvent installer `yfinance` à deux dates différentes et obtenir des versions différentes. Un troisième étudiant qui clone le dépôt ne sait pas quelles bibliothèques installer. C'est pour cette raison qu'on passe progressivement à la déclaration des dépendances.

## 6. Étape B : comprendre `requirements.txt` puis installer AVEC

### 6.1. Ce fichier n'est pas un environnement virtuel

`requirements.txt` est un **fichier texte** listant des dépendances à installer. Il ne contient pas les packages, ne crée pas `.venv` et n'installe rien automatiquement.

Dans le Starter actuel, `requirements.txt` contient uniquement des commentaires expliquant que les dépendances seront ajoutées progressivement. La commande suivante est valide, mais **n'installera aucun package supplémentaire à ce stade** :

```bash
python -m pip install -r requirements.txt
```

La réussite de cette commande ne constitue donc **pas** une preuve que `yfinance` ou `dash` sont déjà installés.

### 6.2. Premier exemple de déclaration, quand TD08 est effectivement abordé

Après validation du TD08, le fichier pourra contenir une ligne telle que :

```text
# Dépendance directe utilisée par le provider Yahoo (TD08)
yfinance
```

Puis :

```bash
python -m pip install -r requirements.txt
python -m pip show yfinance
python -m pip check
```

Plus tard, lors de la mise en place réelle du dashboard, on pourra **ajouter uniquement les bibliothèques effectivement importées et requises**, par exemple `dash` et `plotly`. Il ne faut pas anticiper des dépendances non utilisées par le code du TD courant.

### 6.3. Versions : non épinglées, bornées ou fixes ?

Exemples **illustratifs**, pas une politique de version déjà validée pour le cours :

```text
yfinance
yfinance>=0.2
yfinance==VERSION_VALIDEE
```

- `yfinance` : laisse `pip` choisir une version compatible au moment de l'installation ; simple, mais moins reproductible.
- `yfinance>=0.2` : fixe une borne minimale ; ne garantit toujours pas une version identique.
- `yfinance==VERSION_VALIDEE` : **gabarit non exécutable**, où `VERSION_VALIDEE` doit être remplacé par le numéro réellement testé. Cette forme impose la version exacte du package direct.

Pour le TD, on peut commencer par découvrir les installations, puis **faire valider une combinaison de versions par l'enseignant** avant de l'imposer à tous. Ne pas inventer de numéro de version sans test.

### 6.4. `pip freeze` : utile, mais attention

```bash
python -m pip freeze
```

`pip freeze` liste les packages présents dans l'environnement avec leurs versions. Il comprend généralement **des dépendances directes ET transitives**. C'est un inventaire de l'environnement, pas automatiquement une liste propre des besoins métier de MarketPulse.

La commande suivante existe :

```bash
python -m pip freeze > requirements.txt
```

**Ne pas l'exécuter sur le Starter commun sans analyse :** elle remplacerait son fichier maintenu et pourrait y introduire des packages de démonstration ou des dépendances sans rapport avec le projet. Si l'enseignant veut un instantané strictement reproductible, le générer et le revoir dans un **fichier distinct**, sur une branche dédiée.

### 6.5. Recréer son environnement après un `git clone`

Lorsqu'un étudiant clone le projet sur un autre ordinateur :

Codespaces, macOS, Linux :

```bash
# Exécuter depuis la racine du dépôt cloné
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python src/main.py
```

Windows PowerShell :

```powershell
# Exécuter depuis la racine du dépôt cloné
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
python src/main.py
```

Windows Git Bash :

```bash
py -3 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python -m pip check
python src/main.py
```

**À retenir :** le fichier `requirements.txt` est partagé avec Git, tandis que `.venv/` est reconstruit localement. Un environnement recréé n'est pas forcément identique au précédent si les versions ne sont pas toutes fixées et si Python ou le système diffèrent.

## 7. Configurer VS Code correctement

1. Ouvrir la **racine** du projet MarketPulse, pas seulement `src/`.
2. Installer l'extension **Python** publiée par Microsoft, si elle n'est pas présente.
3. Ouvrir la palette de commandes : `Ctrl+Shift+P` (Windows) ou `Cmd+Shift+P` (macOS).
4. Choisir **Python: Select Interpreter**.
5. Choisir l'interpréteur dans `.venv` du projet.
6. Ouvrir **un nouveau terminal** et confirmer `python -m pip --version`.
7. Exécuter `python src/main.py`.

**Erreur classique :** le terminal intégré est dans `.venv`, mais le bouton **Run Python File** utilise un autre interpréteur. La sélection dans VS Code et l'activation du terminal ne sont pas toujours synchronisées automatiquement.

Documentation officielle : https://code.visualstudio.com/docs/python/environments

## 8. Git et `.gitignore` : que faut-il commiter ?

**À versionner :** code Python, `requirements.txt`, documents, jeux de données pédagogiques autorisés, exemples de configuration non secrets.

**À ne pas versionner :** `.venv/`, `__pycache__/`, fichiers `.env`, identifiants, clés privées, tokens, packages téléchargés.

Le `.gitignore` du Starter ignore déjà `.venv/` et `venv/`. Vérifier **sans rien modifier** :

```bash
git check-ignore -v .venv/ || true
git status --short
git ls-files .venv
```

Si `git ls-files .venv` affiche des fichiers, certains peuvent avoir été ajoutés à Git **avant** l'ajout de la règle d'exclusion. **Ne pas exécuter de suppression automatique** : prévenir l'enseignant pour traiter le suivi Git sans effacer le travail local.

**Ne jamais transférer le dossier `.venv` d'un Codespace vers Windows ou macOS** en espérant disposer du même environnement. Les chemins et les exécutables peuvent être spécifiques au système.

## 9. Arrêter, réactiver et entretenir l'environnement

Pour quitter l'environnement activé :

```bash
deactivate
```

Pour le réactiver lors de la séance suivante, rouvrir le dossier du projet puis relancer seulement la commande `source .../activate` ou `Activate.ps1` correspondant au système. **Il n'est pas nécessaire de recréer `.venv` à chaque terminal.**

Ne pas supprimer `.venv` sans avoir vérifié que les dépendances nécessaires sont documentées, que les fichiers importants sont sauvés et que la recréation a été comprise. Ne jamais utiliser `git reset --hard` ou supprimer un répertoire au hasard pour résoudre une erreur de package.

## 10. Dépannage : un symptôme, une cause à examiner, une correction

| Code | Symptôme | Vérification | Action recommandée |
| --- | --- | --- | --- |
| VENV-01 | `python` ou `python3` introuvable | `python3 --version` / `py -3 --version` | Identifier le bon terminal, puis suivre le guide d'installation |
| VENV-02 | `No module named venv` ou `ensurepip is not available` | `python3 -m venv .venv` | Sous Ubuntu/Debian, demander l'installation autorisée de `python3-venv` ; ne pas modifier un poste administré sans accord |
| VENV-03 | Impossible d'activer `Activate.ps1` | Terminal PowerShell et politique du poste | Exécuter directement `.\.venv\Scripts\python.exe` ou utiliser Git Bash ; ne pas affaiblir une politique IT |
| VENV-04 | `source` inconnu | `PowerShell` au lieu de `Bash` | Utiliser la commande d'activation PowerShell, ou changer de terminal |
| VENV-05 | `ModuleNotFoundError` | `python -m pip show PACKAGE`, `sys.executable` | Installer dans **le Python réellement utilisé**, pas dans un autre environnement |
| VENV-06 | `pip` installe mais l'import échoue | `python -m pip --version` et interpréteur VS Code | Faire correspondre `pip` et interpréteur ; distinguer nom de package et nom du module |
| VENV-07 | `requirements.txt` absent ou chemin incorrect | `pwd`, `ls` ou `Get-Location` | Revenir à la racine du dépôt cloné |
| VENV-08 | `pip install -r requirements.txt` n'installe rien | Ouvrir et lire le fichier | Normal si le Starter ne contient que des commentaires ; n'ajouter les packages qu'au TD concerné |
| VENV-09 | Installation bloquée par réseau, proxy ou index | Message d'erreur exact, accès réseau | Prévenir l'enseignant ; ne pas désactiver TLS ni coller des identifiants dans une commande |
| VENV-10 | `pip check` signale des incompatibilités | Versions installées, dépendances déclarées | Rechercher la combinaison compatible ; éviter les mises à jour successives non expliquées |
| VENV-11 | `.venv` apparaît dans `git status` | `git check-ignore -v .venv/` | Vérifier le `.gitignore` ; si déjà suivi, demander une correction Git guidée |
| VENV-12 | Code correct dans Codespaces mais incorrect en local | OS, `sys.executable`, version Python, `pip list` | Comparer les environnements ; ne pas supposer qu'ils ont les mêmes packages |

**Méthode de dépannage :** 1) identifier le terminal, 2) relever la commande exacte, 3) lire le message d'erreur, 4) identifier l'interpréteur, 5) vérifier `pip` et les dépendances, 6) appliquer **une seule correction à la fois**, 7) retester, 8) conserver une preuve minimale.

## 11. Mini-laboratoire guidé (CORE, environ 15 à 20 minutes)

### Exercice 1 - Comprendre et créer

- Expliquer oralement : « Un `.venv` n'est pas une VM car… ».
- Créer `.venv` dans le dépôt MarketPulse.
- Activer l'environnement ou invoquer son Python directement.
- Vérifier `sys.prefix != sys.base_prefix`.

**Preuve :** `Dans un venv: True`, version Python et nom du terminal. Ne pas diffuser le chemin utilisateur complet.

### Exercice 2 - Tester le projet sans installer de package

- Exécuter `python -c "import csv, json; print('OK')"`.
- Exécuter `python src/main.py`.
- Expliquer pourquoi les deux fonctionnent sans `pip install yfinance` au stade initial.

**Preuve :** sortie réelle de MarketPulse avec instrument et benchmark pédagogiques.

### Exercice 3 - Installer un package (uniquement au TD qui le nécessite)

- Installer `yfinance` **dans `.venv`**.
- Afficher `python -m pip show yfinance` puis `python -m pip check`.
- Tester l'import, en distinguant cet import d'une véritable récupération réseau.

**Preuve :** version du package et résultat de l'import. Un appel Yahoo réussi nécessite une vérification séparée.

### Exercice 4 - Passer à `requirements.txt`

- Lire le fichier existant et noter son état réel.
- Sur la branche de travail autorisée, déclarer la dépendance effectivement utilisée.
- Exécuter `python -m pip install -r requirements.txt`.
- Expliquer ce qui serait perdu si l'on partageait uniquement `.venv` au lieu de partager le code et ses dépendances déclarées.

**Preuve :** fichier modifié, commande exécutée et résultat réel ; ne pas modifier directement `main` dans un dépôt d'équipe.

## 12. Checklist de sortie

| Contrôle | Critère |
| --- | --- |
| ENV-VENV-01 | J'ai identifié mon OS, mon terminal et mon Python de départ |
| ENV-VENV-02 | J'ai créé un `.venv/` dans le bon projet |
| ENV-VENV-03 | J'ai prouvé que le Python exécuté appartient à ce `.venv` |
| ENV-VENV-04 | Je sais utiliser `python -m pip` et expliquer pourquoi |
| ENV-VENV-05 | Je sais installer un package sans `requirements.txt` |
| ENV-VENV-06 | Je sais expliquer puis utiliser `pip install -r requirements.txt` |
| ENV-VENV-07 | Je sais pourquoi `.venv/` n'est pas commité |
| ENV-VENV-08 | J'ai exécuté `python src/main.py` avec succès |
| ENV-VENV-09 | Je sais reproduire le setup après un `git clone` |
| ENV-VENV-10 | Je peux expliquer au moins une erreur rencontrée et sa correction |

**États possibles :** `A_TESTER`, `VALIDE`, `ECHEC`, `NON_APPLICABLE`. Les résultats sont à renseigner **après exécution réelle** ; ne pas cocher « validé » uniquement parce qu'une commande existe dans ce guide.

## 13. Pour aller plus loin (OPTIONAL)

- Comprendre les versions de Python et leur sélection (le gestionnaire de versions `pyenv` n'est pas en lui-même un remplaçant de `venv`).
- Explorer `virtualenv`, `uv` ou `conda` dans des environnements séparés, sans modifier la méthode commune du groupe.
- Introduire plus tard des versions verrouillées, des tests automatiques et une CI, lorsque les bases de `venv` et `pip` sont maîtrisées.
- Compléter la validation par le futur kit `collaboration/diagnostic/` lorsqu'il sera publié. **Ne pas présumer que ce dossier est déjà disponible sur `main`.**

## Références et ressources du Starter

- Guide d'installation du cours : [Codespaces, VS Code local, Git et Python](GUIDE_ENVIRONNEMENT_CODESPACES_VSCODE_LOCAL.md)
- [Rappel actif TD01-TD06](refresh/README.md)
- [Dépannage Git/GitHub/Python](07_DEPANNAGE.md)
- [Guide des dépendances MarketPulse](../docs/13_MARKETPULSE_LIBRARIES_AND_DEPENDENCIES.md)
- [Python : documentation officielle de `venv`](https://docs.python.org/3/library/venv.html)
- [Python Packaging User Guide : `venv` et `pip`](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/)
- [pip : fichier de requirements](https://pip.pypa.io/en/stable/user_guide/#requirements-files)
- [pip : `freeze`](https://pip.pypa.io/en/stable/cli/pip_freeze/)
- [Microsoft VS Code : environnements Python](https://code.visualstudio.com/docs/python/environments)

**Règle pédagogique finale :** « Créer un environnement, identifier le Python actif, installer seulement ce qui est nécessaire, documenter les dépendances, puis prouver que le projet fonctionne. »
