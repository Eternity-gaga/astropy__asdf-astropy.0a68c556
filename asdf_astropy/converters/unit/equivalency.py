from asdf.extension import Converter


class EquivalencyConverter(Converter):
    tags = 'tag:astropy.org:astropy/units/equivalency-*',
    types = 'astropy.units.equivalencies.Equivalency',

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert an Equivalency object to a YAML tree structure."""
        return {
            'name': obj.name,
            'equivalencies': [(func.__name__, args, kwargs) 
                            for func, args, kwargs in obj.equivalencies]
        }

    def from_yaml_tree(self, node, tag, ctx):
        """Reconstruct an Equivalency object from a YAML node."""
        from astropy.units import equivalencies
        equiv_list = []
        for func_name, args, kwargs in node['equivalencies']:
            func = getattr(equivalencies, func_name)
            equiv_list.append((func, args, kwargs))
        return equivalencies.Equivalency(equiv_list, name=node.get('name'))
