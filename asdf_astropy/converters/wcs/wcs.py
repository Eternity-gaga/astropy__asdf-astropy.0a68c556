from asdf.extension import Converter

# These attributes don't end up in the hdulist and
# instead will be stored in "attrs"
_WCS_ATTRS = ("naxis", "colsel", "keysel", "key", "pixel_bounds")


class WCSConverter(Converter):
    tags = 'tag:astropy.org:astropy/wcs/wcs-*',
    types = 'astropy.wcs.wcs.WCS',

    def from_yaml_tree(self, node, tag, ctx):
        """Convert YAML tree to WCS object"""
        from astropy.wcs import WCS

        wcs = WCS(node)
        if 'attrs' in node:
            for attr in _WCS_ATTRS:
                if attr in node['attrs']:
                    setattr(wcs, attr, node['attrs'][attr])
        return wcs

    def to_yaml_tree(self, wcs, tag, ctx):
        """Convert WCS object to YAML tree"""
        tree = wcs.to_header().todict()
        attrs = {}
        
        for attr in _WCS_ATTRS:
            if hasattr(wcs, attr):
                attrs[attr] = getattr(wcs, attr)
        
        if attrs:
            tree['attrs'] = attrs
            
        return tree
