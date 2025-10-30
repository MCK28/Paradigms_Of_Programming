class Songs:

    def __init__(self, lyrics):
        self._lyrics = lyrics

    def sing_me_a_song(self):
        for i in self._lyrics:
            print(i)

the_lyrics = ["im an alien", "im a legal alien", "I am an englishman in New York"]
my_song = Songs(the_lyrics)
my_song.sing_me_a_song()