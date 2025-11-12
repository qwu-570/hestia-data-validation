import ast
import json
import sys
import os
from functools import reduce
import argparse


def get_str_value(node):
    """
    Safely extract a simple string value from an AST node.
    Handles ast.Constant (Python 3.8+) and ast.Str (Python < 3.8).
    Returns None if the node is not a simple string.
    """
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    # For compatibility with Python < 3.8
    if isinstance(node, ast.Str):
        return node.s
    return None


def extract_validations_from_code(source_code: str) -> list:
    """
    Parses Python source code and extracts validation dicts
    containing 'level' and 'message' keys.

    Attributes all found dicts to the top-level function they are
    defined within.
    """
    validations = []

    try:
        # Parse the source code into an Abstract Syntax Tree
        tree = ast.parse(source_code)
    except SyntaxError as e:
        # We'll print the syntax error but continue processing other files
        print(f"Warning: Skipping file due to SyntaxError: {e}", file=sys.stderr)
        return []

    # --- MODIFIED LOGIC ---

    # Iterate through only the top-level nodes in the file's body
    # This will find top-level functions and classes.
    for top_node in tree.body:
        top_level_name = None

        # Check if the node is a top-level function
        if isinstance(top_node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            top_level_name = top_node.name

        # You could add logic for classes here if needed, e.g.:
        # elif isinstance(top_node, ast.ClassDef):
        #     # Logic to handle methods within classes
        #     pass

        # If we didn't find a top-level function, skip this node
        if not top_level_name:
            continue

        # Now, walk through ALL nodes *within* this top-level function
        for child_node in ast.walk(top_node):

            # We are only looking for dictionaries. We don't care
            # if we are inside a nested function or not.
            if isinstance(child_node, ast.Dict):
                details = {}

                # Iterate over the (key, value) pairs in the dict
                for key_node, value_node in zip(child_node.keys, child_node.values):
                    key_str = get_str_value(key_node)
                    value_str = get_str_value(value_node)

                    # We only care about 'level' and 'message' keys
                    # with simple string values
                    if key_str in ["level", "message"] and value_str is not None:
                        details[key_str] = value_str

                # If we found both keys, add it to our list
                # using the TOP-LEVEL function name.
                if "level" in details and "message" in details:
                    validations.append(
                        {
                            "function": top_level_name,  # <-- Uses the top-level name
                            "level": details["level"],
                            "message": details["message"],
                        }
                    )

    # --- END MODIFIED LOGIC ---

    return validations


def find_duplicated_messages(validations: dict):
    grouped_validations = reduce(
        lambda prev, curr: prev
        | {curr["message"]: prev.get(curr["message"], []) + [curr]},
        validations,
        {},
    )
    duplicated_validations = [
        key for key, value in grouped_validations.items() if len(value) > 1
    ]
    if duplicated_validations:
        print(f"\n⚠️  Warning: these messages are duplicated:")
        for message in duplicated_validations:
            print(f'- "{message}"')


def main():
    """
    Main function to parse arguments, scan files, extract validations,
    and write the result to a JSON file.
    """
    # --- 1. Set up Argument Parser ---
    parser = argparse.ArgumentParser(
        description="Extracts validation 'level' and 'message' dicts from Python functions."
    )
    parser.add_argument(
        "-i",
        "--input-folder",
        required=True,
        help="The directory to scan for .py files (scans recursively).",
    )
    parser.add_argument(
        "-o", "--output-file", required=True, help="The path to the output JSON file."
    )
    args = parser.parse_args()

    # --- 2. Scan Directory and Process Files ---
    all_validations = []
    print(f"Scanning for .py files in: {args.input_folder}")

    for root, dirs, files in os.walk(args.input_folder):
        for filename in files:
            if filename.endswith(".py"):
                filepath = os.path.join(root, filename)
                print(f"Processing: {filepath}")

                try:
                    with open(filepath, "r", encoding="utf-8") as f:
                        source_code = f.read()

                    # Extract validations from this file's code
                    validations_from_file = extract_validations_from_code(source_code)
                    all_validations.extend(validations_from_file)

                except FileNotFoundError:
                    print(f"Error: File not found at '{filepath}'", file=sys.stderr)
                except Exception as e:
                    print(f"Error reading file {filepath}: {e}", file=sys.stderr)

    # --- 3. Format and Write Output JSON ---
    output_data = {"validations": all_validations}

    find_duplicated_messages(all_validations)

    try:
        with open(args.output_file, "w", encoding="utf-8") as out_f:
            json.dump(output_data, out_f, indent=2)

        print(f"\n✅ Success! Extracted {len(all_validations)} validation(s).")
        print(f"Results saved to: {args.output_file}")

    except IOError as e:
        print(
            f"\n❌ Error: Could not write to output file {args.output_file}",
            file=sys.stderr,
        )
        print(f"{e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ An unexpected error occurred during writing: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
