import unittest


import unittest

class AgentTest_play(unittest.TestCase):

    def test_play_1(self):
        # No current song on a fresh player, so play returns False.
        musicPlayer = MusicPlayer()
        self.assertFalse(musicPlayer.play())

    def test_play_2(self):
        # Docstring example: the current song is returned.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = "song1"
        self.assertEqual(musicPlayer.play(), 'song1')

    def test_play_3(self):
        # The returned value is the current song, whichever song that is.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = "song2"
        self.assertEqual(musicPlayer.play(), 'song2')

    def test_play_4(self):
        # With no current song, play returns False even when the playlist has songs.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = None
        self.assertFalse(musicPlayer.play())

    def test_play_5(self):
        # Calling play repeatedly with the same current song returns the same song.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = "song1"
        self.assertEqual(musicPlayer.play(), 'song1')
        self.assertEqual(musicPlayer.play(), 'song1')

import unittest

class AgentTest_add_song(unittest.TestCase):

    def test_add_song_1(self):
        # Docstring example: adding a song to a fresh player puts it in the playlist.
        musicPlayer = MusicPlayer()
        musicPlayer.add_song("song1")
        self.assertEqual(musicPlayer.playlist, ['song1'])

    def test_add_song_2(self):
        # Adding two songs to an empty player keeps them in the order they were added.
        musicPlayer = MusicPlayer()
        musicPlayer.add_song("song1")
        musicPlayer.add_song("song2")
        self.assertEqual(musicPlayer.playlist, ['song1', 'song2'])

    def test_add_song_3(self):
        # Adding a song to a playlist that already has songs keeps the existing songs.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1"]
        musicPlayer.add_song("song2")
        self.assertEqual(musicPlayer.playlist, ['song1', 'song2'])

    def test_add_song_4(self):
        # The added song becomes the last entry and the playlist grows by exactly one.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        length_before = len(musicPlayer.playlist)
        musicPlayer.add_song("song3")
        self.assertEqual(len(musicPlayer.playlist), length_before + 1)
        self.assertEqual(musicPlayer.playlist[-1], 'song3')

    def test_add_song_5(self):
        # The docstring example shows no return value, so add_song returns None.
        musicPlayer = MusicPlayer()
        result = musicPlayer.add_song("song1")
        self.assertIsNone(result)

import unittest

class AgentTest_stop(unittest.TestCase):

    def test_stop_1(self):
        # A fresh player has no current song, so stop returns False.
        musicPlayer = MusicPlayer()
        self.assertFalse(musicPlayer.stop())

    def test_stop_2(self):
        # Docstring example: stopping an existing current song returns True.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = "song1"
        self.assertTrue(musicPlayer.stop())

    def test_stop_3(self):
        # With no current song, stop returns False even when the playlist has songs.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = None
        self.assertFalse(musicPlayer.stop())

    def test_stop_4(self):
        # Stop succeeds for whichever song is the current song, not only the first one.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = "song2"
        self.assertTrue(musicPlayer.stop())

    def test_stop_5(self):
        # The return value is the boolean False itself when there is no current song.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1"]
        result = musicPlayer.stop()
        self.assertIs(result, False)

import unittest

class AgentTest_remove_song(unittest.TestCase):

    def test_remove_song_1(self):
        # Docstring example: removing "song1" from ["song1", "song2"] leaves ["song2"].
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.remove_song("song1")
        self.assertEqual(musicPlayer.playlist, ['song2'])

    def test_remove_song_2(self):
        # Removing the second song leaves the first song in the playlist.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.remove_song("song2")
        self.assertEqual(musicPlayer.playlist, ['song1'])

    def test_remove_song_3(self):
        # Removing a song from the middle keeps the remaining songs in their original order.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2", "song3"]
        musicPlayer.remove_song("song2")
        self.assertEqual(musicPlayer.playlist, ['song1', 'song3'])

    def test_remove_song_4(self):
        # The playlist shrinks by exactly one entry when a song is removed.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2", "song3"]
        length_before = len(musicPlayer.playlist)
        musicPlayer.remove_song("song3")
        self.assertEqual(len(musicPlayer.playlist), length_before - 1)
        self.assertNotIn('song3', musicPlayer.playlist)

    def test_remove_song_5(self):
        # Removing the only song in the playlist leaves it empty.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1"]
        musicPlayer.remove_song("song1")
        self.assertEqual(musicPlayer.playlist, [])

import unittest

