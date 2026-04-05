import json
import tkinter as tk
from tkinter import ttk

from frames.windows.new_rcp_window import NewRecipeWindow
from frames.windows.edit_rcp_window import EditRecipeWindow
from frames.windows.delete_rcp_window import DeleteRecipeWindow
from frames.windows.shopping_list_window import ShoppingListWindow

class RecipeActionsFrame(ttk.Frame):
    def select_item(self):
        # Gets Tree (arbol in Spanish) from parent frame
        arbol = self.frame_parent.rcps_table_frame.tree
        # Obtains values on the 'focused' item of the tree.
        rcp_values = arbol.item(arbol.focus())['values']
        if len(rcp_values) > 0:
            rcp_dict = {'name': rcp_values[0],
                    'portions': rcp_values[1],
                    'duration': rcp_values[2],
                    'difficulty': rcp_values[3]}
            return rcp_dict
        else:
            return {}

    # <editor-fold desc="GENERATE SHOPPING LIST Method">
    def generate_shopping_list(self):
        shopping_list = {}
        rcps = self.frame_parent.rcps_table_frame.list_tree.get_children()
        rcps_names = []
        for r in rcps:
            rcp = self.frame_parent.rcps_table_frame.list_tree.item(r)['values']
            rcp_name = rcp[0]
            rcps_names.append(rcp_name)
            json_filename = rcp_name.replace(' ', '_').lower()

            rcp_object = json.load(open(f'./rcp_files/{json_filename}.json', 'r'))
            rcp_ingredients = rcp_object['ingredients']
            for ingredient in rcp_ingredients:
                ing_name = ingredient[0]
                ing_quantity = ingredient[1]
                ing_units = ingredient[2]
                ing_and_unit = ing_name + ' (' + ing_units + ')'
                if shopping_list.get(ing_and_unit) == None:
                    shopping_list.update({ing_and_unit: ing_quantity})
                else:
                    new_q = shopping_list.get(ing_and_unit) + ing_quantity
                    shopping_list.update({ing_and_unit: new_q})
        sh_list = ShoppingListWindow(self.frame_parent, self.abs_path, shopping_list, rcps_names)
    # </editor-fold>

    def __init__(self, parent):
        super().__init__(parent)
        self.pack(anchor= 'center')

        self.frame_parent = parent
        self.abs_path = parent.abs_path

        # Button shared settings
        button_width = 15
        button_font_size = 12
        button_padx = 10

        # <editor-fold desc="CREATE BUTTON">
        button_text = 'CREAR'
        button_color = 'light cyan'

        create_button = tk.Button(self,
                                  text=button_text,
                                  command=lambda: NewRecipeWindow(self, self.abs_path),
                                  width= button_width)

        create_button.pack(side=tk.LEFT, padx = button_padx)
        create_button.config(bg=button_color)
        create_button.config(font=button_font_size)
        # </editor-fold>

        # <editor-fold desc="EDIT BUTTON">
        button_text = 'EDITAR'
        button_color = 'light cyan'

        edit_button = tk.Button(self,
                                  text=button_text,
                                  # command=lambda: EditRecipeWindow(self, self.abs_path, self.select_item()),
                                  command=lambda: print('Not ready, delete and create a new one'),
                                  width=button_width)

        edit_button.pack(side=tk.LEFT, padx=button_padx)
        edit_button.config(bg=button_color)
        edit_button.config(font=button_font_size)
        # </editor-fold>

        # <editor-fold desc="DELETE BUTTON">
        button_text = 'ELIMINAR'
        button_color = 'light salmon'

        delete_button = tk.Button(self,
                                text=button_text,
                                command=lambda: DeleteRecipeWindow(self, self.abs_path, self.select_item()),
                                width=button_width)

        delete_button.pack(side=tk.LEFT, padx=button_padx)
        delete_button.config(bg=button_color)
        delete_button.config(font=button_font_size)
        # </editor-fold>

        # <editor-fold desc="UPDATE BUTTON">
        button_text = 'ACTUALIZAR'
        button_color = 'light cyan'

        update_button = tk.Button(self,
                                text=button_text,
                                command=lambda: self.frame_parent.rcps_table_frame.pull_recipes(self.abs_path),
                                width=button_width)

        update_button.pack(side=tk.LEFT, padx=button_padx)
        update_button.config(bg=button_color)
        update_button.config(font=button_font_size)
        # </editor-fold>

        # <editor-fold desc="SHOPPING LIST BUTTON">
        button_text = 'LISTA COMPRA'
        button_color = 'light cyan'

        shoppinglist_button = tk.Button(self,
                                  text=button_text,
                                  command=lambda: self.generate_shopping_list(),
                                  width=button_width)

        shoppinglist_button.pack(side=tk.LEFT, padx=button_padx)
        shoppinglist_button.config(bg=button_color)
        shoppinglist_button.config(font=button_font_size)
        # </editor-fold>