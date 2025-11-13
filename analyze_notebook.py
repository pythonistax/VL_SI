import json
import pandas as pd
import sys
import io

# Set UTF-8 encoding for output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Load the notebook
with open(r'c:\Users\mmsou\Documents\Valerius Labs\Clients\SmartImpact\DEPREC\SI_Project_DEPREC.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

print("=" * 80)
print("NOTEBOOK ANALYSIS: SI_Project_DEPREC.ipynb")
print("=" * 80)

# Function to extract text from outputs
def get_output_text(outputs):
    result = []
    for output in outputs:
        if 'text' in output:
            result.append(''.join(output['text']))
        elif 'data' in output:
            if 'text/plain' in output['data']:
                result.append(''.join(output['data']['text/plain']))
    return '\n'.join(result)

# Analyze each cell
for idx, cell in enumerate(nb['cells']):
    cell_type = cell.get('cell_type', 'unknown')
    source = ''.join(cell.get('source', []))

    # Look for key operations
    keywords = ['central_df', 'result_df', 'gwid_df', 'processor_df', 'corps_df',
                'filtered_sales_by_gateway', 'sales_by_gateway', 'expect_deposit',
                'occurred_deposits', 'difference', '.sum()', 'Total']

    if any(kw in source for kw in keywords) or (cell_type == 'markdown' and len(source) > 20):
        print(f"\n{'='*80}")
        print(f"CELL {idx} ({cell_type})")
        print('='*80)
        print("SOURCE:")
        print(source[:1000])

        if 'outputs' in cell and len(cell['outputs']) > 0:
            output_text = get_output_text(cell['outputs'])
            if output_text:
                print("\nOUTPUT:")
                print(output_text[:2000])
        print()
