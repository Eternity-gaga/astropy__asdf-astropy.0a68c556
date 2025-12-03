class UncertaintyConverter:
    tags = ("tag:astropy.org:astropy/nddata/uncertainty-*",)
    types = (
        "astropy.nddata.nduncertainty.StdDevUncertainty",
        "astropy.nddata.nduncertainty.UnknownUncertainty",
        "astropy.nddata.nduncertainty.VarianceUncertainty",
    )

    # Mapping of uncertainty class name (attribute of astropy.nddata)
    # and code "name" stored in the data file.
    # This will need to be separately versioned if the schema is updated.
    _class_name_to_code = {
        "StdDevUncertainty": "stddev",
        "UnknownUncertainty": "unknown",
        "VarianceUncertainty": "variance",
    }
    _class_code_to_name = {v: k for k, v in _class_name_to_code.items()}

    def from_yaml_tree(self, node, tag, ctx):
        """TODO: Implement this function"""
        from astropy.nddata.nduncertainty import (
            StdDevUncertainty,
            UnknownUncertainty,
            VarianceUncertainty,
        )

        # Get the class name from the code in the node
        class_name = self._class_code_to_name[node["name"]]
    
        # Create the appropriate uncertainty class instance
        if class_name == "StdDevUncertainty":
            uncertainty = StdDevUncertainty(node["array"])
        elif class_name == "UnknownUncertainty":
            uncertainty = UnknownUncertainty(node["array"])
        elif class_name == "VarianceUncertainty":
            uncertainty = VarianceUncertainty(node["array"])
        else:
            raise ValueError(f"Unknown uncertainty type: {class_name}")
    
        # Set the unit if present in the node
        if "unit" in node:
            uncertainty.unit = node["unit"]
    
        return uncertainty

    def to_yaml_tree(self, obj, tag, ctx):
        node = {
            "name": self._class_name_to_code[obj.__class__.__name__],
            "array": obj.array,
        }

        if obj.unit is not None:
            node["unit"] = obj.unit

        return node
