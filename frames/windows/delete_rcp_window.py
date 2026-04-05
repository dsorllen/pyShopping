import tkinter as tk
import os

class DeleteRecipeWindow(tk.Toplevel):

    def delete_recipe(self, rcp_name):
        # From recipe file to its json filename
        filename = rcp_name.lower().rstrip().replace(' ','_') + '.json'
        full_path = os.path.join(self.abs_path, f'rcp_files/{filename}')
        # Remove file and close pop-up confirmation window
        os.remove(full_path),
        self.destroy()

    def __init__(self, parent, abs_path, rcp_dict):
        # If no recipe chosen warning message to select one
        if len(rcp_dict) == 0:
            super().__init__(parent)
            self.title('Warning')
            lbl_str = 'Por favor, seleccione una receta a eliminar'
            lbl = tk.Label(self, text=lbl_str, font=('bold', 18), fg='red')
            lbl.pack(padx=30, pady=30)
        else:
            super().__init__(parent)
            # Inheriting inputs
            self.frame_parent = parent
            self.abs_path = abs_path
            self.title('ELIMINAR RECETA')
            xrow = 0

            # <editor-fold desc=" Confirmation label">
            lbl_text = f'¿Quiere eliminar la receta: {rcp_dict['name']}?'
            lbl_color = 'red'
            lbl_fontsize = 14
            lbl = tk.Label(self, text=lbl_text, font=('bold', lbl_fontsize), fg=lbl_color)
            # columnspan = 2 to extend on both buttons, and centered using sticky = wens
            lbl.grid(row=xrow, column=0, columnspan=2, padx=10, pady=10, sticky='wens')
            xrow += 1
            # </editor-fold>

            # <editor-fold desc="Accept button">
            button_text = 'Si, al fuego'
            button_width = 20
            button_color = 'pale green'
            button_font_size = 11

            accept_button = tk.Button(self,
                                          text=button_text,
                                          command=lambda: self.delete_recipe(rcp_dict['name']),
                                          width=button_width)

            accept_button.grid(row=xrow, column=0, sticky='w', padx=10, pady=10)
            accept_button.config(bg=button_color)
            accept_button.config(font=button_font_size)
            # </editor-fold>

            # <editor-fold desc="Cancel button">
            button_text = 'No, mejor no'
            button_width = 20
            button_color = 'tomato'
            button_font_size = 11

            cancel_button = tk.Button(self,
                                          text=button_text,
                                          command=lambda: self.destroy(),
                                          width=button_width)

            cancel_button.grid(row=xrow, column=1, sticky='w', padx=10, pady=10)
            cancel_button.config(bg=button_color)
            cancel_button.config(font=button_font_size)
            # </editor-fold>