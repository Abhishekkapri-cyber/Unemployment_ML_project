import json

with open(r'c:\Users\Acer\OneDrive\Desktop\unemployment-ML-project\unemployment_analysis.ipynb', encoding='utf-8') as f:
    d = json.load(f)
for c in d['cells']:
    if c['cell_type'] == 'code':
        print(''.join(c['source']))
        print('\n#----------\n')
