#!/usr/bin/env python3
"""
Helper script to organize extracted code snippets.
Use this to combine multiple code files or organize them by type.
"""

import os
import sys
import argparse
from pathlib import Path
from collections import defaultdict


def organize_code(input_dir, output_file="organized_code.txt"):
    """
    Combine all code files from a directory into one organized file.
    """
    code_files = []
    
    # Find all text files
    for file in Path(input_dir).glob("*.txt"):
        code_files.append(file)
    
    if not code_files:
        print(f"No code files found in {input_dir}")
        return
    
    code_files.sort()
    
    print(f"Found {len(code_files)} code files")
    print(f"Organizing into {output_file}...")
    
    with open(output_file, 'w', encoding='utf-8') as outfile:
        outfile.write("=" * 70 + "\n")
        outfile.write("EXTRACTED CODE FROM VIDEO\n")
        outfile.write("=" * 70 + "\n\n")
        
        for i, code_file in enumerate(code_files, 1):
            outfile.write(f"\n{'=' * 70}\n")
            outfile.write(f"FILE {i}: {code_file.name}\n")
            outfile.write(f"{'=' * 70}\n\n")
            
            try:
                with open(code_file, 'r', encoding='utf-8') as infile:
                    content = infile.read()
                    outfile.write(content)
                    outfile.write("\n\n")
            except Exception as e:
                outfile.write(f"Error reading file: {e}\n\n")
    
    print(f"Code organized into: {output_file}")
    print(f"\nYou can now share this file with AI to rebuild the project.")


def categorize_code(input_dir, output_dir="categorized_code"):
    """
    Categorize code files by type (e.g., Python, JavaScript, HTML, etc.)
    """
    Path(output_dir).mkdir(exist_ok=True)
    
    categories = defaultdict(list)
    
    # Common file extensions and their categories
    extensions = {
        '.py': 'python',
        '.js': 'javascript',
        '.jsx': 'javascript',
        '.ts': 'typescript',
        '.tsx': 'typescript',
        '.html': 'html',
        '.css': 'css',
        '.json': 'json',
        '.md': 'markdown',
        '.yml': 'yaml',
        '.yaml': 'yaml',
    }
    
    for file in Path(input_dir).glob("*.txt"):
        content = file.read_text(encoding='utf-8')
        
        # Try to detect language from content
        detected = 'unknown'
        
        if 'def ' in content or 'import ' in content or 'class ' in content:
            detected = 'python'
        elif 'function' in content or 'const ' in content or 'let ' in content:
            detected = 'javascript'
        elif '<html' in content or '<div' in content:
            detected = 'html'
        elif '{' in content and '}' in content and ':' in content:
            if '"' in content or "'" in content:
                detected = 'json'
        
        categories[detected].append((file.name, content))
    
    # Save categorized files
    for category, files in categories.items():
        cat_dir = Path(output_dir) / category
        cat_dir.mkdir(exist_ok=True)
        
        for filename, content in files:
            output_path = cat_dir / filename
            output_path.write_text(content, encoding='utf-8')
        
        print(f"Category '{category}': {len(files)} files")
    
    print(f"\nCategorized code saved to: {output_dir}/")


def main():
    parser = argparse.ArgumentParser(
        description="Organize extracted code snippets"
    )
    parser.add_argument(
        "input_dir",
        help="Directory containing extracted code files"
    )
    parser.add_argument(
        "-o", "--output",
        default="organized_code.txt",
        help="Output file for combined code (default: organized_code.txt)"
    )
    parser.add_argument(
        "-c", "--categorize",
        action="store_true",
        help="Categorize code by type instead of combining"
    )
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input_dir):
        print(f"Error: Directory not found: {args.input_dir}")
        sys.exit(1)
    
    if args.categorize:
        categorize_code(args.input_dir)
    else:
        organize_code(args.input_dir, args.output)


if __name__ == "__main__":
    main()

