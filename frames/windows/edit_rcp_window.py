
import tkinter as tk
from tkinter import ttk
from os import path
import json

from frames.windows.choose_ingredients_window import ChooseIngredientsWindow

class EditRecipeWindow(tk.Toplevel):
    def __init__(self, parent, abs_path, rcp_dict):
        # If no recipe selected from list, open a warning window
        if len(rcp_dict) == 0:
            super().__init__(parent)
            self.title('Warning')
            lbl_str = 'Por favor, seleccione una receta a editar'
            lbl = tk.Label(self, text=lbl_str, font=('bold', 18), fg='red')
            lbl.pack(padx=30, pady=30)

        else:
            super().__init__(parent)
            self.frame_parent = parent

            # Window bar title
            self.title('FORMULARIO - EDITAR RECETA')

            xrow = 0
            fontsize = 12

            # <editor-fold desc="TITLE Label">
            lbl_text = 'Modifique su receta'
            lbl_color = 'navy'
            lbl_fontsize = 14
            lbl = tk.Label(self, text=lbl_text, font=('bold', lbl_fontsize), fg=lbl_color)
            lbl.grid(row=0, column=0, padx=10, pady=10, sticky='w')
            # </editor-fold>

            # <editor-fold desc="NAME Label + Entry">
            # Name label
            lbl_str = 'Nombre: '
            lbl = tk.Label(self, text=lbl_str, font=('bold', fontsize))
            xrow += 1
            lbl.grid(row=xrow, column=0, padx=10, pady=10, sticky='w')
            # Name entry
            name_e = tk.Entry(self, font=('normal', fontsize))
            name_e.grid(row=xrow, column=1, padx=10, pady=10)
            name_e.focus()
            name_e.insert(0, rcp_dict['name'])
            # </editor-fold>

            # <editor-fold desc="PORTIONS Label + Entry">
            # Portions label
            lbl_str = 'Porciones: '
            lbl = tk.Label(self, text=lbl_str, font=('bold', fontsize))
            xrow += 1
            lbl.grid(row=xrow, column=0, padx=10, pady=10, sticky='w')
            # Portions entry
            portions_e = tk.Entry(self, font=('normal', fontsize))
            portions_e.grid(row=xrow, column=1, padx=10, pady=10)
            portions_e.insert(0, rcp_dict['portions'])
            # </editor-fold>

            # <editor-fold desc="DURATION Label + Combobox">
            # Duration label
            lbl_str = 'Duracion: '
            lbl = tk.Label(self, text=lbl_str, font=('bold', fontsize))
            xrow += 1
            lbl.grid(row=xrow, column=0, padx=10, pady=10, sticky='w')
            # Durations combobox
            filename = path.join(abs_path, 'aux_files/durations.dat')
            with open(filename) as f:
                lista = [x.strip() for x in f]
            durations_cb = ttk.Combobox(self, values=lista, width=20, state='readonly')
            durations_cb.current(lista.index(str(rcp_dict['duration'])))
            durations_cb.grid(column=1, row=xrow, padx=10, pady=10, sticky='w')
            xrow += 1
            # </editor-fold>

            # <editor-fold desc="DIFFICULTY Label + Combobox">
            lbl_str = 'Dificultad: '
            lbl = tk.Label(self, text=lbl_str, font=('bold', fontsize))
            xrow += 1
            lbl.grid(row=xrow, column=0, padx=10, pady=10, sticky='w')
            # Difficulties combobox
            difficulty_levels = [x + 1 for x in range(5)]
            difficulties_cb = ttk.Combobox(self, values = difficulty_levels, width=20, state='readonly')
            difficulties_cb.current(difficulty_levels.index(rcp_dict['difficulty']))
            difficulties_cb.grid(column=1, row=xrow, padx=10, pady=10, sticky='w')
            xrow += 1
            # </editor-fold>

            # <editor-fold desc="RECIPE Tree">
            columns = ['Ingrediente',
                       'Cantidad',
                       'Unidades']

            tree = ttk.Treeview(self, columns=columns, show='headings', height=10)
            # Define headings
            for c in columns:
                tree.heading(c, text=c)
                tree.column(c, width=120)

            tree.grid(row=1, column=2, columnspan=1, rowspan=15, padx=15, pady=10, sticky='n')

            file = rcp_dict['name'].replace(' ', '_').lower()
            file_path = path.join(abs_path, f'rcp_files/{file}.json')
            recipe = json.load(open(file_path, 'r'))

            for ing in recipe['ingredients']:
                line = [ing[0], ing[1], ing[2]]
                tree.insert('', tk.END, values=line)
            # </editor-fold>

            # <editor-fold desc="SELECT INGREDIENTS Button">
            button_text = 'EDITAR INGREDIENTES'
            button_width = 30
            button_color = 'light cyan'
            button_font_size = 11

            select_ing_button = tk.Button(self,
                                      text=button_text,
                                      command=lambda: ChooseIngredientsWindow(self,abs_path, recipe['ingredients']),
                                      width=button_width)

            select_ing_button.grid(row=xrow, column=0, columnspan = 2, sticky='w', padx=10, pady=10)
            select_ing_button.config(bg=button_color)
            select_ing_button.config(font=button_font_size)
            # </editor-fold>

            # <editor-fold desc="GUARDAR RECETA Button">
            button_text = 'GUARDAR CAMBIOS'
            button_width = 20
            button_color = 'pale green'
            button_font_size = 11

            save_rcp_button = tk.Button(self,
                                          text=button_text,
                                          command=lambda: print(button_text),
                                          width=button_width)

            save_rcp_button.grid(row=xrow + 1, column=0, columnspan = 2, sticky='w', padx=10, pady=10)
            save_rcp_button.config(bg=button_color)
            save_rcp_button.config(font=button_font_size)
            # </editor-fold>
