

from aux_modules.classes.app_class import RecipeManagerApp
from os import path

absolute_path = path.dirname(__file__)  # Absolute path

# Main application object
pyShopping = RecipeManagerApp('pyShopping', absolute_path)
pyShopping.mainloop()
