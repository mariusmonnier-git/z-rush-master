# Z Rush 🧟

**Jeu de déduction sociale multijoueur - Projet EPITA SUP**

## 📖 Description

Z Rush est un jeu de déduction sociale où 10 joueurs s'affrontent dans une forêt sombre. Les zombies tentent d'infecter les villageois pendant la nuit, tandis que le shérif et les villageois doivent identifier et éliminer les zombies pendant le jour.

## 🎮 Fonctionnalités

- **Multijoueur** : 10 joueurs en simultané
- **3 rôles** : Zombies, Villageois, Shérif
- **Cycle jour/nuit** : 45s (nuit) + 60s (jour)
- **Vue en plongée** : Style cartoon horrifique
- **Déduction sociale** : Observation et stratégie

## 🚀 Installation

```bash
# Cloner le repository
git clone https://gitlab.com/votre-username/zrush.git
cd zrush

# Installer les dépendances
pip install -r requirements.txt

# Lancer le serveur
python src/server/main.py

# Lancer le client (dans un autre terminal)
python src/client/main.py
```

## 🎯 Équipe

- **Loris** - Chef de projet & Game Design
- **Alban** - Responsable son et technique
- **Marius** - Développeur
- **Maxime** - Développeur

## 📝 Structure du projet

```
zrush/
├── src/
│   ├── client/      # Client Pygame
│   ├── server/      # Serveur de jeu
│   ├── common/      # Code partagé
│   └── utils/       # Utilitaires
├── assets/          # Images, sons, fonts
├── config/          # Configuration JSON
├── docs/            # Documentation
└── tests/           # Tests unitaires
```

## 🔧 Technologies

- **Python 3.11+**
- **Pygame** - Rendu graphique 2D
- **Socket** - Communication réseau
- **Threading** - Multijoueur

## 📄 License

MIT License - Projet étudiant EPITA SUP 2024
