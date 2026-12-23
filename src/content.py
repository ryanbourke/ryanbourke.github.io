# -*- coding: utf-8 -*-
"""All site copy, EN + FR. Edit text here, then run `python3 src/build.py`."""

SITE_URL = "https://ryanbourke.github.io"
NAME = "Ryan Bourke"
EMAIL = "ryanbalbourke@gmail.com"

# Order = order in the banner and on the Services page.
SERVICES = [
    {
        "slug": {"en": "recording", "fr": "enregistrement"},
        "name": {"en": "Recording", "fr": "Enregistrement"},
        "body": {
            "en": [
                "My recording work centres on overdubs for the moment: vocals, guitars, bass, keys, percussion, sound design, and other instrumentation, layered onto existing tracks or built up song by song. It’s focused, intimate work where we can take the time to get the right performance and the right sound.",
                "I can record out of my own space or a space of your choosing. Every project is a little different, so recording is quoted case by case. Tell me about the songs, what’s already been tracked, and what you’re hearing in your head, and we’ll figure out the right approach together.",
            ],
            "fr": [
                "Pour l’instant, mon travail d’enregistrement est centré sur les overdubs : voix, guitares, basse, claviers, percussions, conception sonore et autres instruments, ajoutés à des pistes existantes ou construits chanson par chanson. C’est un travail concentré et intime, où l’on peut prendre le temps d’aller chercher la bonne performance et le bon son.",
                "Je peux enregistrer dans mon propre espace ou dans un lieu de votre choix. Chaque projet est un peu différent, alors l’enregistrement est évalué au cas par cas. Parlez-moi des chansons, de ce qui a déjà été enregistré et de ce que vous entendez dans votre tête, et on trouvera ensemble la bonne approche.",
            ],
        },
    },
    {
        "slug": {"en": "production", "fr": "realisation"},
        "name": {"en": "Production", "fr": "Réalisation"},
        "body": {
            "en": [
                "Production looks different on every record. Sometimes it’s hands-on: shaping arrangements, tightening song structures, choosing sounds and instrumentation, and helping you land the take that feels right. Other times, it’s simply being a second set of ears and keeping the big picture in focus.",
                "However involved you’d like me to be, my job is to help steer your project towards becoming the version of what it already is, not to turn it into something it’s not.",
            ],
            "fr": [
                "La réalisation prend une forme différente sur chaque album. Parfois, c’est un travail très concret : façonner les arrangements, resserrer la structure des chansons, choisir les sons et l’instrumentation, et vous aider à décrocher la prise qui sonne juste. D’autres fois, il s’agit simplement d’être une deuxième paire d’oreilles et de garder la vue d’ensemble.",
                "Peu importe à quel point vous souhaitez que je m’implique, mon rôle est d’aider votre projet à devenir la meilleure version de ce qu’il est déjà, pas de le transformer en quelque chose qu’il n’est pas.",
            ],
        },
    },
    {
        "slug": {"en": "mixing", "fr": "mixage"},
        "name": {"en": "Mixing", "fr": "Mixage"},
        "body": {
            "en": [
                "Mixing is my absolute favourite part of the process. My goal is to get your songs sounding the way you imagine them. References are always welcome. If there’s a record, a playlist, a song, or even one moment in a song whose sound you love, send it my way. It’s the fastest way for us to speak the same language.",
                "I mix remotely from my home studio. Quotes are set song by song, depending on the track count, editing requirements, and overall scope. Every mix includes three rounds of revisions, with additional revisions billed at a fixed rate.",
            ],
            "fr": [
                "Le mixage est de loin ma partie préférée du processus. Mon but est que vos chansons sonnent comme vous les imaginez. Les références sont toujours les bienvenues. S’il y a un album, une liste de lecture, une chanson ou même un seul moment dans une chanson dont vous aimez le son, envoyez-le-moi. C’est le moyen le plus rapide de parler le même langage.",
                "Je mixe à distance depuis mon studio maison. Les soumissions sont établies chanson par chanson, selon le nombre de pistes, le montage requis et l’ampleur du projet. Chaque mix comprend trois séries de révisions ; les révisions supplémentaires sont facturées à un tarif fixe.",
            ],
        },
    },
    {
        "slug": {"en": "mastering", "fr": "matricage"},
        "name": {"en": "Mastering", "fr": "Matriçage"},
        "body": {
            "en": [
                "Mastering is the final polish before release: balancing your songs so the record flows as a whole and translates across all platforms and speakers. I’m happy to master mixes from other engineers too. Stem mastering is also available if you’d like a little more flexibility than a stereo mix allows.",
            ],
            "fr": [
                "Le matriçage (mastering) est la dernière touche avant la sortie : équilibrer vos chansons pour que l’album coule comme un tout et sonne bien sur toutes les plateformes et tous les haut-parleurs. Je matrice volontiers des mix faits par d’autres ingénieurs. Le matriçage par stems est aussi offert si vous voulez un peu plus de flexibilité qu’un mix stéréo.",
            ],
        },
    },
    {
        "slug": {"en": "sound-editing", "fr": "montage-sonore"},
        "name": {"en": "Sound Editing", "fr": "Montage sonore"},
        "body": {
            "en": [
                "Editing is the detail work nobody should notice, and that’s the point. This includes comping takes, tightening timing, tuning, cleaning up unwanted artifacts and clicks, and preparing sessions for mixing.",
                "Available as a standalone service or as part of any project above. I also offer podcast, dialogue, and post-production editing.",
            ],
            "fr": [
                "Le montage, c’est le travail de détail que personne ne devrait remarquer, et c’est justement le but. Cela comprend la compilation des prises, le resserrement du timing, la justesse, le nettoyage des artefacts et des clics indésirables, et la préparation des sessions pour le mixage.",
                "Offert comme service indépendant ou dans le cadre de n’importe quel projet ci-dessus. J’offre aussi le montage de balados, de dialogues et de postproduction.",
            ],
        },
    },
]

