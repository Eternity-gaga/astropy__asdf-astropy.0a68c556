from asdf.extension import Converter


class EarthLocationConverter(Converter):
    tags = 'tag:astropy.org:astropy/coordinates/earthlocation-*',
    types = 'astropy.coordinates.earth.EarthLocation',

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert EarthLocation object to a YAML-compatible tree structure"""
        return {
            'lon': obj.lon.value,
            'lat': obj.lat.value,
            'height': obj.height.value,
            'unit': str(obj.lon.unit),
            'ellipsoid': obj.ellipsoid
        }

    def from_yaml_tree(self, node, tag, ctx):
        """Convert YAML tree structure back to EarthLocation object"""
        from astropy.coordinates import EarthLocation
        from astropy import units as u
        
        return EarthLocation(
            lon=node['lon'] * u.Unit(node['unit']),
            lat=node['lat'] * u.Unit(node['unit']),
            height=node['height'] * u.Unit(node['unit']),
            ellipsoid=node.get('ellipsoid', None)
        )
