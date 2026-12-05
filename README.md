# Baghchal (बाघचाल) - Tigers and Goats

Nepal's traditional strategy board game Bagh-chal, playable in the browser. Works on phone and desktop, and can be installed as an app.

**Play now:** [https://schhidal.github.io/bagchal/](https://schhidal.github.io/bagchal/)

## Features

- Play against the computer as Goats or Tigers (Easy, Medium, Hard)
- Two players on one screen
- Online two-player mode with a room code (peer-to-peer, no account needed)
- Spectator mode: watch a live game with the room code
- In-game chat with an emoji picker (chat can be shown or hidden at any time)
- Optional voice and video calls between the two players
- Reset button and rematch, with automatic reconnect if the connection drops
- Rules in English and German, plus Google Translate for other languages
- Sound effects and background music (on/off, volume control)
- Game clocks (show/hide, start, stop, reset)
- Winning fireworks and a spoken announcement
- Installable as an app (PWA) on phone or computer
- Responsive layout: chat and rules appear beside the board on wide screens

## Rules

- 5x5 board, 4 tigers vs 20 goats. Tigers start on the corners and goats move first.
- Phase 1: goats are placed one per turn on any empty point. Placed goats cannot move yet.
- Phase 2: once all 20 goats are placed, goats also move one step along the lines.
- Tigers step to a neighbouring point or jump over a goat in a straight line into an empty point to capture it.
- Tigers win with 5 captures. Goats win by trapping all tigers so none can move.

## Online play

1. One player clicks "Online Game", then "Host online game", and shares the room code (host plays Goats).
2. The other player enters the code and clicks "Join" (guest plays Tigers).
3. Anyone else can enter the code and click "Watch" to follow the game as a spectator.
4. Use the chat, emojis, or voice/video buttons to talk during the game.

## Files

- `index.html` - the browser version (HTML, CSS, JavaScript)
- `manifest.json`, `sw.js`, `icon-192.png`, `icon-512.png` - app install and offline support
- `tiger.png`, `goat.png` - game pieces
- `baghchal.py` - the desktop version (Python and Tkinter)

To run the desktop version:

    sudo apt install python3-tk
    python3 baghchal.py

## License

Copyright (c) 2026 Sandip Chhidal. See the [LICENSE](LICENSE) file.

You may play and share the game freely. Copying, redistributing or reusing the code, images or music in other projects requires permission.

Third-party software remains under its own licence, e.g. [PeerJS](https://peerjs.com/) (MIT) and the Google Website Translator widget.

## Credits

Copyright and Royalty Free Music from pixabay.com/music/

- [https://pixabay.com/music/world-nepal-nepali-himalayan-music-497309/](https://pixabay.com/music/world-nepal-nepali-himalayan-music-497309/)
- [https://pixabay.com/music/folk-peaceful-music-605271/](https://pixabay.com/music/folk-peaceful-music-605271/)


> Dedicated to my love, Prena - made so we can play together, online adsfree. ❤️
