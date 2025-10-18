from swap_meet.item import Item


class Clothing(Item):
    def __init__(self, id=None, fabric="Unknown", condition=0):
        super().__init__(id=id, condition=condition)
        self.fabric = fabric

    def get_category(self):
        return "Clothing"

    def __str__(self):
        parent_str = super().__str__()
        return f"{parent_str} It is made from {self.fabric} fabric."

