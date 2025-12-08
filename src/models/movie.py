from models.media_item import MediaItem

class Movie(MediaItem):
    def __init__(self, title, release_year, status="planned", 
                 rating=None, director = None, cinematographer = None, producer = None, genre = None, 
                 runtime = None, rtScore = None, screenwriters = None):
        super().__init__(title, release_year, status, rating)
        self.director = director
        self.cinematographer = cinematographer
        self.producer = producer
        self.genre = genre
        self.runtime = runtime
        self.rtScore = rtScore  
        self.screenwritters = screenwriters 
        
    def movie_info(self):
        movie_information = super().show_info()
        return(
            f"{movie_information} | "
            f"Director: {self.director}, "
            f"Cinematographer: {self.cinematographer}, "
            f"Producer: {self.producer}, "
            f"Genre: {self.genre}, "
            f"Runtime: {self.runtime} mins, "
            f"Rotten Tomatoes: {self.rtScore}, "
            f"Screenwriters: {self.screenwritters}"
        )
        
