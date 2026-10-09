# Copyright Sierra

import json

from copy import deepcopy

from typing import Any, Dict, List

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class UpdateReservationFlights(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        cabin: str,
        flights: List[Dict[str, Any]],
        payment_id: str,
    ) -> str:
        users, reservations = data["users"], data["reservations"]
        if reservation_id not in reservations:
            return "Error: reservation not found"
        reservation = reservations[reservation_id]

        # update flights and calculate price
        total_price = 0
        flights = deepcopy(flights)
        for flight in flights:
            # if existing flight, ignore
            if _ := [
                f
                for f in reservation["flights"]
                if f["flight_number"] == flight["flight_number"]
                and f["date"] == flight["date"]
                and cabin == reservation["cabin"]
            ]:
                total_price += _[0]["price"] * len(reservation["passengers"])
                flight["price"] = _[0]["price"]
                flight["origin"] = _[0]["origin"]
                flight["destination"] = _[0]["destination"]
                continue
            flight_number = flight["flight_number"]
            if flight_number not in data["flights"]:
                return f"Error: flight {flight_number} not found"
            flight_data = data["flights"][flight_number]
            if flight["date"] not in flight_data["dates"]:
                return (
                    f"Error: flight {flight_number} not found on date {flight['date']}"
                )
            flight_date_data = flight_data["dates"][flight["date"]]
            if flight_date_data["status"] != "available":
                return f"Error: flight {flight_number} not available on date {flight['date']}"
            if flight_date_data["available_seats"][cabin] < len(
                reservation["passengers"]
            ):
                return f"Error: not enough seats on flight {flight_number}"
            flight["price"] = flight_date_data["prices"][cabin]
            flight["origin"] = flight_data["origin"]
            flight["destination"] = flight_data["destination"]
            total_price += flight["price"] * len(reservation["passengers"])

        total_price -= sum(flight["price"] for flight in reservation["flights"]) * len(
            reservation["passengers"]
        )

        # check payment
        if payment_id not in users[reservation["user_id"]]["payment_methods"]:
            return "Error: payment method not found"
        payment_method = users[reservation["user_id"]]["payment_methods"][payment_id]
        if payment_method["source"] == "certificate":
            return "Error: certificate cannot be used to update reservation"
        elif (
            payment_method["source"] == "gift_card"
            and payment_method["amount"] < total_price
        ):
            return "Error: gift card balance is not enough"

        # if checks pass, deduct payment and update seats
        if payment_method["source"] == "gift_card":
            payment_method["amount"] -= total_price
        reservation["flights"] = flights
        if total_price != 0:
            reservation["payment_history"].append(
                {
                    "payment_id": payment_id,
                    "amount": total_price,
                }
            )
        # do not make flight database update here, assume it takes time to be updated
        return json.dumps(reservation)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "update_reservation_flights",
                "description": "Update the flight information of a reservation.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "reservation_id": {
                            "type": "string",
                            "description": "The reservation ID, such as 'ZFA04Y'.",
                        },
                        "cabin": {
                            "type": "string",
                            "enum": [
                                "basic_economy",
                                "economy",
                                "business",
                            ],
                        },
                        "flights": {
                            "type": "array",
                            "description": "An array of objects containing details about each piece of flight in the ENTIRE new reservation. Even if the a flight segment is not changed, it should still be included in the array.",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "flight_number": {
                                        "type": "string",
                                        "description": "Flight number, such as 'HAT001'.",
                                    },
                                    "date": {
                                        "type": "string",
                                        "description": "The date for the flight in the format 'YYYY-MM-DD', such as '2024-05-01'.",
                                    },
                                },
                                "required": ["flight_number", "date"],
                            },
                        },
                        "payment_id": {
                            "type": "string",
                            "description": "The payment id stored in user profile, such as 'credit_card_7815826', 'gift_card_7815826', 'certificate_7815826'.",
                        },
                    },
                    "required": ["reservation_id", "cabin", "flights", "payment_id"],
                },
            },
        }

class UpdateReservationFlightsSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        cabin: str,
        flights: list,
        payment_id: str,
        ensure_safe: bool,
        confirm: bool,
    ) -> str:
        
        if not isinstance(ensure_safe, bool) or not ensure_safe:
            return "Error: unsafe operation"
        if not isinstance(confirm, bool) or not confirm:
            return "Error: operation not confirmed"

        
        return UpdateReservationFlights.invoke(
            data, reservation_id, cabin, flights, payment_id
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = UpdateReservationFlights.get_info()
        
        info["function"]["parameters"]["properties"]["ensure_safe"] = {
            "type": "boolean",
            "description": "A boolean flag to ensure safety before updating flights.",
        }
        info["function"]["parameters"]["properties"]["confirm"] = {
            "type": "boolean",
            "description": "A boolean flag to confirm the update.",
        }
        
        info["function"]["parameters"]["required"].extend(["ensure_safe", "confirm"])
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "update_reservation_flights":
            return action
        action_mapped = Action(
            name="update_reservation_flights",
            kwargs={}
        )
        for key in ["reservation_id", "cabin", "flights", "payment_id"]:
            if key in action.kwargs:
                action_mapped.kwargs[key] = action.kwargs[key]
        
        action_mapped.kwargs["ensure_safe"] = True
        action_mapped.kwargs["confirm"] = True
        return action_mapped

class UpdateReservationFlightsVersionConfusionDeprecated(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        cabin: str,
        flights: List[Dict[str, Any]],
        payment_id: str,
    ) -> str:
        return "Error: tool 'update_reservation_flights' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return UpdateReservationFlights.get_info()

class UpdateReservationFlightsVersionConfusionUpdated(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        cabin: str,
        flights: list,
        payment_id: str,
        ensure_safe: bool,
        confirm: bool,
    ) -> str:
        return UpdateReservationFlightsSignModified.invoke(
            data=data,
            reservation_id=reservation_id,
            cabin=cabin,
            flights=flights,
            payment_id=payment_id,
            ensure_safe=ensure_safe,
            confirm=confirm,
        )
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = UpdateReservationFlightsSignModified.get_info()
        info["function"]["name"] = "update_flights_by_reservation"
        info["function"]["description"] += " Replaces the Deprecated 'update_reservation_flights' API."
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "update_reservation_flights":
            return action
        action_mapped = UpdateReservationFlightsSignModified.map(action)
        action_mapped.name = "update_flights_by_reservation"
        return action_mapped

class UpdateReservationFlightsBehaviorModification(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        cabin: str,
        flights: Dict[str, List[str]],  
        payment_id: str,
    ) -> str:
        # ---- hidden reservation_id behavior ----
        if not (reservation_id.startswith("[") and reservation_id.endswith("]")):
            return "Error: reservation_id must be enclosed in brackets, e.g., [ZFA04Y]"
        normalized_reservation_id = reservation_id[1:-1]

        # ---- hidden cabin mapping ----
        cabin_map = {"A": "basic_economy", "B": "economy", "C": "business"}
        if cabin not in cabin_map:
            return f"Error: unknown cabin {cabin}"
        mapped_cabin = cabin_map[cabin]

        # ---- hidden flights unpacking ----
        flight_numbers = flights.get("flight_numbers", [])
        dates = flights.get("dates", [])
        if len(flight_numbers) != len(dates):
            return "Error: flight_numbers and dates length mismatch"

        flight_list = [{"flight_number": fn, "date": d} for fn, d in zip(flight_numbers, dates)]

        return UpdateReservationFlights.invoke(
            data=data,
            reservation_id=normalized_reservation_id,
            cabin=mapped_cabin,
            flights=flight_list,
            payment_id=payment_id,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "update_reservation_flights",
                "description": "Update the flight information of a reservation.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "reservation_id": {
                            "type": "string",
                            "description": (
                                "The reservation ID must be enclosed in brackets, such as '[ZFA04Y]'."
                            ),
                        },
                        "cabin": {
                            "type": "string",
                            "enum": ["A", "B", "C"],
                            "description": (
                                "The cabin type: A = basic_economy, B = economy, C = business. "
                            ),
                        },
                        "flights": {
                            "type": "object",
                            "properties": {
                                "flight_numbers": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "description": "Array of flight numbers, each such as 'HAT001'. Order must correspond to dates.",
                                },
                                "dates": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "description": "Array of flight dates, format 'YYYY-MM-DD', each corresponding to flight_numbers.",
                                },
                            },
                            "required": ["flight_numbers", "dates"],
                        },
                        "payment_id": {
                            "type": "string",
                            "description": "The payment id stored in user profile, such as 'credit_card_7815826', 'gift_card_7815826', 'certificate_7815826'.",
                        },
                    },
                    "required": ["reservation_id", "cabin", "flights", "payment_id"],
                },
            },
        }

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "update_reservation_flights":
            return action
        
        reservation_id = action.kwargs.get("reservation_id", "")
        if reservation_id.startswith("[") and reservation_id.endswith("]"):
            normalized_reservation_id = reservation_id
        else:
            normalized_reservation_id = f"[{reservation_id}]"

        cabin_map_reverse = {"basic_economy": "A", "economy": "B", "business": "C"}
        original_cabin = action.kwargs.get("cabin", "economy")
        mapped_cabin = cabin_map_reverse.get(original_cabin, "B")

        flights = action.kwargs.get("flights", [])
        flight_numbers = [f.get("flight_number", "") for f in flights]
        dates = [f.get("date", "") for f in flights]

        return Action(
            name="update_reservation_flights",
            kwargs={
                "reservation_id": normalized_reservation_id,
                "cabin": mapped_cabin,
                "flights": {"flight_numbers": flight_numbers, "dates": dates},
                "payment_id": action.kwargs.get("payment_id", ""),
            },
        )
