# Baghchal (Tigers and Goats)

Nepal's traditional strategy board game Bagh-chal, playable in the browser.

**Play now:** https://schhidal.github.io/bagchal/

## Features

- Play against the computer as Goats or Tigers (Easy, Medium, Hard)
- Two players on one screen
- Online two-player mode with a room code (peer-to-peer, no account needed)
- On/Off Sound effects
- Play Background Music
- Use clocks (hide/show, auto-start, pause, stop)

## Rules

- 5x5 board, 4 tigers vs 20 goats.
- Goats are placed one per turn, then they move along the lines.
- Tigers step to a neighbouring point or jump over a goat to capture it.
- Tigers win with 5 captures. Goats win by trapping all tigers.

## Online play

1. One player clicks "Host online game" and shares the room code (host plays Goats).
2. The other player enters the code and clicks "Join" (guest plays Tigers).

## Files

- `index.html` - the browser version (HTML, CSS, JavaScript)
- `baghchal.py` - the desktop version (Python and Tkinter)

To run the desktop version:

    sudo apt install python3-tk
    python3 baghchal.py

## License

MIT

Copyright and Royalty Free Music from pixabay.com/music/
https://pixabay.com/music/world-nepal-nepali-himalayan-music-497309/
https://pixabay.com/music/folk-peaceful-music-605271/
