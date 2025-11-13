import json
import sys
import io

# Set UTF-8 encoding for output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Load the notebook
with open(r'c:\Users\mmsou\Documents\Valerius Labs\Clients\SmartImpact\DEPREC\SI_Project_DEPREC.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

def extract_output(cell):
    """Extract text from cell outputs."""
    if 'outputs' not in cell:
        return ""

    texts = []
    for output in cell['outputs']:
        if 'text' in output:
            texts.append(''.join(output['text']))
        elif 'data' in output and 'text/plain' in output['data']:
            texts.append(''.join(output['data']['text/plain']))
    return '\n'.join(texts)

print("=" * 100)
print("COMPREHENSIVE DATA FLOW ANALYSIS: SI_Project_DEPREC.ipynb")
print("=" * 100)

# Key cells to analyze
analysis_map = {
    "CELL 11 - central_df creation": 11,
    "CELL 15 - credit_df filtering": 15,
    "CELL 24 - result_df enrichment": 24,
    "CELL 25 - result_df display": 25,
    "CELL 26 - pivot tables creation": 26,
    "CELL 27 - gwid_df display": 27,
    "CELL 28 - processor_df display": 28,
    "CELL 29 - corps_df display": 29,
    "CELL 30 - Totals validation": 30,
    "CELL 31 - central_df amount total": 31,
    "CELL 35 - Sales By Gateway loading": 35,
    "CELL 37 - Filtered sales_by_gateway": 37,
    "CELL 38 - total_rev calculation": 38,
    "CELL 39-42 - expect_deposit, occurred_deposits, difference": [39, 40, 41, 42],
}

for desc, cell_idx in analysis_map.items():
    if isinstance(cell_idx, list):
        for idx in cell_idx:
            if idx < len(nb['cells']):
                cell = nb['cells'][idx]
                print(f"\n{'='*100}")
                print(f"{desc.split('-')[0]} IDX {idx}")
                print('='*100)
                source = ''.join(cell.get('source', []))
                print("SOURCE:")
                print(source[:500] if len(source) > 500 else source)
                output = extract_output(cell)
                if output:
                    print("\nOUTPUT:")
                    print(output[:1000] if len(output) > 1000 else output)
    else:
        if cell_idx < len(nb['cells']):
            cell = nb['cells'][cell_idx]
            print(f"\n{'='*100}")
            print(desc)
            print('='*100)
            source = ''.join(cell.get('source', []))
            print("SOURCE:")
            print(source[:800] if len(source) > 800 else source)
            output = extract_output(cell)
            if output:
                print("\nOUTPUT:")
                print(output[:1500] if len(output) > 1500 else output)

print("\n" + "=" * 100)
print("SUMMARY OF KEY FINDINGS")
print("=" * 100)

# Extract key totals from Cell 30
cell_30 = nb['cells'][30]
output_30 = extract_output(cell_30)
print("\nKEY TOTALS FROM CELL 30:")
print(output_30)

# Extract sales by gateway info from subsequent cells
print("\n" + "=" * 100)
print("SALES BY GATEWAY ANALYSIS")
print("=" * 100)

for idx in range(35, min(43, len(nb['cells']))):
    cell = nb['cells'][idx]
    source = ''.join(cell.get('source', []))
    if any(keyword in source for keyword in ['expect_deposit', 'occurred_deposits', 'difference', 'total_rev', 'processed']):
        print(f"\n--- CELL {idx} ---")
        print("SOURCE:", source[:300])
        output = extract_output(cell)
        if output:
            print("OUTPUT:", output[:500])
