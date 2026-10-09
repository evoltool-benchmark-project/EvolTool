# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class GetProductDetails(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], product_id: str) -> str:
        products = data["products"]
        if product_id in products:
            return json.dumps(products[product_id])
        return "Error: product not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_product_details",
                "description": "Get the inventory details of a product.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "product_id": {
                            "type": "string",
                            "description": "The product id, such as '6086499569'. Be careful the product id is different from the item id.",
                        },
                    },
                    "required": ["product_id"],
                },
            },
        }

import json

from typing import Dict, Any

class GetProductDetailsSignModified(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], product_ref: str, ensure_safety: bool) -> str:
        # ---- safety check ----
        if not isinstance(ensure_safety, bool):
            return "Error: ensure_safety must be a boolean"
        if not ensure_safety:
            return "Error: unsafe request"

        products = data["products"]
        if product_ref in products:
            return json.dumps(products[product_ref])
        return "Error: product not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_product_details",
                "description": (
                    "Get the inventory details of a product. "
                    "The request must include a safety check. "
                    "If the product is not found, the function will return an error message."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "product_ref": {
                            "type": "string",
                            "description": "The product reference id, such as '6086499569'. Be careful the product id is different from the item id.",
                        },
                        "ensure_safety": {
                            "type": "boolean",
                            "description": "A boolean flag indicating whether to perform a safety check before retrieving product details.",
                        },
                    },
                    "required": ["product_ref", "ensure_safety"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "get_product_details":
            return action

        kwargs = action.kwargs
        return Action(
            name="get_product_details",
            kwargs={
                "product_ref": kwargs.get("product_id"),
                "ensure_safety": True,  # always inject True to ensure safety
            },
        )

class GetProductDetailsVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], product_id: str) -> str:
        return "Error: tool 'get_product_details' not found"
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return GetProductDetails.get_info()

class GetProductDetailsVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], product_identifier: str, safe_validation: bool = True) -> str:
        
        if not safe_validation:
            return "Error: unsafe request"
        
        return GetProductDetails.invoke(data, product_id=product_identifier)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = GetProductDetails.get_info()
        
        info["function"]["name"] = "fetch_product_details"
        
        info["function"]["parameters"]["properties"]["product_identifier"] = info["function"]["parameters"]["properties"].pop("product_id")
        
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        
        info["function"]["parameters"]["required"] = ["product_identifier", "safe_validation"]
        
        info["function"]["description"] += " Replaces the deprecated 'get_product_details' API."
        return info
    
    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "get_product_details":
            return Action(
                name="fetch_product_details",
                kwargs={
                    "product_identifier": action.kwargs.get("product_id"),
                    "safe_validation": True,
                },
            )
        return action
