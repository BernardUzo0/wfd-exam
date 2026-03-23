import random


class Artist:
    def __init__(self, name, dob, country):
        self.name = name
        self.dob = dob
        self.country = country
        self.albums = []
        self.songs = []

    def add_album(self, album):
        self.albums.append(album)

    def add_song(self, song):
        self.songs.append(song)

    def display_info(self):
        print("Artist:", self.name)
        print("DOB:", self.dob)
        print("Country:", self.country)
        print("Albums:", [album.title for album in self.albums])
        print("Songs:", [song.title for song in self.songs])
        print()


class Song:
    def __init__(self, title, artist_name, year):
        self.title = title
        self.artist_name = artist_name
        self.year = year

    def display_info(self):
        print("Song:", self.title)
        print("Artist:", self.artist_name)
        print("Year:", self.year)
        print()

    def __str__(self):
        return f"{self.title} - {self.artist_name} ({self.year})"


class Album:
    def __init__(self, title, artist_name, year):
        self.title = title
        self.artist_name = artist_name
        self.year = year
        self.songs = []

    def add_song(self, title, year):
        song = Song(title, self.artist_name, year)
        self.songs.append(song)

    def display_info(self):
        print("Album:", self.title)
        print("Artist:", self.artist_name)
        print("Year:", self.year)
        print("Songs:", [song.title for song in self.songs])
        print()


class Playlist:
    def __init__(self, title):
        self.title = title
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def print_all_song(self):
        print("Playlist:", self.title)
        for song in self.songs:
            print(song)
        print()

    def sort_playlist(self, order="ASC"):
        if order == "DES":
            self.songs.sort(key=lambda song: song.title, reverse=True)
        else:
            self.songs.sort(key=lambda song: song.title)

    def shuffle_playlist(self):
        random.shuffle(self.songs)


# Demonstration 
if __name__ == "__main__":

    # create artist
    artist = Artist("Taylor Swift", "13/12/1989", "USA")

    # create album
    album = Album("Midnights", "Taylor Swift", 2022)

    # create songs
    song1 = Song("Anti-Hero", "Taylor Swift", 2022)
    song2 = Song("Bejeweled", "Taylor Swift", 2022)
    song3 = Song("Karma", "Taylor Swift", 2022)

    # add songs to the artist
    artist.add_song(song1)
    artist.add_song(song2)
    artist.add_song(song3)

    # use add_song method to add songs to album list
    album.add_song("Lavender Haze", 2022)
    album.add_song("Maroon", 2022)

    # add songs already created to the album list
    album.songs.append(song1)
    album.songs.append(song2)
    album.songs.append(song3)

    # use add_album method to add album to artist list
    artist.add_album(album)

    # create playlist
    playlist = Playlist("My Playlist")

    # add songs in the album to the created playlist
    for song in album.songs:
        playlist.add_song(song)

    # display info
    artist.display_info()
    album.display_info()
    song1.display_info()

    # print the playlist
    playlist.print_all_song()

    # sort playlist in ascending order
    playlist.sort_playlist("ASC")
    print("Sorted ascending playlist order:")
    playlist.print_all_song()

    # sort playlist in descending order
    playlist.sort_playlist("DES")
    print("Sorted descending playlist order:")
    playlist.print_all_song()

    # shuffle playlist
    playlist.shuffle_playlist()
    print("Shuffled playlist order:")
    playlist.print_all_song()