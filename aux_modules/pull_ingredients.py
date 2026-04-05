import os, json
from aux_modules.classes.ing_class import Ingredient
import tkinter as tk

def pull_ingredients(abs_path, arbol, tipo):

    # Clean treeview content
    for i in arbol.get_children():
        arbol.delete(i)

    # Getting ingredient files
    ings_path = os.path.join(abs_path, 'ing_files')
    json_files = os.listdir(ings_path)  # list of json files

    for file in json_files:
        # Opening each json file to get ingredient dict
        file_path = os.path.join(ings_path, file)
        ingredient = json.load(open(file_path, 'r'))
        # Creating an object from json
        i = Ingredient(ingredient['long_name'])
        i.category = ingredient['category']
        i.units = ingredient['units']
        # Creating line to insert in treeview
        line = [i.long_name, i.category, i.units]

        # Filter on ingredient type
        if tipo == 'Todos':
            arbol.insert('', tk.END, values=line)
        elif ingredient['category'] == tipo:
            arbol.insert('', tk.END, values=line)
        else:
            pass





