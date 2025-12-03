from .core import TransformConverterBase

__all__ = ["TabularConverter"]


class TabularConverter(TransformConverterBase):
    """
    ASDF support for serializing tabular models.
    """

    tags = ("tag:stsci.edu:asdf/transform/tabular-*",)
    types = (
        "astropy.modeling.tabular.Tabular1D",
        "astropy.modeling.tabular.Tabular2D",
    )

    def to_yaml_tree_transform(self, model, tag, ctx):
        node = {}
        if model.fill_value is not None:
            node["fill_value"] = model.fill_value
        node["lookup_table"] = model.lookup_table
        node["points"] = list(model.points)
        node["method"] = str(model.method)
        node["bounds_error"] = model.bounds_error

        return node

    def from_yaml_tree_transform(self, node, tag, ctx):
        """TODO: Implement this function"""
        from astropy.modeling.tabular import Tabular1D, Tabular2D
    
        # Determine model type from tag
        if '1d' in tag.lower():
            model_class = Tabular1D
        else:
            model_class = Tabular2D
    
        # Get required parameters from node
        lookup_table = node['lookup_table']
        points = node['points']
        method = node['method']
        bounds_error = node['bounds_error']
    
        # Optional parameter
        fill_value = node.get('fill_value')
    
        # Create and return the model
        return model_class(
            points=points,
            lookup_table=lookup_table,
            method=method,
            bounds_error=bounds_error,
            fill_value=fill_value,
            name=node.get('name')
        )
