import sys
import importlib.util

modules = [
    ('main', './main.py'),
    ('preprocessed', './preprocessed/preprocessed.py'),
    ('retina_edge_operators', './edges/retina_edge_operators.py'),
    ('frequency_analysis', './frequency/frequency_analysis.py')
]

for name, path in modules:
    try:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    except Exception as e:
        print(f'ERROR in {path}: {type(e).__name__}: {e}')
        sys.exit(1)

print('All modules passed syntax check')
