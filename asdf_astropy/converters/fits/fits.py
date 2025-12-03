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
        """Convert FITS object to YAML tree structure"""
        tree = []
        for hdu in obj:
            hdu_dict = {}
            
            # Process header
            if hdu.header:
                hdu_dict['header'] = [_card_to_node(card) for card in hdu.header.cards]
            
            # Process data
            if hdu.data is not None:
                if isinstance(hdu.data, NDArrayType):
                    hdu_dict['data'] = hdu.data
                else:
                    hdu_dict['data'] = NDArrayType(hdu.data)
            
            tree.append(hdu_dict)
        
        return tree

    def from_yaml_tree(self, node, tag, ctx):
        """Reconstruct FITS object from YAML tree"""
        from astropy.io.fits import PrimaryHDU, ImageHDU, Header
        
        hdulist = []
        for hdu_node in node:
            # Reconstruct header
            header = Header()
            if 'header' in hdu_node:
                for card in hdu_node['header']:
                    if len(card) == 3:
                        header[card[0]] = (card[1], card[2])
                    elif len(card) == 2:
                        header[card[0]] = card[1]
                    elif len(card) == 1:
                        header[card[0]] = ""
            
            # Reconstruct data
            data = hdu_node.get('data', None)
            
            # Create appropriate HDU
            if not hdulist:  # First HDU should be primary
                hdu = PrimaryHDU(data=data, header=header)
            else:
                hdu = ImageHDU(data=data, header=header)
            
            hdulist.append(hdu)
        
        return hdulist


class AsdfFitsConverter(FitsConverter):
    tags = ("tag:stsci.edu:asdf/fits/fits-*",)
    types = ()


class AstropyFitsConverter(FitsConverter):
    tags = ("tag:astropy.org:astropy/fits/fits-*",)
    types = ("astropy.io.fits.hdu.hdulist.HDUList",)
