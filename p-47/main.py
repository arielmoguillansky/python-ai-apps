from dotenv import load_dotenv
from ytmusicapi import YTMusic
from bs4 import BeautifulSoup
import requests
import sys

load_dotenv()

date_select = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")

response = requests.get(f'https://appbrewery.github.io/bakeboard-hot-100/{date_select}')
bb_page = response.text
soup = BeautifulSoup(bb_page, 'html.parser')
song_list = soup.find_all('div', class_='chart-entry__info')
songs=[]

for song in song_list:
  song_name = song.find('h3').get_text(strip=True)
  song_artist = song.find('span').get_text(strip=True)
  songs.append([song_name, song_artist])

new_playlist_title = f'{date_select} Billboard 100'
yt = YTMusic("browser.json")
playlists = yt.get_library_playlists(limit=None)

existing = next((p for p in playlists if p.get("title") == new_playlist_title), None)
playlist_id=None
if existing:
  playlist_id = existing["playlistId"]
  print(f"Playlist '{new_playlist_title}' already exists (ID: {playlist_id}).")
  sys.exit(0)
else:
  playlist_id = yt.create_playlist(
    title=new_playlist_title,
    description=new_playlist_title,
  )
  print(f"Created playlist '{new_playlist_title}' (ID: {playlist_id}).")

song_count = 1
for song in songs:
  print(f"Adding songs to playlists: {song_count}/{len(songs)}")
  hit =  yt.search(filter="songs", query=f'{song[0], song[1]}')
  yt.add_playlist_items(playlist_id, [hit[0]['videoId']])
  song_count = song_count + 1
