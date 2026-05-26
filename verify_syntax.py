#!/usr/bin/env python
"""Verify syntax and imports for morphology and reporting modules."""

import sys
import py_compile
import ast

def check_syntax(filepath):
    """Check Python syntax."""
    try:
        py_compile.compile(filepath, doraise=True)
        return True, "Syntax OK"
    except py_compile.PyCompileError as e:
        return False, str(e)

def check_imports(filepath):
    """Check imports are valid."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            tree = ast.parse(f.read(), filename=filepath)
        imports = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                imports.append(f"{node.module}")
        return True, imports
    except SyntaxError as e:
        return False, str(e)

def main():
    files_to_check = [
        ("morphology/morphology_analysis.py", [
            "os", "collections", "cv2", "numpy", "common.image_io"
        ]),
        ("reporting/final_report.py", [
            "os", "collections"
        ])
    ]
    
    all_pass = True
    
    for filepath, expected_imports in files_to_check:
        print(f"\n{'='*60}")
        print(f"Checking: {filepath}")
        print('='*60)
        
        # Syntax check
        ok, msg = check_syntax(filepath)
        if ok:
            print(f"✓ Syntax check: PASSED")
        else:
            print(f"✗ Syntax check: FAILED")
            print(f"  Error: {msg}")
            all_pass = False
            continue
        
        # Import check
        ok, imports = check_imports(filepath)
        if not ok:
            print(f"✗ Import parse: FAILED - {imports}")
            all_pass = False
            continue
        
        print(f"✓ Imports found: {imports}")
        for expected in expected_imports:
            if expected in imports:
                print(f"  ✓ {expected}")
            else:
                print(f"  ✗ MISSING: {expected}")
                all_pass = False
    
    print(f"\n{'='*60}")
    if all_pass:
        print("✓ ALL CHECKS PASSED")
        return 0
    else:
        print("✗ SOME CHECKS FAILED")
        return 1

if __name__ == "__main__":
    sys.exit(main())
