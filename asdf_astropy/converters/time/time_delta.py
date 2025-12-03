from asdf.extension import Converter


class TimeDeltaConverter(Converter):
    tags = 'tag:astropy.org:astropy/time/timedelta-*',
    types = 'astropy.time.core.TimeDelta',

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert TimeDelta object to YAML tree representation"""
        return {
            'value': obj.value,
            'unit': str(obj.unit)
        }

    def from_yaml_tree(self, node, tag, ctx):
        """Convert YAML node back to TimeDelta object"""
        from astropy.time import TimeDelta
        from astropy import units as u
        return TimeDelta(node['value'], unit=u.Unit(node['unit']))
