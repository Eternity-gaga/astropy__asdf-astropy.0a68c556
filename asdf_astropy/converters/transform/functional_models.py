from packaging.version import parse as parse_version

from asdf_astropy.converters.helpers import parse_tag_version

from .core import TransformConverterBase, parameter_to_value


class ConstantConverter(TransformConverterBase):
    """
    ASDF support for serializing the Const1D and Const2D models.
    """

    # The 'dimensions' property was added in 1.4.0,
    # previously all values were 1D.
    _2D_MIN_VERSION = parse_version("1.4.0")

    tags = ("tag:stsci.edu:asdf/transform/constant-*",)
    types = (
        "astropy.modeling.functional_models.Const1D",
        "astropy.modeling.functional_models.Const2D",
    )

    def to_yaml_tree_transform(self, model, tag, ctx):
        """Convert constant model to YAML tree structure."""
        node = {"value": parameter_to_value(model.amplitude)}
    
        if parse_tag_version(tag) >= self._2D_MIN_VERSION:
            if model.__class__.__name__ == "Const1D":
                node["dimensions"] = 1
            else:  # Const2D
                node["dimensions"] = 2
    
        return node

    def from_yaml_tree_transform(self, node, tag, ctx):
        from astropy.modeling.functional_models import Const1D, Const2D

        if parse_tag_version(tag) < self._2D_MIN_VERSION:
            return Const1D(node["value"])

        if node["dimensions"] == 1:
            return Const1D(node["value"])

        if node["dimensions"] == 2:  # noqa: PLR2004
            return Const2D(node["value"])

        msg = f"Invalid dimensions: {node['dimensions']}"
        raise RuntimeError(msg)
