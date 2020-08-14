from .site import validate_site


VALIDATE_NODE_TYPE = {
    'Site': lambda v: validate_site(v)
}


def validate_node(node: dict):
    node_type = node['type'] if 'type' in node else node['@type']
    validations = VALIDATE_NODE_TYPE[node_type](node) if node_type in VALIDATE_NODE_TYPE else []
    return list(filter(lambda v: v is not True, validations))
