from importlib import import_module

PKG = 'hestia_earth.validators'
VALIDATE_NODE_TYPE = {
    'Site': import_module('.site', package=PKG).validate
}


def validate_node(node: dict):
    return VALIDATE_NODE_TYPE[node['@type']](node) if node['@type'] in VALIDATE_NODE_TYPE else True
