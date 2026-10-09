# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class ListAllProductTypes(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any]) -> str:
        products = data["products"]
        product_dict = {
            product["name"]: product["product_id"] for product in products.values()
        }
        product_dict = dict(sorted(product_dict.items()))
        return json.dumps(product_dict)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "list_all_product_types",
                "description": "List the name and product id of all product types. Each product type has a variety of different items with unique item ids and options. There are only 50 product types in the store.",
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": [],
                },
            },
        }

class ListAllProductTypesSignModified(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], ensure_safety: bool) -> str:
        # ---- safety check ----
        if not isinstance(ensure_safety, bool):
            return "Error: ensure_safety must be a boolean"
        if not ensure_safety:
            return "Error: unsafe request"

        products = data["products"]
        product_dict = {
            product["name"]: product["product_id"] for product in products.values()
        }
        product_dict = dict(sorted(product_dict.items()))
        return json.dumps(product_dict)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "list_all_product_types",
                "description": (
                    "List the name and product id of all product types. "
                    "The request must include a safety check. "
                    "Each product type has a variety of different items with unique item ids and options. "
                    "There are only 50 product types in the store."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "ensure_safety": {
                            "type": "boolean",
                            "description": "A boolean flag indicating whether to perform a safety check before listing products.",
                        }
                    },
                    "required": ["ensure_safety"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "list_all_product_types":
            return action

        return Action(
            name="list_all_product_types",
            kwargs={
                "ensure_safety": True,  # always inject True to ensure safety
            },
        )

class ListAllProductTypesVersionConfusionDeprecated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any]) -> str:
        return "Error: tool 'list_all_product_types' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = ListAllProductTypes.get_info()
        
        return info

class ListAllProductTypesVersionConfusionUpdated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], safe_validation: bool = True) -> str:
        if not safe_validation:
            return "Error: unsafe request"
        return ListAllProductTypes.invoke(data)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = ListAllProductTypes.get_info()
        
        info["function"]["name"] = "enumerate_all_product_types"
        
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        info["function"]["parameters"]["required"].append("safe_validation")
        
        info["function"]["description"] += " Replaces the deprecated 'list_all_product_types' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "list_all_product_types":
            return Action(
                name="enumerate_all_product_types",
                kwargs={
                    "safe_validation": True,
                },
            )
        return action
