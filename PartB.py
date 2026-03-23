import unittest
from PartA import Artist, Song, Album, Playlist


class TestMusic(unittest.TestCase):

    def setUp(self):
        self.artist = Artist("Taylor Swift", "13/12/1989", "USA")
        self.song = Song("Anti-Hero", "Taylor Swift", 2022)
        self.album = Album("Midnights", "Taylor Swift", 2022)
        self.playlist = Playlist("My Playlist")

    # is instance
    def test_artist_instance(self):
        self.assertIsInstance(self.artist, Artist)

    def test_song_instance(self):
        self.assertIsInstance(self.song, Song)

    def test_album_instance(self):
        self.assertIsInstance(self.album, Album)

    def test_playlist_instance(self):
        self.assertIsInstance(self.playlist, Playlist)

    # not is instance
    def test_artist_not_song(self):
        self.assertNotIsInstance(self.artist, Song)

    def test_song_not_album(self):
        self.assertNotIsInstance(self.song, Album)

    def test_album_not_playlist(self):
        self.assertNotIsInstance(self.album, Playlist)

    def test_playlist_not_artist(self):
        self.assertNotIsInstance(self.playlist, Artist)

    # identical or similar
    def test_identical_objects(self):
        same_song = self.song
        self.assertIs(self.song, same_song)

    def test_similar_but_not_identical(self):
        other_song = Song("Anti-Hero", "Taylor Swift", 2022)
        self.assertEqual(self.song.title, other_song.title)
        self.assertIsNot(self.song, other_song)

    # methods added
    def test_artist_add_song(self):
        self.artist.add_song(self.song)
        self.assertIn(self.song, self.artist.songs)

    def test_artist_add_album(self):
        self.artist.add_album(self.album)
        self.assertIn(self.album, self.artist.albums)

    def test_album_add_song(self):
        self.album.add_song("Karma", 2022)
        self.assertEqual(len(self.album.songs), 1)

    def test_playlist_add_song(self):
        self.playlist.add_song(self.song)
        self.assertIn(self.song, self.playlist.songs)

    # playlist methods added
    def test_sort_playlist_asc(self):
        s1 = Song("Karma", "Taylor Swift", 2022)
        s2 = Song("Anti-Hero", "Taylor Swift", 2022)
        self.playlist.add_song(s1)
        self.playlist.add_song(s2)
        self.playlist.sort_playlist("ASC")
        self.assertEqual(self.playlist.songs[0].title, "Anti-Hero")

    def test_sort_playlist_des(self):
        s1 = Song("Karma", "Taylor Swift", 2022)
        s2 = Song("Anti-Hero", "Taylor Swift", 2022)
        self.playlist.add_song(s1)
        self.playlist.add_song(s2)
        self.playlist.sort_playlist("DES")
        self.assertEqual(self.playlist.songs[0].title, "Karma")

    def test_shuffle_playlist(self):
        s1 = Song("Karma", "Taylor Swift", 2022)
        s2 = Song("Anti-Hero", "Taylor Swift", 2022)
        self.playlist.add_song(s1)
        self.playlist.add_song(s2)
        self.playlist.shuffle_playlist()
        self.assertEqual(len(self.playlist.songs), 2)


if __name__ == "__main__":
    unittest.main()