from asdf.extension import Converter


class TimeDeltaConverter(Converter):
    tags = ("tag:astropy.org:astropy/time/timedelta-*",)
    types = ("astropy.time.core.TimeDelta",)

    def to_yaml_tree(self, obj, tag, ctx):
        """TODO: Implement this function"""
        return {
            'value': obj.value,
            'format': obj.format,
            'scale': obj.scale,
            'location': obj.location
        }

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.time.core import TimeDelta

        return TimeDelta.info._construct_from_dict(node)
