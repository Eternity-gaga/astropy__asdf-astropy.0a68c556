from asdf.extension import Converter
from asdf.tags.core.ndarray import NDArrayType


class ColumnConverter(Converter):
    tags = ('tag:stsci.edu:asdf/core/column-*',
        'tag:stsci.edu:asdf/table/column-*')
    types = 'astropy.table.column.Column', 'astropy.table.column.MaskedColumn'

    def to_yaml_tree(self, obj, tag, ctx):
        """Convert a Column/MaskedColumn to a YAML tree."""
        node = {
            'data': NDArrayType(obj.data),
            'name': obj.name,
        }
        
        if hasattr(obj, 'mask'):
            node['mask'] = NDArrayType(obj.mask)
            
        if obj.meta:
            node['meta'] = obj.meta
            
        return node

    def from_yaml_tree(self, node, tag, ctx):
        """Convert a YAML tree to a Column/MaskedColumn."""
        from astropy.table import Column, MaskedColumn
        
        data = node['data']
        name = node.get('name', None)
        meta = node.get('meta', None)
        
        if 'mask' in node:
            column = MaskedColumn(data=data, name=name, mask=node['mask'], meta=meta)
        else:
            column = Column(data=data, name=name, meta=meta)
            
        return column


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
    tags = ("tag:astropy.org:astropy/table/table-*",)
    types = (
        "astropy.table.table.Table",
        "astropy.table.table.QTable",
    )

    def to_yaml_tree(self, obj, tag, ctx):
        from astropy.table import QTable

        node = {
            "columns": [obj[name] for name in obj.colnames],
            "colnames": obj.colnames,
            "qtable": isinstance(obj, QTable),
        }

        if obj.meta:
            node["meta"] = obj.meta

        return node

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.table import QTable, Table

        table = QTable(meta=node.get("meta")) if node.get("qtable", False) else Table(meta=node.get("meta"))

        for name, column in zip(node["colnames"], node["columns"]):
            table[name] = column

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
