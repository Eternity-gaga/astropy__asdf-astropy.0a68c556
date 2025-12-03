from asdf.extension import Converter
from asdf.tags.core.ndarray import NDArrayType


class ColumnConverter(Converter):
    tags = (
        "tag:stsci.edu:asdf/core/column-*",
        "tag:stsci.edu:asdf/table/column-*",
    )
    types = (
        "astropy.table.column.Column",
        "astropy.table.column.MaskedColumn",
    )

    def to_yaml_tree(self, obj, tag, ctx):
        node = {"data": obj.data, "name": obj.name}

        if obj.description:
            node["description"] = obj.description

        if obj.unit:
            node["unit"] = obj.unit

        if obj.meta:
            node["meta"] = obj.meta

        return node

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.table import Column, MaskedColumn
        from numpy.ma.core import MaskedArray

        data = node["data"]
        if isinstance(data, NDArrayType):
            # TODO: Why doesn't NDArrayType work?  This needs some research
            # and documentation.
            data = data._make_array()

        column_class = MaskedColumn if isinstance(data, MaskedArray) else Column

        return column_class(
            data=data,
            name=node["name"],
            description=node.get("description"),
            unit=node.get("unit"),
            meta=node.get("meta"),
        )


class AsdfTableConverter(Converter):
    tags = (
        "tag:stsci.edu:asdf/core/table-*",
        "tag:stsci.edu:asdf/table/table-*",
    )
    types = ()

    def to_yaml_tree(self, obj, tag, ctx):
        msg = "astropy does not support writing astropy.table.Table with the ASDF table-1.0.0 tag"
        raise NotImplementedError(msg)

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.table import Table

        return Table(node["columns"], meta=node.get("meta"))


class AstropyTableConverter(Converter):
    tags = 'tag:astropy.org:astropy/table/table-*',
    types = 'astropy.table.table.Table', 'astropy.table.table.QTable'

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert an Astropy Table to a YAML tree."""
        node = {
            'columns': [col.info._represent_as_dict() for col in obj.columns.values()],
        }
        
        if obj.meta:
            node['meta'] = obj.meta
            
        return node

    def from_yaml_tree(self, node, tag, ctx):
        """Convert a YAML tree to an Astropy Table."""
        from astropy.table import Table, QTable
        
        # Determine whether to create a Table or QTable based on the tag
        table_class = QTable if 'qtable' in tag.lower() else Table
        
        columns = []
        for col_node in node['columns']:
            # Reconstruct each column from its serialized form
            col = col_node['__class__'](col_node['data'])
            col.info._construct_from_dict(col_node)
            columns.append(col)
            
        # Create the table with the reconstructed columns
        table = table_class(columns, meta=node.get('meta'))
        
        return table


class NdarrayMixinConverter(Converter):
    tags = ("tag:astropy.org:astropy/table/ndarraymixin-*",)
    types = ("astropy.table.ndarray_mixin.NdarrayMixin",)

    def to_yaml_tree(self, obj, tag, ctx):
        import numpy as np

        return {"array": np.asarray(obj)}

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.table import NdarrayMixin

        arr = node["array"]

        # this will trigger reading the ASDF block that contains the array data
        return arr.view(NdarrayMixin)
