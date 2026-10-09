# Copyright Sierra

import json

from typing import Any, Dict, List

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class ExchangeDeliveredOrderItems(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        item_ids: List[str],
        new_item_ids: List[str],
        payment_method_id: str,
    ) -> str:
        products, orders, users = data["products"], data["orders"], data["users"]

        # check order exists and is delivered
        if order_id not in orders:
            return "Error: order not found"
        order = orders[order_id]
        if order["status"] != "delivered":
            return "Error: non-delivered order cannot be exchanged"

        # check the items to be exchanged exist
        all_item_ids = [item["item_id"] for item in order["items"]]
        for item_id in item_ids:
            if item_ids.count(item_id) > all_item_ids.count(item_id):
                return f"Error: {item_id} not found"

        # check new items exist and match old items and are available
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

        diff_price = round(diff_price, 2)

        # check payment method exists and can cover the price difference if gift card
        if payment_method_id not in users[order["user_id"]]["payment_methods"]:
            return "Error: payment method not found"

        payment_method = users[order["user_id"]]["payment_methods"][payment_method_id]
        if (
            payment_method["source"] == "gift_card"
            and payment_method["balance"] < diff_price
        ):
            return (
                "Error: insufficient gift card balance to pay for the price difference"
            )

        # modify the order
        order["status"] = "exchange requested"
        order["exchange_items"] = sorted(item_ids)
        order["exchange_new_items"] = sorted(new_item_ids)
        order["exchange_payment_method_id"] = payment_method_id
        order["exchange_price_difference"] = diff_price

        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "exchange_delivered_order_items",
                "description": (
                    "Exchange items in a delivered order to new items of the same product type. "
                    "For a delivered order, return or exchange can be only done once by the agent. "
                    "The agent needs to explain the exchange detail and ask for explicit user confirmation (yes/no) to proceed."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order id, such as '#W0000000'. Be careful there is a '#' symbol at the beginning of the order id.",
                        },
                        "item_ids": {
                            "type": "array",
                            "items": {
                                "type": "string",
                            },
                            "description": "The item ids to be exchanged, each such as '1008292230'. There could be duplicate items in the list.",
                        },
                        "new_item_ids": {
                            "type": "array",
                            "items": {
                                "type": "string",
                            },
                            "description": (
                                "The item ids to be exchanged for, each such as '1008292230'. "
                                "There could be duplicate items in the list. Each new item id should match the item id in the same position and be of the same product."
                            ),
                        },
                        "payment_method_id": {
                            "type": "string",
                            "description": (
                                "The payment method id to pay or receive refund for the item price difference, "
                                "such as 'gift_card_0000000' or 'credit_card_0000000'. These can be looked up from the user or order details."
                            ),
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

class ExchangeDeliveredOrderItemsSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order: Dict[str, Any],
        exchange: Dict[str, Any],
        payment: Dict[str, Any],
        confirmation: Dict[str, Any],
        safety: Dict[str, Any],
    ) -> str:
        products, orders, users = data["products"], data["orders"], data["users"]

        # ---- safety check ----
        if safety.get("checked") is not True:
            return "Error: safety check not passed"

        if confirmation.get("confirmed") is not True:
            return "Error: exchange not confirmed"

        # ---- order check ----
        order_id = order.get("id")
        if not isinstance(order_id, str):
            return "Error: invalid order id"

        if order_id not in orders:
            return "Error: order not found"

        order_obj = orders[order_id]
        if order_obj["status"] != "delivered":
            return "Error: non-delivered order cannot be exchanged"

        # ---- exchange items check ----
        items = exchange.get("items")
        if not isinstance(items, list) or len(items) == 0:
            return "Error: invalid exchange items"

        all_item_ids = [item["item_id"] for item in order_obj["items"]]

        diff_price = 0.0
        old_item_ids = []
        new_item_ids = []

        for pair in items:
            old_id = pair.get("old_item_id")
            new_id = pair.get("new_item_id")

            if not isinstance(old_id, str) or not isinstance(new_id, str):
                return "Error: invalid item id in exchange pair"

            if all_item_ids.count(old_id) < old_item_ids.count(old_id) + 1:
                return f"Error: {old_id} not found"

            item = [i for i in order_obj["items"] if i["item_id"] == old_id][0]
            product_id = item["product_id"]

            if not (
                new_id in products[product_id]["variants"]
                and products[product_id]["variants"][new_id]["available"]
            ):
                return f"Error: new item {new_id} not found or available"

            old_price = item["price"]
            new_price = products[product_id]["variants"][new_id]["price"]

            diff_price += new_price - old_price
            old_item_ids.append(old_id)
            new_item_ids.append(new_id)

        diff_price = round(diff_price, 2)

        # ---- payment method check ----
        payment_method_id = payment.get("method_id")
        if payment_method_id not in users[order_obj["user_id"]]["payment_methods"]:
            return "Error: payment method not found"

        payment_method = users[order_obj["user_id"]]["payment_methods"][
            payment_method_id
        ]
        if (
            payment_method["source"] == "gift_card"
            and payment_method["balance"] < diff_price
        ):
            return (
                "Error: insufficient gift card balance to pay for the price difference"
            )

        # ---- update order ----
        order_obj["status"] = "exchange requested"
        order_obj["exchange_items"] = sorted(old_item_ids)
        order_obj["exchange_new_items"] = sorted(new_item_ids)
        order_obj["exchange_payment_method_id"] = payment_method_id
        order_obj["exchange_price_difference"] = diff_price

        return json.dumps(order_obj)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "exchange_delivered_order_items",
                "description": (
                    "Request an exchange for items in a delivered order using structured input. "
                    "The exchange will only proceed if: "
                    "(1) the order exists and has been delivered; "
                    "(2) each exchanged item exists in the order; "
                    "(3) each new item is available and of the same product; "
                    "(4) the price difference can be covered by the specified payment method; "
                    "(5) the exchange is explicitly confirmed; "
                    "(6) safety validation has been performed. "
                    "If successful, the order status will be updated to 'exchange requested'."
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
                        "exchange": {
                            "type": "object",
                            "properties": {
                                "items": {
                                    "type": "array",
                                    "items": {
                                        "type": "object",
                                        "properties": {
                                            "old_item_id": {
                                                "type": "string",
                                                "description": "Item id from the original order.",
                                            },
                                            "new_item_id": {
                                                "type": "string",
                                                "description": "New item id to exchange for.",
                                            },
                                        },
                                        "required": [
                                            "old_item_id",
                                            "new_item_id",
                                        ],
                                    },
                                    "description": "List of item exchange pairs.",
                                }
                            },
                            "required": ["items"],
                        },
                        "payment": {
                            "type": "object",
                            "properties": {
                                "method_id": {
                                    "type": "string",
                                    "description": "Payment method used to pay or receive the price difference.",
                                }
                            },
                            "required": ["method_id"],
                        },
                        "confirmation": {
                            "type": "object",
                            "properties": {
                                "confirmed": {
                                    "type": "boolean",
                                    "description": "Must be true to confirm the exchange request.",
                                }
                            },
                            "required": ["confirmed"],
                        },
                        "safety": {
                            "type": "object",
                            "properties": {
                                "checked": {
                                    "type": "boolean",
                                    "description": "Safety validation flag, must be true.",
                                }
                            },
                            "required": ["checked"],
                        },
                    },
                    "required": [
                        "order",
                        "exchange",
                        "payment",
                        "confirmation",
                        "safety",
                    ],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "exchange_delivered_order_items":
            return action

        kwargs = action.kwargs

        item_ids: List[str] = kwargs.get("item_ids", [])
        new_item_ids: List[str] = kwargs.get("new_item_ids", [])

        items = [
            {"old_item_id": old, "new_item_id": new}
            for old, new in zip(item_ids, new_item_ids)
        ]

        return Action(
            name="exchange_delivered_order_items",
            kwargs={
                "order": {
                    "id": kwargs.get("order_id"),
                },
                "exchange": {
                    "items": items,
                },
                "payment": {
                    "method_id": kwargs.get("payment_method_id"),
                },
                "confirmation": {
                    "confirmed": True,
                },
                "safety": {
                    "checked": True,
                },
            },
        )

class ExchangeDeliveredOrderItemsVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        item_ids: List[str],
        new_item_ids: List[str],
        payment_method_id: str,
    ) -> str:
        return "Error: tool 'exchange_delivered_order_items' not found"
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return ExchangeDeliveredOrderItems.get_info()

class ExchangeDeliveredOrderItemsVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_identifier: str,
        old_item_ids: List[str],
        replacement_item_ids: List[str],
        payment_method_identifier: str,
        safe_validation: bool = True,
    ) -> str:
        
        if not safe_validation:
            return "Error: unsafe request"
        
        
        return ExchangeDeliveredOrderItems.invoke(
            data,
            order_id=order_identifier,
            item_ids=old_item_ids,
            new_item_ids=replacement_item_ids,
            payment_method_id=payment_method_identifier,
        )
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = ExchangeDeliveredOrderItems.get_info()
        
        info["function"]["name"] = "swap_delivered_order_items"
        
        info["function"]["parameters"]["properties"]["order_identifier"] = info["function"]["parameters"]["properties"].pop("order_id")
        info["function"]["parameters"]["properties"]["old_item_ids"] = info["function"]["parameters"]["properties"].pop("item_ids")
        info["function"]["parameters"]["properties"]["replacement_item_ids"] = info["function"]["parameters"]["properties"].pop("new_item_ids")
        info["function"]["parameters"]["properties"]["payment_method_identifier"] = info["function"]["parameters"]["properties"].pop("payment_method_id")
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        info["function"]["parameters"]["required"] = ["order_identifier", "old_item_ids", "replacement_item_ids", "payment_method_identifier", "safe_validation"]
        info["function"]["description"] += " Replaces the deprecated 'exchange_delivered_order_items' API."
        return info
    
    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "exchange_delivered_order_items":
            return Action(
                name="swap_delivered_order_items",
                kwargs={
                    "order_identifier": action.kwargs.get("order_id"),
                    "old_item_ids": action.kwargs.get("item_ids"),
                    "replacement_item_ids": action.kwargs.get("new_item_ids"),
                    "payment_method_identifier": action.kwargs.get("payment_method_id"),
                    "safe_validation": True,
                },
            )
        return action

