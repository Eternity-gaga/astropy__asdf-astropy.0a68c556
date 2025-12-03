import numpy as np
from asdf.extension import Converter
from asdf.tags.core.ndarray import NDArrayType

_GUESSABLE_FORMATS = {"iso", "byear", "jyear", "yday"}

_ASTROPY_FORMAT_TO_ASDF_FORMAT = {
    "isot": "iso",
    "byear_str": "byear",
    "jyear_str": "jyear",
}


class TimeConverter(Converter):
    tags = 'tag:stsci.edu:asdf/time/time-*',
    types = 'astropy.time.core.Time',

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert an Astropy Time object to a YAML tree for ASDF serialization."""
        from astropy.time import Time
        import numpy as np

        format = obj.format
        asdf_format = _ASTROPY_FORMAT_TO_ASDF_FORMAT.get(format, format)
        
        node = {
            'value': obj.value if obj.isscalar else NDArrayType(obj.value),
            'format': asdf_format,
            'scale': obj.scale,
        }
        
        if obj.location is not None:
            node['location'] = NDArrayType(obj.location.value)
            
        return node

    def from_yaml_tree(self, node, tag, ctx):
        """Convert a YAML tree to an Astropy Time object."""
        from astropy.time import Time
        from astropy.coordinates import EarthLocation
        import numpy as np
        
        value = node['value']
        format = node['format']
        scale = node['scale']
        
        # Convert format back to Astropy's format if needed
        astropy_format = None
        for k, v in _ASTROPY_FORMAT_TO_ASDF_FORMAT.items():
            if v == format:
                astropy_format = k
                break
        if astropy_format is None:
            astropy_format = format
            
        kwargs = {'scale': scale}
        if 'location' in node:
            kwargs['location'] = EarthLocation.from_geocentric(
                *node['location'], unit='m'
            )
            
        return Time(value, format=astropy_format, **kwargs)
