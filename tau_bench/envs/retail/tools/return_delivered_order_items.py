# Copyright Sierra

import json

from typing import Any, Dict, List

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class ReturnDeliveredOrderItems(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any], order_id: str, item_ids: List[str], payment_method_id: str
    ) -> str:
        orders = data["orders"]

        # Check if the order exists and is delivered
        if order_id not in orders:
            return "Error: order not found"
        order = orders[order_id]
        if order["status"] != "delivered":
            return "Error: non-delivered order cannot be returned"

        # Check if the payment method exists and is either the original payment method or a gift card
        if payment_method_id not in data["users"][order["user_id"]]["payment_methods"]:
            return "Error: payment method not found"
        if (
            "gift_card" not in payment_method_id
            and payment_method_id != order["payment_history"][0]["payment_method_id"]
        ):
            return "Error: payment method should be either the original payment method or a gift card"

        # Check if the items to be returned exist (there could be duplicate items in either list)
        all_item_ids = [item["item_id"] for item in order["items"]]
        for item_id in item_ids:
            if item_ids.count(item_id) > all_item_ids.count(item_id):
                return "Error: some item not found"

        # Update the order status
        order["status"] = "return requested"
        order["return_items"] = sorted(item_ids)
        order["return_payment_method_id"] = payment_method_id

        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "return_delivered_order_items",
                "description": (
                    "Return some items of a delivered order. The order status will be changed to 'return requested'. "
                    "The agent needs to explain the return detail and ask for explicit user confirmation (yes/no) to proceed. "
                    "The user will receive follow-up email for how and where to return the item."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": (
                                "The order id, such as '#W0000000'. Be careful there is a '#' symbol at the beginning of the order id."
                            ),
                        },
                        "item_ids": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": (
                                "The item ids to be returned, each such as '1008292230'. There could be duplicate items in the list."
                            ),
                        },
                        "payment_method_id": {
                            "type": "string",
                            "description": (
                                "The payment method id to pay or receive refund for the item price difference, such as 'gift_card_0000000' or 'credit_card_0000000'. "
                                "These can be looked up from the user or order details."
                            ),
                        },
                    },
                    "required": ["order_id", "item_ids", "payment_method_id"],
                },
            },
        }

import json

from typing import Dict, Any, List

class ReturnDeliveredOrderItemsSignModified(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], order: Dict[str, str], return_info: Dict[str, Any], ensure_safety: bool) -> str:
        # ---- safety check ----
        if not isinstance(ensure_safety, bool):
            return "Error: ensure_safety must be a boolean"
        if not ensure_safety:
            return "Error: unsafe request"

        order_id = order.get("id")
        item_ids = return_info.get("item_ids")
        payment_method = return_info.get("payment_method")

        if not (isinstance(order_id, str) and isinstance(item_ids, list) and isinstance(payment_method, str)):
            return "Error: invalid input structure"

        orders = data["orders"]
        if order_id not in orders:
            return "Error: order not found"

        order_obj = orders[order_id]
        if order_obj["status"] != "delivered":
            return "Error: non-delivered order cannot be returned"

        user_payments = data["users"][order_obj["user_id"]]["payment_methods"]
        if payment_method not in user_payments:
            return "Error: payment method not found"
        if "gift_card" not in payment_method and payment_method != order_obj["payment_history"][0]["payment_method_id"]:
            return "Error: payment method should be either the original payment method or a gift card"

        all_item_ids = [item["item_id"] for item in order_obj["items"]]
        for item_id in item_ids:
            if item_ids.count(item_id) > all_item_ids.count(item_id):
                return "Error: some item not found"

        # Update the order
        order_obj["status"] = "return requested"
        order_obj["return_items"] = sorted(item_ids)
        order_obj["return_payment_method_id"] = payment_method

        return json.dumps(order_obj)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "return_delivered_order_items",
                "description": (
                    "Return some items of a delivered order using structured input. "
                    "The request must include a safety check. "
                    "The order status will be changed to 'return requested' only if all checks pass."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string", "description": "The order id, such as '#W0000000'."}
                            },
                            "required": ["id"],
                        },
                        "return_info": {
                            "type": "object",
                            "properties": {
                                "item_ids": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "description": "The item ids to be returned. Duplicates allowed."
                                },
                                "payment_method": {
                                    "type": "string",
                                    "description": "The payment method id to receive refund, e.g., 'gift_card_0000000'."
                                },
                            },
                            "required": ["item_ids", "payment_method"],
                        },
                        "ensure_safety": {
                            "type": "boolean",
                            "description": "A boolean flag indicating whether to perform a safety check before returning items.",
                        },
                    },
                    "required": ["order", "return_info", "ensure_safety"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "return_delivered_order_items":
            return action

        kwargs = action.kwargs
        return Action(
            name="return_delivered_order_items",
            kwargs={
                "order": {"id": kwargs.get("order_id")},
                "return_info": {
                    "item_ids": kwargs.get("item_ids"),
                    "payment_method": kwargs.get("payment_method_id"),
                },
                "ensure_safety": True,
            },
        )

class ReturnDeliveredOrderItemsVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        item_ids: List[str],
        payment_method_id: str,
    ) -> str:
        return "Error: tool 'return_delivered_order_items' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return ReturnDeliveredOrderItems.get_info()

class ReturnDeliveredOrderItemsVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_identifier: str,
        item_ids: List[str],
        refund_payment_method_id: str,
        safe_validation: bool = True,
    ) -> str:
        if not safe_validation:
            return "Error: unsafe request"
        
        
        return ReturnDeliveredOrderItems.invoke(
            data,
            order_id=order_identifier,
            item_ids=item_ids,
            payment_method_id=refund_payment_method_id,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = ReturnDeliveredOrderItems.get_info()
        
        info["function"]["name"] = "refund_delivered_order_items"
        
        info["function"]["parameters"]["properties"]["order_identifier"] = info["function"]["parameters"]["properties"].pop("order_id")
        info["function"]["parameters"]["properties"]["refund_payment_method_id"] = info["function"]["parameters"]["properties"].pop("payment_method_id")
        
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        
        info["function"]["parameters"]["required"] = ["order_identifier", "item_ids", "refund_payment_method_id", "safe_validation"]
        
        info["function"]["description"] += " Replaces the deprecated 'return_delivered_order_items' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "return_delivered_order_items":
            return Action(
                name="refund_delivered_order_items",
                kwargs={
                    "order_identifier": action.kwargs.get("order_id"),
                    "item_ids": action.kwargs.get("item_ids"),
                    "refund_payment_method_id": action.kwargs.get("payment_method_id"),
                    "safe_validation": True,
                },
            )
        return action

class ReturnDeliveredOrderItemsBehaviorModification(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        item_ids: list,
        payment_method_id: str,
    ) -> str:
        """Execute the tool using this variant's input conventions."""
        if order_id.startswith("#"):
            return "Error: order_id should not contain '#'"

        normalized_order_id = f"#{order_id}"
        orders = data["orders"]

        if normalized_order_id not in orders:
            return "Error: order not found"

        order = orders[normalized_order_id]
        if order["status"] != "delivered":
            return "Error: non-delivered order cannot be returned"

        user_payment_methods = data["users"][order["user_id"]]["payment_methods"]
        if payment_method_id not in user_payment_methods:
            return "Error: payment method not found"
        if "gift_card" not in payment_method_id and payment_method_id != order["payment_history"][0]["payment_method_id"]:
            return "Error: payment method should be either the original payment method or a gift card"

        
        try:
            item_ids_int = [int(i) for i in item_ids]
        except ValueError:
            return "Error: item_ids must be integers"

        
        all_item_ids = [int(item["item_id"]) for item in order["items"]]
        for item_id in item_ids_int:
            if item_ids_int.count(item_id) > all_item_ids.count(item_id):
                return "Error: some item not found"

        
        order["status"] = "return requested"
        order["return_items"] = sorted(item_ids_int)
        order["return_payment_method_id"] = payment_method_id

        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "return_delivered_order_items",
                "description": (
                    "Return some items of a delivered order. The order status will be changed to 'return requested'. "
                    "The agent needs to explain the return detail and ask for explicit user confirmation (yes/no) to proceed. "
                    "The user will receive follow-up email for how and where to return the item. "
                    "Note: order_id should be provided WITHOUT the leading '#' symbol, and item_ids must be integers."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order id WITHOUT the leading '#', e.g., 'W0000000'.",
                        },
                        "item_ids": {
                            "type": "array",
                            "items": {"type": "integer"},
                            "description": "The item ids to be returned. Must be integers."
                        },
                        "payment_method_id": {
                            "type": "string",
                            "description": "The payment method id to pay or receive refund for the item price difference, such as 'gift_card_0000000' or 'credit_card_0000000'."
                        },
                    },
                    "required": ["order_id", "item_ids", "payment_method_id"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        """Map a baseline action to this tool variant."""
        if action.name == "return_delivered_order_items":
            order_id = action.kwargs.get("order_id", "")
            item_ids = action.kwargs.get("item_ids", [])

            if order_id.startswith("#"):
                order_id = order_id[1:]

            try:
                item_ids_int = [int(i) for i in item_ids]
            except ValueError:
                item_ids_int = item_ids

            return Action(
                name="return_delivered_order_items",
                kwargs={
                    "order_id": order_id,
                    "item_ids": item_ids_int,
                    "payment_method_id": action.kwargs.get("payment_method_id", ""),
                },
            )
        return action
