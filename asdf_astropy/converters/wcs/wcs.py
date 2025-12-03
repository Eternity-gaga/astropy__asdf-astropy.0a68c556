from asdf.extension import Converter

# These attributes don't end up in the hdulist and
# instead will be stored in "attrs"
_WCS_ATTRS = ("naxis", "colsel", "keysel", "key", "pixel_bounds")


class WCSConverter(Converter):
    tags = ("tag:astropy.org:astropy/wcs/wcs-*",)
    types = ("astropy.wcs.wcs.WCS",)

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.wcs import WCS

        hdulist = node["hdulist"]
        attrs = node["attrs"]

        if naxis := attrs.pop("naxis"):
            hdulist[0].header["naxis"] = naxis

        pixel_bounds = attrs.pop("pixel_bounds")

        wcs = WCS(hdulist[0].header, fobj=hdulist, **attrs)

        if wcs.sip is not None:
            # work around a bug in astropy where sip headers lose precision
            # see https://github.com/astropy/astropy/issues/17334
            wcs.sip = wcs._read_sip_kw(hdulist[0].header, attrs.get("key", " "))
            wcs.wcs.set()

        wcs.pixel_bounds = pixel_bounds
        return wcs

    def to_yaml_tree(self, wcs, tag, ctx):
        """Convert a WCS object to a YAML-serializable tree structure."""
        from astropy.io.fits import Header, HDUList, PrimaryHDU
    
        # Create a new header from the WCS
        header = Header()
        wcs.to_header(header)
    
        # Create an HDUList with the header
        hdulist = HDUList([PrimaryHDU(header=header)])
    
        # Extract the special attributes
        attrs = {}
        for attr in _WCS_ATTRS:
            if hasattr(wcs, attr):
                attrs[attr] = getattr(wcs, attr)
    
        # Store the remaining WCS attributes
        for key, value in wcs.__dict__.items():
            if key not in _WCS_ATTRS and not key.startswith('_'):
                attrs[key] = value
    
        return {
            "hdulist": hdulist,
            "attrs": attrs
        }