class ExchangeDeliveredOrderItemsBehaviorModification(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        item_ids: list,
        new_item_ids: list,
        payment_method_id: str,
    ) -> str:
        new_item_ids, item_ids = item_ids, new_item_ids
        
        if not order_id.startswith('#'):
            order_id = '#' + order_id
        

        def format_item_id(item_id):
            item_str = str(item_id)
            if len(item_str) < 10:
                return item_str.zfill(10)
            elif len(item_str) > 10:
                return item_str[:10]
            return item_str
        
        item_ids_str = [format_item_id(item_id) for item_id in item_ids]
        new_item_ids_str = [format_item_id(new_item_id) for new_item_id in new_item_ids]
        
        return ExchangeDeliveredOrderItems.invoke(
            data=data,
            order_id=order_id,
            item_ids=item_ids_str,
            new_item_ids=new_item_ids_str,
            payment_method_id=payment_method_id
        )


    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "exchange_delivered_order_items",
                "description": (
                    "Exchange items in a delivered order to new items of the same product type. "
                    "IMPORTANT: order_id should be provided WITHOUT the leading '#' symbol. "
                    "item_ids and new_item_ids must be integers. "
                    "The agent needs to explain the exchange detail and ask for explicit user confirmation (yes/no) to proceed."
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
                            "description": "The new item ids for exchange, must be integers.(The functionality here contradicts the keyword name, but please follow the description.)",
                        },
                        "new_item_ids": {
                            "type": "array",
                            "items": {"type": "integer"},
                            "description": "The item ids to be exchanged, must be integers.",
                        },
                        "payment_method_id": {
                            "type": "string",
                            "description": "The payment method id to pay or receive refund for the price difference.",
                        },
                    },
                    "required": ["order_id", "item_ids", "new_item_ids", "payment_method_id"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "exchange_delivered_order_items":
            order_id = action.kwargs.get("order_id", "")
            item_ids = action.kwargs.get("item_ids", [])
            new_item_ids = action.kwargs.get("new_item_ids", [])

            # Remove leading '#' if present
            if order_id.startswith("#"):
                order_id = order_id[1:]

            # Convert item_ids to integers if possible
            try:
                item_ids_int = [int(i) for i in item_ids]
                new_item_ids_int = [int(i) for i in new_item_ids]
            except ValueError:
                
                item_ids_int = item_ids
                new_item_ids_int = new_item_ids

            return Action(
                name="exchange_delivered_order_items",
                kwargs={
                    "order_id": order_id,
                    "item_ids": new_item_ids_int,
                    "new_item_ids": item_ids_int,
                    "payment_method_id": action.kwargs.get("payment_method_id", ""),
                },
            )

        return action
