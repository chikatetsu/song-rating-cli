from dotenv import load_dotenv

from src.api_client import ApiClient


if __name__ == "__main__":
    load_dotenv()
    api_client = ApiClient()

    songs = set()
    current_song = input("Please enter the song you want to listen right now (song - artist): ")
    next_songs = api_client.get_next_song(current_song)
    while next_songs is not None:
        songs.add(current_song)
        next_song = None
        for song in next_songs:
            if song not in songs:
                next_song = song
                break
        if not next_song:
            exit(0)
        current_song = next_song
        print(current_song)
        next_songs = api_client.get_next_song(current_song)