T = {
    "en": {
        "lang": "en", "locale": "en_CA", "other": "fr", "other_label": "FR", "other_name": "Français",
        "role": "Audio engineer — recording, production, mixing, mastering & sound editing",
        "nav_services": "Services", "nav_about": "About me", "nav_contact": "Contact",
        "theme_label": "Switch light / dark mode",
        "home_title": "Ryan Bourke — Recording, Production, Mixing & Mastering",
        "home_desc": "Ryan Bourke is an audio engineer offering recording, production, mixing, mastering and sound editing. Selected records and credits.",
        "home_h1": "Selected records",
        "tile_hint": "Tap a cover for details",
        "services_title": "Services — Ryan Bourke",
        "services_desc": "Recording, production, mixing, mastering and sound editing with Ryan Bourke. Remote mixing from a home studio, quotes song by song.",
        "services_h1": "Services",
        "services_intro": "At the end of the day, it’s your music. You bring the vision; I’m here to help bring it to life. The records I’ve had the pleasure of being a part of have all been built on trust, honest communication, openness, and everyone hearing the same thing at the finish line. That’s what I aim to bring to every project, big or small.",
        "about_title": "About me — Ryan Bourke",
        "about_desc": "About Ryan Bourke, audio engineer: recording, production, mixing, mastering and sound editing.",
        "about_h1": "About me",
        "about_body": [
            "I’m Ryan Bourke, an audio engineer working across recording, production, mixing, mastering and sound editing.",
            "[Bio to come — placeholder text.]",
        ],
        "talk_h": "Let’s talk",
        "talk_body": "Every great record starts with a conversation. Tell me about your project, what you’re hearing, and where you’d like it to go. I’d love to help get it there.",
        "mail_label": "Email Ryan",
        "banner_label": "Services",
        "skip": "Skip to content",
        "notfound_title": "Page not found — Ryan Bourke",
        "notfound_h1": "Page not found",
        "notfound_body": "That page doesn’t exist.",
        "notfound_link": "Back to the home page",
        "role_label": "Role",
        "film_h": "Film", "film_label": "Film", "film_alt": "film poster",
    },
    "fr": {
        "lang": "fr", "locale": "fr_CA", "other": "en", "other_label": "EN", "other_name": "English",
        "role": "Ingénieur du son — enregistrement, réalisation, mixage, matriçage et montage sonore",
        "nav_services": "Services", "nav_about": "À propos", "nav_contact": "Contact",
        "theme_label": "Basculer en mode clair / sombre",
        "home_title": "Ryan Bourke — Enregistrement, réalisation, mixage et matriçage",
        "home_desc": "Ryan Bourke est ingénieur du son : enregistrement, réalisation, mixage, matriçage et montage sonore. Albums et crédits choisis.",
        "home_h1": "Albums choisis",
        "tile_hint": "Touchez une pochette pour les détails",
        "services_title": "Services — Ryan Bourke",
        "services_desc": "Enregistrement, réalisation, mixage, matriçage et montage sonore avec Ryan Bourke. Mixage à distance depuis un studio maison, soumissions chanson par chanson.",
        "services_h1": "Services",
        "services_intro": "Au bout du compte, c’est votre musique. Vous apportez la vision ; je suis là pour vous aider à lui donner vie. Les albums auxquels j’ai eu le plaisir de participer reposent tous sur la confiance, une communication honnête, l’ouverture, et le fait que tout le monde entende la même chose à la ligne d’arrivée. C’est ce que je souhaite apporter à chaque projet, petit ou grand.",
        "about_title": "À propos — Ryan Bourke",
        "about_desc": "À propos de Ryan Bourke, ingénieur du son : enregistrement, réalisation, mixage, matriçage et montage sonore.",
        "about_h1": "À propos",
        "about_body": [
            "Je suis Ryan Bourke, ingénieur du son en enregistrement, réalisation, mixage, matriçage et montage sonore.",
            "[Biographie à venir — texte provisoire.]",
        ],
        "talk_h": "Parlons-en",
        "talk_body": "Tout grand album commence par une conversation. Parlez-moi de votre projet, de ce que vous entendez et de la direction que vous aimeriez prendre. J’aimerais beaucoup vous aider à y arriver.",
        "mail_label": "Écrire à Ryan",
        "banner_label": "Services",
        "skip": "Aller au contenu",
        "notfound_title": "Page introuvable — Ryan Bourke",
        "notfound_h1": "Page introuvable",
        "notfound_body": "Cette page n’existe pas.",
        "notfound_link": "Retour à l’accueil",
        "role_label": "Rôle",
        "film_h": "Cinéma", "film_label": "Film", "film_alt": "affiche du film",
    },
}
