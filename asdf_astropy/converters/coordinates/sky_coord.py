from asdf.extension import Converter


class SkyCoordConverter(Converter):
    tags = 'tag:astropy.org:astropy/coordinates/skycoord-*',
    types = 'astropy.coordinates.sky_coordinate.SkyCoord',

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert SkyCoord object to YAML-compatible dictionary"""
        return {
            'ra': obj.ra.value,
            'dec': obj.dec.value,
            'unit': str(obj.ra.unit),
            'frame': obj.frame.name
        }

    def from_yaml_tree(self, node, tag, ctx):
        """Reconstruct SkyCoord object from YAML dictionary"""
        from astropy.coordinates import SkyCoord
        import astropy.units as u
        
        return SkyCoord(
            ra=node['ra'],
            dec=node['dec'],
            unit=node['unit'],
            frame=node['frame']
        )
