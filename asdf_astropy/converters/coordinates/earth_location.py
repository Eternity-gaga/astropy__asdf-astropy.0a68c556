from asdf.extension import Converter


class EarthLocationConverter(Converter):
    tags = ("tag:astropy.org:astropy/coordinates/earthlocation-*",)
    types = ("astropy.coordinates.earth.EarthLocation",)

    def to_yaml_tree(self, obj, tag, ctx):
        """TODO: Implement this function"""
        return {
            'x': obj.x.value,
            'y': obj.y.value,
            'z': obj.z.value,
            'unit': str(obj.x.unit)
        }

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.coordinates.earth import EarthLocation

        return EarthLocation.info._construct_from_dict(node)
