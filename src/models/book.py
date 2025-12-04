from models.media_item import MediaItem

class Book(MediaItem):
    def __init__(self, title, release_year, author, num_pages, color, publisher, genre, status="planned", rating=None):
        super().__init__(title, release_year, status, rating)
        self.author = author
        self.num_pages = num_pages
        self.color = color
        self.publisher = publisher
        self.genre = genre
        
        
    