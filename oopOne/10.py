class TV:
    def __init__(self):
        self.channel = 1
        self.volume = 10

    def change_channel(self, new_channel):
        if new_channel >= 1:
            self.channel = new_channel

    def change_volume(self, change_by):
        if self.volume + change_by >= 1:
            self.volume = self.volume + change_by


tv = TV()
tv.change_channel(3)
tv.change_volume(-2)
tv.change_volume(-20)
print("Канал:", tv.channel)
print("Громкость:", tv.volume)