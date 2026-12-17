# telecharger\_video

Script Python en ligne de commande qui télécharge une vidéo à partir d'un lien web (YouTube, X/Twitter, TikTok, Instagram, Reddit, Vimeo, ok.ru, pages avec lecteur intégré, liens directs `.mp4`, etc.).

Il s'appuie sur [yt-dlp](https://github.com/yt-dlp/yt-dlp), qui prend en charge des milliers de sites.

## Fonctionnalités

* Téléchargement de n'importe quelle vidéo à partir de son URL
* Fusion automatique vidéo + audio en MP4
* Téléchargement parallèle des fragments (16 à la fois), bien plus rapide sur les flux HLS/DASH
* Reprise automatique d'un téléchargement interrompu
* Choix de la qualité maximale (720p, 1080p, etc.)
* Extraction audio seule en MP3
* Téléchargement de plusieurs liens depuis un fichier texte
* Utilisation des cookies du navigateur pour les vidéos qui demandent une connexion

## Prérequis

* Python 3.10 ou plus récent
* [ffmpeg](https://ffmpeg.org/) installé et accessible dans le `PATH`
* yt-dlp

### Installation

```bash
pip install -U yt-dlp
```

Installation de ffmpeg selon le système :

|Système|Commande|
|-|-|
|Windows|`winget install ffmpeg`|
|macOS|`brew install ffmpeg`|
|Debian / Ubuntu|`sudo apt install ffmpeg`|
|Fedora|`sudo dnf install ffmpeg` (nécessite [RPM Fusion](https://rpmfusion.org/))|

## Utilisation

```bash
python telecharger\_video.py "https://lien-de-la-video"
```

La vidéo est enregistrée en MP4 dans le dossier `telechargements/`.

### Options

|Option|Description|
|-|-|
|`-o`, `--dossier`|Dossier de sortie (par défaut : `telechargements`)|
|`-q`, `--qualite`|Hauteur maximale en pixels (ex. `720`, `1080`)|
|`--audio`|Extrait uniquement l'audio en MP3|
|`--cookies NAVIGATEUR`|Utilise les cookies d'un navigateur (`chrome`, `firefox`, `edge`...)|

### Exemples

```bash
# Dossier de sortie personnalisé
python telecharger\_video.py "https://..." -o \~/Videos

# Qualité limitée à 720p
python telecharger\_video.py "https://..." -q 720

# Audio seulement, en MP3
python telecharger\_video.py "https://..." --audio

# Vidéo qui demande d'être connecté
python telecharger\_video.py "https://..." --cookies firefox

# Plusieurs liens, un par ligne (les lignes commençant par # sont ignorées)
python telecharger\_video.py liens.txt
```

## Dépannage

**Un site ne fonctionne plus.** Les sites changent souvent leur fonctionnement. Mets d'abord yt-dlp à jour :

```bash
pip install -U yt-dlp
```

**Le téléchargement est lent.** Le script télécharge déjà 16 fragments en parallèle. Tu peux modifier la valeur de `concurrent\_fragment\_downloads` dans `construire\_options`. Si le serveur limite le débit globalement, il n'y a pas grand-chose à faire.

**La taille affichée change pendant le téléchargement.** Pour les flux en streaming, la taille totale est une estimation (préfixée par `\~`) qui se précise au fil des fragments.

**Le fichier est introuvable avec `ls` (Linux/macOS).** Si la page n'a pas de titre, le nom peut commencer par un point et être masqué. Utilise `ls -a` ou renomme le fichier avec `mv`.

**La vidéo saccade ou les sauts dans la vidéo sont lents.** Les vidéos issues de flux HLS ont peu d'images-clés. Active le décodage matériel dans ton lecteur (par exemple `mpv --hwdec=auto --hr-seek=no video.mp4`) ou réencode le fichier avec des images-clés fréquentes :

```bash
ffmpeg -i video.mp4 -c:v libx264 -crf 20 -preset veryfast -g 24 -c:a copy video\_seek.mp4
```

Le réencodage entraîne une légère perte de qualité : garde l'original.

## Avertissement

Ce script est destiné à un usage personnel. Respecte les conditions d'utilisation des sites et les droits d'auteur : ne télécharge que du contenu que tu as le droit de copier ou de conserver, et ne le redistribue pas sans autorisation.

## 

