from os import path
import json

def markdown_generator(abs_path, json_filename):

    # Path with recipe json files
    rcps_path = path.join(abs_path, 'rcp_files')
    # Opening each json recipe file
    file_path = path.join(rcps_path, f'{json_filename}.json')
    recipe = json.load(open(file_path, 'r'))

    # Path to save recipe Markdown
    md_filename = json_filename + '.md'
    md_path = path.join(abs_path,f'markdowns/{md_filename}')

    with open(md_path, 'w') as f_md:
        f_md.write(f'# {recipe['name']}\n')
        f_md.write(f'## Ingredientes\n')
        for ing in recipe['ingredients']:
            f_md.write(f'- {ing[1]} {ing[2]} {ing[0]}\n')
        f_md.write('\n')
        f_md.write(f'## Proceso ({recipe['portions']} porciones, {recipe['duration']} min) \n')
