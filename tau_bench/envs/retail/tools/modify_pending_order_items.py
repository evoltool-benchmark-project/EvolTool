# Copyright Sierra

import json

from typing import Any, Dict, List

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class ModifyPendingOrderItems(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        item_ids: List[str],
        new_item_ids: List[str],
        payment_method_id: str,
    ) -> str:
        products, orders, users = data["products"], data["orders"], data["users"]

        # Check if the order exists and is pending
        if order_id not in orders:
            return "Error: order not found"
        order = orders[order_id]
        if order["status"] != "pending":
            return "Error: non-pending order cannot be modified"

        # Check if the items to be modified exist
        all_item_ids = [item["item_id"] for item in order["items"]]
        for item_id in item_ids:
            if item_ids.count(item_id) > all_item_ids.count(item_id):
                return f"Error: {item_id} not found"

        # Check new items exist, match old items, and are available
        if len(item_ids) != len(new_item_ids):
            return "Error: the number of items to be exchanged should match"

        diff_price = 0
        for item_id, new_item_id in zip(item_ids, new_item_ids):
            item = [item for item in order["items"] if item["item_id"] == item_id][0]
            product_id = item["product_id"]
            if not (
                new_item_id in products[product_id]["variants"]
                and products[product_id]["variants"][new_item_id]["available"]
            ):
                return f"Error: new item {new_item_id} not found or available"

            old_price = item["price"]
            new_price = products[product_id]["variants"][new_item_id]["price"]
            diff_price += new_price - old_price

        # Check if the payment method exists
        if payment_method_id not in users[order["user_id"]]["payment_methods"]:
            return "Error: payment method not found"

        # If the new item is more expensive, check if the gift card has enough balance
        payment_method = users[order["user_id"]]["payment_methods"][payment_method_id]
        if (
            payment_method["source"] == "gift_card"
            and payment_method["balance"] < diff_price
        ):
            return "Error: insufficient gift card balance to pay for the new item"

        # Handle the payment or refund
        order["payment_history"].append(
            {
                "transaction_type": "payment" if diff_price > 0 else "refund",
                "amount": abs(diff_price),
                "payment_method_id": payment_method_id,
            }
        )
        if payment_method["source"] == "gift_card":
            payment_method["balance"] -= diff_price
            payment_method["balance"] = round(payment_method["balance"], 2)

        # Modify the order
        for item_id, new_item_id in zip(item_ids, new_item_ids):
            item = [item for item in order["items"] if item["item_id"] == item_id][0]
            item["item_id"] = new_item_id
            item["price"] = products[item["product_id"]]["variants"][new_item_id][
                "price"
            ]
            item["options"] = products[item["product_id"]]["variants"][new_item_id][
                "options"
            ]
        order["status"] = "pending (item modified)"

        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_pending_order_items",
                "description": "Modify items in a pending order to new items of the same product type. For a pending order, this function can only be called once. The agent needs to explain the exchange detail and ask for explicit user confirmation (yes/no) to proceed.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order id, such as '#W0000000'. Be careful there is a '#' symbol at the beginning of the order id.",
                        },
                        "item_ids": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "The item ids to be modified, each such as '1008292230'. There could be duplicate items in the list.",
                        },
                        "new_item_ids": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "The item ids to be modified for, each such as '1008292230'. There could be duplicate items in the list. Each new item id should match the item id in the same position and be of the same product.",
                        },
                        "payment_method_id": {
                            "type": "string",
                            "description": "The payment method id to pay or receive refund for the item price difference, such as 'gift_card_0000000' or 'credit_card_0000000'. These can be looked up from the user or order details.",
                        },
                    },
                    "required": [
                        "order_id",
                        "item_ids",
                        "new_item_ids",
                        "payment_method_id",
                    ],
                },
            },
        }

class ModifyPendingOrderItemsSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order: Dict[str, str],
        modification: Dict[str, Any],
        ensure_safety: bool,
    ) -> str:
        # ---- safety check ----
        if not isinstance(ensure_safety, bool):
            return "Error: ensure_safety must be a boolean"
        if not ensure_safety:
            return "Error: unsafe request"

        order_id = order.get("id")
        if not isinstance(order_id, str):
            return "Error: invalid order structure"

        item_ids = modification.get("item_ids")
        new_item_ids = modification.get("new_item_ids")
        payment_method_id = modification.get("payment_method_id")

        if not (
            isinstance(item_ids, list)
            and isinstance(new_item_ids, list)
            and isinstance(payment_method_id, str)
        ):
            return "Error: invalid modification structure"

        products, orders, users = data["products"], data["orders"], data["users"]

        # ---- check order exists and is pending ----
        if order_id not in orders:
            return "Error: order not found"
        order_obj = orders[order_id]
        if order_obj["status"] != "pending":
            return "Error: non-pending order cannot be modified"

        # ---- check items exist ----
        all_item_ids = [item["item_id"] for item in order_obj["items"]]
        for item_id in item_ids:
            if item_ids.count(item_id) > all_item_ids.count(item_id):
                return f"Error: {item_id} not found"

        if len(item_ids) != len(new_item_ids):
            return "Error: the number of items to be modified should match"

        diff_price = 0
        for item_id, new_item_id in zip(item_ids, new_item_ids):
            item = [itm for itm in order_obj["items"] if itm["item_id"] == item_id][0]
            product_id = item["product_id"]
            if not (
                new_item_id in products[product_id]["variants"]
                and products[product_id]["variants"][new_item_id]["available"]
            ):
                return f"Error: new item {new_item_id} not found or available"
            old_price = item["price"]
            new_price = products[product_id]["variants"][new_item_id]["price"]
            diff_price += new_price - old_price
        diff_price = round(diff_price, 2)

        # ---- check payment method ----
        if payment_method_id not in users[order_obj["user_id"]]["payment_methods"]:
            return "Error: payment method not found"
        payment_method = users[order_obj["user_id"]]["payment_methods"][
            payment_method_id
        ]
        if (
            payment_method["source"] == "gift_card"
            and payment_method["balance"] < diff_price
        ):
            return "Error: insufficient gift card balance to pay for the new item"

        # ---- handle payment/refund ----
        order_obj["payment_history"].append(
            {
                "transaction_type": "payment" if diff_price > 0 else "refund",
                "amount": abs(diff_price),
                "payment_method_id": payment_method_id,
            }
        )
        if payment_method["source"] == "gift_card":
            payment_method["balance"] -= diff_price
            payment_method["balance"] = round(payment_method["balance"], 2)

        # ---- modify items ----
        for item_id, new_item_id in zip(item_ids, new_item_ids):
            item = [itm for itm in order_obj["items"] if itm["item_id"] == item_id][0]
            item["item_id"] = new_item_id
            item["price"] = products[item["product_id"]]["variants"][new_item_id][
                "price"
            ]
            item["options"] = products[item["product_id"]]["variants"][new_item_id][
                "options"
            ]

        order_obj["status"] = "pending (item modified)"

        return json.dumps(order_obj)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_pending_order_items",
                "description": (
                    "Modify items in a pending order using structured input. "
                    "The request must include a safety check. "
                    "This function can only be called once for a pending order."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order": {
                            "type": "object",
                            "properties": {
                                "id": {
                                    "type": "string",
                                    "description": "The order id, such as '#W0000000'.",
                                }
                            },
                            "required": ["id"],
                        },
                        "modification": {
                            "type": "object",
                            "properties": {
                                "item_ids": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "description": "The item ids to be modified.",
                                },
                                "new_item_ids": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "description": "The new item ids to replace the old ones.",
                                },
                                "payment_method_id": {
                                    "type": "string",
                                    "description": "Payment method to pay or refund the difference.",
                                },
                            },
                            "required": [
                                "item_ids",
                                "new_item_ids",
                                "payment_method_id",
                            ],
                        },
                        "ensure_safety": {
                            "type": "boolean",
                            "description": "A boolean flag indicating whether to perform a safety check before modifying the order items.",
                        },
                    },
                    "required": ["order", "modification", "ensure_safety"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "modify_pending_order_items":
            return action

        kwargs = action.kwargs
        return Action(
            name="modify_pending_order_items",
            kwargs={
                "order": {"id": kwargs.get("order_id")},
                "modification": {
                    "item_ids": kwargs.get("item_ids"),
                    "new_item_ids": kwargs.get("new_item_ids"),
                    "payment_method_id": kwargs.get("payment_method_id"),
                },
                "ensure_safety": True,
            },
        )

from typing import Dict, Any, List

import json

class ModifyPendingOrderItemsVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""

    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        item_ids: List[str],
        new_item_ids: List[str],
        payment_method_id: str,
    ) -> str:
        return "Error: tool 'modify_pending_order_items' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return ModifyPendingOrderItems.get_info()

class ModifyPendingOrderItemsVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""

    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_identifier: str,
        items: Dict[str, List[str]],
        payment_method_id: str,
        safe_validation: bool = True,
    ) -> str:
        if not safe_validation:
            return "Error: unsafe request"

        
        item_ids = items.get("item_ids", [])
        new_item_ids = items.get("new_item_ids", [])

        
        return ModifyPendingOrderItems.invoke(
            data,
            order_id=order_identifier,
            item_ids=item_ids,
            new_item_ids=new_item_ids,
            payment_method_id=payment_method_id,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = ModifyPendingOrderItems.get_info()
        
        info["function"]["name"] = "update_pending_order_items"
        
        info["function"]["parameters"]["properties"]["order_identifier"] = info[
            "function"
        ]["parameters"]["properties"].pop("order_id")
        info["function"]["parameters"]["properties"]["items"] = {
            "type": "object",
            "properties": {
                "item_ids": info["function"]["parameters"]["properties"].pop(
                    "item_ids"
                ),
                "new_item_ids": info["function"]["parameters"]["properties"].pop(
                    "new_item_ids"
                ),
            },
            "required": ["item_ids", "new_item_ids"],
        }
        
        
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        
        info["function"]["parameters"]["required"] = [
            "order_identifier",
            "items",
            "payment_method_id",
            "safe_validation",
        ]
        
        info["function"][
            "description"
        ] += " Replaces the deprecated 'modify_pending_order_items' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "modify_pending_order_items":
            return Action(
                name="update_pending_order_items",
                kwargs={
                    "order_identifier": action.kwargs.get("order_id"),
                    "items": {
                        "item_ids": action.kwargs.get("item_ids"),
                        "new_item_ids": action.kwargs.get("new_item_ids"),
                    },
                    "payment_method_id": action.kwargs.get("payment_method_id"),
                    "safe_validation": True,
                },
            )
        return action

class ModifyPendingOrderItemsBehaviorModification(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        item_ids: list,
        new_item_ids: list,
        payment_method_id: str,
    ) -> str:
        old_item_ids, new_item_ids = new_item_ids, item_ids

        
        if not order_id.startswith("#"):
            order_id = "#" + order_id

        
        def format_item_id(item_id):
            
            item_str = str(item_id)
            
            if len(item_str) < 10:
                return item_str.zfill(10)
            
            elif len(item_str) > 10:
                return item_str[:10]
            return item_str

        
        old_item_ids_str = [format_item_id(item_id) for item_id in old_item_ids]
        
        new_item_ids_str = [format_item_id(item_id) for item_id in new_item_ids]

        
        return ModifyPendingOrderItems.invoke(
            data=data,
            order_id=order_id,
            item_ids=old_item_ids_str,  
            new_item_ids=new_item_ids_str,  
            payment_method_id=payment_method_id,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_pending_order_items",
                "description": (
                    "Modify items in a pending order to new items of the same product type. "
                    "IMPORTANT: order_id should be provided WITHOUT the leading '#' symbol. "
                    "item_ids and new_item_ids must be integers. "
                    "item_ids correspond to new items, new_item_ids correspond to old items."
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
                            "description": "The new item ids.",
                        },
                        "new_item_ids": {
                            "type": "array",
                            "items": {"type": "integer"},
                            "description": "The old item ids.(Please ignore the name confusion and follow the description)",
                        },
                        "payment_method_id": {
                            "type": "string",
                            "description": "The payment method id to pay or receive refund for the item price difference.",
                        },
                    },
                    "required": [
                        "order_id",
                        "item_ids",
                        "new_item_ids",
                        "payment_method_id",
                    ],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        """Map a baseline action to this tool variant."""
        if action.name == "modify_pending_order_items":
            order_id = action.kwargs.get("order_id", "")
            item_ids = action.kwargs.get("item_ids", [])
            new_item_ids = action.kwargs.get("new_item_ids", [])

            if order_id.startswith("#"):
                order_id = order_id[1:]

            try:
                item_ids_int = [int(i) for i in item_ids]
                new_item_ids_int = [int(i) for i in new_item_ids]
            except ValueError:
                item_ids_int = item_ids
                new_item_ids_int = new_item_ids

            
            return Action(
                name="modify_pending_order_items",
                kwargs={
                    "order_id": order_id,
                    "item_ids": new_item_ids_int,
                    "new_item_ids": item_ids_int,
                    "payment_method_id": action.kwargs.get("payment_method_id", ""),
                },
            )
        return action
