from asdf.extension import Converter


class TimeDeltaConverter(Converter):
    tags = ("tag:astropy.org:astropy/time/timedelta-*",)
    types = ("astropy.time.core.TimeDelta",)

    def to_yaml_tree(self, obj, tag, ctx):
        return obj.info._represent_as_dict()

    def from_yaml_tree(self, node, tag, ctx):
        """TODO: Implement this function"""
        from astropy.time import TimeDelta
        return TimeDelta(**node)
