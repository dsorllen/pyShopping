
class Recipe:
    def __init__(self, name):
        
        self.name = name
        
        self.duration = 0    # minutes
        
        self.difficulty = 0  # scale 1 - 5, create a method to avoid something out of this range
        
        self.category = ' '
        
        self.is_vegan = False
        
        self.portions = 0    # Number of portions for quantities given

        # Todo: change to dictionary, and find units from ingredient name database.
        # self.ingredients = {} # Dictionary; {ingredient name: quantity}
        self.ingredients = []

    def add_ingredient(self, ing):
        self.ingredients.append(ing)

    # todo: def is_vegan
    # todo: def scale_portions

    # def scale_portions(self, new_p):
    #     new_dict = {}
    #     for x in self.ingredients.keys():
    #         new_q = (self.ingredients.get(x) / self.portions) * new_p
    #         new_dict.update( {x: new_q} )
    #         return new_dict

            
        
        
    

        