from models.media_item import MediaItem

class Game(MediaItem):
    def __init__(self, title, release_year, dev = None, 
                 publisher = None, genre = None, ESRBrating = None, engine = None, platform = None, price = None):
        super().__init__(title, release_year)
        self.dev = dev
        self.publisher = publisher
        self.genre = genre
        self.ESRBrating = ESRBrating
        self.engine = engine
        self.platform = platform
        self.price = price
        
    def show_info(self):
        game_information = super().show_info()
        return(
            f"{game_information} | "
            f"Publisher: {self.publisher}, "
            f"Dev: {self.dev}, "
            f"ESRB Rating: {self.ESRBrating}, "
            f"Genre: {self.genre}, "
            f"Platform: {self.platform}, "
            f"Engine: {self.engine}, "
            f"Price: {self.price}"
        )
        
    def to_dict(self):
        game_dict = super().to_dict()
        game_dict.update(
            {
                "type":"video game",
                "publisher":self.publisher,
                "dev":self.dev,
                "ESRBrating": self.ESRBrating,
                "genre":self.genre,
                "platform":self.platform,
                "engine":self.engine,
                "price":self.price
            }
        )
        return game_dict
    
    @classmethod
    def from_dict(cls, data):
        game = cls(
            title = data.get("title"),
            release_year = data.get("release_year"),
            dev = data.get("dev"),
            publisher = data.get("publisher"),
            genre = data.get("genre"),
            ESRBrating = data.get("ESRBrating"),
            engine = data.get("engine"),
            platform = data.get("platform"),
            price = data.get("price"),
        )
        
        game.update_status(data.get("status", "planned"))
        game.update_rating(data.get("rating", None))
        
        return game