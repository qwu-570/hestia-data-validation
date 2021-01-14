# usage:
# 1. Install python-dotenv
# 2. Set your env variables in a `.env` file
# 3. Put your test nodes into the `samples` folder
# 3. Run `python run.py samples/nodes.jsonld`
from dotenv import load_dotenv
load_dotenv()


import sys
import json
from hestia_earth.validation import validate


def main(args):
    filepath = args[0]
    with open(filepath) as f:
        data = json.load(f)

    print(f"processing {filepath}")
    data = validate(data.get('nodes', data))

    with open(f"{filepath}-validated", 'w') as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
