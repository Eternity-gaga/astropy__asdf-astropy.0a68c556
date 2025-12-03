from asdf.extension import Converter


class MagUnitConverter(Converter):
    tags = 'tag:astropy.org:astropy/units/magunit-*',
    types = 'astropy.units.function.logarithmic.MagUnit',

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert a MagUnit to a YAML tree."""
        return {
            'physical_type': obj.physical_type,
            'unit': str(obj._unit)
        }

    def from_yaml_tree(self, node, tag, ctx):
        """Convert a YAML tree back to a MagUnit."""
        from astropy.units import mag
        from astropy.units.function.logarithmic import MagUnit
        
        physical_type = node.get('physical_type', None)
        unit = node['unit']
        
        if unit == 'AB':
            return mag.AB
        elif unit == 'ST':
            return mag.ST
        else:
            return MagUnit(unit, physical_type=physical_type)
