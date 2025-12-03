from asdf.extension import Converter


class SlicedWCSConverter(Converter):
    tags = ("tag:astropy.org:astropy/wcs/slicedwcs-*",)
    types = ("astropy.wcs.wcsapi.wrappers.sliced_wcs.SlicedLowLevelWCS",)

    def from_yaml_tree(self, node, tag, ctx):
        """TODO: Implement this function"""
        from astropy.wcs.wcsapi.wrappers.sliced_wcs import SlicedLowLevelWCS
    
        slices_array = []
        for s in node["slices_array"]:
            if isinstance(s, dict):
                slices_array.append(slice(s["start"], s["stop"], s["step"]))
            else:
                slices_array.append(s)
    
        return SlicedLowLevelWCS(node["wcs"], slices_array)

    def to_yaml_tree(self, sl, tag, ctx):
        slices_array = []

        for s in sl._slices_array:
            if isinstance(s, slice):
                slices_array.append(
                    {
                        "start": s.start,
                        "stop": s.stop,
                        "step": s.step,
                    },
                )
            else:
                slices_array.append(s)
        return {
            "wcs": sl._wcs,
            "slices_array": slices_array,
        }
