from dotenv import load_dotenv

from src.api_client import ApiClient


if __name__ == "__main__":
    load_dotenv()
    api_client = ApiClient()

    is_song_exist = False
    while not is_song_exist:
        song = input("Please enter the song you want to keep: ")
        is_song_exist = api_client.is_song_exists(song)
        if not is_song_exist:
            print("This song doesn't exist")
    is_song_exist = False
    while not is_song_exist:
        alias = input("Please enter the alias of the song: ")
        is_song_exist = api_client.is_song_exists(alias)
        if not is_song_exist:
            print("This song doesn't exist")
    is_successful = api_client.merge_songs(song, alias)
    if is_successful:
        print("The two songs has been merged successfully")
    else:
        print("Something went wrong")
