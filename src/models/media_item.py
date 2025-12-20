class MediaItem:
    VALID_STATUSES = ["planned", "in progress", "completed"]

    def __init__(self, title, release_year, status="planned", rating=None):
        self.title = title
        self.release_year = release_year
        self.status = status
        self.rating = rating

    def show_info(self):
        """Return a human-readable description of this media item."""
        rating_display = f"{self.rating}/5" if self.rating is not None else "no rating"
        return f"{self.title} ({self.release_year}) - {self.status}, Rating: {rating_display}"

    def update_status(self, new_status):
        """Update the status if it is one of the allowed values."""
        if new_status not in self.VALID_STATUSES:
            allowed = ", ".join(self.VALID_STATUSES)
            raise ValueError(f"Status is invalid; must be one of: {allowed}")
        self.status = new_status

    def update_rating(self, new_rating):
        """
        Update the rating.

        new_rating can be:
        - None  -> means 'no rating'
        - an int between 1 and 5 (inclusive)
        """
        if new_rating is None:
            self.rating = None
            return

        if not isinstance(new_rating, int):
            raise ValueError("Rating must be an integer between 1 and 5, or None")

        if 1 <= new_rating <= 5:
            self.rating = new_rating
        else:
            raise ValueError("Rating must be between 1 and 5")
        
    def to_dict(self):
        media_dict = {"title": self.title, 
                      "release_year": self.release_year, 
                      "status":self.status, 
                      "rating":self.rating}
        return media_dict
        

         