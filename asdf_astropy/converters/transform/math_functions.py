from .core import TransformConverterBase

_MODEL_NAMES = [
    "AbsoluteUfunc",
    "AddUfunc",
    "ArccosUfunc",
    "ArccoshUfunc",
    "ArcsinUfunc",
    "ArcsinhUfunc",
    "Arctan2Ufunc",
    "ArctanUfunc",
    "ArctanhUfunc",
    "CbrtUfunc",
    "CosUfunc",
    "CoshUfunc",
    "Deg2radUfunc",
    # DivideUfunc is an alias for True_divideUfunc
    "DivmodUfunc",
    "Exp2Ufunc",
    "ExpUfunc",
    "Expm1Ufunc",
    "FabsUfunc",
    "Floor_divideUfunc",
    "FmodUfunc",
    "HypotUfunc",
    "Log10Ufunc",
    "Log1pUfunc",
    "Log2Ufunc",
    "LogUfunc",
    "Logaddexp2Ufunc",
    "LogaddexpUfunc",
    # ModUfunc is an alias for RemainderUfunc
    "MultiplyUfunc",
    "NegativeUfunc",
    "PositiveUfunc",
    "PowerUfunc",
    "Rad2degUfunc",
    "ReciprocalUfunc",
    "RemainderUfunc",
    "RintUfunc",
    "SinUfunc",
    "SinhUfunc",
    "SqrtUfunc",
    "SquareUfunc",
    "SubtractUfunc",
    "TanUfunc",
    "TanhUfunc",
    "True_divideUfunc",
]


class MathFunctionsConverter(TransformConverterBase):
    """
    ASDF support for serializing the math functions models,
    each of which corresponds to a numpy ufunc.
    """
    tags = 'tag:stsci.edu:asdf/transform/math_functions-*',
    types = tuple('astropy.modeling.math_functions.' + m for m in _MODEL_NAMES)

    def to_yaml_tree_transform(self, model, tag, ctx):
        """Convert the math function model to a YAML tree."""
        # For these simple math functions, we just need to store the class name
        # as they typically don't have any parameters beyond their inputs
        return {'name': model.__class__.__name__}

    def from_yaml_tree_transform(self, node, tag, ctx):
        """Convert the YAML tree back to a math function model."""
        from astropy.modeling import math_functions
        
        # Get the model class from math_functions module using the stored name
        model_class = getattr(math_functions, node['name'])
        # Create and return an instance of the model
        return model_class()
