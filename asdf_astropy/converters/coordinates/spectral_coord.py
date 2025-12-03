from asdf.extension import Converter
from asdf.tags.core.ndarray import NDArrayType


class SpectralCoordConverter(Converter):
    tags = 'tag:astropy.org:astropy/coordinates/spectralcoord-*',
    types = 'astropy.coordinates.spectral_coordinate.SpectralCoord',

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert a SpectralCoord object to a YAML tree."""
        from astropy.units import Quantity
        
        tree = {}
        if isinstance(obj.value, Quantity):
            tree['value'] = obj.value.value
            tree['unit'] = str(obj.value.unit)
        else:
            tree['value'] = obj.value
        
        # Store other relevant attributes
        if hasattr(obj, 'observer'):
            tree['observer'] = obj.observer
        if hasattr(obj, 'target'):
            tree['target'] = obj.target
        if hasattr(obj, 'doppler_rest'):
            tree['doppler_rest'] = obj.doppler_rest
        if hasattr(obj, 'doppler_convention'):
            tree['doppler_convention'] = obj.doppler_convention
            
        return tree

    def from_yaml_tree(self, node, tag, ctx):
        """Convert a YAML tree back to a SpectralCoord object."""
        from astropy.coordinates.spectral_coordinate import SpectralCoord
        from astropy.units import Unit
        
        value = node['value']
        if 'unit' in node:
            value = value * Unit(node['unit'])
            
        kwargs = {}
        if 'observer' in node:
            kwargs['observer'] = node['observer']
        if 'target' in node:
            kwargs['target'] = node['target']
        if 'doppler_rest' in node:
            kwargs['doppler_rest'] = node['doppler_rest']
        if 'doppler_convention' in node:
            kwargs['doppler_convention'] = node['doppler_convention']
            
        return SpectralCoord(value, **kwargs)
