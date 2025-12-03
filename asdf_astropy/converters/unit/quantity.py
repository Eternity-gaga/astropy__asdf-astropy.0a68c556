from asdf.extension import Converter
from asdf.tags.core.ndarray import NDArrayType


class QuantityConverter(Converter):
    tags = 'tag:stsci.edu:asdf/unit/quantity-*',
    types = ('astropy.units.quantity.Quantity',
        'astropy.coordinates.distances.Distance')

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert a Quantity or Distance object to a YAML tree."""
        return {
            'value': obj.value,
            'unit': str(obj.unit)
        }

    def from_yaml_tree(self, node, tag, ctx):
        """Convert a YAML tree node back to a Quantity or Distance object."""
        from astropy import units as u
        from astropy.units import Quantity
        from astropy.coordinates import Distance
        
        value = node['value']
        unit = u.Unit(node['unit'])
        
        if tag.startswith('tag:stsci.edu:asdf/unit/quantity-'):
            return Quantity(value, unit)
        elif tag.startswith('tag:stsci.edu:asdf/unit/distance-'):
            return Distance(value, unit)
        else:
            raise ValueError(f"Unknown tag: {tag}")
