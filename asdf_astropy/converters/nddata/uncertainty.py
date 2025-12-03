class UncertaintyConverter:
    tags = 'tag:astropy.org:astropy/nddata/uncertainty-*',
    types = ('astropy.nddata.nduncertainty.StdDevUncertainty',
        'astropy.nddata.nduncertainty.UnknownUncertainty',
        'astropy.nddata.nduncertainty.VarianceUncertainty')
    _class_name_to_code = {'StdDevUncertainty': 'stddev',
        'UnknownUncertainty': 'unknown', 'VarianceUncertainty': 'variance'}
    _class_code_to_name = {v: k for k, v in _class_name_to_code.items()}

    def from_yaml_tree(self, node, tag, ctx):
        """Convert a YAML node to an uncertainty object"""
        from astropy.nddata.nduncertainty import (StdDevUncertainty,
            UnknownUncertainty, VarianceUncertainty)
        
        class_name = self._class_code_to_name[node['uncertainty_type']]
        uncertainty_value = node['uncertainty_value']
        
        if class_name == 'StdDevUncertainty':
            return StdDevUncertainty(uncertainty_value)
        elif class_name == 'VarianceUncertainty':
            return VarianceUncertainty(uncertainty_value)
        elif class_name == 'UnknownUncertainty':
            return UnknownUncertainty(uncertainty_value)
        else:
            raise ValueError(f"Unknown uncertainty type: {class_name}")

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert an uncertainty object to a YAML node"""
        class_name = obj.__class__.__name__
        if class_name not in self._class_name_to_code:
            raise ValueError(f"Unsupported uncertainty type: {class_name}")
            
        return {
            'uncertainty_type': self._class_name_to_code[class_name],
            'uncertainty_value': obj.array.tolist()
        }
