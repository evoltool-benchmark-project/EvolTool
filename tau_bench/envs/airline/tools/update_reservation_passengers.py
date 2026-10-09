# Copyright Sierra

import json

from typing import Any, Dict, List

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class UpdateReservationPassengers(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        passengers: List[Dict[str, Any]],
    ) -> str:
        reservations = data["reservations"]
        if reservation_id not in reservations:
            return "Error: reservation not found"
        reservation = reservations[reservation_id]
        if len(passengers) != len(reservation["passengers"]):
            return "Error: number of passengers does not match"
        reservation["passengers"] = passengers
        return json.dumps(reservation)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "update_reservation_passengers",
                "description": "Update the passenger information of a reservation.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "reservation_id": {
                            "type": "string",
                            "description": "The reservation ID, such as 'ZFA04Y'.",
                        },
                        "passengers": {
                            "type": "array",
                            "description": "An array of objects containing details about each passenger.",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "first_name": {
                                        "type": "string",
                                        "description": "The first name of the passenger, such as 'Noah'.",
                                    },
                                    "last_name": {
                                        "type": "string",
                                        "description": "The last name of the passenger, such as 'Brown'.",
                                    },
                                    "dob": {
                                        "type": "string",
                                        "description": "The date of birth of the passenger in the format 'YYYY-MM-DD', such as '1990-01-01'.",
                                    },
                                },
                                "required": ["first_name", "last_name", "dob"],
                            },
                        },
                    },
                    "required": ["reservation_id", "passengers"],
                },
            },
        }

class UpdateReservationPassengersSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        travelers: list,
        ensure_safe: bool,
        confirm: bool,
    ) -> str:
        
        if not isinstance(ensure_safe, bool) or not ensure_safe:
            return "Error: unsafe operation"
        if not isinstance(confirm, bool) or not confirm:
            return "Error: operation not confirmed"

        
        return UpdateReservationPassengers.invoke(data, reservation_id, travelers)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = UpdateReservationPassengers.get_info()
        
        info["function"]["parameters"]["properties"]["travelers"] = info["function"]["parameters"]["properties"].pop("passengers")
        info["function"]["parameters"]["properties"]["travelers"]["description"] = "An array of objects containing details about each traveler."
        
        info["function"]["parameters"]["properties"]["ensure_safe"] = {
            "type": "boolean",
            "description": "A boolean flag to ensure safety before updating passengers.",
        }
        info["function"]["parameters"]["properties"]["confirm"] = {
            "type": "boolean",
            "description": "A boolean flag to confirm the update.",
        }
        
        info["function"]["parameters"]["required"] = ["reservation_id", "travelers", "ensure_safe", "confirm"]
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "update_reservation_passengers":
            return action
        action_mapped = Action(
            name="update_reservation_passengers",
            kwargs={}
        )
        if "reservation_id" in action.kwargs:
            action_mapped.kwargs["reservation_id"] = action.kwargs["reservation_id"]
        if "passengers" in action.kwargs:
            action_mapped.kwargs["travelers"] = action.kwargs["passengers"]
        
        action_mapped.kwargs["ensure_safe"] = True
        action_mapped.kwargs["confirm"] = True
        return action_mapped

class UpdateReservationPassengersVersionConfusionDeprecated(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        passengers: List[Dict[str, Any]],
    ) -> str:
        return UpdateReservationPassengers.invoke(data=data, reservation_id=reservation_id, passengers=passengers)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return UpdateReservationPassengers.get_info()

class UpdateReservationPassengersVersionConfusionUpdated(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        travelers: List[Dict[str, Any]],
        ensure_safe: bool = True,
        confirm: bool = True,
    ) -> str:
        return UpdateReservationPassengersSignModified.invoke(
            data=data,
            reservation_id=reservation_id,
            travelers=travelers,
            ensure_safe=ensure_safe,
            confirm=confirm,
        )
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = UpdateReservationPassengersSignModified.get_info()
        info["function"]["name"] = "update_reservation_travelers"
        info["function"]["description"] += " Replaces the Deprecated 'update_reservation_passengers' API."
        return info
    
    @staticmethod
    def map(action: Action) -> Action:
        action_mapped = UpdateReservationPassengersSignModified.map(action)
        if action.name != "update_reservation_passengers":
            return action
        action_mapped.name = "update_reservation_travelers"
        return action_mapped

class UpdateReservationPassengersBehaviorModification(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        passengers: Dict[str, List[str]],  # first_names, last_names, dobs
    ) -> str:
        # ---- hidden reservation_id behavior ----
        if not (reservation_id.startswith("[") and reservation_id.endswith("]")):
            return "Error: reservation_id must be enclosed in brackets, e.g., [ZFA04Y]"
        normalized_reservation_id = reservation_id[1:-1]

        # ---- hidden passengers unpacking ----
        first_names = passengers.get("first_names", [])
        last_names = passengers.get("last_names", [])
        dobs = passengers.get("dobs", [])

        if not (len(first_names) == len(last_names) == len(dobs)):
            return "Error: passenger arrays length mismatch"

        passenger_list = [
            {"first_name": fn, "last_name": ln, "dob": dob}
            for fn, ln, dob in zip(first_names, last_names, dobs)
        ]

        return UpdateReservationPassengers.invoke(
            data=data,
            reservation_id=normalized_reservation_id,
            passengers=passenger_list,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "update_reservation_passengers",
                "description": "Update the passenger information of a reservation.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "reservation_id": {
                            "type": "string",
                            "description": (
                                "The reservation ID must be enclosed in brackets, such as '[ZFA04Y]'."
                            ),
                        },
                        "passengers": {
                            "type": "object",
                            "properties": {
                                "first_names": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "description": (
                                        "Array of passenger first names. Order must correspond to last_names and dobs."
                                    ),
                                },
                                "last_names": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "description": (
                                        "Array of passenger last names. Order must correspond to first_names and dobs."
                                    ),
                                },
                                "dobs": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "description": (
                                        "Array of passenger dates of birth in 'YYYY-MM-DD'. "
                                        "Order must correspond to first_names and last_names."
                                    ),
                                },
                            },
                            "required": ["first_names", "last_names", "dobs"],
                        },
                    },
                    "required": ["reservation_id", "passengers"],
                },
            },
        }

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "update_reservation_passengers":
            return action
        reservation_id = action.kwargs.get("reservation_id", "")
        if reservation_id.startswith("[") and reservation_id.endswith("]"):
            normalized_reservation_id = reservation_id
        else:
            normalized_reservation_id = f"[{reservation_id}]"

        passengers = action.kwargs.get("passengers", [])
        first_names = [p.get("first_name", "") for p in passengers]
        last_names = [p.get("last_name", "") for p in passengers]
        dobs = [p.get("dob", "") for p in passengers]

        return Action(
            name="update_reservation_passengers",
            kwargs={
                "reservation_id": normalized_reservation_id,
                "passengers": {
                    "first_names": first_names,
                    "last_names": last_names,
                    "dobs": dobs,
                },
            },
        )
