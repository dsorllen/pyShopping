import tkinter as tk
from tkinter import ttk
from os import path, listdir
import json


class RecipesTableFrame(ttk.Frame):
    # <editor-fold desc="ADD TO SHOPPING LIST Method">
    def add_to_shoppinglist(self):
        recipe = self.tree.item(self.tree.focus())['values']
        if len(recipe) > 0:
            rcp_dict = {'name': recipe[0],
                        'portions': recipe[1],
                        'duration': recipe[2]}
            self.list_tree.insert('', tk.END, values=[rcp_dict['name']])
        else:
            # If no ingredient is selected show a warning message to user.
            warning = tk.Toplevel()
            warning.title('Warning!')
            lbl_str = 'Por favor, seleccione una receta'
            lbl = tk.Label(warning, text=lbl_str, font=('bold', 18), fg='red')
            lbl.pack(padx=30, pady=30)

        # COMMENTED ALL THESE LINES IN CASE IN FUTURE YOU WANT TO PLAY WITH PORTIONS
        # quantity_prompt = tk.Toplevel()
        # quantity_prompt.title('Defina la cantidad + ENTER')
        #
        # lbl_str = f'{ingredient[0]} '
        # lbl = tk.Label(quantity_prompt, text=lbl_str, font=('bold', self.fontsize + 4))
        # lbl.grid(row=0, column=0, padx=10, pady=10, sticky='w')
        #
        # lbl_str = f'Cantidad [{ingredient[2]}]: '
        # lbl = tk.Label(quantity_prompt, text=lbl_str, font=('bold', self.fontsize))
        # lbl.grid(row=1, column=0, padx=10, pady=10, sticky='w')
        #
        # quantity_e = tk.Entry(quantity_prompt, font=('normal', self.fontsize))
        # quantity_e.grid(row=1, column=1, padx=10, pady=10)
        # quantity_e.focus()


        # def confirm(event):
        #     line = [ingredient[0], quantity_e.get(), ingredient[2]]
        #     quantity_prompt.destroy()
        # # Make it valid with an keyboard ENTER
        # quantity_e.bind('<Return>', confirm)
    # </editor-fold>

    # <editor-fold desc="REMOVE FROM SHOPPING LIST Method">
    def remove_from_shoppinglist(self):
        try:
            chosen_recipe = self.list_tree.focus()
            self.list_tree.delete(chosen_recipe)
        except:
            warning = tk.Toplevel()
            warning.title('Warning!')
            lbl_str = 'Ninguna receta a eliminar seleccionada'
            lbl = tk.Label(warning, text=lbl_str, font=('bold', 18), fg='red')
            lbl.pack(padx=30, pady=30)
            print('No item selected')
    # </editor-fold>

    # <editor-fold desc="PULL Recipes to TABLE Method">
    def pull_recipes(self, abs_path):

        for item in self.tree.get_children():
            self.tree.delete(item)

        rcps_path = path.join(abs_path, 'rcp_files')
        json_files = listdir(rcps_path)  # list of json files

        for file in json_files:
            # Opening each json recipe file
            file_path = path.join(rcps_path, file)
            recipe = json.load(open(file_path, 'r'))

            line = [recipe['name'],
                    recipe['portions'],
                    recipe['duration'],
                    recipe['difficulty']]

            self.tree.insert('', tk.END, values=line)
    # </editor-fold>

    def __init__(self, parent):
        super().__init__(parent)
        self.pack(anchor= 'center')

        self.frame_parent = parent

        # <editor-fold desc="INGREDIENTS + RECIPE INGREDIENTS Treeviews">
        columns = ['Receta',
                   'Porciones',
                   'Duracion (min)']

        tree_column_width = 160
        tree_padx = 2
        tree_pady = 2

        self.tree = ttk.Treeview(self, columns=columns, show='headings', height=15)
        self.list_tree = ttk.Treeview(self, columns=columns[0], show='headings', height=15)
        # Define headings
        for c in columns:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=tree_column_width)

        self.list_tree.heading(columns[0], text=columns[0])
        self.list_tree.column(columns[0], width=tree_column_width)

        self.tree.grid(row=0, column=0, columnspan=4, rowspan=15, padx=tree_padx, pady=tree_pady)
        self.list_tree.grid(row=0, column=6, columnspan=3, rowspan=15, padx=tree_padx, pady=tree_pady)
        # </editor-fold>

        # <editor-fold desc="ADD INGREDIENT Button">
        button_text = '>>>'
        button_width = 10
        button_color = 'light cyan'
        button_font_size = 12

        add_button = tk.Button(self,
                               text=button_text,
                               command=lambda: self.add_to_shoppinglist(),
                               width=button_width)

        add_button.grid(row=3, column=5, padx=10, pady=10)
        add_button.config(bg=button_color)
        add_button.config(font=button_font_size)
        # </editor-fold>

        # <editor-fold desc="REMOVE INGREDIENT Button">
        button_text = '<<<'
        button_width = 10
        button_color = 'light salmon'
        button_font_size = 12

        remove_button = tk.Button(self,
                                  text=button_text,
                                  command=lambda: self.remove_from_shoppinglist(),
                                  width=button_width)

        remove_button.grid(row=6, column=5, padx=10, pady=10)
        remove_button.config(bg=button_color)
        remove_button.config(font=button_font_size)
        # </editor-fold>
