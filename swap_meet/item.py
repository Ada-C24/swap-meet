import uuid


class Item:
    def __init__(self, id=None, condition=0):
        self.id = id if id is not None else uuid.uuid4().int
        self.condition = condition        

    
    def get_category(self):
        return "Item"
    
    def __str__(self):
        return f"An object of type {self.get_category()} with id {self.id}."

    def condition_description(self):
        if self.condition == 0:
            return "heavily used"
        elif self.condition < 4:
            return "mint"
        elif self.condition <= 5:
            return "excellent"

    