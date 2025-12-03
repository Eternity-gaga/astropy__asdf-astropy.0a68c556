from asdf.extension import Converter


class EquivalencyConverter(Converter):
    tags = ("tag:astropy.org:astropy/units/equivalency-*",)
    types = ("astropy.units.equivalencies.Equivalency",)

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert an Equivalency object to a YAML-compatible tree structure."""
        tree = []
        for equiv in obj:
            # Get the name of the equivalency function
            name = equiv.name if hasattr(equiv, 'name') else None
        
            # Handle special case for with_H0
            if name is None and "with_H0" in str(equiv):
                name = "with_H0"
        
            # Get the kwargs
            kwargs = equiv.kwargs if hasattr(equiv, 'kwargs') else {}
        
            # Prepare the node for this equivalency
            node = {
                "name": name,
                "kwargs_names": list(kwargs.keys()),
                "kwargs_values": list(kwargs.values())
            }
            tree.append(node)
    
        return tree

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.cosmology.units import with_H0
        from astropy.units import equivalencies

        components = []
        for equivalency_node in node:
            name = equivalency_node["name"]
            equivalency_method = with_H0 if name == "with_H0" else getattr(equivalencies, name)

            kwargs = dict(zip(equivalency_node["kwargs_names"], equivalency_node["kwargs_values"]))
            # astropy 7.0 deprecated factor, if it's None, don't provide it to spectral_density
            if "factor" in kwargs and name == "spectral_density" and kwargs["factor"] is None:
                del kwargs["factor"]
            components.append(equivalency_method(**kwargs))

        # The Equivalency class is a UserList that overrides __add__ to
        # provide special behavior when combined with another Equivalency.
        # We're using sum here to add each subsequent Equivalency to the
        # first so we end up with a single correctly combined Equivalency
        # object at the end.
        return sum(components[1:], components[0])
