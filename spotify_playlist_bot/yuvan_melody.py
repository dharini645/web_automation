import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
from pprint import pprint

load_dotenv()

song_uris = []


auth_manager=SpotifyOAuth(
        client_id=os.getenv("CLIENT_ID"),
        client_secret=os.getenv("CLIENT_SECRET"),
        redirect_uri=os.getenv("REDIRECT_URI"),
        scope="playlist-read-private playlist-modify-private",
        cache_path="token1.txt"
)

sp = spotipy.Spotify(auth_manager=auth_manager)

result = sp.search(
    q="Yuvan melody",
    type="track",
    limit=10
)

pprint(result)

for name in result['tracks']['items']:
    print(name['name'])

for uri in result["tracks"]["items"]:
    try:
        song_uris.append(uri['uri'])
    except Exception as e:
        print("The song has not found")
print(song_uris)

user = sp.current_user()
user_id = user['id']
print(user_id)

playlist = sp.current_user_playlist_create(
    name="U1",
    public=False,
    description="Created using Python"
)

add_songs = sp.playlist_add_items(
    playlist_id=playlist['id'],
    items=song_uris,
)
