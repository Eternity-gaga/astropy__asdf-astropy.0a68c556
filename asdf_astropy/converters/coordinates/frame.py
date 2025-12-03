from asdf.extension import Converter

from asdf_astropy.converters.utils import import_type


class FrameConverter(Converter):

    def __init__(self, tags, frame_type_name):
        """Initialize the converter with specific tags and frame type name"""
        self._tags = tags
        self._frame_type_name = frame_type_name
        self._frame_type = None

    @property
    def tags(self):
        """Return the tags associated with this converter"""
        return self._tags

    @property
    def types(self):
        """Return the frame type class that this converter handles"""
        if self._frame_type is None:
            self._frame_type = import_type(self._frame_type_name)
        return [self._frame_type]

    @property
    def frame_type(self):
        """Return the frame type name"""
        return self._frame_type_name

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert a frame object to a YAML tree"""
        from astropy.units import Quantity

        tree = {}
        for component in obj.get_representation_component_names():
            value = getattr(obj, component)
            component_tree = {
                "value": value.value,
                "unit": value.unit.to_string(),
            }
            if hasattr(value, 'wrap_angle'):
                component_tree['wrap_angle'] = Quantity(value.wrap_angle)
            tree[component] = component_tree
        return tree

    def from_yaml_tree(self, node, tag, ctx):
        """Convert a YAML tree back to a frame object"""
        from astropy.coordinates import Angle, Latitude, Longitude

        kwargs = {}
        for component, component_node in node.items():
            if component in ['ra', 'lon', 'l']:  # longitude-like components
                wrap_angle = Angle(component_node['wrap_angle']) if 'wrap_angle' in component_node else None
                kwargs[component] = Longitude(
                    component_node['value'],
                    unit=component_node['unit'],
                    wrap_angle=wrap_angle
                )
            elif component in ['dec', 'lat', 'b']:  # latitude-like components
                kwargs[component] = Latitude(
                    component_node['value'],
                    unit=component_node['unit']
                )
            else:  # other components
                kwargs[component] = Angle(
                    component_node['value'],
                    unit=component_node['unit']
                )

        frame_type = import_type(self._frame_type_name)
        return frame_type(**kwargs)


class LegacyICRSConverter(Converter):
    tags = ("tag:astropy.org:astropy/coordinates/frames/icrs-1.0.0",)
    # Leave the types list empty so that the 1.1.0 ICRS converter
    # is used on write.
    types = ()

    def to_yaml_tree(self, obj, tag, ctx):
        from astropy.units import Quantity

        return {
            "ra": {
                "value": obj.ra.value,
                "unit": obj.ra.unit.to_string(),
                "wrap_angle": Quantity(obj.ra.wrap_angle),
            },
            "dec": {
                "value": obj.dec.value,
                "unit": obj.dec.unit.to_string(),
            },
        }

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.coordinates import ICRS, Angle, Latitude, Longitude

        ra = Longitude(node["ra"]["value"], unit=node["ra"]["unit"], wrap_angle=Angle(node["ra"]["wrap_angle"]))

        dec = Latitude(node["dec"]["value"], unit=node["dec"]["unit"])

        return ICRS(ra=ra, dec=dec)
