import warnings

from asdf.extension import Converter


class UnitConverter(Converter):
    tags = ('tag:stsci.edu:asdf/unit/unit-*',
        'tag:astropy.org:astropy/units/unit-*')
    types = ('astropy.units.core.CompositeUnit',
        'astropy.units.core.IrreducibleUnit',
        'astropy.units.core.NamedUnit', 'astropy.units.core.PrefixUnit',
        'astropy.units.core.Unit', 'astropy.units.core.UnitBase',
        'astropy.units.core.UnrecognizedUnit',
        'astropy.units.function.mixin.IrreducibleFunctionUnit',
        'astropy.units.function.mixin.RegularFunctionUnit')

    def select_tag(self, obj, tags, ctx):
        """Select the appropriate tag for the unit object."""
        for tag in tags:
            if tag.startswith('tag:astropy.org:astropy/units/unit-'):
                return tag
        return tags[0]

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert unit object to YAML-serializable tree (string representation)."""
        return str(obj)

    def from_yaml_tree(self, node, tag, ctx):
        """Reconstruct unit object from YAML tree (string representation)."""
        from astropy import units as u
        return u.Unit(node, parse_strict='warn')
