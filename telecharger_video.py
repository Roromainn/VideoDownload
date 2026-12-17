#!/usr/bin/env python3
"""
Télécharge une vidéo à partir d'un lien web (YouTube, Twitter/X, TikTok,
Instagram, Reddit, Vimeo, pages avec lecteur intégré, liens directs .mp4, etc.).
Repose sur yt-dlp, qui supporte des milliers de sites.

Installation :
    pip install -U yt-dlp
    + ffmpeg installé (pour fusionner vidéo + audio) :
        Windows : winget install ffmpeg
        macOS   : brew install ffmpeg
        Linux   : sudo apt install ffmpeg

Utilisation :
    python telecharger_video.py "https://..."
    python telecharger_video.py "https://..." -o ~/Videos
    python telecharger_video.py "https://..." --audio          # MP3 seulement
    python telecharger_video.py "https://..." -q 720           # max 720p
    python telecharger_video.py liste.txt                      # un lien par ligne
"""

import argparse
import sys
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    sys.exit("yt-dlp n'est pas installé. Lance : pip install -U yt-dlp")


def construire_options(dossier: Path, audio: bool, qualite: int | None, cookies: str | None) -> dict:
    opts = {
        "outtmpl": str(dossier / "%(title|video).150B [%(id)s].%(ext)s"),
        "noplaylist": True,          # une seule vidéo, pas toute la playlist
        "retries": 10,
        "fragment_retries": 10,
        "continuedl": True,          # reprend un téléchargement interrompu
        "concurrent_fragment_downloads": 16,  # télécharge 16 fragments en parallèle
        "restrictfilenames": False,
        "windowsfilenames": True,    # noms de fichiers valides partout
        "quiet": False,
        "no_warnings": False,
    }

    if audio:
        opts["format"] = "bestaudio/best"
        opts["postprocessors"] = [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }]
    else:
        if qualite:
            opts["format"] = (
                f"bestvideo[height<={qualite}]+bestaudio/best[height<={qualite}]/best"
            )
        else:
            opts["format"] = "bestvideo+bestaudio/best"
        opts["merge_output_format"] = "mp4"

    if cookies:
        # Utile pour les vidéos qui demandent d'être connecté
        # ex: "chrome", "firefox", "edge" -> lit les cookies du navigateur
        opts["cookiesfrombrowser"] = (cookies,)

    return opts


def lire_liens(entree: str) -> list[str]:
    chemin = Path(entree)
    if chemin.is_file():
        return [l.strip() for l in chemin.read_text(encoding="utf-8").splitlines()
                if l.strip() and not l.startswith("#")]
    return [entree]


def main() -> int:
    p = argparse.ArgumentParser(description="Télécharge une vidéo depuis un lien web.")
    p.add_argument("source", help="Lien de la vidéo, ou fichier .txt contenant un lien par ligne")
    p.add_argument("-o", "--dossier", default="telechargements", help="Dossier de sortie")
    p.add_argument("--audio", action="store_true", help="Extraire uniquement l'audio en MP3")
    p.add_argument("-q", "--qualite", type=int, help="Hauteur max en pixels (ex: 720, 1080)")
    p.add_argument("--cookies", metavar="NAVIGATEUR",
                   help="Utiliser les cookies d'un navigateur (chrome, firefox, edge...)")
    args = p.parse_args()

    dossier = Path(args.dossier).expanduser()
    dossier.mkdir(parents=True, exist_ok=True)

    liens = lire_liens(args.source)
    opts = construire_options(dossier, args.audio, args.qualite, args.cookies)

    echecs = 0
    with yt_dlp.YoutubeDL(opts) as ydl:
        for lien in liens:
            print(f"\n==> {lien}")
            try:
                ydl.download([lien])
            except yt_dlp.utils.DownloadError as e:
                echecs += 1
                print(f"[ERREUR] {e}", file=sys.stderr)

    if echecs:
        print(f"\n{echecs}/{len(liens)} téléchargement(s) en échec. "
              "Essaie : pip install -U yt-dlp (les sites changent souvent).")
        return 1

    print(f"\nTerminé. Fichiers dans : {dossier.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
