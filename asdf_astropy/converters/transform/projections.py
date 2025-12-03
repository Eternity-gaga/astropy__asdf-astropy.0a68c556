from .core import TransformConverterBase, import_type, parameter_to_value


class ProjectionConverter(TransformConverterBase):
    """
    ASDF support for serializing most projection models.
    An instance of this class must be created for each
    projection.

    Parameters
    ----------
    tags : list of str
        Tag patterns.
    pix2sky_type_name : str
        Fully-qualified type name of the projection's Pix2Sky model.
    sky2pix_type_name : str
        Fully-qualified type name of the projection's Sky2Pix model.
    """

    def __init__(self, tags, pix2sky_type_name, sky2pix_type_name):
        self._tags = tags
        self._pix2sky_type_name = pix2sky_type_name
        self._sky2pix_type_name = sky2pix_type_name
        self._pix2sky_type = import_type(pix2sky_type_name)
        self._sky2pix_type = import_type(sky2pix_type_name)

    @property
    def tags(self):
        return self._tags

    @property
    def types(self):
        return [self._pix2sky_type, self._sky2pix_type]

    @property
    def pix2sky_type(self):
        return self._pix2sky_type

    @property
    def sky2pix_type(self):
        return self._sky2pix_type

    def to_yaml_tree_transform(self, model, tag, ctx):
        return {'parameters': [parameter_to_value(p) for p in model.parameters]}

    def from_yaml_tree_transform(self, node, tag, ctx):
        model_type = self.pix2sky_type if 'Pix2Sky' in tag else self.sky2pix_type
        return model_type(*node['parameters'])
