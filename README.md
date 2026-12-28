# 🌭 Voice Not Hot Dog Assistant

Ce projet est un assistant virtuel intelligent capable de détecter si une image contient un hot dog ou non, et de répondre vocalement en utilisant une voix naturelle.

## 🚀 Fonctionnalités
- **Vision** : Utilise l'API d'inférence Hugging Face avec le modèle `julien-c/hotdog-not-hotdog`.
- **Voix** : Synthèse vocale haute qualité via **ElevenLabs** (modèle Multilingual v2).
- **Interface** : Application web interactive construite avec **Gradio**.

## 🛠️ Installation

1. Clonez ce répertoire.
2. Installez les dépendances :
   ```bash
   pip install -r requirements.txt
   ```
3. Configurez vos clés API dans un fichier `.env` :
   ```env
   HF_API_KEY=votre_cle_hugging_face
   ELEVENLABS_API_KEY=votre_cle_elevenlabs
   ```

## 💻 Utilisation
Lancez l'application avec :
```bash
python app.py
```
L'interface sera disponible sur `http://localhost:7860`.

## ☁️ Déploiement sur Hugging Face Spaces
1. Créez un nouveau Space sur Hugging Face (choisissez le SDK **Gradio**).
2. Uploadez les fichiers : `app.py`, `vision_module.py`, `voice_module.py`, et `requirements.txt`.
3. Allez dans les **Settings** de votre Space et ajoutez vos clés API (`HF_API_KEY` et `ELEVENLABS_API_KEY`) comme **Repository Secrets**.

## 📝 Structure du projet
- `app.py` : Point d'entrée de l'application et interface Gradio.
- `vision_module.py` : Gestion de la détection d'image via Hugging Face.
- `voice_module.py` : Gestion de la synthèse vocale via ElevenLabs.
- `requirements.txt` : Liste des bibliothèques Python nécessaires.
- `.env` : Fichier de configuration des secrets (à ne pas partager).
