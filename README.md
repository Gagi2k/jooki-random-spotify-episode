<div align="center">
  
# 🎧 jooki-random-spotify-episode
  
[![GitHub stars](https://img.shields.io/github/stars/Gagi2k/jooki-random-spotify-episode?style=for-the-badge)](https://github.com/Gagi2k/jooki-random-spotify-episode/stargazers) [![GitHub forks](https://img.shields.io/github/forks/Gagi2k/jooki-random-spotify-episode?style=for-the-badge)](https://github.com/Gagi2k/jooki-random-spotify-episode/network) [![GitHub issues](https://img.shields.io/github/issues/Gagi2k/jooki-random-spotify-episode?style=for-the-badge)](https://github.com/Gagi2k/jooki-random-spotify-episode/issues) [![GitHub license](https://img.shields.io/github/license/Gagi2k/jooki-random-spotify-episode?style=for-the-badge)](LICENSE)
</div>

**A Python script to create a Spotify playlist with a random album from a chosen artist.**

## 📖 Overview

This Python script leverages the Spotify API to select a random album from a specified artist and then saves that album as a new playlist.  This is useful in connection with a Jooki Kids Music Player to hear radio plays e.g. as bedtime story.

1. Assign a Jooki token to spotify playlist.
2. Let the script choose a random album from a chosen artist
3. Write the album to the selected spotify playlist
4. Enjoy a new bedtime story everyday

## 🚀 Quick Start

### Prerequisites

- Python 3.x
- A Spotify Developer account and app credentials.  You'll need your `client_id`, `client_secret`, and a valid `redirect_uri`.
- Install the required Python libraries:
  ```bash
  pip install spotipy
  ```

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Gagi2k/jooki-random-spotify-episode.git
   cd jooki-random-spotify-episode
   ```

2. **Configure the script:**
   Create a `config.json` file based on the `config.json.sample`:

   ```json
   {
     "client_id": "YOUR_SPOTIFY_CLIENT_ID",
     "client_secret": "YOUR_SPOTIFY_CLIENT_SECRET",
     "redirect_uri": "YOUR_SPOTIFY_REDIRECT_URI",
     "config": [
     {
     "name": "CONFIG_NAME", // Name to make management easier
     "artist_id": "SPOTIFY_ARTIST_ID",  // Spotify ID of the artist
     "playlist_id": "SPOTIFY_PLAYLIST_ID" //Spotify ID of the playlist to be filled.
     }
     ]
   }
   ```
   Replace placeholders with your actual Spotify credentials and desired artist ID.

3. **Run the script:**
   ```bash
   python main.py
   ```

   The script will then prompt you to authorize the application in your Spotify account.  After successful authentication, it will create a playlist with a random album from the specified artist.

## ⚙️ Configuration

The script uses a `config.json` file for configuration:

| Variable        | Description                                      | Required |
|-----------------|--------------------------------------------------|----------|
| `client_id`     | Your Spotify client ID                           | Yes      |
| `client_secret` | Your Spotify client secret                       | Yes      |
| `redirect_uri`  | Your Spotify redirect URI                        | Yes      |
| `name`          | The config name                                  | No       |
| `artist_id`     | The Spotify ID of the artist                     | Yes      |
| `show_id`       | The Spotify ID of the show                       | Yes      |
| `playlist_id`   | The Spotify ID for the new playlist to be filled | Yes      |


## 🤝 Contributing

Contributions are welcome!  Please open an issue or submit a pull request.

## 📄 License

This project is licensed under the GPLv3 License - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Made with ❤️ by Gagi2k**

</div>

