from models.media_item import MediaItem

class Book(MediaItem):
    def __init__(self, title, release_year, author = None, num_pages = None, color = None, publisher = None, genre = None):
        super().__init__(title, release_year)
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
        
    def to_dict(self):
        book_dict = super().to_dict()
        book_dict.update({"type": "book", 
                     "author":self.author, 
                     "num_pages": self.num_pages, 
                     "color":self.color, 
                     "publisher":self.publisher, 
                     "genre":self.genre})
        return book_dict
    
    @classmethod
    def from_dict(cls, data):
        book = cls(
            title = data.get("title"),
            release_year = data.get("release_year"),
            author = data.get("author"),
            num_pages = data.get("num_pages"),
            color = data.get("color"),
            publisher = data.get("publisher"),
            genre = data.get("genre")
            )
        
        book.update_status(data.get("status", "planned"))
        book.update_rating(data.get("rating", None))
        
        return book