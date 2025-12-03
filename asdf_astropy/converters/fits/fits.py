from asdf.extension import Converter
from asdf.tags.core.ndarray import NDArrayType


def _card_to_node(card):
    from astropy.io.fits import Undefined

    value = "" if isinstance(card.value, Undefined) else card.value

    if card.comment:
        return [card.keyword, value, card.comment]

    if value:
        return [card.keyword, value]

    if card.keyword:
        return [card.keyword]

    return []


class FitsConverter(Converter):
    def to_yaml_tree(self, obj, tag, ctx):
        from astropy.table import Table

        node = []
        for hdu in obj:
            header_node = [_card_to_node(c) for c in hdu.header.cards]
            hdu_node = {"header": header_node}

            if hdu.data is not None:
                if hdu.data.dtype.names is not None:
                    hdu_node["data"] = Table(hdu.data)
                else:
                    hdu_node["data"] = hdu.data

            node.append(hdu_node)

        return node

    def from_yaml_tree(self, node, tag, ctx):
        """TODO: Implement this function"""
        from astropy.io.fits import PrimaryHDU, ImageHDU, HDUList, Card
        from astropy.table import Table
        from numpy import ndarray

        hdulist = HDUList()
        for i, hdu_node in enumerate(node):
            # Process header
            header_cards = []
            for card_node in hdu_node['header']:
                if len(card_node) == 3:
                    card = Card(card_node[0], card_node[1], card_node[2])
                elif len(card_node) == 2:
                    card = Card(card_node[0], card_node[1])
                elif len(card_node) == 1:
                    card = Card(card_node[0])
                else:
                    continue
                header_cards.append(card)
        
            # Create HDU
            if i == 0:
                hdu = PrimaryHDU(header=header_cards)
            else:
                hdu = ImageHDU(header=header_cards)
        
            # Process data if present
            if 'data' in hdu_node:
                data = hdu_node['data']
                if isinstance(data, Table):
                    hdu.data = data.as_array()
                elif isinstance(data, ndarray) or isinstance(data, NDArrayType):
                    hdu.data = data
        
            hdulist.append(hdu)
    
        return hdulist


class AsdfFitsConverter(FitsConverter):
    tags = ("tag:stsci.edu:asdf/fits/fits-*",)
    types = ()


class AstropyFitsConverter(FitsConverter):
    tags = ("tag:astropy.org:astropy/fits/fits-*",)
    types = ("astropy.io.fits.hdu.hdulist.HDUList",)
