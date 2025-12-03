from asdf_astropy.converters.helpers import get_tag_name

from .core import TransformConverterBase

__all__ = ["CompoundConverter"]


_OPERATOR_TO_TAG_NAME = {
    "+": "add",
    "-": "subtract",
    "*": "multiply",
    "/": "divide",
    "**": "power",
    "|": "compose",
    "&": "concatenate",
    "fix_inputs": "fix_inputs",
}


_TAG_NAME_TO_MODEL_METHOD = {
    "add": "__add__",
    "subtract": "__sub__",
    "multiply": "__mul__",
    "divide": "__truediv__",
    "power": "__pow__",
    "compose": "__or__",
    "concatenate": "__and__",
    "fix_inputs": "fix_inputs",
}


class CompoundConverter(TransformConverterBase):
    """
    ASDF serialization support for CompoundModel.
    """
    tags = ('tag:stsci.edu:asdf/transform/add-*',
        'tag:stsci.edu:asdf/transform/subtract-*',
        'tag:stsci.edu:asdf/transform/multiply-*',
        'tag:stsci.edu:asdf/transform/divide-*',
        'tag:stsci.edu:asdf/transform/power-*',
        'tag:stsci.edu:asdf/transform/compose-*',
        'tag:stsci.edu:asdf/transform/concatenate-*',
        'tag:stsci.edu:asdf/transform/fix_inputs-*')
    types = 'astropy.modeling.core.CompoundModel',

    def select_tag(self, model, tags, ctx):
        operator = model.op
        tag_name = _OPERATOR_TO_TAG_NAME.get(operator)
        if tag_name is None:
            raise ValueError(f"Unknown operator: {operator}")
        return get_tag_name(f"transform/{tag_name}", ctx)

    def to_yaml_tree_transform(self, model, tag, ctx):
        operator = model.op
        tag_name = _OPERATOR_TO_TAG_NAME.get(operator)
        if tag_name is None:
            raise ValueError(f"Unknown operator: {operator}")
        
        node = {
            'forward': [ctx.to_yaml_tree(c) for c in model._left],
            'operator': tag_name
        }
        
        if model._right is not None:
            node['backward'] = [ctx.to_yaml_tree(c) for c in model._right]
        
        return node

    def from_yaml_tree_transform(self, node, tag, ctx):
        from astropy.modeling.core import CompoundModel
        
        operator = node['operator']
        method_name = _TAG_NAME_TO_MODEL_METHOD.get(operator)
        if method_name is None:
            raise ValueError(f"Unknown operator: {operator}")
        
        forward = [ctx.from_yaml_tree(c) for c in node['forward']]
        if 'backward' in node:
            backward = [ctx.from_yaml_tree(c) for c in node['backward']]
        else:
            backward = None
        
        if len(forward) == 1 and (backward is None or len(backward) == 1):
            if backward is None:
                return forward[0]
            else:
                return getattr(forward[0], method_name)(backward[0])
        else:
            if backward is None:
                return CompoundModel(method_name, *forward)
            else:
                return CompoundModel(method_name, *forward, *backward)
