from models.media_item import MediaItem

class Book(MediaItem):
    def __init__(self, title, release_year, author = None, num_pages = None, color = None, publisher = None, genre = None, status="planned", rating=None):
        super().__init__(title, release_year, status, rating)
        self.author = author
        self.num_pages = num_pages
        self.color = color
        self.publisher = publisher
        self.genre = genre
    def show_info(self):
        base_info = super().show_info()
        return(
            "Here is the current information on your book item: \n"
            f"{base_info} | "
            f"Author: {self.author}, "
            f"Publisher: {self.publisher}, "
            f"Color: {self.color}, "
            f"Pages: {self.num_pages}, "
            f"Genre: {self.genre}"
        )
        
        
    