class AgentTest_switch_song(unittest.TestCase):

    def test_switch_song_1(self):
        # Docstring example: with "song1" current in ["song1", "song2"], switching returns True.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = "song1"
        self.assertTrue(musicPlayer.switch_song())

    def test_switch_song_2(self):
        # Switching moves the current song to the next song in the playlist.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = "song1"
        musicPlayer.switch_song()
        self.assertEqual(musicPlayer.current_song, 'song2')

    def test_switch_song_3(self):
        # Switching from a middle song moves to the song directly after it, not further along.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2", "song3"]
        musicPlayer.current_song = "song2"
        self.assertTrue(musicPlayer.switch_song())
        self.assertEqual(musicPlayer.current_song, 'song3')

    def test_switch_song_4(self):
        # When the current song is the last song, there is no next song, so switching returns False.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = "song2"
        self.assertFalse(musicPlayer.switch_song())

    def test_switch_song_5(self):
        # A playlist with only one song has no next song, so switching returns False.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1"]
        musicPlayer.current_song = "song1"
        self.assertFalse(musicPlayer.switch_song())

import unittest

class AgentTest_previous_song(unittest.TestCase):

    def test_previous_song_1(self):
        # Docstring example: with "song2" current in ["song1", "song2"], switching back returns True.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = "song2"
        self.assertTrue(musicPlayer.previous_song())

    def test_previous_song_2(self):
        # Switching back moves the current song to the previous song in the playlist.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = "song2"
        musicPlayer.previous_song()
        self.assertEqual(musicPlayer.current_song, 'song1')

    def test_previous_song_3(self):
        # From a later song, switching back moves to the song directly before it, not further back.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2", "song3"]
        musicPlayer.current_song = "song3"
        self.assertTrue(musicPlayer.previous_song())
        self.assertEqual(musicPlayer.current_song, 'song2')

    def test_previous_song_4(self):
        # When the current song is the first song, there is no previous song, so switching returns False.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        musicPlayer.current_song = "song1"
        self.assertFalse(musicPlayer.previous_song())

    def test_previous_song_5(self):
        # A playlist with only one song has no previous song, so switching returns False
        # and the current song is left unchanged.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1"]
        musicPlayer.current_song = "song1"
        self.assertFalse(musicPlayer.previous_song())
        self.assertEqual(musicPlayer.current_song, 'song1')

import unittest

class AgentTest_set_volume(unittest.TestCase):

    def test_set_volume_1(self):
        # A value between 0 and 100 is valid, so set_volume returns True and stores the volume.
        musicPlayer = MusicPlayer()
        self.assertTrue(musicPlayer.set_volume(30))
        self.assertEqual(musicPlayer.volume, 30)

    def test_set_volume_2(self):
        # 0 is the lower bound of the valid range, so it is accepted.
        musicPlayer = MusicPlayer()
        self.assertTrue(musicPlayer.set_volume(0))
        self.assertEqual(musicPlayer.volume, 0)

    def test_set_volume_3(self):
        # 100 is the upper bound of the valid range, so it is accepted.
        musicPlayer = MusicPlayer()
        self.assertTrue(musicPlayer.set_volume(100))
        self.assertEqual(musicPlayer.volume, 100)

    def test_set_volume_4(self):
        # A volume below 0 is invalid, so set_volume returns False and the default volume of 50 is kept.
        musicPlayer = MusicPlayer()
        self.assertFalse(musicPlayer.set_volume(-1))
        self.assertEqual(musicPlayer.volume, 50)

    def test_set_volume_5(self):
        # A volume above 100 is invalid, so set_volume returns False and the previously set volume is kept.
        musicPlayer = MusicPlayer()
        musicPlayer.set_volume(70)
        self.assertFalse(musicPlayer.set_volume(101))
        self.assertEqual(musicPlayer.volume, 70)

import unittest

class AgentTest_shuffle(unittest.TestCase):

    def test_shuffle_1(self):
        # Docstring example: shuffling a non-empty playlist returns True.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2"]
        self.assertTrue(musicPlayer.shuffle())

    def test_shuffle_2(self):
        # An empty playlist cannot be shuffled, so shuffle returns False.
        musicPlayer = MusicPlayer()
        self.assertFalse(musicPlayer.shuffle())

    def test_shuffle_3(self):
        # Shuffling reorders the playlist, so it still holds the same songs.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2", "song3"]
        musicPlayer.shuffle()
        self.assertEqual(sorted(musicPlayer.playlist), ["song1", "song2", "song3"])

    def test_shuffle_4(self):
        # Shuffling does not add or remove songs, so the playlist length is unchanged.
        musicPlayer = MusicPlayer()
        musicPlayer.playlist = ["song1", "song2", "song3", "song4"]
        length_before = len(musicPlayer.playlist)
        musicPlayer.shuffle()
        self.assertEqual(len(musicPlayer.playlist), length_before)

    def test_shuffle_5(self):
        # The return value is the boolean False itself for an empty playlist,
        # and the playlist stays empty.
        musicPlayer = MusicPlayer()
        result = musicPlayer.shuffle()
        self.assertIs(result, False)
        self.assertEqual(musicPlayer.playlist, [])