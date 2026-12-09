<p align="center"><img src="https://www.itii-pdl.com/wp-content/uploads/2024/11/logo_esilv_couleur.jpg?ver=1733410620" alt="Logo ESILV" width="115"></p>

# ESILV IF5 - Guide complet de mise en place de l'environnement de travail

**GitHub Codespaces, VS Code local Windows/macOS, Python, Git et GitHub**  
**Projet pédagogique :** MarketPulse
**Version Google Docs enrichie :** https://docs.google.com/document/d/1UxrB9FRf58bRflNR7SbcwM5wlrGjH579Grcn2uldpkY/edit  
**Public :** A4 Ingénierie Financière - débutants  
**Version :** 1.2 - 9 décembre 2026 - installation graphique détaillée Windows/macOS et alternatives CLI  
**Statut :** support de préparation pédagogique, à valider sur les postes réels  
**Périmètre :** CORE = Codespaces + VS Code local ; DEMO = VPS Ubuntu ; ADVANCED = cloud et Multipass dans des documents séparés.

> **À retenir en une phrase :** on peut écrire du Python dans le navigateur ou sur son ordinateur, mais dans les deux cas Git permet de conserver l'historique et GitHub de partager les modifications.

> **Édition GitHub :** les 16 captures sont liées depuis leurs sites sources et peuvent évoluer ou ne plus être disponibles. Les captures tierces doivent faire l'objet d'une vérification de droits avant réutilisation externe. Les quatre schémas sont reproduits en Mermaid, rendu nativement sur GitHub. Les interfaces sont des exemples et ne constituent pas une preuve de réussite individuelle.

## Mode d'emploi du guide

Ce guide s'utilise dans l'ordre des chapitres 00 à 10. Les étudiants effectuent les exercices CORE dans leur environnement personnel, en donnant la priorité à Codespaces quand l'installation locale échoue. Les activités cloud ne sont pas demandées aux étudiants.

Les commandes indiquées **CODESPACE** s'exécutent dans le terminal Linux ouvert dans le navigateur. Les commandes indiquées **WINDOWS / GIT BASH** s'exécutent dans Git Bash (ou dans le terminal VS Code configuré sur Git Bash). Les commandes indiquées **WINDOWS / POWERSHELL** sont réservées à PowerShell. Les commandes **MACOS / TERMINAL** utilisent le shell zsh du Mac. Ne pas mélanger les syntaxes.

**Convention de validation pour chaque manipulation :** 1) Pourquoi ? 2) Sur quelle machine ? 3) Quelle commande ou action ? 4) Quel résultat attendu ? 5) Que faire en cas d'erreur ? 6) Quelle preuve conserver ?

**Règle de sécurité :** aucune capture ne doit montrer de token, mot de passe, clé SSH privée ou secret `.env`. Ne transmettre au professeur que les preuves techniques minimales.

### Vue d'ensemble des 11 chapitres

| Chapitre | Contenu | Niveau |
| --- | --- | --- |
| 00 | Comprendre l'environnement et choisir un parcours | CORE |
| 01 | Diagnostiquer les prérequis et le poste | CORE |
| 02 | Démarrer avec GitHub Codespaces | CORE |
| 03 | Installer VS Code, Git et Python en local Windows/macOS | CORE |
| 04 | Configurer Git, les branches et le dépôt distant | CORE |
| 05 | Comprendre et tester HTTPS + token GitHub | CORE |
| 06 | Configurer GitHub par SSH | CORE |
| 07 | Isoler Python dans `.venv` et produire un premier commit | CORE |
| 08 | Observer un VPS Ubuntu et VS Code Remote-SSH | DEMO enseignant |
| 09 | Reproduire sur d'autres fournisseurs cloud | ADVANCED, document séparé |
| 10 | Dépannage, sécurité, preuves et nettoyage | CORE |

### Schéma 01 - Où s'exécute le code ?

```mermaid
flowchart TB
  A["Étudiant - navigateur ou VS Code"]
  A --> B["GitHub Codespaces - Python et Git distants"]
  A --> C["VS Code local - Windows ou macOS"]
  A -.->|"Démo enseignant"| D["VPS Ubuntu - Python distant"]
  B --> E["GitHub - dépôts et commits partagés"]
  C --> E
  D --> E
  classDef main fill:#F7F1F8,stroke:#6758A2,color:#1F293B
  classDef demo fill:#FFF6F9,stroke:#CF1152,color:#1F293B
  class B,C,E main
  class D demo
```

*Schéma original ESILV IF5 : Codespaces et VS Code local sont CORE ; le VPS reste une démonstration.*


## 00. Comprendre où s'exécute le code et choisir son environnement

### 00.1. Les quatre outils à ne plus confondre

- **Python** est le langage qui exécute les programmes MarketPulse.
- **Git** conserve l'historique des modifications (commits, branches).
- **GitHub** héberge les dépôts et permet la collaboration en équipe.
- **VS Code** est l'éditeur de fichiers. Il peut afficher des fichiers locaux ou un environnement distant.

### 00.2. Codespaces versus VS Code local

| Question | GitHub Codespaces | VS Code local |
| --- | --- | --- |
| Où s'exécute Python ? | Dans le conteneur distant du Codespace | Sur Windows ou macOS |
| Où sont les fichiers de travail ? | Dans l'environnement hébergé | Sur le disque de l'ordinateur |
| Faut-il installer Python/Git ? | Souvent déjà présents ; vérifier | Oui, ou vérifier les installations existantes |
| Quel terminal ? | Généralement Bash Linux | Git Bash sous Windows, zsh sur macOS |
| Connexion Internet nécessaire ? | Pour accéder au Codespace | Pour GitHub, installations et synchronisation |
| Comment conserver le travail ? | Commit puis push GitHub ; vérifier aussi les fichiers non suivis | Commit puis push GitHub |
| Coûts / quotas | Consommation Codespaces à surveiller | Pas de VPS, pas de facturation d'éditeur |

**Important :** `github.dev` (simple éditeur web) n'est pas équivalent à un Codespace avec terminal de développement. Un étudiant doit vérifier qu'il dispose d'un terminal permettant `python3 --version`.

### 00.3. Quel parcours choisir ?

1. Si tu es sur un PC de l'école avec droits limités : commence par **Codespaces**.
2. Si tu es sur ton ordinateur personnel : vérifie Codespaces, puis installe ou valide **VS Code + Git + Python**.
3. Si l'installation locale est bloquée : garde Codespaces comme environnement de travail de secours.
4. Ne crée ni VM Multipass ni compte chez un fournisseur cloud pour réussir le niveau CORE.

### 00.4. Deux dépôts, deux finalités

