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
    tags = ("tag:stsci.edu:asdf/time/time-*",)
    types = ("astropy.time.core.Time",)

    def to_yaml_tree(self, obj, tag, ctx):
        from astropy.time import Time

        base_format = obj.format
        if base_format == "byear":
            obj = Time(obj, format="byear_str")
        elif base_format == "jyear":
            obj = Time(obj, format="jyear_str")
        elif base_format in ("fits", "datetime", "plot_date", "ymdhms", "datetime64"):
            obj = Time(obj, format="isot")

        asdf_format = _ASTROPY_FORMAT_TO_ASDF_FORMAT.get(obj.format, obj.format)
        guessable_format = asdf_format in _GUESSABLE_FORMATS

        if obj.scale == "utc" and guessable_format and obj.isscalar and base_format == obj.format:
            return obj.value

        node = {
            "value": obj.value,
        }

        if not guessable_format:
            node["format"] = asdf_format

        if base_format != obj.format:
            node["base_format"] = base_format

        if obj.scale != "utc":
            node["scale"] = obj.scale

        if obj.location is not None:
            # The 1.0.0 and 1.1.0 tags differ in how location is represented.
            # In 1.0.0, there is a single "unit" property that is shared among
            # x, y, and z, and in 1.1.0 each is a quantity with its own unit.
            location = (
                {
                    "x": obj.location.x.value,
                    "y": obj.location.y.value,
                    "z": obj.location.z.value,
                    "unit": obj.location.unit,
                }
                if tag.endswith("1.0.0")
                else {
                    "x": obj.location.x,
                    "y": obj.location.y,
                    "z": obj.location.z,
                }
            )

            node["location"] = location

        return node

    def from_yaml_tree(self, node, tag, ctx):
        """Convert YAML tree representation back to astropy Time object"""
        from astropy.time import Time
        import astropy.units as u
        from astropy.coordinates import EarthLocation

        # Handle simple scalar case
        if isinstance(node, (str, float, np.ndarray)):
            return Time(node)

        # Get format information
        format = node.get("format", None)
        base_format = node.get("base_format", None)
        scale = node.get("scale", "utc")

        # Convert from ASDF format names to astropy format names if needed
        if format is not None:
            astropy_format = {v: k for k, v in _ASTROPY_FORMAT_TO_ASDF_FORMAT.items()}.get(format, format)
        else:
            astropy_format = None

        # Create the Time object
        value = node["value"]
        if astropy_format is not None:
            time = Time(value, format=astropy_format, scale=scale)
        else:
            time = Time(value, scale=scale)

        # Handle location if present
        if "location" in node:
            loc_node = node["location"]
            if tag.endswith("1.0.0"):
                x = loc_node["x"] * u.Unit(loc_node["unit"])
                y = loc_node["y"] * u.Unit(loc_node["unit"])
                z = loc_node["z"] * u.Unit(loc_node["unit"])
            else:
                x = loc_node["x"]
                y = loc_node["y"]
                z = loc_node["z"]
            location = EarthLocation(x=x, y=y, z=z)
            time.location = location

        # Restore original format if it was different
        if base_format is not None:
            time = Time(time, format=base_format)

        return time
