from .core import TransformConverterBase


class SplineConverter(TransformConverterBase):
    """
    ASDF support for serializing 1D spline models
    """
    tags = 'tag:stsci.edu:asdf/transform/spline1d-*',
    types = 'astropy.modeling.spline.Spline1D',

    def to_yaml_tree_transform(self, model, tag, ctx):
        """Convert a spline model to a YAML tree representation."""
        node = {
            'knots': model.t,
            'coefficients': model.c,
            'degree': model.k,
            'extrapolate': model.ext
        }
        return node

    def from_yaml_tree_transform(self, node, tag, ctx):
        """Reconstruct a spline model from a YAML tree representation."""
        from astropy.modeling.spline import Spline1D
        
        return Spline1D(
            knots=node['knots'],
            coefficients=node['coefficients'],
            degree=node['degree'],
            extrapolate=node['extrapolate']
        )
