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
    artist_id = config["artist_id"]
    print("Searching for all Albums from: ", sp.artist(artist_id)['name'])
    results = sp.artist_albums(artist_id, album_type='album')
    albums = results['items']
    while results['next']:
        results = sp.next(results)
        albums.extend(results['items'])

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

