

class Ingredient:
    def __init__(self, name):

        self.long_name = name
        
        self.category = ' '
        
        self.is_vegan = False
        
        self.units = ''

    def get_units(self):
        return self.units

    def translate_to(self, language):
        pass

