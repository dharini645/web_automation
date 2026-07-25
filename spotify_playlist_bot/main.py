from bs4 import BeautifulSoup
from dotenv import load_dotenv
from ytmusicapi import YTMusic
import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
from pprint import pprint

URL = "https://www.billboard.com/charts/hot-100/"
song_titles = []

load_dotenv()

# date_with_year = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")
# print(date_with_year)

response = requests.get(URL)
data =response.text

soup = BeautifulSoup(data, 'html.parser')
title =soup.title.string
# print(title)

song = soup.find_all('h3', class_='c-title a-font-basic u-letter-spacing-0010 u-max-width-397 lrv-u-font-size-16 lrv-u-font-size-14@mobile-max u-line-height-22px u-word-spacing-0063 u-line-height-normal@mobile-max a-truncate-ellipsis-2line lrv-u-margin-b-025 lrv-u-margin-b-00@mobile-max')

for songs in song:
    result = songs.getText()
    song_titles.append(result.strip())

print(song_titles)
# print(response.status_code)
# print(soup.title.string)

yt = YTMusic("browser.json")
playlists = yt.get_library_playlists()

playlist_name = 'Billboard 100'

for playlist in playlists:
    print(playlist['title'])

# playlist_id = yt.create_playlist(
#     title=playlist_name,
#     description='Billboard 100',
#     privacy_status="PRIVATE"
# )

video_id = []

# for songs in song_titles:
#     try:
#         search_song = yt.search(query=songs, filter="songs")
#         video_id = search_song[0]["videoId"]
#
#         add_songs = yt.add_playlist_items(
#             playlistId="PLPqdJ5Nstz0A",
#             videoIds=[video_id])
#         print(search_song)
#     except Exception as e:
#         print(f"This {songs} is not found.")

# print(playlist_id)
print(f"Found {len(playlists)} playlists in your library.")


song_uris = []

auth_manager=SpotifyOAuth(
        client_id=os.getenv("CLIENT_ID"),
        client_secret=os.getenv("CLIENT_SECRET"),
        redirect_uri=os.getenv("REDIRECT_URI"),
        scope="playlist-read-private playlist-modify-private",
        cache_path="token.txt"
)

sp = spotipy.Spotify(auth_manager=auth_manager)

result = sp.search(
    q="Billboard Hot 100",
    type="track",
    limit=10
)

# pprint(result)

# for name in result['tracks']['items']:
#     print(name['name'])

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
    name="Billboard Hot 100",
    public=False,
    description="Created using Python"
)

add_songs = sp.playlist_add_items(
    playlist_id=playlist['id'],
    items=song_uris,
)
