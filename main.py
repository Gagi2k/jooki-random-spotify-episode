import spotipy
import re, random
import json
from spotipy.oauth2 import SpotifyClientCredentials, SpotifyOAuth

settings = {}
with open('config.json') as f:
    settings = json.load(f)

scope = "playlist-modify-private"
#auth_manager = SpotifyClientCredentials()
auth_manager = SpotifyOAuth(scope=scope, client_id=settings["client_id"], client_secret=settings["client_secret"], redirect_uri=settings["redirect_uri"])
sp = spotipy.Spotify(auth_manager=auth_manager)

for idx, config in enumerate(settings["config"]):
    print("Config " + str(idx) + "\n")
    if "artist_id" in config:
        artist_id = config["artist_id"]
        print("Searching for all Albums from: ", sp.artist(artist_id)['name'])
        results = sp.artist_albums(artist_id, album_type='album')
        albums = results['items']
        while results['next']:
            results = sp.next(results)
            albums.extend(results['items'])

        albums = [x for x in albums if x is not None]
        filtered_albums = list(filter(lambda album : re.match(config["include_regex"],album['name']), albums))

        print("Available Albums:")
        for album in filtered_albums:
            print(album['name'])

        album=random.choice(filtered_albums)
        album_id=album['id']
        print("New random Album: ", album['name'])

        playlist_id = config["playlist_id"]
        print("Adding it to the playlist: ", sp.playlist(playlist_id)['name'])
        tracks = sp.album_tracks(album_id)
        track_ids = []
        for track in tracks['items']:
            track_ids.append(str(track['id']))
        sp.playlist_replace_items(playlist_id, track_ids)
        print("")
    elif "show_id" in config:
        show_id = config["show_id"]
        print("Searching for all Episodes from: ", sp.show(show_id)['name'])
        results = sp.show_episodes(show_id)
        episodes = results['items']
        while results['next']:
            results = sp.next(results)
            episodes.extend(results['items'])

        episodes = [x for x in episodes if x is not None]
        filtered_episodes = list(filter(lambda episode : re.match(config["include_regex"],episode['name']) and episode['is_playable'], episodes))

        print("Available Episodes:")
        for episode in filtered_episodes:
            print(episode['name'])

        episode=random.choice(filtered_episodes)
        episode_id=episode['id']
        print("New random Episode: ", episode['name'])

        playlist_id = config["playlist_id"]
        print("Adding it to the playlist: ", sp.playlist(playlist_id)['name'])
        sp.playlist_replace_items(playlist_id, ["spotify:episode:" + episode_id])
        sp.playlist_add_items(playlist_id, items=["spotify:episode:" + episode_id], position=0)
        print("")

