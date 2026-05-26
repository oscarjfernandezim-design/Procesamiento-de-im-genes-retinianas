import ast
import sys

files = [
    'main.py',
    'preprocessed/preprocessed.py',
    'edges/retina_edge_operators.py',
    'frequency/frequency_analysis.py',
    'morphology/morphology_analysis.py'
]

all_pass = True
for filepath in files:
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
        ast.parse(code)
        print(f'✓ {filepath}')
    except SyntaxError as e:
        print(f'✗ {filepath}: SyntaxError at line {e.lineno}: {e.msg}')
        all_pass = False
        break
    except FileNotFoundError:
        print(f'✗ {filepath}: File not found')
        all_pass = False
        break
    except Exception as e:
        print(f'✗ {filepath}: {type(e).__name__}: {e}')
        all_pass = False
        break

if all_pass:
    print('\nAll files pass syntax check ✓')
    sys.exit(0)
else:
    print('\nSyntax check failed')
    sys.exit(1)
