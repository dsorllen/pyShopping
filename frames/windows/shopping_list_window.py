import tkinter as tk
import pyperclip

class ShoppingListWindow(tk.Toplevel):

    def dict_to_string(self, list_dict):
        list_string = []
        for ing in list_dict.items():
            ing_str = ing[0] + ': ' + str(ing[1])
            list_string.append(ing_str)
        return '\n'.join(list_string)

    def __init__(self, parent, abs_path, shopping_list, recipes):
        super().__init__(parent)
        self.frame_parent = parent
        self.abs_path = abs_path

        # Window bar title
        self.title('LISTA DE LA COMPRA')

        xrow = 0
        fontsize = 12
        default_pad = 10

        # <editor-fold desc="TITLE Label">
        rcps_str = '\n'.join(recipes)
        lbl_text = 'Ingredientes para:\n' + rcps_str
        lbl_color = 'navy'
        lbl_fontsize = fontsize + 2
        lbl = tk.Label(self, text=lbl_text, font=('bold', lbl_fontsize), fg=lbl_color)
        lbl.grid(row=0, column=0, padx=default_pad, pady=default_pad, sticky='w')
        # </editor-fold>

        # <editor-fold desc="Ingredients list">
        # Ingredient list label
        lbl_str = self.dict_to_string(shopping_list)
        lbl = tk.Label(self, text=lbl_str, font=('normal', fontsize))
        xrow += 1
        lbl.grid(row=xrow, column=0, padx=default_pad, pady=default_pad, sticky='we')
        # </editor-fold>

        # <editor-fold desc="COPY to CLIPBOARD BUTTON">
        button_width = 25
        button_font_size = 12
        button_padx = 10
        button_text = 'COPIAR al PORTAPAPELES'
        button_color = 'light cyan'

        clipboard_button = tk.Button(self,
                                  text=button_text,
                                  command=lambda: pyperclip.copy(lbl_str),
                                  width=button_width)

        xrow += 1
        clipboard_button.grid(row=xrow, column=0, padx=default_pad, pady=default_pad, sticky='e')
        clipboard_button.config(bg=button_color)
        clipboard_button.config(font=button_font_size)
        # </editor-fold>
