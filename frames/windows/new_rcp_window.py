
import tkinter as tk
from tkinter import ttk
from os import path
import json

from frames.windows.choose_ingredients_window import ChooseIngredientsWindow
from aux_modules.classes.rcp_class import Recipe
from markdowns.json_to_md import markdown_generator

class NewRecipeWindow(tk.Toplevel):

    # <editor-fold desc="SAVE RECIPE method">
    def save_recipe(self):
        recipe = Recipe(self.name_e.get())
        recipe.category = 'Random'
        recipe.duration = self.durations_cb.get()
        recipe.difficulty = self.difficulties_cb.get()
        recipe.portions = self.portions_e.get()

        if not recipe.name:
            warning = tk.Toplevel()
            warning.title("WARNING")
            warning.geometry("400x100")
            msg = tk.Label(warning, text='Al menos dame un nombre !', font=24)
            msg.pack(pady=20)

        else:
            # Extracting defined ingredients from the tree
            ingredient_line = []
            for i in self.tree.get_children():
                for value in self.tree.item(i)['values']:
                    ingredient_line.append(value)
                recipe.add_ingredient([
                    ingredient_line[0],
                    ingredient_line[1],
                    ingredient_line[2]
                ])
                ingredient_line = []

            # Changing object r to JSON string
            json_str = json.dumps(recipe.__dict__, indent=2)

            # Creation of recipe file as JSON format. Name with spaces removed
            json_filename = recipe.name.replace(' ', '_').lower()

            # Todo: Check if the name is already in the database
            # exists = validate_rcp_name(ap, r.long_name)
            recipe_exists = False

            if recipe_exists:
                print('Can not save, that recipe is already available')
            else:
                new_path = path.join(self.abs_path, f'rcp_files/{json_filename}.json')
                with open(new_path, 'w') as file:
                    file.write(json_str)
                file.close()
                self.destroy()

                # Printout to terminal
                print(f'Recipe saved as: {json_filename}.json')
                markdown_generator(self.abs_path, json_filename)
                print(f'Recipe markdown (MD) saved as: {json_filename}.md')
    # </editor-fold>

    def __init__(self, parent, abs_path):
        super().__init__(parent)
        self.frame_parent = parent
        self.abs_path = abs_path

        # Window bar title
        self.title('FORMULARIO - NUEVA RECETA')

        xrow = 0
        fontsize = 12
        default_pad = 10

        # <editor-fold desc="TITLE Label">
        lbl_text = 'Cree su receta'
        lbl_color = 'navy'
        lbl_fontsize = fontsize + 2
        lbl = tk.Label(self, text=lbl_text, font=('bold', lbl_fontsize), fg=lbl_color)
        lbl.grid(row=0, column=0, padx=default_pad, pady=default_pad, sticky='w')
        # </editor-fold>

        # <editor-fold desc="NAME Label + Entry">
        # Name label
        lbl_str = 'Nombre: '
        lbl = tk.Label(self, text=lbl_str, font=('bold', fontsize))
        xrow += 1
        lbl.grid(row=xrow, column=0, padx=default_pad, pady=default_pad, sticky='w')
        # Name entry
        self.name_e = tk.Entry(self, font=('normal', fontsize))
        self.name_e.grid(row=xrow, column=1, padx=default_pad, pady=default_pad)
        self.name_e.focus()
        # </editor-fold>

        # <editor-fold desc="PORTIONS Label + Entry">
        # Portions label
        lbl_str = 'Porciones: '
        lbl = tk.Label(self, text=lbl_str, font=('bold', fontsize))
        xrow += 1
        lbl.grid(row=xrow, column=0, padx=default_pad, pady=default_pad, sticky='w')
        # Portions entry
        self.portions_e = tk.Entry(self, font=('normal', fontsize))
        self.portions_e.grid(row=xrow, column=1, padx=default_pad, pady=default_pad)
        # portions_e.focus()
        # </editor-fold>

        # <editor-fold desc="DURATION Label + Combobox">
        # Duration label
        lbl_str = 'Duracion: '
        lbl = tk.Label(self, text=lbl_str, font=('bold', fontsize))
        xrow += 1
        lbl.grid(row=xrow, column=0, padx=default_pad, pady=default_pad, sticky='w')
        # Durations combobox
        filename = path.join(abs_path, 'aux_files/durations.dat')
        with open(filename) as f:
            lista = [x.strip() for x in f]
        self.durations_cb = ttk.Combobox(self, values=lista, width=20, state='readonly')
        self.durations_cb.current(0)
        self.durations_cb.grid(column=1, row=xrow, padx=default_pad, pady=default_pad, sticky='w')
        xrow += 1
        # </editor-fold>

        # <editor-fold desc="DIFFICULTY Label + Combobox">
        lbl_str = 'Dificultad: '
        lbl = tk.Label(self, text=lbl_str, font=('bold', fontsize))
        xrow += 1
        lbl.grid(row=xrow, column=0, padx=10, pady=10, sticky='w')
        # Difficulties combobox
        difficulty_levels = [x + 1 for x in range(5)]
        self.difficulties_cb = ttk.Combobox(self, values = difficulty_levels, width=20, state='readonly')
        self.difficulties_cb.current(0)
        self.difficulties_cb.grid(column=1, row=xrow, padx=10, pady=10, sticky='w')
        xrow += 1
        # </editor-fold>

        # <editor-fold desc="NEW RECIPE Tree">
        columns = ['Ingrediente',
                   'Cantidad',
                   'Unidades']

        self.tree = ttk.Treeview(self, columns=columns, show='headings', height=10)
        # Define headings
        for c in columns:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=120)

        self.tree.grid(row=1, column=2, columnspan=1, rowspan=15, padx=15, pady=default_pad, sticky='n')
        # </editor-fold>

        # <editor-fold desc="SELECT INGREDIENTS Button">
        button_text = 'SELECCIONAR INGREDIENTES'
        button_width = 30
        button_color = 'light cyan'
        button_font_size = 11

        select_ing_button = tk.Button(self,
                                  text=button_text,
                                  command=lambda: ChooseIngredientsWindow(self,abs_path, []),
                                  width=button_width)

        select_ing_button.grid(row=xrow, column=0, columnspan = 2, sticky='w', padx=default_pad, pady=default_pad)
        select_ing_button.config(bg=button_color)
        select_ing_button.config(font=button_font_size)
        # </editor-fold>

        # <editor-fold desc="GUARDAR RECETA Button">
        button_text = 'GUARDAR RECETA'
        button_width = 20
        button_color = 'pale green'
        button_font_size = 11

        save_rcp_button = tk.Button(self,
                                      text=button_text,
                                      command=lambda: self.save_recipe(),
                                      width=button_width)

        save_rcp_button.grid(row=xrow + 1, column=0, columnspan = 2, sticky='w', padx=default_pad, pady=default_pad)
        save_rcp_button.config(bg=button_color)
        save_rcp_button.config(font=button_font_size)
        # </editor-fold>
