#!/usr/bin/env python3

"""
Script to extract docstrings from a Python file and all its local imports
and compile them into a single Markdown file.
"""

import ast
import argparse
import re
from pathlib import Path
from typing import List, Set, Optional

# Regex to detect common markdown list items
LIST_MARKER_REGEX = re.compile(r"^\s*(-|\*|\+|\d+\.)\s")


def format_docstring(
    docstring: str, is_module: bool = False, node_name: Optional[str] = None
) -> str:
    """
    Formats a single docstring into Markdown.

    - First line becomes a header (# for module, ## for func/class).
    - Body is cleaned.
    - Sections like "Parameters", "Returns" are skipped.
    - Backticks are removed from the header.
    """
    if not docstring:
        return ""

    lines = [line.strip() for line in docstring.strip().split("\n")]
    if not lines:
        return ""

    header_level = "#" if is_module else "##"
    # Remove backticks from the header line
    title = lines[0].strip().replace("`", "")

    if not is_module and node_name:
        # For functions/classes, add the anchor link
        header = f"{header_level} <a href=\"#{node_name}\">{title}</a>"
    else:
        # For modules, just the title
        header = f"{header_level} {title}"

    body_lines = []
    # Stop keywords for sections we want to skip
    stop_keywords = (
        "Parameters",
        "Returns",
        "Yields",
        "Raises",
        "Attributes",
        "Parameters:",
        "Returns:",
        "Yields:",
        "Raises:",
        "Attributes:",
    )

    skipping_section = False
    for line in lines[1:]:
        if any(line.strip().startswith(keyword) for keyword in stop_keywords):
            skipping_section = True

        if not skipping_section:
            body_lines.append(line)

    # New logic to reflow/unwrap paragraphs
    reflowed_body = []
    current_line = ""

    for line in body_lines:
        if not line:  # Line is empty
            if current_line:
                reflowed_body.append(current_line)
                current_line = ""
            reflowed_body.append("")  # Keep the empty line

        elif LIST_MARKER_REGEX.match(line):  # Line is a list item
            if current_line:
                reflowed_body.append(current_line)
                current_line = ""
            reflowed_body.append(line)  # Add list item as is

        elif line.startswith((" ", "\t")):  # Line is indented (code block, etc.)
            if current_line:
                reflowed_body.append(current_line)
                current_line = ""
            reflowed_body.append(line)  # Add indented line as is

        else:  # Normal text line
            if not current_line:
                current_line = line
            else:
                current_line += " " + line

    # Add any trailing paragraph
    if current_line:
        reflowed_body.append(current_line)

    body = "\n".join(reflowed_body).strip()

    if body:
        return f"{header}\n\n{body}\n\n"
    else:
        return f"{header}\n\n"


def extract_documentation(
    entry_file: str, output_file: str, include_empty: bool = False
) -> None:
    """
    Main function to extract docs and write to the output file.
    """
    entry_path = Path(entry_file).resolve()
    base_dir = entry_path.parent
    files_to_process: List[Path] = [entry_path]
    processed_files: Set[Path] = set()
    all_markdown: List[str] = []

    print(f"Starting documentation extraction from: {entry_file}")
    print(f"Base directory: {base_dir}")

    while files_to_process:
        current_file = files_to_process.pop(0)
        if current_file in processed_files:
            continue

        print(f"Processing: {current_file.relative_to(base_dir)}")
        processed_files.add(current_file)

        try:
            with open(current_file, "r", encoding="utf-8") as f:
                content = f.read()
            tree = ast.parse(content)
        except Exception as e:
            print(f"  [Error] Could not parse {current_file}: {e}")
            continue

        # --- 1. Extract docstrings from this file's top-level nodes ---

        # Handle module docstring first
        module_docstring = ast.get_docstring(tree)
        if module_docstring:
            formatted_doc = format_docstring(module_docstring, is_module=True)
            all_markdown.append(formatted_doc)

        # Handle top-level functions and classes
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)):
                docstring = ast.get_docstring(node)
                node_name = node.name

                if docstring:
                    # Found a real docstring, format and add it
                    formatted_doc = format_docstring(
                        docstring, is_module=False, node_name=node_name
                    )
                    all_markdown.append(formatted_doc)

                elif include_empty and not node_name.startswith("_"):
                    # No docstring, not private, and flag is enabled:
                    # Generate a placeholder

                    # 1. Generate title from function name
                    title = node_name.replace("_", " ").capitalize()

                    # 2. Format as H2 with anchor
                    header = f"## <a href=\"#{node_name}\">{title}</a>"

                    # 3. Add "Coming soon..." body
                    body = "Coming soon..."

                    all_markdown.append(f"{header}\n\n{body}\n\n")

        # --- 2. Find new local imports to process ---
        for node in ast.walk(tree):
            import_path: Optional[Path] = None

            if isinstance(node, ast.Import):
                # e.g., import utils, other.module
                for alias in node.names:
                    name_parts = alias.name.split(".")
                    potential_path = base_dir / name_parts[0]
                    if potential_path.is_dir():
                        import_path = potential_path / "__init__.py"
                    else:
                        import_path = potential_path.with_suffix(".py")

            elif isinstance(node, ast.ImportFrom):
                # e.g., from . import utils
                # e.g., from .utils import helper
                if node.level > 0:  # Relative import
                    level_dir = current_file.parent
                    for _ in range(node.level - 1):
                        level_dir = level_dir.parent

                    if node.module:
                        module_parts = node.module.split(".")
                        potential_path = level_dir.joinpath(*module_parts)
                    else:
                        potential_path = level_dir

                    if potential_path.is_dir():
                        import_path = potential_path / "__init__.py"
                    else:
                        import_path = potential_path.with_suffix(".py")

                elif node.module:  # Absolute import (check if it's local)
                    name_parts = node.module.split(".")
                    potential_path = base_dir / name_parts[0]
                    if potential_path.is_dir():
                        import_path = potential_path / "__init__.py"
                    else:
                        import_path = potential_path.with_suffix(".py")

            if (
                import_path
                and import_path.exists()
                and import_path.is_file()
                and import_path.parent.is_relative_to(base_dir)
            ):
                if (
                    import_path not in processed_files
                    and import_path not in files_to_process
                ):
                    print(f"  Found local import: {import_path.relative_to(base_dir)}")
                    files_to_process.append(import_path)

    # --- 3. Write all collected markdown to the output file ---
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.writelines(all_markdown)
        print(f"\nSuccessfully generated documentation at: {output_file}")
    except Exception as e:
        print(f"\n[Error] Could not write to output file {output_file}: {e}")


def main():
    """
    Parses command-line arguments and runs the extractor.
    """
    parser = argparse.ArgumentParser(
        description="Extracts docstrings from a Python file and its local imports into a Markdown file.",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog="""
Example Usage:
  python doc_extractor.py --input-file my_app/main.py --output-file DOCS.md
""",
    )

    parser.add_argument(
        "--input-file",
        required=True,
        help="The main Python file to start processing from.",
    )
    parser.add_argument(
        "--output-file",
        required=True,
        help="The path to the final output Markdown file.",
    )

    parser.add_argument(
        "--include-empty-functions",
        action="store_true",
        help="Include placeholders for functions without docstrings.",
    )

    args = parser.parse_args()

    if not Path(args.input_file).exists():
        print(f"[Error] Input file not found: {args.input_file}")
        return

    extract_documentation(
        args.input_file, args.output_file, args.include_empty_functions
    )


if __name__ == "__main__":
    main()
