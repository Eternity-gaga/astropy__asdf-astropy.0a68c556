from asdf.extension import Converter


class RepresentationConverter(Converter):
    tags = 'tag:astropy.org:astropy/coordinates/representation-*',
    types = ('astropy.coordinates.representation.CartesianDifferential',
        'astropy.coordinates.representation.CartesianRepresentation',
        'astropy.coordinates.representation.CylindricalDifferential',
        'astropy.coordinates.representation.CylindricalRepresentation',
        'astropy.coordinates.representation.PhysicsSphericalDifferential',
        'astropy.coordinates.representation.PhysicsSphericalRepresentation',
        'astropy.coordinates.representation.RadialDifferential',
        'astropy.coordinates.representation.RadialRepresentation',
        'astropy.coordinates.representation.SphericalCosLatDifferential',
        'astropy.coordinates.representation.SphericalDifferential',
        'astropy.coordinates.representation.SphericalRepresentation',
        'astropy.coordinates.representation.UnitSphericalCosLatDifferential',
        'astropy.coordinates.representation.UnitSphericalDifferential',
        'astropy.coordinates.representation.UnitSphericalRepresentation',
        'astropy.coordinates.representation.cartesian.CartesianDifferential',
        'astropy.coordinates.representation.cartesian.CartesianRepresentation',
        'astropy.coordinates.representation.cylindrical.CylindricalDifferential'
        ,
        'astropy.coordinates.representation.cylindrical.CylindricalRepresentation'
        ,
        'astropy.coordinates.representation.spherical.PhysicsSphericalDifferential'
        ,
        'astropy.coordinates.representation.spherical.PhysicsSphericalRepresentation'
        , 'astropy.coordinates.representation.spherical.RadialDifferential',
        'astropy.coordinates.representation.spherical.RadialRepresentation',
        'astropy.coordinates.representation.spherical.SphericalCosLatDifferential'
        ,
        'astropy.coordinates.representation.spherical.SphericalDifferential',
        'astropy.coordinates.representation.spherical.SphericalRepresentation',
        'astropy.coordinates.representation.spherical.UnitSphericalRepresentation'
        ,
        'astropy.coordinates.representation.spherical.UnitSphericalDifferential'
        ,
        'astropy.coordinates.representation.spherical.UnitSphericalCosLatDifferential'
        )

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert a representation object to a YAML tree."""
        components = {}
        for component in obj.components:
            components[component] = getattr(obj, component)
        return components

    def from_yaml_tree(self, node, tag, ctx):
        """Convert a YAML tree back to a representation object."""
        # Get the class from the tag
        class_name = tag.split('/')[-1].split('-')[0]
        module_name = 'astropy.coordinates.representation'
        
        # Import the appropriate class
        import importlib
        module = importlib.import_module(module_name)
        representation_class = getattr(module, class_name)
        
        # Create and return the representation object
        return representation_class(**node)
