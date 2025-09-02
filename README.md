# SpotLofi

A minimal Spotify controller with retro vibes. Built for people who miss when music players were simple and looked cool.

## What it does

SpotLofi connects to your Spotify account and lets you control playback through a small desktop app. Inspired by old gaming consoles and vintage hardware.

It's basically a nostalgic wrapper around the Spotify API.

## Features

- Control Spotify playback (play/pause/skip)
- Search your library and start playing tracks
- Live album artwork with CRT monitor effects
- 18+ retro themes (Game Boy, synthwave, terminal green, etc.)
- Real-time progress tracking
- Compact 344x500 window that stays out of your way

## Themes

**Gaming Era**
- Game Boy Classic (that green screen look)
- Terminal Matrix (green text on black)
- Cyberpunk Neon (hot pink and cyan)

**Hardware Nostalgia** 
- Walkman Blue (Sony portable vibes)
- Aiwa Silver (boombox aesthetic) 
- Studio Monitor (pro audio gear)

**Atmospheric**
- Ocean Blue, Sunset Orange, Forest Earth, Desert Sand
- Vintage Amber (old computer monitors)
- Noir Crimson (film noir + red accents)

**And more - Golden Hour, Midnight Purple, Pastel Dream, Retro Synthwave...

## Setup

You'll need Python and a Spotify Developer account.

### Get Spotify API credentials

1. Go to https://developer.spotify.com/dashboard/
2. Create a new app
3. Grab your Client ID and Client Secret
4. Set redirect URI to `http://localhost:8888/callback`

### Install dependencies

```bash
pip install tkinter tkmacosx spotipy pillow requests python-dotenv numpy
```

### Create .env file

```
CLIENT_ID=your_client_id_here
CLIENT_SECRET=your_client_secret_here  
REDIRECT_URI=http://localhost:8888/callback
```

### Run it

```bash
python main.py
```

First time will open a browser window for Spotify authentication.

## Controls

- Gear icon (⚙) cycles through themes
- Search box + enter or search button to find tracks
- Standard playback controls (prev/play/next)
- Click any search result to start playing it

## How the CRT effects work

The `applyCRT.py` file processes album artwork to simulate old CRT monitors:

- **RGB separation**: Splits colour channels like a misaligned CRT
- **Scanlines**: Adds horizontal lines across the image  
- **Green phosphor**: Makes everything look like an old terminal
- **Contrast tweaks**: Mimics how CRT displays handled brightness

Two modes: `crt_green` for that classic terminal look, and `crt_rgb` for color separation effects.

## File structure

```
SpotLofi/
├── main.py          # Main app and Spotify integration
├── theme.py         # All the visual themes and colour management  
├── applyCRT.py      # Image processing for retro effects
├── .env             # Your API credentials
└── images/
    └── artwork.png  # Fallback image when no album art
```

The code is straightforward - `SpotifyController` handles the Spotify API stuff, `ThemeManager` deals with colours and styling, and the CRT functions process images.

## Customizing

Want to add your own theme? Edit the `themes` dictionary in `theme.py`. Each theme needs colours for backgrounds, text, buttons, etc.

The fonts are hardcoded but you can change them in the `setup_gui()` function. Currently uses:
- WarText Inverse (main text)
- ByteBounce (search results)
- New York Small (buttons)

## Troubleshooting

**Authentication fails**: Double-check your .env file has the right credentials

**"No active device"**: Open Spotify on your phone/computer first - the app needs an active device to control

**Search doesn't work**: Usually an internet/credentials issue

**Themes look broken**: Make sure all the font files are available on your system

## Why this exists

Modern music apps are cluttered. Spotify's desktop client is getting heavier every update. Sometimes you just want to play music without being sold podcasts or shown what your friends are listening to.

This strips it back to the basics with a coat of retro paint.

## Requirements

- Python 3.7+
- macOS (uses tkmacosx) 
- Spotify account (Premium recommended)
- Active internet connection

## License

MIT - do whatever you want with it.