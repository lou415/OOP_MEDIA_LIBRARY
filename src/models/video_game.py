from media_item import MediaItem

class Game(MediaItem):
    def __init__(self, title, release_year, status="planned", rating=None, dev = None, 
                 publisher = None, genre = None, ESRBrating = None, engine = None, platform = None, price = None):
        super().__init__(title, release_year, status, rating)
        self.dev = dev
        self.publisher = publisher
        self.genre = genre
        self.ESRBrating = ESRBrating
        self.engine = engine
        self.platform = platform
        self.price = price
        
    def game_info(self):
        game_information = super().show_info()
        return(
            f"{game_information} | "
            f"Publisher: {self.publisher}, "
            f"Dev: {self.dev}, "
            f"ESRB Rating: {self.ESRBrating}, "
            f"Genre: {self.genre}, "
            f"Platform: {self.platform}"
            f"Engine: {self.engine}, "
            f"Price: {self.price}"
        )