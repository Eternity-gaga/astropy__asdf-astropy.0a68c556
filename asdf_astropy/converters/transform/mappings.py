from asdf.extension import Converter

from .core import TransformConverterBase


class IdentityConverter(TransformConverterBase):
    """
    ASDF support for serializing the Identity model.
    """

    tags = ("tag:stsci.edu:asdf/transform/identity-*",)
    types = ("astropy.modeling.mappings.Identity",)

    def to_yaml_tree_transform(self, model, tag, ctx):
        node = {}
        if model.n_inputs != 1:
            node["n_dims"] = model.n_inputs
        return node

    def from_yaml_tree_transform(self, node, tag, ctx):
        from astropy.modeling.mappings import Identity

        return Identity(node.get("n_dims", 1))


class RemapAxesConverter(TransformConverterBase):
    """
    ASDF support for serializing the Mapping model
    """

    tags = ("tag:stsci.edu:asdf/transform/remap_axes-*",)
    types = ("astropy.modeling.mappings.Mapping",)

    def to_yaml_tree_transform(self, model, tag, ctx):
        """TODO: Implement this function"""
        node = {}
        node["mapping"] = model.mapping
        if model.n_inputs != len(model.mapping):
            node["n_inputs"] = model.n_inputs
        return node

    def from_yaml_tree_transform(self, node, tag, ctx):
        from astropy.modeling.models import Mapping

        return Mapping(tuple(node["mapping"]), node.get("n_inputs"))


class UnitsMappingConverter(Converter):
    """
    ASDF support for serializing the UnitsMapping model.
    Note that this converter does not inherit from TransformConverterBase,
    because the inputs and outputs are written differently
    from other models.
    """
    tags = 'tag:astropy.org:astropy/transform/units_mapping-*',
    types = 'astropy.modeling.mappings.UnitsMapping',

    def to_yaml_tree(self, model, tag, ctx):
        """Convert UnitsMapping model to YAML tree"""
        node = {
            'input_units': model.input_units,
            'output_units': model.output_units,
        }
        if model.inputs is not None:
            node['inputs'] = list(model.inputs)
        if model.outputs is not None:
            node['outputs'] = list(model.outputs)
        return node

    def from_yaml_tree(self, node, tag, ctx):
        """Convert YAML tree to UnitsMapping model"""
        from astropy.modeling.mappings import UnitsMapping
        
        input_units = node['input_units']
        output_units = node['output_units']
        inputs = node.get('inputs')
        outputs = node.get('outputs')
        
        return UnitsMapping(input_units, output_units, inputs=inputs, outputs=outputs)
