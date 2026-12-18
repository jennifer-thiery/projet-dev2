# Logiciel de gestion de tournoi de tennis de table – M. Delvaux

## Installation

###  1. Cloner le projet
```
git clone https://github.com/jennifer-thiery/projet-dev2.git
cd projet-dev2
```

### 2. Créer et activer un environnement virtuel
```
python -m venv .venv        # Créer .venv
.venv\Scripts\activate      # Activer venv : Windows
source .venv/bin/activate   # Activer venv : Linux / MacOs
```

### 3. Installer les dépendances
```
pip install -r requirements.txt
```

## Utilisation

Lancez le programme depuis la racine du projet :
```
python main.py
```

**Options :**
| Options courtes | Options longues | Description |
|:-----|:-----|:-----|
| `-g` | `--gui` | Lance l'interface graphique NiceGUI (par défaut). |
| `-t` | `--tui` | Lance l'interface terminal Textual. |
| `-d` | `--demo` | Lance le logiciel en mode démonstration. |