import json
import sys

def convert_notebook_to_script(notebook_name, output_script_name):
    """
    Convert Jupyter notebook to Python script
    
    Args:
        notebook_name: Name of the .ipynb file (e.g., 'my_notebook.ipynb')
        output_script_name: Name for output .py file (e.g., 'my_script.py')
    """
    # Load notebook
    with open(notebook_name, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    # Open output file
    with open(output_script_name, 'w', encoding='utf-8') as out:
        out.write(f'# Converted from {notebook_name}\n\n')
        
        # Extract all code cells
        for cell in nb['cells']:
            if cell['cell_type'] == 'code':
                # Get cell source
                source = ''.join(cell.get('source', []))
                
                # Write to output
                out.write(source)
                out.write('\n\n')
    
    print(f'Successfully converted {notebook_name} -> {output_script_name}')

# Usage
if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python convert.py <notebook_name.ipynb> <output_name.py>")
        print("Example: python convert.py general_deprec_code.ipynb script.py")
    else:
        convert_notebook_to_script(sys.argv[1], sys.argv[2])