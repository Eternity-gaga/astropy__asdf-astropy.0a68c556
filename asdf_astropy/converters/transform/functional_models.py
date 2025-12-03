from packaging.version import parse as parse_version

from asdf_astropy.converters.helpers import parse_tag_version

from .core import TransformConverterBase, parameter_to_value


class ConstantConverter(TransformConverterBase):
    """
    ASDF support for serializing the Const1D and Const2D models.
    """
    _2D_MIN_VERSION = parse_version('1.4.0')
    tags = 'tag:stsci.edu:asdf/transform/constant-*',
    types = ('astropy.modeling.functional_models.Const1D',
        'astropy.modeling.functional_models.Const2D')

    def to_yaml_tree_transform(self, model, tag, ctx):
        """Convert the model to a YAML tree."""
        return {"value": parameter_to_value(model.value)}

    def from_yaml_tree_transform(self, node, tag, ctx):
        """
        Convert YAML node into model.
        
        Parameters
        ----------
        node : dict
            ASDF node
        tag : str
            Tag of the model being converted
        ctx : object
            ASDF context
            
        Returns
        -------
        astropy.modeling.Model
            Constant model instance
        """
        from astropy.modeling.models import Const1D, Const2D
        
        tag_version = parse_tag_version(tag)
        if tag_version >= self._2D_MIN_VERSION:
            return Const2D(node["value"])
        return Const1D(node["value"])
