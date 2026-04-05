
import tkinter as tk
from tkinter import ttk
from os import path
import json
from aux_modules.classes.ing_class import Ingredient

class NewIngredientWindow(tk.Toplevel):

    def save_ingredient(self):

        # Ingredient object creation
        ingredient = Ingredient(self.name_e.get())

        # Ingredient attributes
        ingredient.long_name = self.name_e.get()
        ingredient.category = self.categories_cb.get()
        ingredient.units = self.units_cb.get()

        # Is vegan?
        if ingredient.category[-3:] == '(v)':
            ingredient.is_vegan = True
        else:
            ingredient.is_vegan = False

        # Check if there's a name before saving
        if not ingredient.long_name:
            warning = tk.Toplevel()
            warning.title("WARNING")
            warning.geometry("400x100")
            msg = tk.Label(warning, text='Al menos dame un nombre !', font=24)
            msg.pack(pady=20)
        else:
            # Changing object r to JSON string
            json_str = json.dumps(ingredient.__dict__, indent=2)

            # Creation of recipe file as JSON format. Name with spaces removed
            json_filename = ingredient.long_name.replace(' ', '_').lower()

            # Todo: Check if the name is already in the database
            # exists = validate_ing_name(ap, ingredient.long_name)
            ingredient_exists = False

            if ingredient_exists:
                print('Can not save, that ingredient is already available')
            else:
                new_path = path.join(self.abs_path, f'ing_files/{json_filename}.json')
                with open(new_path, 'w') as file:
                    file.write(json_str)
                file.close()
                self.destroy()

                # Printout to terminal
                print(f'Ingredient saved as: {json_filename}.json')


    def __init__(self, parent, abs_path):
        super().__init__(parent)
        self.frame_parent = parent
        self.abs_path = abs_path

        # Window bar title
        self.title('FORMULARIO - NUEVO INGREDIENTE')

        xrow = 0
        fontsize = 12
        default_pad = 10

        # <editor-fold desc="TITLE Label">
        lbl_text = 'Cree su ingrediente'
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

        # <editor-fold desc="TIPO Label + Combobox">
        # Category label
        lbl_str = 'Tipo: '
        lbl = tk.Label(self, text=lbl_str, font=('bold', fontsize))
        xrow += 1
        lbl.grid(row=xrow, column=0, padx=default_pad, pady=default_pad, sticky='w')
        # Category combobox
        filename = path.join(abs_path, 'aux_files/categories.dat')
        with open(filename) as f:
            lista = [x.strip() for x in f]
        self.categories_cb = ttk.Combobox(self, values=lista, width=20, state='readonly')
        self.categories_cb.current(0)
        self.categories_cb.grid(column=1, row=xrow, padx=default_pad, pady=default_pad, sticky='w')
        xrow += 1
        # </editor-fold>

        # <editor-fold desc="UNIDADES Label + Combobox">
        # Units label
        lbl_str = 'Unidades: '
        lbl = tk.Label(self, text=lbl_str, font=('bold', fontsize))
        xrow += 1
        lbl.grid(row=xrow, column=0, padx=default_pad, pady=default_pad, sticky='w')
        # Units combobox
        filename = path.join(abs_path, 'aux_files/units.dat')
        with open(filename) as f:
            lista = [x.strip() for x in f]
        self.units_cb = ttk.Combobox(self, values=lista, width=20, state='readonly')
        self.units_cb.current(0)
        self.units_cb.grid(column=1, row=xrow, padx=default_pad, pady=default_pad, sticky='w')
        xrow += 1
        # </editor-fold>

        # <editor-fold desc="GUARDAR INGREDIENTE Button">
        button_text = 'GUARDAR INGREDIENTE'
        button_width = 20
        button_color = 'pale green'
        button_font_size = 11

        save_ing_button = tk.Button(self,
                                      text=button_text,
                                      command=lambda: self.save_ingredient(),
                                      width=button_width)

        save_ing_button.grid(row=xrow + 1, column=0, columnspan=2, sticky='ew', padx=default_pad, pady=default_pad)
        save_ing_button.config(bg=button_color)
        save_ing_button.config(font=button_font_size)
        # </editor-fold>
