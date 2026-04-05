import tkinter as tk

from frames.rcps_table_frame import RecipesTableFrame
from frames.rcp_actions_frame import RecipeActionsFrame


class RecipeManagerApp(tk.Tk):
    def __init__(self, title, abs_path):
        super().__init__()
        super().title(title)

        self.abs_path = abs_path

        self.rcps_table_frame = RecipesTableFrame(self)
        self.rcps_table_frame['relief'] = 'groove'
        self.rcps_table_frame['padding'] = 10
        # Pulling all available recipes to the table
        self.rcps_table_frame.pull_recipes(abs_path)
        
        self.rcp_actions_frame = RecipeActionsFrame(self)
        self.rcp_actions_frame['relief'] = 'groove'
        self.rcp_actions_frame['padding'] = 5

