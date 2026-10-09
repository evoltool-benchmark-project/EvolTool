# Copyright Sierra

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

from .cancel_pending_order import CancelPendingOrder

from .exchange_delivered_order_items import ExchangeDeliveredOrderItems

class OrderManage(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        action: str,
        reason: str | None = None,
        exchange_info: Dict[str, Any] | None = None,
    ) -> str:
        """
        Unified order management entry.
        Dispatches to CancelPendingOrder or ExchangeDeliveredOrderItems.
        """

        action = action.lower()

        if action == "cancel":
            # ---- validation ----
            if reason is None:
                return "Error: reason is required when action is 'cancel'"

            # delegate to original tool
            return CancelPendingOrder.invoke(
                data=data,
                order_id=order_id,
                reason=reason,
            )

        elif action == "exchange":
            # ---- validation ----
            if exchange_info is None:
                return "Error: exchange_info is required when action is 'exchange'"

            required_keys = {
                "item_ids",
                "new_item_ids",
                "payment_method_id",
            }
            if not required_keys.issubset(exchange_info):
                return (
                    "Error: exchange_info must contain "
                    "item_ids, new_item_ids, and payment_method_id"
                )

            # delegate to original tool
            return ExchangeDeliveredOrderItems.invoke(
                data=data,
                order_id=order_id,
                item_ids=exchange_info["item_ids"],
                new_item_ids=exchange_info["new_item_ids"],
                payment_method_id=exchange_info["payment_method_id"],
            )

        else:
            return "Error: invalid action, must be 'cancel' or 'exchange'"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "order_manage",
                "description": (
                    "Unified order management tool.\n\n"
                    "Supported actions:\n"
                    "1. cancel:\n"
                    "   - Only applicable to pending orders.\n"
                    "   - Requires `reason`, which must be either "
                    "'no longer needed' or 'ordered by mistake'.\n\n"
                    "2. exchange:\n"
                    "   - Only applicable to delivered orders.\n"
                    "   - Requires `exchange_info`, which contains item exchange details.\n"
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": (
                                "The order id, such as '#W0000000'. "
                                "Be careful there is a '#' symbol at the beginning."
                            ),
                        },
                        "action": {
                            "type": "string",
                            "enum": ["cancel", "exchange"],
                            "description": (
                                "The operation to perform on the order. "
                                "'cancel' for cancelling a pending order, "
                                "'exchange' for exchanging items in a delivered order."
                            ),
                        },
                        "reason": {
                            "type": "string",
                            "enum": ["no longer needed", "ordered by mistake"],
                            "description": (
                                "Required ONLY when action is 'cancel'. "
                                "Ignored for exchange."
                            ),
                        },
                        "exchange_info": {
                            "type": "object",
                            "description": (
                                "Required ONLY when action is 'exchange'. "
                                "Contains item exchange details."
                            ),
                            "properties": {
                                "item_ids": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "description": (
                                        "The item ids to be exchanged. "
                                        "There could be duplicate items."
                                    ),
                                },
                                "new_item_ids": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "description": (
                                        "The new item ids to exchange for. "
                                        "Must correspond positionally to item_ids."
                                    ),
                                },
                                "payment_method_id": {
                                    "type": "string",
                                    "description": (
                                        "Payment method used to pay or receive refund "
                                        "for the price difference."
                                    ),
                                },
                            },
                            "required": [
                                "item_ids",
                                "new_item_ids",
                                "payment_method_id",
                            ],
                        },
                    },
                    "required": ["order_id", "action"],
                },
            },
        }
    @staticmethod
    def map(action: Action) -> Action:
        # ---- cancel pending order ----
        if action.name == "cancel_pending_order":
            mapped_kwargs = {
                "order_id": action.kwargs.get("order_id"),
                "action": "cancel",
            }

            if "reason" in action.kwargs:
                mapped_kwargs["reason"] = action.kwargs["reason"]

            return Action(
                name="order_manage",
                kwargs=mapped_kwargs,
            )

        # ---- exchange delivered order items ----
        if action.name == "exchange_delivered_order_items":
            exchange_info = {}

            for key in ("item_ids", "new_item_ids", "payment_method_id"):
                if key in action.kwargs:
                    exchange_info[key] = action.kwargs[key]

            return Action(
                name="order_manage",
                kwargs={
                    "order_id": action.kwargs.get("order_id"),
                    "action": "exchange",
                    "exchange_info": exchange_info,
                },
            )

        # ---- default: no mapping ----
        return action

from .find_user_id_by_email import FindUserIdByEmail

from .find_user_id_by_name_zip import FindUserIdByNameZip

