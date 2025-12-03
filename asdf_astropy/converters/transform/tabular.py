from .core import TransformConverterBase

__all__ = ["TabularConverter"]


class TabularConverter(TransformConverterBase):
    """
    ASDF support for serializing tabular models.
    """
    tags = 'tag:stsci.edu:asdf/transform/tabular-*',
    types = ('astropy.modeling.tabular.Tabular1D',
        'astropy.modeling.tabular.Tabular2D')

    def to_yaml_tree_transform(self, model, tag, ctx):
        """Convert the tabular model to a YAML tree."""
        node = {
            'fill_value': model.fill_value,
            'method': model.method,
            'points': model.points,
            'lookup_table': model.lookup_table,
            'bounds_error': model.bounds_error
        }
        return node

    def from_yaml_tree_transform(self, node, tag, ctx):
        """Convert the YAML tree to a tabular model."""
        from astropy.modeling.tabular import Tabular1D, Tabular2D
        
        ndim = len(node['points'])
        if ndim == 1:
            model_class = Tabular1D
        else:
            model_class = Tabular2D
            
        return model_class(
            points=node['points'],
            lookup_table=node['lookup_table'],
            method=node['method'],
            bounds_error=node['bounds_error'],
            fill_value=node['fill_value']
        )
