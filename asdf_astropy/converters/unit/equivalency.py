from asdf.extension import Converter


class EquivalencyConverter(Converter):
    tags = ("tag:astropy.org:astropy/units/equivalency-*",)
    types = ("astropy.units.equivalencies.Equivalency",)

    def to_yaml_tree(self, obj, tag, ctx):
        return [
            {"name": name, "kwargs_names": list(kw.keys()), "kwargs_values": list(kw.values())}
            for name, kw in zip(obj.name, obj.kwargs)
        ]

    def from_yaml_tree(self, node, tag, ctx):
        """Convert YAML tree back into an Astropy Equivalency object."""
        from astropy import units as u
    
        equivalencies = []
        for item in node:
            name = item['name']
            kwargs = dict(zip(item['kwargs_names'], item['kwargs_values']))
            equiv_func = getattr(u.equivalencies, name)
            equivalencies.append(equiv_func(**kwargs))
    
        return equivalencies[0] if len(equivalencies) == 1 else equivalencies
