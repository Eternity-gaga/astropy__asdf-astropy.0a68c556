from asdf.extension import Converter

# These attributes don't end up in the hdulist and
# instead will be stored in "attrs"
_WCS_ATTRS = ("naxis", "colsel", "keysel", "key", "pixel_bounds")


class WCSConverter(Converter):
    tags = ("tag:astropy.org:astropy/wcs/wcs-*",)
    types = ("astropy.wcs.wcs.WCS",)

    def from_yaml_tree(self, node, tag, ctx):
        """TODO: Implement this function"""
        from astropy.io import fits
        from astropy.wcs import WCS
    
        # Create WCS object from the FITS hdulist
        hdulist = fits.HDUList.fromstring(node['hdulist'])
        wcs = WCS(hdulist[0].header)
    
        # Set additional attributes if they exist
        if 'attrs' in node:
            for attr, value in node['attrs'].items():
                setattr(wcs, attr, value)
    
        return wcs

    def to_yaml_tree(self, wcs, tag, ctx):
        hdulist = wcs.to_fits(relax=True)
        attrs = {a: getattr(wcs, a) for a in _WCS_ATTRS if hasattr(wcs, a)}
        return {"hdulist": hdulist, "attrs": attrs}
