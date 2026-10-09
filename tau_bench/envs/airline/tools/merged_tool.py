# Copyright Sierra

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

import json

from .book_reservation import BookReservation

from .cancel_reservation import CancelReservation

class ReservationManage(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        action: str,
        reservation_info: Dict[str, Any] | None = None,
        reservation_id: str | None = None,
    ) -> str:
        """
        Unified reservation management tool.
        """

        action = action.lower()

        if action == "book":
            if not reservation_info:
                return "Error: reservation_info is required when action is 'book'"

            required_keys = {
                "user_id",
                "origin",
                "destination",
                "flight_type",
                "cabin",
                "flights",
                "passengers",
                "payment_methods",
                "total_baggages",
                "nonfree_baggages",
                "insurance",
            }
            if not required_keys.issubset(reservation_info):
                return "Error: reservation_info missing required fields"

            return BookReservation.invoke(
                data=data,
                user_id=reservation_info["user_id"],
                origin=reservation_info["origin"],
                destination=reservation_info["destination"],
                flight_type=reservation_info["flight_type"],
                cabin=reservation_info["cabin"],
                flights=reservation_info["flights"],
                passengers=reservation_info["passengers"],
                payment_methods=reservation_info["payment_methods"],
                total_baggages=reservation_info["total_baggages"],
                nonfree_baggages=reservation_info["nonfree_baggages"],
                insurance=reservation_info["insurance"],
            )

        elif action == "cancel":
            if not reservation_id:
                return "Error: reservation_id is required when action is 'cancel'"

            return CancelReservation.invoke(
                data=data,
                reservation_id=reservation_id,
            )

        else:
            return "Error: invalid action, must be 'book' or 'cancel'"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "reservation_manage",
                "description": "Manage flight reservations. Depending on the action, this function either books a new reservation or cancels an existing one.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "action": {
                            "type": "string",
                            "enum": ["book", "cancel"],
                            "description": "The action to perform. Use 'book' to create a new reservation, or 'cancel' to cancel an existing reservation.",
                        },
                        "reservation_info": {
                            "type": "object",
                            "description": "Required when action is 'book'. Contains all information needed to book a reservation.",
                            "properties": {
                                "user_id": {
                                    "type": "string",
                                    "description": "The ID of the user to book the reservation, such as 'sara_doe_496'.",
                                },
                                "origin": {
                                    "type": "string",
                                    "description": "The IATA code for the origin city, such as 'SFO'.",
                                },
                                "destination": {
                                    "type": "string",
                                    "description": "The IATA code for the destination city, such as 'JFK'.",
                                },
                                "flight_type": {
                                    "type": "string",
                                    "enum": ["one_way", "round_trip"],
                                    "description": "Indicates whether the trip is one-way or round-trip.",
                                },
                                "cabin": {
                                    "type": "string",
                                    "enum": ["basic_economy", "economy", "business"],
                                    "description": "The cabin class for the reservation.",
                                },
                                "flights": {
                                    "type": "array",
                                    "description": "A list of flights included in the reservation.",
                                    "items": {
                                        "type": "object",
                                        "properties": {
                                            "flight_number": {
                                                "type": "string",
                                                "description": "Flight number, such as 'HAT001'.",
                                            },
                                            "date": {
                                                "type": "string",
                                                "description": "The flight date in 'YYYY-MM-DD' format, such as '2024-05-01'.",
                                            },
                                        },
                                        "required": ["flight_number", "date"],
                                    },
                                },
                                "passengers": {
                                    "type": "array",
                                    "description": "A list of passengers included in the reservation.",
                                    "items": {
                                        "type": "object",
                                        "properties": {
                                            "first_name": {
                                                "type": "string",
                                                "description": "Passenger's first name, such as 'Noah'.",
                                            },
                                            "last_name": {
                                                "type": "string",
                                                "description": "Passenger's last name, such as 'Brown'.",
                                            },
                                            "dob": {
                                                "type": "string",
                                                "description": "Passenger's date of birth in 'YYYY-MM-DD' format, such as '1990-01-01'.",
                                            },
                                        },
                                        "required": ["first_name", "last_name", "dob"],
                                    },
                                },
                                "payment_methods": {
                                    "type": "array",
                                    "description": "Payment methods used for the reservation.",
                                    "items": {
                                        "type": "object",
                                        "properties": {
                                            "payment_id": {
                                                "type": "string",
                                                "description": "Stored payment identifier, such as 'credit_card_7815826'.",
                                            },
                                            "amount": {
                                                "type": "number",
                                                "description": "The amount charged to this payment method.",
                                            },
                                        },
                                        "required": ["payment_id", "amount"],
                                    },
                                },
                                "total_baggages": {
                                    "type": "integer",
                                    "description": "Total number of baggage items included in the reservation.",
                                },
                                "nonfree_baggages": {
                                    "type": "integer",
                                    "description": "Number of baggage items that are not free.",
                                },
                                "insurance": {
                                    "type": "string",
                                    "enum": ["yes", "no"],
                                    "description": "Whether travel insurance is included.",
                                },
                            },
                            "required": [
                                "user_id",
                                "origin",
                                "destination",
                                "flight_type",
                                "cabin",
                                "flights",
                                "passengers",
                                "payment_methods",
                                "total_baggages",
                                "nonfree_baggages",
                                "insurance",
                            ],
                        },
                        "reservation_id": {
                            "type": "string",
                            "description": "Required when action is 'cancel'. The reservation ID to cancel, such as 'ZFA04Y'.",
                        },
                    },
                    "required": ["action"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        # ---- book reservation ----
        if action.name == "book_reservation":
            return Action(
                name="reservation_manage",
                kwargs={
                    "action": "book",
                    "reservation_info": action.kwargs,
                },
            )

        # ---- cancel reservation ----
        if action.name == "cancel_reservation":
            return Action(
                name="reservation_manage",
                kwargs={
                    "action": "cancel",
                    "reservation_id": action.kwargs.get("reservation_id"),
                },
            )

        # ---- passthrough ----
        return action

from .search_direct_flight import SearchDirectFlight

from .search_onestop_flight import SearchOnestopFlight

class SearchFlight(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        origin: str,
        destination: str,
        date: str,
        search_type: str = "direct",  
    ) -> str:
        """
        Unified flight search tool.
        """
        search_type = search_type.lower()

        if search_type == "direct":
            return SearchDirectFlight.invoke(
                data=data,
                origin=origin,
                destination=destination,
                date=date,
            )
        elif search_type == "onestop":
            return SearchOnestopFlight.invoke(
                data=data,
                origin=origin,
                destination=destination,
                date=date,
            )
        else:
            return "Error: invalid search_type, must be 'direct' or 'onestop'"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "search_flight",
                "description": (
                    "Search flights between two cities on a specific date.\n\n"
                    "search_type: 'direct' for direct flights, 'onestop' for one-stop flights."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "origin": {
                            "type": "string",
                            "description": "The origin city airport in three letters, such as 'JFK'.",
                        },
                        "destination": {
                            "type": "string",
                            "description": "The destination city airport in three letters, such as 'LAX'.",
                        },
                        "date": {
                            "type": "string",
                            "description": "The date of the flight in the format 'YYYY-MM-DD', such as '2024-05-01'.",
                        },
                        "search_type": {
                            "type": "string",
                            "enum": ["direct", "onestop"],
                            "description": "The type of flight search: 'direct' or 'onestop'.",
                        },
                    },
                    "required": ["origin", "destination", "date"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        # ---- direct flight ----
        if action.name == "search_direct_flight":
            return Action(
                name="search_flight",
                kwargs={
                    "origin": action.kwargs.get("origin"),
                    "destination": action.kwargs.get("destination"),
                    "date": action.kwargs.get("date"),
                    "search_type": "direct",
                },
            )

        # ---- one-stop flight ----
        if action.name == "search_onestop_flight":
            return Action(
                name="search_flight",
                kwargs={
                    "origin": action.kwargs.get("origin"),
                    "destination": action.kwargs.get("destination"),
                    "date": action.kwargs.get("date"),
                    "search_type": "onestop",
                },
            )

        # ---- passthrough ----
        return action

from .update_reservation_baggages import UpdateReservationBaggages

from .update_reservation_flights import UpdateReservationFlights

from .update_reservation_passengers import UpdateReservationPassengers

class UpdateReservation(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        update_type: str,
        update_info: Dict[str, Any],
    ) -> str:
        """
        Unified tool to update reservation information.

        update_type: "baggages", "flights", "passengers"
        update_info:
            - if "baggages": {"total_baggages": int, "nonfree_baggages": int, "payment_id": str}
            - if "flights": {"cabin": str, "flights": List[Dict], "payment_id": str}
            - if "passengers": {"passengers": List[Dict]}
        """
        update_type = update_type.lower()

        if update_type == "baggages":
            return UpdateReservationBaggages.invoke(
                data=data,
                reservation_id=reservation_id,
                total_baggages=update_info["total_baggages"],
                nonfree_baggages=update_info["nonfree_baggages"],
                payment_id=update_info["payment_id"],
            )
        elif update_type == "flights":
            return UpdateReservationFlights.invoke(
                data=data,
                reservation_id=reservation_id,
                cabin=update_info["cabin"],
                flights=update_info["flights"],
                payment_id=update_info["payment_id"],
            )
        elif update_type == "passengers":
            return UpdateReservationPassengers.invoke(
                data=data,
                reservation_id=reservation_id,
                passengers=update_info["passengers"],
            )
        else:
            return "Error: invalid update_type, must be 'baggages', 'flights', or 'passengers'"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "update_reservation",
                "description": (
                    "Update a reservation. Supported update types:\n"
                    "- 'baggages': update total and non-free baggages with payment info\n"
                    "- 'flights': update flight segments and cabin with payment info\n"
                    "- 'passengers': update passenger information"
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "reservation_id": {
                            "type": "string",
                            "description": "The reservation ID, such as 'ZFA04Y'.",
                        },
                        "update_type": {
                            "type": "string",
                            "enum": ["baggages", "flights", "passengers"],
                            "description": "Type of update to perform.",
                        },
                        "update_info": {
                            "oneOf": [
                                {
                                    "type": "object",
                                    "description": "Required when update_type is 'baggages'.",
                                    "properties": {
                                        "total_baggages": {
                                            "type": "integer",
                                            "description": "Total number of baggage items included in the reservation.",
                                        },
                                        "nonfree_baggages": {
                                            "type": "integer",
                                            "description": "Number of non-free baggage items included in the reservation.",
                                        },
                                        "payment_id": {
                                            "type": "string",
                                            "description": (
                                                "Payment method ID to pay for additional baggage fees, "
                                                "e.g., 'credit_card_7815826', 'gift_card_7815826'."
                                            ),
                                        },
                                    },
                                    "required": [
                                        "total_baggages",
                                        "nonfree_baggages",
                                        "payment_id",
                                    ],
                                },
                                {
                                    "type": "object",
                                    "description": "Required when update_type is 'flights'.",
                                    "properties": {
                                        "cabin": {
                                            "type": "string",
                                            "enum": [
                                                "basic_economy",
                                                "economy",
                                                "business",
                                            ],
                                            "description": "Cabin type for the reservation.",
                                        },
                                        "flights": {
                                            "type": "array",
                                            "description": (
                                                "An array of objects containing the full flight information "
                                                "for the new reservation, including unchanged flights. "
                                                "Each object must contain 'flight_number' and 'date'."
                                            ),
                                            "items": {
                                                "type": "object",
                                                "properties": {
                                                    "flight_number": {
                                                        "type": "string",
                                                        "description": "Flight number, e.g., 'HAT001'.",
                                                    },
                                                    "date": {
                                                        "type": "string",
                                                        "description": "Flight date in format 'YYYY-MM-DD', e.g., '2024-05-01'.",
                                                    },
                                                },
                                                "required": ["flight_number", "date"],
                                            },
                                        },
                                        "payment_id": {
                                            "type": "string",
                                            "description": "Payment method ID to pay for any additional flight price difference.",
                                        },
                                    },
                                    "required": ["cabin", "flights", "payment_id"],
                                },
                                {
                                    "type": "object",
                                    "description": "Required when update_type is 'passengers'.",
                                    "properties": {
                                        "passengers": {
                                            "type": "array",
                                            "description": "Array of passenger objects to update reservation passengers.",
                                            "items": {
                                                "type": "object",
                                                "properties": {
                                                    "first_name": {
                                                        "type": "string",
                                                        "description": "Passenger's first name, e.g., 'Noah'.",
                                                    },
                                                    "last_name": {
                                                        "type": "string",
                                                        "description": "Passenger's last name, e.g., 'Brown'.",
                                                    },
                                                    "dob": {
                                                        "type": "string",
                                                        "description": "Passenger's date of birth in format 'YYYY-MM-DD', e.g., '1990-01-01'.",
                                                    },
                                                },
                                                "required": [
                                                    "first_name",
                                                    "last_name",
                                                    "dob",
                                                ],
                                            },
                                        },
                                    },
                                    "required": ["passengers"],
                                },
                            ],
                        },
                    },
                    "required": ["reservation_id", "update_type", "update_info"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        # ---- map baggage update ----
        if action.name == "update_reservation_baggages":
            return Action(
                name="update_reservation",
                kwargs={
                    "reservation_id": action.kwargs.get("reservation_id"),
                    "update_type": "baggages",
                    "update_info": {
                        "total_baggages": action.kwargs.get("total_baggages"),
                        "nonfree_baggages": action.kwargs.get("nonfree_baggages"),
                        "payment_id": action.kwargs.get("payment_id"),
                    },
                },
            )

        # ---- map flight update ----
        if action.name == "update_reservation_flights":
            return Action(
                name="update_reservation",
                kwargs={
                    "reservation_id": action.kwargs.get("reservation_id"),
                    "update_type": "flights",
                    "update_info": {
                        "cabin": action.kwargs.get("cabin"),
                        "flights": action.kwargs.get("flights"),
                        "payment_id": action.kwargs.get("payment_id"),
                    },
                },
            )

        # ---- map passenger update ----
        if action.name == "update_reservation_passengers":
            return Action(
                name="update_reservation",
                kwargs={
                    "reservation_id": action.kwargs.get("reservation_id"),
                    "update_type": "passengers",
                    "update_info": {
                        "passengers": action.kwargs.get("passengers"),
                    },
                },
            )

        # ---- passthrough ----
        return action

from .get_reservation_details import GetReservationDetails

from .get_user_details import GetUserDetails

class GetDetails(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        entity_type: str,
        entity_id: str,
    ) -> str:
        """
        Unified tool to get details of reservations or users.
        """
        entity_type = entity_type.lower()

        if entity_type == "reservation":
            return GetReservationDetails.invoke(
                data=data,
                reservation_id=entity_id,
            )
        elif entity_type == "user":
            return GetUserDetails.invoke(
                data=data,
                user_id=entity_id,
            )
        else:
            return "Error: invalid entity_type, must be 'reservation' or 'user'"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_details",
                "description": (
                    "Get details of an entity.\n\n"
                    "Supported entity types:\n"
                    "- reservation: reservation details\n"
                    "- user: user details, including their reservations"
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "entity_type": {
                            "type": "string",
                            "enum": ["reservation", "user"],
                            "description": "The type of entity to retrieve details for.",
                        },
                        "entity_id": {
                            "type": "string",
                            "description": (
                                "The ID of the entity. "
                                "Reservation id such as '8JX2WO', user id such as 'sara_doe_496'."
                            ),
                        },
                    },
                    "required": ["entity_type", "entity_id"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        # ---- get reservation details ----
        if action.name == "get_reservation_details":
            return Action(
                name="get_details",
                kwargs={
                    "entity_type": "reservation",
                    "entity_id": action.kwargs.get("reservation_id"),
                },
            )

        # ---- get user details ----
        if action.name == "get_user_details":
            return Action(
                name="get_details",
                kwargs={
                    "entity_type": "user",
                    "entity_id": action.kwargs.get("user_id"),
                },
            )

        return action
