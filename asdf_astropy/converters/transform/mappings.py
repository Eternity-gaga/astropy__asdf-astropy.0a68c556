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
        node = {"mapping": list(model.mapping)}
        if model.n_inputs > max(model.mapping) + 1:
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

    tags = ("tag:astropy.org:astropy/transform/units_mapping-*",)
    types = ("astropy.modeling.mappings.UnitsMapping",)

    def to_yaml_tree(self, model, tag, ctx):
        node = {}

        if model.name is not None:
            node["name"] = model.name

        inputs = []
        outputs = []
        for i, o, m in zip(model.inputs, model.outputs, model.mapping):
            input_ = {
                "name": i,
                "allow_dimensionless": model.input_units_allow_dimensionless[i],
            }
            if m[0] is not None:
                input_["unit"] = m[0]
            if model.input_units_equivalencies is not None and i in model.input_units_equivalencies:
                input_["equivalencies"] = model.input_units_equivalencies[i]
            inputs.append(input_)

            output = {
                "name": o,
            }
            if m[-1] is not None:
                output["unit"] = m[-1]
            outputs.append(output)

        node["unit_inputs"] = inputs
        node["unit_outputs"] = outputs

        return node

    def from_yaml_tree(self, node, tag, ctx):
        """TODO: Implement this function"""
        from astropy.modeling.mappings import UnitsMapping

        name = node.get("name")
    
        # Process inputs
        input_units = {}
        input_units_allow_dimensionless = {}
        input_units_equivalencies = {}
        for input_ in node["unit_inputs"]:
            input_name = input_["name"]
            input_units[input_name] = input_.get("unit")
            input_units_allow_dimensionless[input_name] = input_["allow_dimensionless"]
            if "equivalencies" in input_:
                input_units_equivalencies[input_name] = input_["equivalencies"]
    
        # Process outputs
        output_units = {}
        for output in node["unit_outputs"]:
            output_name = output["name"]
            output_units[output_name] = output.get("unit")
    
        # Create mapping
        mapping = []
        for input_, output in zip(node["unit_inputs"], node["unit_outputs"]):
            mapping.append((input_.get("unit"), output.get("unit")))
    
        return UnitsMapping(
            mapping,
            input_units=input_units,
            output_units=output_units,
            input_units_allow_dimensionless=input_units_allow_dimensionless,
            input_units_equivalencies=input_units_equivalencies if input_units_equivalencies else None,
            name=name
        )
