from asdf.extension import Converter
from asdf.tags.core.ndarray import NDArrayType


class SpectralCoordConverter(Converter):
    tags = ("tag:astropy.org:astropy/coordinates/spectralcoord-*",)
    types = ("astropy.coordinates.spectral_coordinate.SpectralCoord",)

    def to_yaml_tree(self, obj, tag, ctx):
        node = {
            "value": obj.value,
            "unit": obj.unit,
        }

        if obj.observer is not None:
            node["observer"] = obj.observer

        if obj.target is not None:
            node["target"] = obj.target

        return node

    def from_yaml_tree(self, node, tag, ctx):
        """TODO: Implement this function"""
        from astropy.coordinates.spectral_coordinate import SpectralCoord
    
        value = node['value']
        unit = node['unit']
        observer = node.get('observer')
        target = node.get('target')
    
        return SpectralCoord(value, unit=unit, observer=observer, target=target)
