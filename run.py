# usage:
# 1. Install python-dotenv
# 2. Set your env variables in a `.env` file
# 3. Put your test nodes into the `samples` folder
# 3. Run `python run.py samples/nodes.jsonld`
from dotenv import load_dotenv
load_dotenv()


import os
import json
import argparse
from hestia_earth.utils.pipeline import to_string
from hestia_earth.utils.api import api_url, _safe_get_request
from hestia_earth.models.preload_requests import enable_preload as models_enable_preload
from hestia_earth.validation.preload_requests import enable_preload
from hestia_earth.validation import validate


parser = argparse.ArgumentParser(description='Run validation on nodes.')
parser.add_argument('--file-id', type=str,
                    help='The ID of the file on HESTIA.')
parser.add_argument('--filepath', type=str,
                    help='The path of the file containing the nodes.')
args = parser.parse_args()


def _enable_mock_models():
    models_enable_preload(os.path.join('.', 'models-search-results.json'), overwrite_existing=False, use_glossary=True)
    enable_preload(os.path.join('.', 'validation-search-results.json'), overwrite_existing=False, use_glossary=True)


def main():
    if args.filepath:
        print(f"processing {args.filepath}")
        filename = args.filepath.split('.')[0]
        with open(args.filepath) as f:
            data = json.load(f)
    elif args.file_id:
        file_data = _safe_get_request(f"{api_url()}/files/{args.file_id}")
        filename = args.file_id
        data = _safe_get_request(file_data['hestiaPath'])
        with open(f"samples/{args.file_id}.json", 'w') as f:
            f.write(to_string(data, indent=2))

    _enable_mock_models()

    data = validate(data if isinstance(data, list) else data.get('nodes', [data]))

    dest_filepath = f"samples/{filename}-validated.json"
    print('Storing results in', dest_filepath)
    with open(dest_filepath, 'w') as f:
        f.write(to_string(data, indent=2))


if __name__ == "__main__":
    main()
