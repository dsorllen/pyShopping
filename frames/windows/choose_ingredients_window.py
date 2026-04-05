

import tkinter as tk
from tkinter import ttk
from os import path
from aux_modules.pull_ingredients import pull_ingredients
from frames.windows.new_ing_window import NewIngredientWindow

class ChooseIngredientsWindow(tk.Toplevel):

    # <editor-fold desc="ADD INGREDIENT to RECIPE method">
    def add_ingredient(self):
        ingredient = self.ing_tree.item(self.ing_tree.focus())['values']
        # If no ingredient is selected show a warning message to user.
        if len(ingredient) == 0:
            warning = tk.Toplevel()
            warning.title('Warning!')
            lbl_str = 'Por favor, seleccione un ingrediente'
            lbl = tk.Label(warning, text=lbl_str, font=('bold', 18), fg='red')
            lbl.pack(padx=30, pady=30)
        # Else prompt a window for the required quantity
        else:
            quantity_prompt = tk.Toplevel()
            quantity_prompt.title('Defina la cantidad + ENTER')

            lbl_str = f'{ingredient[0]} '
            lbl = tk.Label(quantity_prompt, text=lbl_str, font=('bold', self.fontsize + 4))
            lbl.grid(row=0, column=0, padx=10, pady=10, sticky='w')

            lbl_str = f'Cantidad [{ingredient[2]}]: '
            lbl = tk.Label(quantity_prompt, text=lbl_str, font=('bold', self.fontsize))
            lbl.grid(row=1, column=0, padx=10, pady=10, sticky='w')

            quantity_e = tk.Entry(quantity_prompt, font=('normal', self.fontsize))
            quantity_e.grid(row=1, column=1, padx=10, pady=10)
            quantity_e.focus()

            def confirm(event):
                line = [ingredient[0], quantity_e.get(), ingredient[2]]
                self.rcp_tree.insert('', tk.END, values=line)
                quantity_prompt.destroy()
            # Make it valid with an keyboard ENTER
            quantity_e.bind('<Return>', confirm)
    # </editor-fold>

    # <editor-fold desc="REMOVE INGREDIENT from RECIPE method">
    def remove_ingredient(self):
        try:
            chosen_ingredient = self.rcp_tree.focus()
            self.rcp_tree.delete(chosen_ingredient)
        except:
            warning = tk.Toplevel()
            warning.title('Warning!')
            lbl_str = 'Por favor, seleccione un ingrediente de la receta'
            lbl = tk.Label(warning, text=lbl_str, font=('bold', 18), fg='red')
            lbl.pack(padx=30, pady=30)
            print('No item selected')
    # </editor-fold>

    # <editor-fold desc="VALIDATE INGREDIENTS method">
    def validate_ingredients(self):
        # Clean upper tree content
        for i in self.frame_parent.tree.get_children():
            self.frame_parent.tree.delete(i)
        # Get selected ingredients and add them to the previous window tree
        ingredient_line = []
        for i in self.rcp_tree.get_children():
            for value in self.rcp_tree.item(i)['values']:
                ingredient_line.append(value)
            # Send the info of the ingredients to the upper window tree
            self.frame_parent.tree.insert('', tk.END, values=ingredient_line)
            ingredient_line = []
        # Close the Ingredient selection window
        self.destroy()
    # </editor-fold>

    # <editor-fold desc="PASS INGREDIENTS TO NEW WINDOW method">
    def pass_ingredients(self):
        ingredient_line = []
        for i in self.frame_parent.tree.get_children():
            for value in self.frame_parent.tree.item(i)['values']:
                ingredient_line.append(value)
            self.rcp_tree.insert('', tk.END, values=ingredient_line)
            ingredient_line = []
    # </editor-fold>

    def __init__(self, parent, abs_path, rcp_ingredients):
        super().__init__(parent)
        self.frame_parent = parent
        self.abs_path = abs_path

        # Window bar title
        self.title('SELECCION DE INGREDIENTES')

        self.fontsize = 12

        # <editor-fold desc="FILTER Label + Combobox">
        lbl_str = 'Filtrar por tipo: '
        lbl = tk.Label(self, text=lbl_str, font=('bold', self.fontsize))
        lbl.grid(row=0, column=0, padx=10, pady=10, sticky='w')
        # ------------------------------------------------------------------------------
        filename = path.join(abs_path,'aux_files/categories.dat')
        with open(filename) as f:
            lista = [x.strip() for x in f]
        lista.append('Todos')
        categories_cb = ttk.Combobox(self, values=lista, width=20, state='readonly')
        categories_cb.current(len(lista) - 1)
        categories_cb.grid(row=0, column=1, padx=10, pady=10)
        # </editor-fold>

        # <editor-fold desc="INGREDIENTS + RECIPE INGREDIENTS Treeviews">
        # Treeview columns
        cols = ['Ingrediente',
                   'Tipo',
                   'Unidades'
                   ]
        # Treeview creation
        self.ing_tree = ttk.Treeview(self, columns=cols, show='headings', height=20)
        self.rcp_tree = ttk.Treeview(self, columns=cols, show='headings', height=20)
        # Define headings
        for c in cols:
            self.ing_tree.heading(c, text=c)
            self.rcp_tree.heading(c, text=c)

            self.ing_tree.column(c, width=160)
            self.rcp_tree.column(c, width=110)

        # Positioning
        self.ing_tree.grid(row=1, column=0, columnspan=4, rowspan=15, padx=15, pady=10)
        self.rcp_tree.grid(row=1, column=6, columnspan=3, rowspan=15, padx=15, pady=10)
        # </editor-fold>

        # <editor-fold desc="FILL Treeviews FUNCTIONS">
        # Load ingredients to Ingredients Treeview
        pull_ingredients(abs_path, self.ing_tree, categories_cb.get())
        self.pass_ingredients()

        # Creation of filter linked to value in categories combobox
        def tree_filter(event):
            pull_ingredients(abs_path, self.ing_tree, categories_cb.get())
        categories_cb.bind('<<ComboboxSelected>>', tree_filter)

        # For EDIT case, to show current ingredients
        if len(rcp_ingredients) > 0:
            for ing in rcp_ingredients:
                line = [ing[0], ing[1], ing[2]]
                self.rcp_tree.insert('', tk.END, values=line)
        # </editor-fold>

        # <editor-fold desc="ADD INGREDIENT Button">
        button_text = '>>>'
        button_width = 10
        button_color = 'light cyan'
        button_font_size = 12

        add_button = tk.Button(self,
                                text=button_text,
                                command=lambda: self.add_ingredient(),
                                width=button_width)

        add_button.grid(row = 3, column =5, padx = 10, pady = 10)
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
                               command=lambda: self.remove_ingredient(),
                               width=button_width)

        remove_button.grid(row = 6, column =5, padx = 10, pady = 10)
        remove_button.config(bg=button_color)
        remove_button.config(font=button_font_size)
        # </editor-fold>

        # <editor-fold desc="NEW INGREDIENT Button">
        button_text = 'CREAR'
        button_width = 10
        button_color = 'pale green'
        button_font_size = 12

        newing_button = tk.Button(self,
                                  text=button_text,
                                  command=lambda: NewIngredientWindow(self.frame_parent, self.abs_path),
                                  width=button_width)

        newing_button.grid(row=8, column=5, padx=10, pady=10)
        newing_button.config(bg=button_color)
        newing_button.config(font=button_font_size)
        # </editor-fold>

        # <editor-fold desc="VALIDATE Button">
        button_text = 'VALIDAR'
        button_width = 10
        button_color = 'pale green'
        button_font_size = 12

        validate_button = tk.Button(self,
                               text=button_text,
                               command=lambda: self.validate_ingredients(),
                               width=button_width)

        validate_button.grid(row = 0, column =7, padx = 10, pady = 10)
        validate_button.config(bg=button_color)
        validate_button.config(font=button_font_size)
        # </editor-fold>