![Capture réelle 14 - Écran de clonage et de démarrage d'un dépôt GitHub vide. Le projet final d'équipe doit être créé sans fork du Starter.](https://docs.github.com/assets/cb-38644/images/help/repository/empty-https-url-clone-button.png)

*Capture réelle 14 - Écran de clonage et de démarrage d'un dépôt GitHub vide. Le projet final d'équipe doit être créé sans fork du Starter. [Source : GitHub Docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository).*


- **Dépôt pédagogique TD / starter :** les forks sont possibles lorsque le professeur le demande pour les exercices.
- **Dépôt final MarketPulse :** **nouveau dépôt créé par équipe, sans fork du starter**. Convention : `esilv-marketpulse-if5-t01`, `esilv-marketpulse-if5-t02`, etc. Les droits des collaborateurs et de l'enseignant sont à contrôler avant de commencer.

**Vérification finale 00** : l'étudiant est capable d'expliquer sur quelle machine s'exécute `python` et de distinguer l'éditeur VS Code, Git et GitHub. **Preuve :** une phrase « J'utilise … ; mon Python s'exécute … ».

## 01. Vérifier les prérequis et diagnostiquer son ordinateur

### 01.1. Liste de départ

- Compte GitHub personnel accessible avec authentification renforcée si configurée.
- URL exacte du dépôt pédagogique autorisé, fournie par l'enseignant.
- Navigateur récent ; accès Internet ; VS Code facultatif au départ.
- Pour l'installation locale : droits d'installation, disque disponible, terminal fonctionnel.
- Ne pas communiquer les secrets du compte GitHub à un tiers.

### 01.2. Diagnostic Windows - PowerShell ou Git Bash

**Pourquoi ?** Savoir ce qui est déjà installé avant de télécharger des programmes.

**Machine :** Windows, terminal **PowerShell** pour les commandes suivantes.

```powershell
Get-ComputerInfo | Select-Object WindowsProductName, OsArchitecture
where.exe git
where.exe python
py --version
git --version
code --version
ssh -V
```

Une erreur « commande introuvable » n'est pas une faute : elle indique simplement que l'outil est absent ou que son chemin n'est pas encore connu du terminal. `py --version` fonctionne seulement lorsque le lanceur Python Windows est installé. `where.exe` peut trouver plusieurs exécutables, dont des alias Windows Store : vérifier le chemin réel.

**Résultat attendu :** identifier l'OS et la disponibilité de Git, Python, VS Code et SSH. **Dépannage :** rouvrir le terminal après installation ; demander l'accord du support informatique sur les postes administrés. **Preuve :** tableau « installé / absent / version » sans données personnelles.

### 01.3. Diagnostic macOS - Terminal

**Machine :** Terminal macOS (zsh).

```bash
sw_vers
uname -m
command -v git || true
git --version
command -v python3 || true
python3 --version
command -v code || true
ssh -V
```

`arm64` désigne habituellement un Mac Apple Silicon. `x86_64` correspond à un Mac Intel. Ne pas supposer que la version préinstallée de Python est adaptée ou stable pour le TD ; utiliser Python 3 vérifié.

**Résultat attendu :** architecture et versions connues. **Dépannage :** installer seulement les outils manquants ; si `code` est inconnu, ouvrir VS Code graphiquement puis installer la commande de shell. **Preuve :** copie du diagnostic sans chemins personnels inutiles.

### 01.4. Linux déjà installé sur l'ordinateur

Le parcours principal de ce document cible Windows et macOS. Pour un étudiant ayant Linux en hôte, les commandes Git, Python et `.venv` suivent globalement celles du terminal Bash de Codespaces ; l'installation des paquets dépend de la distribution. Ubuntu/Debian sont les exemples de référence. **Aucune VM Linux supplémentaire n'est obligatoire**.

## 02. Démarrer avec GitHub Codespaces (CORE)

### 02.1. Créer le Codespace depuis le bon dépôt

![Capture réelle 02 - Exemple d'écran de création Codespaces indiquant qui prend en charge les ressources. L'écran peut varier selon le compte.](https://docs.github.com/assets/cb-49943/images/help/codespaces/who-will-pay.png)

*Capture réelle 02 - Exemple d'écran de création Codespaces indiquant qui prend en charge les ressources. L'écran peut varier selon le compte. [Source : GitHub Docs](https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository?tool=webui).*


**Pourquoi ?** Commencer immédiatement, sans dépendre des installations Windows ou macOS.

**Machine :** navigateur connecté au compte GitHub.

1. Ouvrir la page GitHub du dépôt pédagogique autorisé.
2. Cliquer sur **Code**, puis **Codespaces**.
3. Choisir **Create codespace on ...** sur la branche indiquée par l'enseignant.
4. Laisser l'éditeur démarrer ; repérer l'explorateur de fichiers, la barre de statut et le terminal intégré.
5. Dans VS Code web, ouvrir **Terminal > New Terminal**.

**Résultat attendu :** un VS Code dans le navigateur et un terminal Linux. **Dépannage :** vérifier l'autorisation Codespaces sur le dépôt, les quotas, le navigateur et l'état de la machine ; demander le lien exact au professeur si la création est impossible. **Preuve :** capture montrant l'explorateur, le terminal et le nom du dépôt, sans secrets.

### 02.2. Prouver que l'environnement est réellement exécutable

![Capture réelle 03 - Interface VS Code Web dans un Codespace : explorateur, éditeur et terminal.](https://docs.github.com/assets/cb-320995/images/help/codespaces/codespace-annotated-vscode.png)

*Capture réelle 03 - Interface VS Code Web dans un Codespace : explorateur, éditeur et terminal. [Source : GitHub Docs](https://docs.github.com/en/codespaces/developing-in-a-codespace/developing-in-a-codespace).*


**Machine :** terminal du Codespace, pas celui de Windows ou du Mac.

```bash
pwd
whoami
uname -s
python3 --version
git --version
git status
git remote -v
```

**Résultat attendu :** `uname -s` affiche généralement `Linux` ; Python et Git renvoient leur version ; `git status` s'exécute si le dossier ouvert est un dépôt. **Dépannage :** se positionner dans le bon dossier si « not a git repository » ; vérifier le terminal actif si `uname` ne répond pas. **Preuve :** versions + `git status`.

### 02.3. Préparer une petite branche de démonstration

Ne pas modifier `main` directement pour ce test. Utiliser une branche d'exercice **uniquement dans un dépôt où l'étudiant dispose du droit d'écriture**.

```bash
git switch -c feature/if5-environment-smoke
mkdir -p labs/environment
printf 'Codespace IF5 OK\n' > labs/environment/codespace-check.txt
git add labs/environment/codespace-check.txt
git commit -m "test: verify Codespaces environment"
git status
```

Le commit peut échouer si l'identité Git n'est pas encore configurée. Dans ce cas, passer au chapitre 04 et recommencer. Le push et la Pull Request complète seront travaillés dans le TD collaboratif ultérieur.

### 02.4. Arrêter correctement le Codespace

![Capture réelle 04 - Menu de gestion d'un Codespace : arrêter l'instance plutôt que simplement fermer l'onglet.](https://docs.github.com/assets/cb-90117/images/help/codespaces/stop-codespace-webui.png)

*Capture réelle 04 - Menu de gestion d'un Codespace : arrêter l'instance plutôt que simplement fermer l'onglet. [Source : GitHub Docs](https://docs.github.com/en/codespaces/developing-in-a-codespace/stopping-and-starting-a-codespace).*


1. Ouvrir `https://github.com/codespaces`.
2. Identifier le Codespace du cours et utiliser **Stop codespace** après utilisation.
3. Vérifier les quotas de calcul et de stockage dans les paramètres de facturation du compte.
4. Ne supprimer un Codespace que lorsque les fichiers utiles ont été poussés sur GitHub ou sauvegardés autrement.

**Important :** fermer l'onglet du navigateur ne garantit pas l'arrêt immédiat du Codespace. Une suppression peut emporter les modifications non poussées. **Preuve :** statut « Stopped », sans capture du détail de facturation personnelle.

**Référence officielle :** https://docs.github.com/en/codespaces/quickstart et https://docs.github.com/en/codespaces/developing-in-a-codespace/stopping-and-starting-a-codespace

## 03. Installer VS Code, Git et Python sur Windows ou macOS (CORE)

> **Parcours principal : installation graphique.** Pour chaque logiciel, nous commençons sur son site officiel, choisissons le système d'exploitation et téléchargeons le programme. L'installation par ligne de commande est **facultative** et présentée après le parcours graphique. Les étudiants sur PC administré par l'ESILV ne doivent jamais contourner les règles de l'établissement : utiliser Codespaces en cas de blocage.

### Schéma 02 - Choisir son environnement

```mermaid
flowchart LR
  A{"Quel est votre poste ?"}
  A -->|"Windows"| B["Télécharger .exe / .msix"]
  A -->|"macOS"| C["Télécharger .dmg / .pkg ou outils Apple"]
  B --> D["VS Code + Git + Python locaux"]
  C --> D
  A -->|"Installation bloquée"| E["Codespaces dans le navigateur"]
  D --> F["Dépôt GitHub autorisé"]
  E --> F
  classDef core fill:#F7F1F8,stroke:#6758A2,color:#1F293B
  class B,C,D,E,F core
```

*Schéma original ESILV IF5 : choisir la méthode et les installateurs adaptés à son poste. L'image d'un installateur peut varier selon sa version.*

### 03.0. Comprendre les trois logiciels avant de les installer

| Outil | Rôle | Usage dans MarketPulse | Ce qu'il ne fait PAS |
| --- | --- | --- | --- |
| **Visual Studio Code (VS Code)** | Éditeur de code : ouvrir des dossiers, écrire et modifier des fichiers, afficher un terminal, travailler avec les extensions et Git. | Éditer `marketpulse_smoke.py`, `src/main.py`, naviguer dans `data/`, lancer un terminal, consulter les changements. | VS Code n'est **pas l'interpréteur Python** : installer l'éditeur ne suffit pas pour exécuter un `.py`. |
| **Git** | Logiciel de gestion de versions installé sur la machine : suivre les modifications, créer des commits, branches et gérer `origin`. | `git clone`, `git status`, `git add`, `git commit`, `git push` ; isoler une fonctionnalité avant sa PR. | Git n'est **pas GitHub** : Git peut fonctionner hors ligne ; GitHub héberge le dépôt distant. |
| **Python 3** | Interpréteur : lit et exécute les programmes `.py` ; `pip` gère des dépendances ; `venv` isole le projet. | Exécuter le test MarketPulse et les programmes d'analyse sur CSV/JSON. | Installer Python ne crée pas un dépôt Git, ne fournit pas GitHub et ne remplace pas VS Code. |

**Modèle mental :** VS Code = l'atelier dans lequel on écrit ; Python = le moteur qui exécute le programme ; Git = l'historique du travail ; GitHub = le lieu où l'on partage cet historique. L'**extension Python (Microsoft)** donne à VS Code des fonctions Python, mais n'installe pas à elle seule l'interpréteur Python.

**Avant toute installation :** ouvrir un terminal, noter les outils déjà disponibles et **ne réinstaller que ce qui manque** (voir le chapitre 01). Ne pas installer plusieurs gestionnaires Python sans raison.

### 03.1. Parcours Windows - sites officiels et installateurs graphiques (CORE)

**Machine :** Windows 10/11, navigateur, Explorateur de fichiers, puis PowerShell ou Git Bash. Pour les téléchargements, utiliser les sites indiqués ci-dessous, pas des miroirs publicitaires.

#### 03.1.1. Installer Visual Studio Code depuis son site

**Pourquoi ?** Disposer d'un éditeur commun pour les fichiers Python et la collaboration Git.

1. Ouvrir **[https://code.visualstudio.com/download](https://code.visualstudio.com/download)**.
2. Repérer le panneau **Windows**. Choisir la version **Stable, User Installer** correspondant à l'architecture du PC (généralement `x64`, `Arm64` sur certains appareils). Le **User Setup** est recommandé dans la documentation Microsoft car il ne nécessite normalement pas de privilèges administrateur.
3. Télécharger l'installateur `VSCodeUserSetup-...exe` depuis Microsoft.
4. Dans **Téléchargements**, double-cliquer sur le fichier. Vérifier l'éditeur **Microsoft Corporation** lorsque Windows affiche un contrôle de sécurité.
5. Suivre l'assistant d'installation et conserver les options adaptées. Au panneau des tâches supplémentaires, **activer « Add to PATH »** et, si souhaité, « Open with Code ». Ne pas activer automatiquement des fonctions ou abonnements d'IA non requis par le TD.
6. Lancer **Visual Studio Code** depuis le menu Démarrer. Rouvrir PowerShell et contrôler :

```powershell
code --version
```

![Capture 17 - Option Add to PATH de l'installateur VS Code pour Windows](https://www.guide2wsl.com/resources/vscode_path.png)

*Capture 17 - Tâches additionnelles de VS Code sur Windows : ajouter `code` au PATH. [Source : Guide2WSL](https://www.guide2wsl.com/vscode/). Capture tierce, aspect susceptible d'évoluer.*

**Résultat attendu :** VS Code s'ouvre et `code --version` affiche une version. **Si échec :** fermer puis rouvrir le terminal, ou utiliser l'ouverture graphique `File > Open Folder`. **Preuve :** l'application ouverte et la version (sans informations personnelles).

#### 03.1.2. Installer Git et Git Bash depuis git-scm.com

**Pourquoi ?** Tracer les changements et pouvoir utiliser Git depuis un terminal Windows.

1. Ouvrir **[https://git-scm.com/downloads](https://git-scm.com/downloads)** puis choisir **Windows**.
2. Télécharger le **Git for Windows Setup** adapté à votre architecture (`x64` le plus souvent, `ARM64` uniquement si votre PC l'utilise). Choisir l'installateur, pas la version portable pour ce premier TD.
3. Double-cliquer sur le fichier téléchargé et suivre l'assistant **Git Setup**. Conserver les réglages standards si vous ne comprenez pas une option.
4. Dans **Select Components**, garder **Git Bash**, ainsi que l'intégration « Open Git Bash here » lorsque proposée. Il n'est pas nécessaire d'installer un deuxième programme « Git Bash ».
5. Dans **Adjusting your PATH environment**, garder l'option recommandée permettant d'utiliser Git depuis la ligne de commande et les logiciels tiers. **Éviter** l'option qui ajoute toutes les commandes Unix à l'invite Windows, car cela peut créer des collisions.
6. Terminer l'installation, chercher **Git Bash** dans le menu Démarrer, puis vérifier :

```bash
git --version
pwd
```

![Capture 18 - Écran des composants de Git for Windows](https://mpuig.github.io/claude-code-workshop/_next/static/media/git-windows-components.fd6cb058.png)

*Capture 18 - Composants de Git pour Windows, dont « Open Git Bash here ». [Source : atelier GitHub tiers](https://mpuig.github.io/claude-code-workshop/getting-started/install-windows).*

![Capture 19 - Écran de configuration PATH de Git for Windows](https://it-life.net/_astro/git-windows-install_10.BeoRicaY_9OMRm.webp)

*Capture 19 - Choisir l'option recommandée permettant d'utiliser Git depuis Git Bash, PowerShell et VS Code. [Source : IT Knowledge Life](https://it-life.net/blog/git-windows-install/).*

**Résultat attendu :** une version Git et un terminal Git Bash fonctionnel. **Si échec :** ouvrir un nouveau terminal ; vérifier l'installation et le PATH sans modifier les variables système au hasard. **Preuve :** fenêtre Git Bash avec `git --version`.

#### 03.1.3. Installer Python depuis python.org

**Pourquoi ?** VS Code est un éditeur ; il faut aussi **un interpréteur Python** pour exécuter `marketpulse_smoke.py`.

1. Ouvrir **[https://www.python.org/downloads/](https://www.python.org/downloads/)** puis la rubrique **Windows** ou **[Python Releases for Windows](https://www.python.org/downloads/windows/)**.
2. Sur les versions récentes, sélectionner le **Python install manager** de la Python Software Foundation, généralement fourni en `.msix`. Le gestionnaire sert à installer ensuite une ou plusieurs versions de Python. **Attention :** un tutoriel ancien qui montre « Install Now / Add Python to PATH » utilise l'ancien installateur `.exe`, ce n'est pas forcément l'écran qui apparaît aujourd'hui.
3. Dans **Téléchargements**, ouvrir le fichier reçu, vérifier l'éditeur **Python Software Foundation**, puis choisir **Install** / **Installer**.
4. Démarrer Python depuis la commande proposée par l'installateur ou depuis le menu Démarrer ; le gestionnaire peut alors télécharger **l'interpréteur Python 3** lors de la première utilisation. Suivre les consignes affichées et attendre la fin de l'installation du runtime.
5. Ouvrir **un nouveau PowerShell** et contrôler :

```powershell
py --version
python --version
py -m pip --version
py list
```

Si aucun interpréteur n'est installé, exécuter `py install default` pour installer le Python par défaut (ou suivre la méthode indiquée par le gestionnaire). **Ne pas confondre** « gestionnaire installé » et « interpréteur prêt ». En cas de conflit entre le lanceur Python historique et le nouveau gestionnaire, consulter la documentation officielle au lieu de modifier manuellement tous les PATH.

![Capture 20 - Installation du Python Install Manager sous Windows](https://assets.st-note.com/img/1768341282-04DahWtsLkxw9Cz1vfJOK8qy.png?width=1200)

*Capture 20 - Exemple réel de la boîte de dialogue « Install Python Install Manager » (versions et texte variables). [Source : article technique illustré](https://note.com/maru_5251/n/n173a1c9623cb).*

**Résultat attendu :** `py --version` ou `python --version` répond avec **Python 3** et `py -m pip --version` fonctionne. **Si échec :** vérifier `py list`, les alias Windows et le PATH ; ne pas installer plusieurs versions au hasard. **Preuve :** les versions Python et pip sans chemins personnels.

**Source faisant autorité :** [Python - Using Python on Windows](https://docs.python.org/3/using/windows.html).

#### 03.1.4. Installer l'extension Python dans VS Code

1. Ouvrir VS Code.
2. Ouvrir **Extensions** avec `Ctrl+Shift+X`, saisir **Python**.
3. Choisir **Python**, éditeur **Microsoft** (identifiant `ms-python.python`), puis **Install**.
4. Ouvrir un fichier `.py` ; dans la palette (`Ctrl+Shift+P`), chercher **Python: Select Interpreter** et sélectionner le Python 3 installé. La sélection du `.venv` de projet sera abordée au chapitre 07.

![Capture 21 - Extension Python de Microsoft dans VS Code](https://user.oc-static.com/upload/2024/04/03/17121346233231_5.Extension-VS-Code.png)

*Capture 21 - Identifier le nom de l'extension et son éditeur ; les nombres de téléchargements et l'interface ont évolué depuis la capture. [Source : OpenClassrooms](https://openclassrooms.com/courses/7168871-apprenez-les-bases-du-langage-python/8406021-installez-votre-environnement-python).*

**Résultat attendu :** extension activée et commande `Python: Select Interpreter` disponible. **Erreur fréquente :** extension installée mais Python indisponible : revenir à l'étape 03.1.3.

#### 03.1.5. Choisir le bon terminal Windows et valider

![Capture réelle 15 - Choisir Git Bash comme terminal dans VS Code sous Windows (illustration tierce, interface susceptible d'évoluer).](https://cdn-ak.f.st-hatena.com/images/fotolife/B/BioErrorLog/20260225/20260225132337.png)

*Capture réelle 15 - Sélection du profil Git Bash dans VS Code. [Source : BioErrorLog](https://en.bioerrorlog.work/entry/vscode-default-terminal-git-bash).*

![Capture réelle 01 - Ouvrir le terminal intégré dans Visual Studio Code.](https://code.visualstudio.com/assets/docs/terminal/getting-started/open-terminal.png)

*Capture réelle 01 - Ouvrir le terminal VS Code. [Source : Microsoft](https://code.visualstudio.com/docs/terminal/getting-started).*

Dans VS Code, ouvrir **Terminal > New Terminal**, puis **Terminal > Select Default Profile > Git Bash** si ce profil est proposé. **PowerShell** reste le bon terminal pour les commandes explicitement données en PowerShell.

**Windows / PowerShell :**
```powershell
py --version
py -m pip --version
git --version
code --version
ssh -V
```

**Windows / Git Bash :**
```bash
pwd
which git
git --version
python --version
# Si la commande python échoue, revenir au diagnostic PowerShell : py --version
```

**Preuves attendues :** capture des versions de Python, Git et VS Code, avec le nom du terminal visible, sans noms d'utilisateurs sensibles. **Si une installation est bloquée** sur un poste géré : poursuivre dans Codespaces.

#### 03.1.6. OPTIONAL - Installer par ligne de commande Windows

Cette méthode **ne remplace pas** le parcours graphique pour les débutants. Elle nécessite le gestionnaire de paquets `winget` et, selon les politiques du poste, des autorisations. Lire les descriptions avant de valider.

**Windows / PowerShell :**
```powershell
# Vérifier la disponibilité de winget
winget --version

# Installer VS Code (Microsoft), puis Git
winget install --id Microsoft.VisualStudioCode -e --source winget
winget install --id Git.Git -e --source winget

# Installer le Python install manager via Microsoft Store
winget install 9NQ7512CXL7T

# Installer ensuite un interpreteur Python, si necessaire
py install default

# Ouvrir un nouveau terminal, puis controler :
code --version
git --version
py --version
```

Ne pas exécuter ces commandes si les logiciels sont déjà installés et fonctionnent. Le paquet `Git.Git` publié dans winget est **diffusé par un tiers** et peut ne pas être exactement au même niveau que le programme d'installation maintenu par Git for Windows. Le téléchargement depuis le site reste notre méthode de référence.

### 03.2. Parcours macOS - Intel et Apple Silicon, installation graphique (CORE)

**Machine :** Mac Intel (`x86_64`) ou Apple Silicon (`arm64`). Ouvrir **Terminal** pour contrôler `uname -m`, puis utiliser le navigateur et le Finder pour les installations.

#### 03.2.1. Installer Visual Studio Code depuis son site

1. Ouvrir **[https://code.visualstudio.com/download](https://code.visualstudio.com/download)**.
2. Choisir **macOS** et le téléchargement Stable : `Universal`, ou la variante adaptée au processeur (**Apple silicon** ou **Intel**).
3. Dans **Téléchargements**, double-cliquer sur l'image disque `.dmg`.
4. Faire **glisser l'application Visual Studio Code.app dans le dossier Applications**. Attendre la fin de la copie.
5. Ouvrir **Applications > Visual Studio Code**, puis fermer/éjecter l'image disque si elle est encore montée.

![Capture 22 - Glisser VS Code dans Applications sur macOS](https://courses.spatialthoughts.com/images/common/vscode_mac3.png)

*Capture 22 - Installation graphique de VS Code par glisser-déposer sur Mac. [Source : Spatial Thoughts](https://courses.spatialthoughts.com/install-vscode.html).*

Pour ouvrir un dossier avec `code .`, dans VS Code utiliser `Cmd+Shift+P`, rechercher **Shell Command**, puis choisir l'action qui ajoute `code` au PATH. Si un choix d'installation **Copilot CLI** apparaît, sélectionner **No / Non** : il n'est pas nécessaire pour MarketPulse.

![Capture réelle 16 - Commande shell dans les options VS Code sur macOS.](https://code.visualstudio.com/assets/docs/setup/mac/macos_install_copilot.png)

*Capture réelle 16 - Exemple de documentation d'installation macOS. [Source : Microsoft](https://code.visualstudio.com/docs/setup/mac).*

**Vérifier après ouverture d'un nouveau Terminal :**
```bash
code --version
```

#### 03.2.2. Installer Git sous macOS avec les outils Apple

**Attention à une particularité importante :** [git-scm.com/downloads/mac](https://git-scm.com/downloads/mac) **ne propose plus de paquet `.dmg` graphique à jour et maintenu**. La page recommande les **Xcode Command Line Tools d'Apple**, Homebrew ou MacPorts. Il serait incorrect de présenter une ancienne image d'installateur Git macOS comme procédure officielle actuelle.

**Procédure graphique recommandée :**
1. Ouvrir le site **[Git - Install for macOS](https://git-scm.com/downloads/mac)** et lire le paragraphe **Xcode Command Line Tools**.
2. Ouvrir **Terminal** et saisir `git --version`.
3. Si macOS affiche « The git command requires the command line developer tools », choisir **Install / Installer** dans **la fenêtre Apple**, accepter les conditions puis attendre le téléchargement et l'installation.
4. Si aucune fenêtre ne s'affiche et Git est absent, déclencher l'assistant d'installation Apple par `xcode-select --install`.
5. Réouvrir Terminal et vérifier `git --version`.

![Capture 23 - Demande d'installation des outils développeur Apple pour Git](https://media.jaranguda.com/2022/10/Screen-Shot-2022-10-13-at-10.58.27.png)

*Capture 23 - Fenêtre réelle d'installation des Command Line Tools d'Apple. [Source : Jaranguda](https://jaranguda.com/macos-minta-install-git/). Le texte du dialogue dépend de macOS.*

**Résultat attendu :** Git est exécutable. **Si échec :** vérifier les mises à jour macOS et les droits d'installation ; ne pas installer de vieux `.dmg` Git provenant de sites inconnus. **Preuve :** `git --version`.

#### 03.2.3. Installer Python 3 depuis python.org, avec un paquet .pkg

1. Ouvrir **[https://www.python.org/downloads/](https://www.python.org/downloads/)** puis choisir **macOS**.
2. Choisir une version **stable de Python 3** compatible avec le Mac. Dans les fichiers proposés, sélectionner **macOS 64-bit universal2 installer (.pkg)** lorsque disponible : il convient aux Macs Intel et Apple Silicon compatibles.
3. Vérifier que le téléchargement vient de `python.org`. Dans **Téléchargements**, double-cliquer sur le fichier `.pkg` signé/notarié par la **Python Software Foundation**.
4. Suivre l'assistant macOS : **Continue / Continuer**, lire les conditions, **Agree / Accepter**, puis **Install / Installer**. Un mot de passe administrateur macOS peut être demandé.
5. À la fin, lire les instructions de la version choisie. Lorsque le dossier `/Applications/Python 3.x/` contient **Install Certificates.command**, le lancer pour finaliser la configuration des certificats SSL indiquée par la documentation Python.
6. Rouvrir le Terminal et contrôler `python3 --version` et `python3 -m pip --version`.

![Capture 24 - Introduction de l'installateur officiel Python pour macOS](https://docs.python.org/3.15/_images/mac_installer_01_introduction.png)

*Capture 24 - Écran d'introduction de l'installateur `.pkg` Python sous macOS. [Source : documentation officielle Python](https://docs.python.org/3.15/using/mac.html).*

![Capture 25 - Choisir l'installation standard de Python sous macOS](https://docs.python.org/3.15/_images/mac_installer_04_installation_type.png)

*Capture 25 - Choix de l'installation standard avant l'installation de Python. [Source : documentation officielle Python](https://docs.python.org/3.15/using/mac.html).*

**Attention :** le Mac peut posséder un `python3` fourni par Apple ou Xcode. **Ne pas supprimer ni remplacer** ces fichiers système. Vérifier le Python réellement exécuté :

```bash
command -v python3
python3 --version
python3 -m pip --version
```

**Résultat attendu :** Python 3 prêt pour MarketPulse. **Si échec :** vérifier le PATH, le fichier `.pkg` installé et la compatibilité macOS. **Preuve :** `python3 --version` et chemin d'interpréteur non sensible.

#### 03.2.4. Installer l'extension Python et valider les outils sur Mac

Ouvrir VS Code, `Cmd+Shift+X`, rechercher **Python** par **Microsoft**, l'installer puis sélectionner l'interpréteur avec **Python: Select Interpreter**. L'extension ne remplace pas l'installation `.pkg`.

**macOS / Terminal zsh :**
```bash
sw_vers
uname -m
command -v git
git --version
command -v python3
python3 --version
python3 -m pip --version
command -v code || true
code --version
```

**Résultat attendu :** VS Code, Git et Python répondent. Si `code` est introuvable, utiliser **File > Open Folder** ou réinstaller la commande shell depuis la palette VS Code, puis rouvrir Terminal.

#### 03.2.5. OPTIONAL - Installer par ligne de commande macOS

**Uniquement si Homebrew est déjà installé et autorisé.** Homebrew est un gestionnaire de paquets distinct ; il n'est pas nécessaire pour réussir le niveau CORE. Ne pas coller aveuglément une commande d'installation provenant d'un blog.

```bash
# Vérifier que Homebrew est déjà disponible
brew --version

# Installer les trois outils
brew install git
brew install python
brew install --cask visual-studio-code

# Vérifier les versions
git --version
python3 --version
code --version
```

Autre option officielle Apple pour Git, qui lance **un assistant graphique** plutôt qu'une installation silencieuse :

```bash
xcode-select --install
```

Si Homebrew est absent, conserver le parcours graphique décrit plus haut. Une installation Python via Homebrew et une installation via `python.org` peuvent coexister, mais il faudra vérifier quel exécutable est utilisé (`command -v python3`).

### 03.2.6. Ce que l'on doit retenir de l'installation

- **Télécharger les logiciels sur le bon site** et sélectionner le bon OS / processeur.
- **Identifier les fichiers reçus** : VS Code Windows `.exe`, Git Windows `.exe`, Python install manager Windows `.msix`, VS Code macOS `.dmg`, Python macOS `.pkg`.
- **Git sous macOS est l'exception** : privilégier l'assistant Apple/Xcode Command Line Tools ou Homebrew ; ne pas chercher un ancien installeur `.dmg` non maintenu.
- **Installer l'extension Python de Microsoft** après l'installation de VS Code et de l'interpréteur.
- **Vérifier chaque installation dans un nouveau terminal**. Une icône dans le menu Démarrer/Applications n'est pas une preuve suffisante de disponibilité en ligne de commande.
- **En cas de blocage de droits, revenir à Codespaces**, sans créer de serveur payant.



### 03.3. Cloner le dépôt pédagogique sur le poste local

![Capture réelle 05 - Copier l'URL HTTPS ou SSH du dépôt GitHub depuis le menu Code.](https://docs.github.com/assets/cb-60499/images/help/repository/https-url-clone-cli.png)

*Capture réelle 05 - Copier l'URL HTTPS ou SSH du dépôt GitHub depuis le menu Code. [Source : GitHub Docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository).*


**IMPORTANT :** utiliser **l'URL exacte du dépôt indiqué par l'enseignant**. Un dépôt privé nécessite des droits ; un dépôt public peut être cloné sans authentification.

**WINDOWS / GIT BASH ou MACOS / TERMINAL** :

```bash
mkdir -p ~/workspace/esilv-if5
cd ~/workspace/esilv-if5
git clone https://github.com/OWNER/DEPOT_AUTORISE.git
cd DEPOT_AUTORISE
git status
git remote -v
code .
```

Remplacer `OWNER` et `DEPOT_AUTORISE` : ce sont des exemples, pas des noms de dépôts à exécuter. Ne pas copier un dossier Git depuis un Codespace en prétendant l'avoir cloné localement : le but est de comprendre le rôle de `git clone`.

**Résultat attendu :** dossier local contenant `.git` et les fichiers du dépôt, VS Code ouvert sur ce dossier. **Dépannage :** « Repository not found » = URL erronée ou absence de droit ; « destination path already exists » = dossier déjà présent ; `code: command not found` = ouverture graphique ou configuration du PATH. **Preuve :** VS Code + `git remote -v` + `git status`.

### 03.4. Tableau de correspondance des terminaux

| Objectif | Codespaces (Linux) | Windows Git Bash | Windows PowerShell | macOS zsh |
| --- | --- | --- | --- | --- |
| Dossier courant | `pwd` | `pwd` | `Get-Location` | `pwd` |
| Liste des fichiers | `ls -la` | `ls -la` | `Get-ChildItem -Force` | `ls -la` |
| Version Python | `python3 --version` | `python --version` | `py --version` | `python3 --version` |
| Créer `.venv` | `python3 -m venv .venv` | `python -m venv .venv` | `py -m venv .venv` | `python3 -m venv .venv` |
| Activer `.venv` | `source .venv/bin/activate` | `source .venv/Scripts/activate` | `.\.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |
| Afficher Git | `git --version` | `git --version` | `git --version` | `git --version` |

Si le terminal Windows affiche **Git Bash**, ne collez pas une commande PowerShell d'activation `.ps1`. L'erreur inverse se produit aussi.

## 04. Configurer Git : nom, e-mail, branches et dépôt distant (CORE)

### 04.1. L'identité Git n'est pas le compte GitHub

- `git config user.name` définit le nom de l'auteur des commits.
- `git config user.email` définit l'e-mail associé aux commits.
- Le **username GitHub** sert à se connecter au service et à accéder à des dépôts.
- Un **token HTTPS** ou une **clé SSH** sert à authentifier les opérations Git réseau.
- Une branche (`feature/...`) organise le travail sans modifier `main` directement.

**Machine :** terminal du Codespace ou terminal local, selon le parcours réellement utilisé. La configuration `--global` s'applique **à cet environnement**, pas automatiquement à tous les autres.

```bash
git config --global user.name "Prenom Nom"
git config --global user.email "adresse-gh-ou-noreply@example.com"
git config --global init.defaultBranch main
git config --global --list --show-origin
```

Remplacer les exemples avec une identité adaptée. Sur un ordinateur partagé, privilégier la configuration **locale au dépôt** et respecter les consignes informatiques. Un e-mail GitHub `noreply` peut protéger l'adresse personnelle publique.

### 04.2. Diagnostiquer le dépôt actif

![Capture réelle 06 - Vue Source Control de VS Code pour inspecter les modifications et leurs différences.](https://code.visualstudio.com/assets/docs/sourcecontrol/overview/overview.png)

*Capture réelle 06 - Vue Source Control de VS Code pour inspecter les modifications et leurs différences. [Source : Microsoft](https://code.visualstudio.com/docs/sourcecontrol/overview).*


```bash
git status
git branch --show-current
git remote -v
git log -1 --oneline
```

`init.defaultBranch main` concerne la branche créée par de futurs `git init` ; cette option **ne renomme pas** une branche existante. `origin` est un alias de dépôt distant, pas une branche.

### 04.3. Mini-cas en branche de test

![Capture réelle 07 - Préparer des fichiers modifiés dans l'interface Source Control avant de créer un commit.](https://docs.github.com/assets/cb-33843/images/help/codespaces/codespaces-commit-stage.png)

*Capture réelle 07 - Préparer des fichiers modifiés dans l'interface Source Control avant de créer un commit. [Source : GitHub Docs](https://docs.github.com/en/codespaces/quickstart).*


Dans un dépôt d'exercice autorisé :

```bash
git switch -c feature/if5-tooling-check
mkdir -p labs/environment
printf 'Environnement IF5 valide\n' > labs/environment/check.txt
git add labs/environment/check.txt
git commit -m "test: check local development tools"
git log -1 --oneline
git status
```

Si la branche existe déjà, choisir un nom unique ; ne pas écraser le travail précédent. Le commit reste **local** tant qu'aucun `git push` ne l'a publié. Dans Codespaces, il existe dans l'environnement du Codespace jusqu'à publication.

**Résultat attendu :** un commit identifié par un hash et une branche `feature/...`. **Dépannage :** erreur identité = vérifier `git config --list` ; `not a git repository` = ouvrir le dossier cloné. **Preuve :** hash du commit, branche active, `git status`.

## 05. Se connecter à GitHub via HTTPS et token (CORE)

### 05.1. Ce qui se passe lors d'un `git push`

Une URL de dépôt HTTPS ressemble à `https://github.com/OWNER/REPOSITORY.git`. Pour lire un dépôt public, le token n'est pas nécessaire ; pour pousser, GitHub doit vérifier que l'utilisateur possède les droits d'écriture.

Le **mot de passe du compte GitHub n'est pas utilisé comme mot de passe Git HTTPS**. Selon la configuration, le navigateur et **Git Credential Manager (GCM)** peuvent gérer l'authentification sans afficher de demande de token. Si Git demande un mot de passe HTTPS, un token autorisé peut être fourni à cet emplacement.

### Schéma 03 - Authentification GitHub HTTPS ou SSH

```mermaid
flowchart TB
  A["Poste local - dépôt Git"] --> B{"Quel remote GitHub ?"}
  B -->|"HTTPS"| C["Git Credential Manager ou token limité"]
  B -->|"SSH"| D["Clé privée conservée sur le poste"]
  D --> E["Clé publique ajoutée aux paramètres GitHub"]
  C --> F["GitHub - droits vérifiés"]
  E --> F
  classDef secure fill:#F7F1F8,stroke:#6758A2,color:#1F293B
  class C,D,E,F secure
```

*Schéma original ESILV IF5 : un token et une clé SSH privée ne doivent jamais apparaître dans les captures ou le dépôt public.*


### 05.2. Démonstration du token (sur ordinateur personnel sécurisé)

![Capture réelle 08 - Exemple d'écran de permissions d'un token GitHub limité. Ne jamais afficher ni copier la valeur du token.](https://docs.digitsec.com/hc/article_attachments/49963182074004)

*Capture réelle 08 - Exemple d'écran de permissions d'un token GitHub limité. Ne jamais afficher ni copier la valeur du token. [Source : Documentation tierce S4](https://docs.digitsec.com/hc/en-us/articles/49963182075540-GitHub-Fine-grained-Personal-Access-Tokens).*


**Pourquoi ?** Comprendre l'autorisation HTTPS avant de comparer SSH.

**Machine :** navigateur GitHub personnel et terminal local Windows/macOS ; ne pas faire cette démonstration avec un token réel projeté devant toute la classe.

1. Vérifier d'abord que le dépôt appartient bien à l'étudiant ou que son compte possède les permissions requises.
2. Dans GitHub, suivre **Settings > Developer settings > Personal access tokens**.
3. Préférer un **fine-grained token** à durée courte, limité au dépôt et aux permissions nécessaires, lorsque GitHub permet ce scénario.
4. **Ne jamais copier le token dans une URL, un script, un document, le terminal projeté ou une capture.**
5. Si un prompt Git interactif demande un mot de passe HTTPS, saisir le token de manière privée ; si GCM ouvre le navigateur, suivre GCM plutôt que forcer un token.
6. Après l'exercice, révoquer ou laisser expirer le token de démonstration.

**Limitation réelle :** les fine-grained PAT ne couvrent pas encore certains cas de dépôts où l'étudiant est collaborateur externe sur un dépôt personnel appartenant à un camarade. Dans ce cas, **SSH ou Git Credential Manager** est le chemin recommandé pour ce TD ; ne pas imposer un token classique à toute la promotion.

**Commande d'observation sans secret :**

```bash
git remote -v
git status
# Seulement sur une branche et un dépôt dont vous avez les droits :
git push -u origin feature/if5-tooling-check
```

**Résultat attendu :** push autorisé ou blocage expliqué par les permissions. **Dépannage :** 403 = droits manquants / mauvais compte / token insuffisant ; 404 = URL ou permissions ; prompt absent = possible authentification déjà gérée par GCM. **Preuve :** nom de branche visible sur GitHub, pas de secret.

**Référence officielle :** https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens

## 06. Passer à l'authentification GitHub par SSH (CORE)

### 06.1. La clé privée reste sur l'ordinateur

SSH repose sur une paire : **clé privée** (à conserver secrète sur le poste) et **clé publique** (à enregistrer dans GitHub). Le fait de configurer `user.email` pour Git n'établit **aucune** connexion SSH.

**WINDOWS / GIT BASH ou MACOS / TERMINAL** :

```bash
ls -la ~/.ssh
# Ne pas créer de nouvelle clé si cette clé dédiée existe déjà.
test -e ~/.ssh/id_ed25519_if5 && echo "Cle IF5 deja presente" || ssh-keygen -t ed25519 -C "if5-github" -f ~/.ssh/id_ed25519_if5
cat ~/.ssh/id_ed25519_if5.pub
```

**Résultat attendu :** une clé publique terminée par un commentaire de l'étudiant, sans divulgation de la clé privée. **Dépannage :** si `ssh-keygen` est introuvable, vérifier OpenSSH ; si le fichier existe, ne pas l'écraser. **Preuve :** existence du fichier `.pub` ou empreinte publique, jamais les octets de la clé privée.

### 06.2. Enregistrer la clé dans GitHub et tester

![Capture réelle 09 - Exemple d'écran d'ajout d'une clé SSH publique GitHub (capture tierce, interface à vérifier).](https://storage.googleapis.com/zenn-user-upload/9152cbfa061e-20221013.png)

*Capture réelle 09 - Exemple d'écran d'ajout d'une clé SSH publique GitHub (capture tierce, interface à vérifier). [Source : Zenn](https://zenn.dev/watakarinto/articles/0f03af0887a547).*


1. Dans GitHub : **Settings > SSH and GPG keys > New SSH key**.
2. Choisir **Authentication Key**, coller seulement le contenu de `id_ed25519_if5.pub`.
3. Dans `~/.ssh/config`, si cela n'interfère pas avec une autre configuration GitHub existante, ajouter :

```text
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_if5
  IdentitiesOnly yes
```

4. Comparer l'empreinte du serveur GitHub avec les empreintes **publiées officiellement** avant de l'approuver au premier accès.
5. Tester :

```bash
ssh -T git@github.com
```

Le message GitHub peut annoncer que l'authentification est réussie tout en précisant que GitHub ne fournit pas de shell distant. C'est normal. Un code de retour non nul ne signifie donc pas automatiquement que l'authentification a échoué.

**Important :** si une autre clé SSH est déjà utilisée pour GitHub, ne pas écraser `~/.ssh/config`. Créer un alias dédié (option avancée) ou garder la connexion HTTPS/GCM.

### 06.3. Passer un dépôt de HTTPS à SSH

**Sur le bon dépôt local, après validation de la clé :**

```bash
git remote -v
git remote set-url origin git@github.com:OWNER/REPOSITORY.git
git remote -v
git fetch origin
```

Remplacer OWNER/REPOSITORY par le dépôt réellement autorisé. Tester le push uniquement si la branche est prête et si l'étudiant est collaborateur :

```bash
git push -u origin feature/if5-tooling-check
```

**Résultat attendu :** `origin` commence par `git@github.com:` et le fetch/push autorisé fonctionne. **Dépannage :** `Permission denied (publickey)` = clé publique GitHub manquante / mauvais agent ou profil ; `Repository not found` = URL ou droits ; ne jamais désactiver la vérification des clés hôtes SSH globalement. **Preuve :** `git remote -v` et lien vers la branche (sans secret).

**Références :** https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account et https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection

## 07. Créer un environnement virtuel Python et valider l'exécution (CORE)

### 07.1. Pourquoi `.venv` ?

Un environnement virtuel Python permet d'installer les dépendances d'un projet sans mélanger toutes les bibliothèques de l'ordinateur. **Un `.venv` n'est pas une machine virtuelle.** Il contient un interpréteur et ses chemins de paquets ; il se recrée au besoin.

### 07.2. Créer et activer `.venv` selon le terminal

**Codespaces (Linux) ou macOS (zsh)** :

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip --version
```

**Windows / Git Bash :**

```bash
python -m venv .venv
source .venv/Scripts/activate
python --version
python -m pip --version
```

**Windows / PowerShell :**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip --version
```

Sous Windows, une stratégie PowerShell peut bloquer le script d'activation. Ne pas désactiver aveuglément une politique du PC de l'école : utiliser Git Bash, Codespaces, ou appeler directement `.\.venv\Scripts\python.exe` si l'exécution est autorisée.

**Résultat attendu :** un interpréteur situé dans `.venv` et une version Python 3. **Dépannage :** `No module named venv` dans Codespaces = image non équipée ; demander à l'enseignant ou utiliser une image adéquate ; erreur de chemin = vérifier le terminal et l'OS. **Preuve :** nom de l'interpréteur ou terminal indiquant `( .venv )`, sans chemin sensible.

### 07.3. Sélectionner l'interpréteur dans VS Code

![Capture réelle 10 - Choisir l'interpréteur Python du projet dans VS Code.](https://code.visualstudio.com/assets/docs/python/environments/selectedInterpreter.png)

*Capture réelle 10 - Choisir l'interpréteur Python du projet dans VS Code. [Source : Microsoft](https://code.visualstudio.com/docs/python/environments).*


1. Installer l'extension **Python (Microsoft)**.
2. Ouvrir le dossier racine du projet contenant `.venv`.
3. Exécuter `Python: Select Interpreter` depuis la palette de commandes.
4. Sélectionner le Python du projet `.venv`.
5. Ouvrir un nouveau terminal et vérifier `python --version` et `python -m pip --version`.

### 07.4. Créer un smoke test MarketPulse sans dépendances réseau

![Capture réelle 11 - Sortie d'un script Python dans le terminal VS Code (exemple Microsoft, pas une preuve MarketPulse).](https://code.visualstudio.com/assets/docs/python/tutorial/output-in-terminal.png)

*Capture réelle 11 - Sortie d'un script Python dans le terminal VS Code (exemple Microsoft, pas une preuve MarketPulse). [Source : Microsoft](https://code.visualstudio.com/docs/python/python-tutorial).*


Dans le dossier du dépôt pédagogique de test :

```python
# marketpulse_smoke.py - test hors ligne, données fictives
prices = {"asset": [100, 103, 105], "index": [100, 101, 102]}
for label, values in prices.items():
    evolution = (values[-1] / values[0] - 1) * 100
    print(f"{label}: {evolution:+.2f}%")
```

Exécuter avec l'interpréteur du `.venv` actif :

```bash
python marketpulse_smoke.py
```

**Résultat attendu :** `asset: +5.00%` puis `index: +2.00%`. Ce sont des valeurs fictives, pas des cours financiers. **Dépannage :** `python: command not found` = activation ou commande Python différente ; erreur d'indentation = contrôler le fichier ; Python d'un autre projet = sélectionner l'interpréteur dans VS Code. **Preuve :** capture du script et de la sortie terminal.

### 07.5. Protéger les fichiers non versionnables

Créer `.gitignore` à la racine du dépôt :

```gitignore
.venv/
__pycache__/
*.py[cod]
.env
.env.*
!.env.example
.DS_Store
```

**Ne pas** ajouter de données personnelles, tokens, clés SSH ou `.env` à Git. Vérifier le contenu avant de faire un commit. Ne pas présumer qu'un `requirements.txt` existe ; s'il y a des dépendances réelles, les documenter proprement plus tard.

### 07.6. Premier commit de validation

```bash
git status
git add marketpulse_smoke.py .gitignore
git commit -m "test: validate Python local environment"
git log -1 --oneline
git status
```

Le push est possible si le dépôt est autorisé et l'authentification configurée. À ce stade, le critère essentiel est **script exécuté + commit identifiable** ; l'Issue, la PR et la review seront dans le TD GitHub collaboratif, non dans ce cours d'installation.

## 08. Démonstration collective : VPS Ubuntu avec VS Code Remote-SSH (DEMO)

**Ce chapitre est exécuté par l'enseignant uniquement. Aucun étudiant n'a besoin d'un compte cloud ni d'une carte bancaire.**

### Schéma 04 - Les deux connexions SSH à distinguer

```mermaid
flowchart TB
  A["Ordinateur enseignant"]
  A -->|"ssh utilisateur@serveur"| B["VPS Ubuntu - ouverture de session Linux"]
  A -->|"ssh -T git@github.com"| C["GitHub - authentification Git"]
  classDef srv fill:#FFF6F9,stroke:#CF1152,color:#1F293B
  classDef git fill:#F7F1F8,stroke:#6758A2,color:#1F293B
  class B srv
  class C git
```

*Schéma original ESILV IF5 : SSH vers un serveur donne accès à un système Linux ; SSH vers GitHub authentifie les opérations Git.*


### 08.1. Préparer le VPS avant le cours

Le professeur provisionne sur le fournisseur choisi une VM Ubuntu compatible, consulte les coûts et quotas réels, configure son pare-feu, ajoute **son** utilisateur non-root et une clé SSH dédiée. Il vérifie l'accès depuis un ordinateur externe, installe Python 3, Git et `python3-venv`, puis teste VS Code Remote-SSH. Aucune clé privée n'est distribuée aux étudiants.

**Ubuntu dans le VPS (sur compte préparé et autorisé) :**

```bash
whoami
hostname
cat /etc/os-release
python3 --version
git --version
pwd
```

### 08.2. Démonstration SSH depuis le poste du professeur

![Capture réelle 13 - Saisir une cible SSH de type utilisateur@serveur dans VS Code (démo enseignant).](https://code.visualstudio.com/assets/docs/remote/ssh/ssh-user@box.png)

*Capture réelle 13 - Saisir une cible SSH de type utilisateur@serveur dans VS Code (démo enseignant). [Source : Microsoft](https://code.visualstudio.com/docs/remote/ssh).*


**Poste enseignant, macOS Terminal ou Windows PowerShell :**

```text
ssh -i CHEMIN_CLE_PRIVEE utilisateur@IP_OU_DNS_DU_VPS
```

Cette ligne est un **gabarit** à compléter, pas une commande que les étudiants doivent copier. La paire SSH ici sert à ouvrir **un système Linux**, tandis que `ssh -T git@github.com` authentifie une opération **sur GitHub**. Les identités et permissions sont distinctes.

### 08.3. VS Code Remote-SSH en démonstration

![Capture réelle 12 - Indicateur de connexion Remote-SSH dans la barre d'état VS Code.](https://code.visualstudio.com/assets/docs/remote/ssh/ssh-statusbar.png)

*Capture réelle 12 - Indicateur de connexion Remote-SSH dans la barre d'état VS Code. [Source : Microsoft](https://code.visualstudio.com/docs/remote/ssh).*


1. Installer l'extension officielle **Remote - SSH** dans VS Code enseignant.
2. S'assurer que la commande SSH réussit depuis le terminal du poste enseignant.
3. Choisir `Remote-SSH: Connect to Host` et sélectionner le VPS configuré.
4. Ouvrir un dossier de démonstration, lancer `hostname`, `python3 --version` et un script Python.
5. Montrer que VS Code s'affiche **sur le PC**, mais que le programme s'exécute **sur le serveur distant**.

### 08.4. Sécurité et clôture de la démonstration

Ne pas afficher les clés privées, tokens, journaux contenant des secrets ou données personnelles. Fermer la session SSH, supprimer les ressources cloud utilisées pour la démo si elles sont temporaires et vérifier explicitement les coûts encore actifs. **Arrêter un VPS ne signifie pas toujours arrêter sa facturation**.

**Résultat attendu :** comparaison claire entre machine locale, Codespace et VPS. **Dépannage :** démo de secours par captures ou enregistrement si le Wi-Fi ou SSH est indisponible. **Preuve :** diapositive « qui exécute Python ? » et sortie `hostname`, sans données sensibles.

**Référence :** https://code.visualstudio.com/docs/remote/ssh

## 09. Autres fournisseurs cloud : aller plus loin (ADVANCED, document distinct)

Ce chapitre donne uniquement la direction. Le tutoriel détaillé sera publié séparément, afin de ne pas surcharger le parcours CORE ni imposer du provisionnement cloud à des débutants.

| Fournisseur | Service VM habituel | Point de vigilance pédagogique |
| --- | --- | --- |
| DigitalOcean | Droplets | Vérifier crédits promotionnels, carte et coût total réel |
| Akamai Linode | Linodes | Tarifs, système et clé SSH |
| Hetzner | Cloud Servers | Quotas, facturation et destruction |
| IONOS | VPS | Conditions du contrat et administration |
| AWS | EC2 | IAM, Security Groups, clés, budgets |
| Microsoft Azure | Virtual Machines | Abonnement, NSG, coûts et droits |
| Google Cloud | Compute Engine | Régions, quotas, firewall, facturation |
| Oracle Cloud | Compute | Éligibilité Always Free, quotas et disponibilité |

**Contrat d'équivalence :** Ubuntu, utilisateur SSH, clé dédiée, adresse IP/DNS, CPU/RAM/disque, pare-feu, Git/Python, VS Code Remote-SSH, procédure de suppression et vérification de facturation.

**Document séparé :** `04_ESILV_IF5_GUIDE_AVANCE_VPS_CLOUD_REMOTE_SSH.md` (à rédiger). Le guide Multipass déjà créé reste une autre ressource facultative sur les VM locales, pas un prérequis pour les 32 étudiants.

## 10. Dépannage, sécurité, preuves et nettoyage (CORE)

### 10.1. Les erreurs les plus fréquentes

| Symptôme | Cause probable | Vérification | Action correcte |
| --- | --- | --- | --- |
| Codespace ne démarre pas | Quota, accès au dépôt, réseau | GitHub > Codespaces | Vérifier droits/quota ; réessayer ; basculer en local |
| `python` introuvable Windows | Python absent ou alias/PATH | `py --version`, `where.exe python` | Utiliser le lanceur valide ; réinstaller proprement si nécessaire |
| `python3` absent macOS | Python 3 absent/PATH | `command -v python3` | Installer Python 3 officiel |
| `git` introuvable | Installation/PATH | `git --version` | Installer Git, ouvrir un nouveau terminal |
| `code .` échoue | Commande shell non activée | `code --version` | Ouvrir VS Code graphiquement ou ajouter la commande de shell |
| `git clone` renvoie 404 | URL ou permissions | Adresse de dépôt dans le navigateur | Corriger l'URL et demander l'invitation adéquate |
| Commit impossible | `user.name` / `user.email` absents | `git config --list` | Configurer l'identité du bon environnement |
| `git push` renvoie 403 | Droits / mauvais compte/token | `git remote -v`, compte GitHub | Vérifier permissions, GCM ou SSH |
| `Permission denied (publickey)` | Clé GitHub non reconnue | `ssh -T git@github.com` | Ajouter la clé publique, vérifier agent/config |
| Erreur activation `.venv` | Shell ou chemin erroné | Terminal affiché / OS | Utiliser syntaxe correspondant à Git Bash, PowerShell ou zsh |
| `.venv` dans `git status` | `.gitignore` absent | `git status --short` | Ajouter `.venv/` à `.gitignore` avant commit |
| `not a git repository` | Dossier incorrect | `pwd`, `ls -la` | Ouvrir la racine du dépôt cloné |
| Projet modifié dans Codespace mais invisible localement | Dépôts non synchronisés | Branche / hash / `git status` | Commit + push, puis pull sur l'autre environnement |

### 10.2. Les preuves attendues

Chaque étudiant complète un **rapport de validation**. Une case n'est « Validée » que si une manipulation a effectivement fonctionné sur son poste ou Codespace.

| Code | Test | Preuve non sensible | État |
| --- | --- | --- | --- |
| IF5-ENV-01 | Environnement identifié | Codespace ou Windows/macOS + terminal | À tester |
| IF5-ENV-02 | Python disponible | Version Python 3 | À tester |
| IF5-ENV-03 | Git disponible | Version Git | À tester |
| IF5-ENV-04 | Dépôt correct | `git remote -v` | À tester |
| IF5-ENV-05 | Identité Git configurée | Nom/e-mail masqué au besoin | À tester |
| IF5-ENV-06 | HTTPS compris / GCM ou token utilisé si nécessaire | Branche sur GitHub, aucun secret | À tester |
| IF5-ENV-07 | SSH GitHub validé | Message d'authentification | À tester |
| IF5-ENV-08 | `.venv` activé | Python de l'environnement | À tester |
| IF5-ENV-09 | Script exécuté | `asset: +5.00%`, `index: +2.00%` | À tester |
| IF5-ENV-10 | Commit créé | Branche + hash | À tester |
| IF5-ENV-11 | Codespace arrêté | État Stopped si concerné | À tester |

**États autorisés :** proposé, à tester, en cours, validé, échec, non applicable. Les preuves devront être datées, sans inventer de résultats.

### 10.3. Questionnaire étudiant à renseigner

- Identifiant IF5 ou équipe (sans donnée personnelle inutile) :
- Parcours principal : Codespaces / Windows local / macOS local :
- Éditeur : VS Code web / VS Code desktop :
- Terminal : Linux Bash / Git Bash / PowerShell / zsh :
- Version Python :
- Version Git :
- URL du dépôt GitHub autorisé :
- Branche et hash du commit de test :
- `.venv` fonctionne : oui / non :
- Authentification HTTPS comprise / utilisée :
- SSH GitHub testé : oui / non / non applicable :
- Blocage exact et correction tentée :
- Preuve :
- Prochaine action :
- Je confirme n'avoir partagé aucun token ni clé privée : oui / non :

### 10.4. Règles de nettoyage

- **Codespaces :** arrêter après la séance ; supprimer seulement après avoir sauvegardé ce qui doit l'être ; consulter quotas et coûts.
- **VS Code local :** fermer l'éditeur n'efface pas les fichiers. Ne pas supprimer un dossier avant de vérifier ce qui a été commité et poussé.
- **`.venv` :** peut généralement être supprimé puis recréé ; ne doit pas être ajouté à Git.
- **Tokens de démonstration :** révoquer ceux qui ne sont plus nécessaires.
- **Clés SSH :** conserver la clé privée dans un endroit protégé et retirer de GitHub les clés inutilisées.
- **VPS enseignant :** s'assurer que les ressources temporaires sont supprimées et que les coûts sont contrôlés.

## Conduite de l'atelier (90 minutes)

| Temps | Contenu | Objectif / preuve |
| --- | --- | --- |
| 0-5 min | Modèle mental et choix Codespaces/local | Identifier le lieu d'exécution |
| 5-15 min | Codespaces | Ouvrir terminal, vérifier Python/Git |
| 15-35 min | VS Code local Windows/macOS | Diagnostiquer, installer si prêt, cloner |
| 35-55 min | Git, HTTPS/token et SSH | Configurer identité, comprendre/authentifier |
| 55-70 min | Python `.venv` et premier commit | Script fonctionnel, hash |
| 70-85 min | Démo VPS Ubuntu / Remote-SSH | Comprendre serveur distant et SSH |
| 85-90 min | Preuves et clôture | Remettre une fiche sans secret |

**Condition de réalisme :** les 20 minutes « VS Code local » supposent les installateurs pré-téléchargés et des postes autorisés. En cas de blocage Windows, préserver le niveau CORE en continuant avec Codespaces ; ne pas consommer tout le TD à modifier le poste informatique. Les Issues, Pull Requests, reviews et merges ne sont pas des objectifs de cette séance, mais du TD collaboratif suivant.

## Préparation de la séance par l'enseignant

1. Préparer les liens GitHub des dépôts pédagogiques et les droits d'accès, sans créer un fork du dépôt final MarketPulse.
2. Tester un compte GitHub et Codespaces avec le dépôt exact de cours ; vérifier les quotas applicables.
3. Tester Windows 11 + Git Bash + VS Code + Git + Python ; noter les erreurs du script `refresh` rencontrées lors de la séance précédente.
4. Tester macOS Apple Silicon + VS Code + Git + Python, sans présumer de la version Python du système.
5. Préparer un mini dépôt d'exercice sur lequel il est permis d'effectuer une branche et un commit.
6. Préparer la démonstration HTTPS/token sur un compte personnel de démonstration, hors affichage du secret, puis SSH via clé publique.
7. Préparer et tester le VPS Ubuntu avant le TD ; avoir une capture de secours en cas d'incident réseau.
8. Distribuer la matrice de commandes selon le terminal, une fiche de preuve et la checklist de sécurité.
9. Distinguer « proposé », « testé par l'enseignant » et « validé par chaque étudiant ».

## Sources officielles utiles et maintenance

- GitHub Codespaces - Quickstart : https://docs.github.com/en/codespaces/quickstart
- GitHub Codespaces - créer un Codespace : https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository
- GitHub Codespaces - arrêter : https://docs.github.com/en/codespaces/developing-in-a-codespace/stopping-and-starting-a-codespace
- GitHub Codespaces - quotas et coûts : https://docs.github.com/en/billing/concepts/product-billing/github-codespaces
- Visual Studio Code - Windows : https://code.visualstudio.com/docs/setup/windows
- Visual Studio Code - macOS : https://code.visualstudio.com/docs/setup/mac
- Visual Studio Code - Python et interpréteurs : https://code.visualstudio.com/docs/python/environments
- Visual Studio Code - Remote SSH (DEMO) : https://code.visualstudio.com/docs/remote/ssh
- Git for Windows : https://git-scm.com/downloads/win
- Python Windows : https://www.python.org/downloads/windows/
- Python macOS : https://www.python.org/downloads/macos/
- GitHub - Personal access tokens : https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- GitHub - vérifier une clé SSH : https://docs.github.com/en/authentication/connecting-to-github-with-ssh/checking-for-existing-ssh-keys
- GitHub - ajouter une clé SSH : https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account
- GitHub - tester SSH : https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection

**Statut de ce document :** contenu préparé et sources officielles consultées au 9 décembre 2026 ; les commandes décrivent les tests à mener, sans affirmer qu'ils ont été exécutés sur les 32 postes. Les interfaces des fournisseurs peuvent évoluer. Les comptes cloud, Multipass et les VM individuelles ne sont pas des prérequis pour ce guide principal.
