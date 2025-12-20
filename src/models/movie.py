from models.media_item import MediaItem

class Movie(MediaItem):
    def __init__(self, title, release_year, director = None, cinematographer = None, producer = None, genre = None, 
                 runtime = None, rtScore = None, screenwriters = None):
        super().__init__(title, release_year)
        self.director = director
        self.cinematographer = cinematographer
        self.producer = producer
        self.genre = genre
        self.runtime = runtime
        self.rtScore = rtScore  
        self.screenwriters = screenwriters 
        
    def show_info(self):
        movie_information = super().show_info()
        return(
            f"{movie_information} | "
            f"Director: {self.director}, "
            f"Cinematographer: {self.cinematographer}, "
            f"Producer: {self.producer}, "
            f"Genre: {self.genre}, "
            f"Runtime: {self.runtime} mins, "
            f"Rotten Tomatoes: {self.rtScore}, "
            f"Screenwriters: {self.screenwriters}"
        )
        
    def to_dict(self):
        movie_dict = super().to_dict()
        movie_dict.update(
            {
                "type":"movie",
                "director":self.director,
                "cinematographer":self.cinematographer,
                "producer":self.producer,
                "genre":self.genre,
                "runtime":self.runtime,
                "rtScore":self.rtScore,
                "screenwriters":self.screenwriters
            }
        )
        return movie_dict
    
    @classmethod
    def from_dict(cls, data):
        movie = cls(
            title = data.get("title"),
            release_year = data.get("release_year"),
            genre = data.get("genre"),
            director = data.get("director"),
            cinematographer = data.get("cinematographer"),
            producer = data.get("producer"),
            runtime = data.get("runtime"),
            rtScore = data.get("rtScore"),
            screenwriters = data.get("screenwriters")
            )
        
        movie.update_status(data.get("status", "planned"))
        movie.update_rating(data.get("rating", None))
        
        return movie