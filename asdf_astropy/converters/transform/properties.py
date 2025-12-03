from asdf.extension import Converter


class ModelBoundingBoxConverter(Converter):
    tags = ("tag:stsci.edu:asdf/transform/property/bounding_box-*",)
    types = ("astropy.modeling.bounding_box.ModelBoundingBox",)

    def to_yaml_tree(self, bbox, tag, ctx):
        return {
            "intervals": {_input: list(interval) for _input, interval in bbox.named_intervals.items()},
            "ignore": list(bbox.ignored_inputs),
            "order": bbox.order,
        }

    def from_yaml_tree(self, node, tag, ctx):
        from astropy.modeling.bounding_box import ModelBoundingBox, get_index, get_name

        intervals = {_input: tuple(interval) for _input, interval in node["intervals"].items()}

        ignored = node["ignore"] if "ignore" in node else []

        order = node["order"] if "order" in node else "C"

        def create_bounding_box(model, cbbox=None):
            if cbbox is None:
                ignore = ignored
            else:
                # Hack to pass compound_bounding_box selector_args ignore in 5.0.4+
                ignore = list(
                    set(ignored + [get_name(model, get_index(model, key)) for key in cbbox.selector_args.ignore]),
                )
                # Add in globally ignored inputs from the compound_bounding_box in 5.1+
                ignore = list(set(ignore + [get_name(model, get_index(model, key)) for key in cbbox.ignored]))

            return ModelBoundingBox(intervals, model, ignored=ignore, order=order)

        return create_bounding_box


class CompoundBoundingBoxConverter(Converter):
    tags = 'tag:stsci.edu:asdf/transform/property/compound_bounding_box-*',
    types = 'astropy.modeling.bounding_box.CompoundBoundingBox',

    def to_yaml_tree(self, cbbox, tag, ctx):
        """Convert CompoundBoundingBox to YAML tree."""
        return {
            "selector_args": {
                "ignore": list(cbbox.selector_args.ignore),
                "order": cbbox.selector_args.order,
            },
            "ignore": list(cbbox.ignored),
            "bounding_boxes": [
                {
                    "intervals": {_input: list(interval) for _input, interval in bbox.named_intervals.items()},
                    "ignore": list(bbox.ignored_inputs),
                    "order": bbox.order,
                }
                for bbox in cbbox.bounding_boxes
            ],
        }

    def from_yaml_tree(self, node, tag, ctx):
        """Convert YAML tree to CompoundBoundingBox."""
        from astropy.modeling.bounding_box import (
            CompoundBoundingBox,
            ModelBoundingBox,
            SelectorBoundingBoxArgs,
        )

        selector_args = SelectorBoundingBoxArgs(
            ignore=node["selector_args"]["ignore"],
            order=node["selector_args"].get("order", "C"),
        )

        ignored = node.get("ignore", [])

        def create_bounding_box(model, bbox_node):
            intervals = {_input: tuple(interval) for _input, interval in bbox_node["intervals"].items()}
            ignored_inputs = bbox_node.get("ignore", [])
            order = bbox_node.get("order", "C")
            return ModelBoundingBox(intervals, model, ignored=ignored_inputs, order=order)

        def create_compound_bounding_box(model):
            bounding_boxes = [create_bounding_box(model, bbox_node) for bbox_node in node["bounding_boxes"]]
            return CompoundBoundingBox(
                bounding_boxes,
                model,
                selector_args=selector_args,
                ignored=ignored,
            )

        return create_compound_bounding_box
