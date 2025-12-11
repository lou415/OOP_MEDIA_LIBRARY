from models.media_item import MediaItem
class Library():
    def __init__(self) -> None:
        self.library_list : list[MediaItem] = []
    def add_item(self, item:MediaItem):
        self.library_list.append(item)
    def list_items(self):
        # pythonic way ==> list comprehension
        # this is recommended for clarity and modular design.
        # let the cli do the printing and what not. 
        return [item.show_info() for item in self.library_list]
    def find_by_title(self, text):
        text = text.lower()
        result = []
        # loop through all the items
        for item in self.library_list:
            if text in item.title.lower():
                result.append(item.show_info())
                
        return result 