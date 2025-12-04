class Media_Item():
    def __init__(self, release_year, title, status, rating) -> None:
        self.release_date = release_year
        self.title = title
        self.status = status
        self.rating = rating
    
    def show_info(self):
        print(f"Here's the info: {self.title}, {self.release_date}, {self.rating}")
        
    def update_status(self, new_status):
        # take the new status and check if it's allowed
            # status is allowed if new_status is "planned", "in progress", "completed"
        valid_status = ["planned", "in progress", "completed"]
        if new_status not in valid_status:
            raise ValueError(f"Status is invalid; must be one of the following: {valid_status}")
        self.status = new_status
        