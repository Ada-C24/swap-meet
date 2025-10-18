class Vendor:
    def __init__(self, inventory=None):
        self.inventory = [] if inventory is None else inventory
        

    def add(self, item):
        self.inventory.append(item)
        return item

    def remove(self, item):
        if item not in self.inventory:
            return False

        self.inventory.remove(item)
        return item

    def get_by_id(self, id):
        for item in self.inventory:
            if item.id == id:
                return item
        return None

    def swap_items(self, other_vendor, my_item, their_item):
        if my_item not in self.inventory or their_item not in other_vendor.inventory:
            return False

        self.inventory.remove(my_item)
        other_vendor.inventory.append(my_item)
        other_vendor.inventory.remove(their_item)
        self.inventory.append(their_item)
        
        return True

    def swap_first_item(self, other_vendor):
        if not self.inventory or not other_vendor.inventory:
            return False
        
        return self.swap_items(other_vendor, self.inventory[0], other_vendor.inventory[0])

    def get_by_category(self, category):
        category_list = []
        for item in self.inventory:
            if item.get_category() == category:
                category_list.append(item)
        
        return category_list

    def get_best_by_category(self, category):
        best_item = None
        items = self.get_by_category(category)
        for item in items:
            if best_item is None or item.condition > best_item.condition:
                best_item = item
        
        return best_item
    
    def swap_best_by_category(self, other_vendor, my_priority, their_priority):
        my_best_for_them = self.get_best_by_category(their_priority)
        their_best_for_me = other_vendor.get_best_by_category(my_priority)
        
        if not their_best_for_me or not my_best_for_them:
            return False
        
        return self.swap_items(other_vendor, my_best_for_them, their_best_for_me)    



        