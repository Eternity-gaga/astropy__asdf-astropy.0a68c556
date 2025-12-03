from asdf.extension import Converter
from asdf.tags.core.ndarray import NDArrayType


class SpectralCoordConverter(Converter):
    tags = ("tag:astropy.org:astropy/coordinates/spectralcoord-*",)
    types = ("astropy.coordinates.spectral_coordinate.SpectralCoord",)

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert a SpectralCoord object into a YAML-serializable dictionary."""
        tree = {
            "value": obj.value,
            "unit": obj.unit.to_string(),
        }
    
        if hasattr(obj, "observer") and obj.observer is not None:
            tree["observer"] = obj.observer
    
        if hasattr(obj, "target") and obj.target is not None:
            tree["target"] = obj.target
        
        return tree

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.coordinates.spectral_coordinate import SpectralCoord

        value = node["value"]
        if isinstance(value, NDArrayType):
            # TODO: Why doesn't NDArrayType work?  This needs some research
            # and documentation.  See similar note in QuantityConverter.
            value = value._make_array()

        return SpectralCoord(
            value,
            unit=node["unit"],
            observer=node.get("observer"),
            target=node.get("target"),
        )
