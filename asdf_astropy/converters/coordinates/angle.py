from asdf_astropy.converters.unit.quantity import QuantityConverter


class AngleConverter(QuantityConverter):
    tags = ("tag:astropy.org:astropy/coordinates/angle-*",)
    types = (
        "astropy.coordinates.angles.Angle",
        "astropy.coordinates.angles.core.Angle",
    )

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.coordinates.angles import Angle

        return Angle(super().from_yaml_tree(node, tag, ctx))


class LatitudeConverter(QuantityConverter):
    tags = ("tag:astropy.org:astropy/coordinates/latitude-*",)
    types = (
        "astropy.coordinates.angles.Latitude",
        "astropy.coordinates.angles.core.Latitude",
    )

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.coordinates.angles import Latitude

        return Latitude(super().from_yaml_tree(node, tag, ctx))


class LongitudeConverter(QuantityConverter):
    tags = ("tag:astropy.org:astropy/coordinates/longitude-*",)
    types = (
        "astropy.coordinates.angles.Longitude",
        "astropy.coordinates.angles.core.Longitude",
    )

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert a Longitude object to a YAML tree."""
        node = super().to_yaml_tree(obj, tag, ctx)
        node["wrap_angle"] = obj.wrap_angle
        return node

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.coordinates.angles import Longitude

        return Longitude(super().from_yaml_tree(node, tag, ctx), wrap_angle=node["wrap_angle"])
