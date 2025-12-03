from asdf.extension import Converter


class SlicedWCSConverter(Converter):
    tags = 'tag:astropy.org:astropy/wcs/slicedwcs-*',
    types = 'astropy.wcs.wcsapi.wrappers.sliced_wcs.SlicedLowLevelWCS',

    def from_yaml_tree(self, node, tag, ctx):
        """Convert YAML node to SlicedLowLevelWCS object"""
        from astropy.wcs.wcsapi.wrappers.sliced_wcs import SlicedLowLevelWCS
        from astropy.wcs.wcsapi import BaseLowLevelWCS
        
        wcs = ctx.from_yaml_tree(node['wcs'], ctx=ctx)
        slices = tuple(node['slices'])
        return SlicedLowLevelWCS(wcs, slices)

    def to_yaml_tree(self, sl, tag, ctx):
        """Convert SlicedLowLevelWCS object to YAML node"""
        return {
            'wcs': ctx.to_yaml_tree(sl._wcs, ctx=ctx),
            'slices': list(sl._slices)
        }