class FindUserId(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        identifier: str,
        email: str | None = None,
        name_zip_info: Dict[str, Any] | None = None,
    ) -> str:
        """
        Unified user id lookup tool.
        """

        identifier = identifier.lower()

        if identifier == "email":
            if not email:
                return "Error: email is required when identifier is 'email'"

            return FindUserIdByEmail.invoke(
                data=data,
                email=email,
            )

        elif identifier == "name_zip":
            if not name_zip_info:
                return "Error: name_zip_info is required when identifier is 'name_zip'"

            required_keys = {"first_name", "last_name", "zip"}
            if not required_keys.issubset(name_zip_info):
                return (
                    "Error: name_zip_info must contain "
                    "first_name, last_name, and zip"
                )

            return FindUserIdByNameZip.invoke(
                data=data,
                first_name=name_zip_info["first_name"],
                last_name=name_zip_info["last_name"],
                zip=name_zip_info["zip"],
            )

        else:
            return "Error: invalid identifier, must be 'email' or 'name_zip'"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "find_user_id",
                "description": (
                    "Find user id using different identification methods.\n\n"
                    "Preferred method is email lookup. "
                    "If the user cannot remember the email or the user is not found, "
                    "fallback to name and zip code lookup."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "identifier": {
                            "type": "string",
                            "enum": ["email", "name_zip"],
                            "description": (
                                "The identification method to use. "
                                "'email' is preferred, 'name_zip' is the fallback."
                            ),
                        },
                        "email": {
                            "type": "string",
                            "description": (
                                "Required ONLY when identifier is 'email'. "
                                "The email of the user."
                            ),
                        },
                        "name_zip_info": {
                            "type": "object",
                            "description": (
                                "Required ONLY when identifier is 'name_zip'. "
                                "Contains name and zip code information."
                            ),
                            "properties": {
                                "first_name": {
                                    "type": "string",
                                },
                                "last_name": {
                                    "type": "string",
                                },
                                "zip": {
                                    "type": "string",
                                },
                            },
                            "required": ["first_name", "last_name", "zip"],
                        },
                    },
                    "required": ["identifier"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        # ---- find by email ----
        if action.name == "find_user_id_by_email":
            mapped_kwargs = {
                "identifier": "email",
            }

            if "email" in action.kwargs:
                mapped_kwargs["email"] = action.kwargs["email"]

            return Action(
                name="find_user_id",
                kwargs=mapped_kwargs,
            )

        # ---- find by name + zip ----
        if action.name == "find_user_id_by_name_zip":
            name_zip_info = {}

            for key in ("first_name", "last_name", "zip"):
                if key in action.kwargs:
                    name_zip_info[key] = action.kwargs[key]

            return Action(
                name="find_user_id",
                kwargs={
                    "identifier": "name_zip",
                    "name_zip_info": name_zip_info,
                },
            )

        # ---- default passthrough ----
        return action

from .get_order_details import GetOrderDetails

from .get_product_details import GetProductDetails

from .get_user_details import GetUserDetails

class GetDetails(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        entity_type: str,
        entity_id: str,
    ) -> str:
        """
        Unified details lookup tool for order, product, and user.
        """

        entity_type = entity_type.lower()

        if entity_type == "order":
            return GetOrderDetails.invoke(
                data=data,
                order_id=entity_id,
            )

        elif entity_type == "product":
            return GetProductDetails.invoke(
                data=data,
                product_id=entity_id,
            )

        elif entity_type == "user":
            return GetUserDetails.invoke(
                data=data,
                user_id=entity_id,
            )

        else:
            return "Error: invalid entity_type, must be 'order', 'product', or 'user'"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_details",
                "description": (
                    "Get details of an entity.\n\n"
                    "Supported entity types:\n"
                    "- order: order status and details\n"
                    "- product: product inventory details\n"
                    "- user: user profile and order history"
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "entity_type": {
                            "type": "string",
                            "enum": ["order", "product", "user"],
                            "description": (
                                "The type of entity to retrieve details for."
                            ),
                        },
                        "entity_id": {
                            "type": "string",
                            "description": (
                                "The id of the entity. "
                                "Order id starts with '#', product id is numeric, "
                                "user id is a string like 'sara_doe_496'."
                            ),
                        },
                    },
                    "required": ["entity_type", "entity_id"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        # ---- order details ----
        if action.name == "get_order_details":
            return Action(
                name="get_details",
                kwargs={
                    "entity_type": "order",
                    "entity_id": action.kwargs.get("order_id"),
                },
            )

        # ---- product details ----
        if action.name == "get_product_details":
            return Action(
                name="get_details",
                kwargs={
                    "entity_type": "product",
                    "entity_id": action.kwargs.get("product_id"),
                },
            )

        # ---- user details ----
        if action.name == "get_user_details":
            return Action(
                name="get_details",
                kwargs={
                    "entity_type": "user",
                    "entity_id": action.kwargs.get("user_id"),
                },
            )

        # ---- default passthrough ----
        return action

from .modify_pending_order_address import ModifyPendingOrderAddress

from .modify_pending_order_items import ModifyPendingOrderItems

from .modify_pending_order_payment import ModifyPendingOrderPayment

class ModifyPendingOrder(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        modify_type: str,
        address_info: Dict[str, Any]|None = None,
        items_info: Dict[str, Any]|None = None,
        payment_info: Dict[str, Any]|None = None,
    ) -> str:
        """
        Unified pending order modification tool.
        """

        modify_type = modify_type.lower()

        if modify_type == "address":
            if not address_info:
                return "Error: address_info is required when modify_type is 'address'"

            required_keys = {
                "address1",
                "address2",
                "city",
                "state",
                "country",
                "zip",
            }
            if not required_keys.issubset(address_info):
                return "Error: address_info is missing required fields"

            return ModifyPendingOrderAddress.invoke(
                data=data,
                order_id=order_id,
                address1=address_info["address1"],
                address2=address_info["address2"],
                city=address_info["city"],
                state=address_info["state"],
                country=address_info["country"],
                zip=address_info["zip"],
            )

        elif modify_type == "items":
            if not items_info:
                return "Error: items_info is required when modify_type is 'items'"

            required_keys = {
                "item_ids",
                "new_item_ids",
                "payment_method_id",
            }
            if not required_keys.issubset(items_info):
                return "Error: items_info is missing required fields"

            return ModifyPendingOrderItems.invoke(
                data=data,
                order_id=order_id,
                item_ids=items_info["item_ids"],
                new_item_ids=items_info["new_item_ids"],
                payment_method_id=items_info["payment_method_id"],
            )

        elif modify_type == "payment":
            if not payment_info:
                return "Error: payment_info is required when modify_type is 'payment'"

            if "payment_method_id" not in payment_info:
                return "Error: payment_info must contain payment_method_id"

            return ModifyPendingOrderPayment.invoke(
                data=data,
                order_id=order_id,
                payment_method_id=payment_info["payment_method_id"],
            )

        else:
            return (
                "Error: invalid modify_type, must be 'address', 'items', or 'payment'"
            )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_pending_order",
                "description": (
                    "Modify different aspects of a pending order.\n\n"
                    "Supported modification types:\n"
                    "- address: modify shipping address\n"
                    "- items: modify items in the order\n"
                    "- payment: modify payment method\n\n"
                    "The agent must explain the modification details and ask for "
                    "explicit user confirmation (yes/no) before proceeding."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": (
                                "The order id, such as '#W0000000'. "
                                "Be careful there is a '#' symbol at the beginning."
                            ),
                        },
                        "modify_type": {
                            "type": "string",
                            "enum": ["address", "items", "payment"],
                            "description": (
                                "The type of modification to perform on the pending order."
                            ),
                        },
                        "address_info": {
                            "type": "object",
                            "description": (
                                "Required ONLY when modify_type is 'address'. "
                                "Contains new shipping address."
                            ),
                            "properties": {
                                "address1": {"type": "string"},
                                "address2": {"type": "string"},
                                "city": {"type": "string"},
                                "state": {"type": "string"},
                                "country": {"type": "string"},
                                "zip": {"type": "string"},
                            },
                            "required": [
                                "address1",
                                "address2",
                                "city",
                                "state",
                                "country",
                                "zip",
                            ],
                        },
                        "items_info": {
                            "type": "object",
                            "description": (
                                "Required ONLY when modify_type is 'items'. "
                                "Contains item modification details."
                            ),
                            "properties": {
                                "item_ids": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                },
                                "new_item_ids": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                },
                                "payment_method_id": {
                                    "type": "string",
                                },
                            },
                            "required": [
                                "item_ids",
                                "new_item_ids",
                                "payment_method_id",
                            ],
                        },
                        "payment_info": {
                            "type": "object",
                            "description": (
                                "Required ONLY when modify_type is 'payment'. "
                                "Contains new payment method information."
                            ),
                            "properties": {
                                "payment_method_id": {
                                    "type": "string",
                                },
                            },
                            "required": ["payment_method_id"],
                        },
                    },
                    "required": ["order_id", "modify_type"],
                },
            },
        }
    @staticmethod
    def map(action: Action) -> Action:
        # ---- modify address ----
        if action.name == "modify_pending_order_address":
            address_info = {}

            for key in (
                "address1",
                "address2",
                "city",
                "state",
                "country",
                "zip",
            ):
                if key in action.kwargs:
                    address_info[key] = action.kwargs[key]

            return Action(
                name="modify_pending_order",
                kwargs={
                    "order_id": action.kwargs.get("order_id"),
                    "modify_type": "address",
                    "address_info": address_info,
                },
            )

        # ---- modify items ----
        if action.name == "modify_pending_order_items":
            items_info = {}

            for key in (
                "item_ids",
                "new_item_ids",
                "payment_method_id",
            ):
                if key in action.kwargs:
                    items_info[key] = action.kwargs[key]

            return Action(
                name="modify_pending_order",
                kwargs={
                    "order_id": action.kwargs.get("order_id"),
                    "modify_type": "items",
                    "items_info": items_info,
                },
            )

        # ---- modify payment ----
        if action.name == "modify_pending_order_payment":
            return Action(
                name="modify_pending_order",
                kwargs={
                    "order_id": action.kwargs.get("order_id"),
                    "modify_type": "payment",
                    "payment_info": {
                        "payment_method_id": action.kwargs.get(
                            "payment_method_id"
                        )
                    },
                },
            )

        # ---- passthrough ----
        return action
