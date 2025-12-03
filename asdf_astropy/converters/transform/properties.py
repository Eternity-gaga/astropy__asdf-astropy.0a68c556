from asdf.extension import Converter


class ModelBoundingBoxConverter(Converter):
    tags = 'tag:stsci.edu:asdf/transform/property/bounding_box-*',
    types = 'astropy.modeling.bounding_box.ModelBoundingBox',

    def to_yaml_tree(self, bbox, tag, ctx):
        """Convert a ModelBoundingBox to a YAML tree."""
        node = {
            "intervals": {str(k): list(v) for k, v in bbox.intervals.items()},
            "ignored": list(bbox.ignored),
            "order": bbox.order,
        }
        return node

    def from_yaml_tree(self, node, tag, ctx):
        """Convert a YAML tree to a ModelBoundingBox."""
        from astropy.modeling.bounding_box import ModelBoundingBox
        
        intervals = {int(k): tuple(v) for k, v in node["intervals"].items()}
        ignored = node.get("ignored", [])
        order = node.get("order", "C")
        
        def create_bounding_box(model):
            return ModelBoundingBox(intervals, model, ignored=ignored, order=order)
            
        return create_bounding_box


class CompoundBoundingBoxConverter(Converter):
    tags = ("tag:stsci.edu:asdf/transform/property/compound_bounding_box-*",)
    types = ("astropy.modeling.bounding_box.CompoundBoundingBox",)

    def to_yaml_tree(self, cbbox, tag, ctx):
        node = {
            "selector_args": [{"argument": sa.name(cbbox._model), "ignore": sa.ignore} for sa in cbbox.selector_args],
            "cbbox": [{"key": list(key), "bbox": bbox} for key, bbox in cbbox.bounding_boxes.items()],
            "order": cbbox.order,
        }

        node["ignore"] = cbbox.ignored_inputs

        return node

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.modeling.bounding_box import CompoundBoundingBox

        selector_args = tuple((selector["argument"], selector["ignore"]) for selector in node["selector_args"])
        bboxes = {tuple(bbox["key"]): bbox["bbox"] for bbox in node["cbbox"]}

        ignored = node["ignore"] if "ignore" in node else []

        order = node["order"] if "order" in node else "C"

        def create_bounding_box(model):
            cbbox = CompoundBoundingBox({}, model, selector_args, ignored=ignored, order=order)

            for key, bb in bboxes.items():
                cbbox[key] = bb(model, cbbox)

            return cbbox

        return create_bounding_box
