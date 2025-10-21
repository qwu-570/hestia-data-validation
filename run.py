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
from hestia_earth.utils.api import api_url, _safe_get_request, download_hestia
from hestia_earth.models.preload_requests import enable_preload as models_enable_preload
from hestia_earth.validation.preload_requests import enable_preload
from hestia_earth.validation import validate


parser = argparse.ArgumentParser(description='Run validation on nodes.')
parser.add_argument('--file-id', type=str,
                    help='The ID of the file on HESTIA.')
parser.add_argument('--filepath', type=str,
                    help='The path of the file containing the nodes.')
parser.add_argument('--node-id', type=str,
                    help='The ID of the node to recalculate.')
parser.add_argument('--node-type', type=str,
                    help='The Type of the node to recalculate. Can be determined by the model to run when specified.')
parser.add_argument('--data-state', type=str, default='original',
                    choices=['original', 'recalculated'],
                    help='DataState of nodes found in file or on the platform.')
args = parser.parse_args()


def _enable_mock_models():
    models_enable_preload(os.path.join('.', 'models-search-results.json'), overwrite_existing=False, use_glossary=True)
    enable_preload(os.path.join('.', 'validation-search-results.json'), overwrite_existing=False, use_glossary=True)


def _safe_download_node(node: dict, data_state):
    return (
        download_hestia(node['@id'], node['@type'], data_state=data_state) or
        download_hestia(node['@id'], node['@type'])
    )


def _download_node(node: dict):
    data = _safe_download_node(node, data_state=args.data_state)
    # include site and cycle
    if data.get('cycle', {}).get('@id'):
        data['cycle'] = _safe_download_node(data['cycle'], data_state='recalculated')
    if data.get('site', {}).get('@id'):
        data['site'] = _safe_download_node(data['site'], data_state='recalculated')
    return data


def main():
    if args.filepath:
        print(f"processing {args.filepath}")
        filename = args.filepath.split('.')[0]
        with open(args.filepath) as f:
            data = json.load(f)
    elif args.file_id:
        file_data = _safe_get_request(f"{api_url()}/files/{args.file_id}")
        filename = f"samples/{args.file_id}"
        data = _safe_get_request(file_data['hestiaPath'])
        with open(f"{filename}.json", 'w') as f:
            f.write(to_string(data, indent=2))
    elif args.node_type and args.node_id:
        data = [_download_node({'@type': args.node_type, '@id': args.node_id})]
        filename = f"samples/{'-'.join([args.node_type, args.node_id])}"
        os.environ['VALIDATE_EXISTING_NODES'] = 'true'

    _enable_mock_models()

    data = validate(data if isinstance(data, list) else data.get('nodes', [data]))

    dest_filepath = f"{filename}-validated.json"
    print('Storing results in', dest_filepath)
    with open(dest_filepath, 'w') as f:
        f.write(to_string(data, indent=2))


if __name__ == "__main__":
    main()
