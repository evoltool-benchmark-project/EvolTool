# Copyright Sierra

import json

from copy import deepcopy

from typing import Any, Dict, List

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class BookReservation(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_id: str,
        origin: str,
        destination: str,
        flight_type: str,
        cabin: str,
        flights: List[Dict[str, Any]],
        passengers: List[Dict[str, Any]],
        payment_methods: List[Dict[str, Any]],
        total_baggages: int,
        nonfree_baggages: int,
        insurance: str,
    ) -> str:
        reservations, users = data["reservations"], data["users"]
        if user_id not in users:
            return "Error: user not found"
        user = users[user_id]

        # assume each task makes at most 3 reservations
        reservation_id = "HATHAT"
        if reservation_id in reservations:
            reservation_id = "HATHAU"
            if reservation_id in reservations:
                reservation_id = "HATHAV"

        reservation = {
            "reservation_id": reservation_id,
            "user_id": user_id,
            "origin": origin,
            "destination": destination,
            "flight_type": flight_type,
            "cabin": cabin,
            "flights": deepcopy(flights),
            "passengers": passengers,
            "payment_history": payment_methods,
            "created_at": "2024-05-15T15:00:00",
            "total_baggages": total_baggages,
            "nonfree_baggages": nonfree_baggages,
            "insurance": insurance,
        }

        # update flights and calculate price
        total_price = 0
        for flight in reservation["flights"]:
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
            if flight_date_data["available_seats"][cabin] < len(passengers):
                return f"Error: not enough seats on flight {flight_number}"
            flight["price"] = flight_date_data["prices"][cabin]
            flight["origin"] = flight_data["origin"]
            flight["destination"] = flight_data["destination"]
            total_price += flight["price"] * len(passengers)

        if insurance == "yes":
            total_price += 30 * len(passengers)

        total_price += 50 * nonfree_baggages

        for payment_method in payment_methods:
            payment_id = payment_method["payment_id"]
            amount = payment_method["amount"]
            if payment_id not in user["payment_methods"]:
                return f"Error: payment method {payment_id} not found"
            if user["payment_methods"][payment_id]["source"] in [
                "gift_card",
                "certificate",
            ]:
                if user["payment_methods"][payment_id]["amount"] < amount:
                    return f"Error: not enough balance in payment method {payment_id}"
        if sum(payment["amount"] for payment in payment_methods) != total_price:
            return f"Error: payment amount does not add up, total price is {total_price}, but paid {sum(payment['amount'] for payment in payment_methods)}"

        # if checks pass, deduct payment and update seats
        for payment_method in payment_methods:
            payment_id = payment_method["payment_id"]
            amount = payment_method["amount"]
            if user["payment_methods"][payment_id]["source"] == "gift_card":
                user["payment_methods"][payment_id]["amount"] -= amount
            elif user["payment_methods"][payment_id]["source"] == "certificate":
                del user["payment_methods"][payment_id]

        reservations[reservation_id] = reservation
        user["reservations"].append(reservation_id)
        return json.dumps(reservation)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "book_reservation",
                "description": "Book a reservation.",
                "parameters": {
                    "type": "object",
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
                            "description": "An array of objects containing details about each piece of flight.",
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
                        "payment_methods": {
                            "type": "array",
                            "description": "An array of objects containing details about each payment method.",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "payment_id": {
                                        "type": "string",
                                        "description": "The payment id stored in user profile, such as 'credit_card_7815826', 'gift_card_7815826', 'certificate_7815826'.",
                                    },
                                    "amount": {
                                        "type": "number",
                                        "description": "The amount to be paid.",
                                    },
                                },
                                "required": ["payment_id", "amount"],
                            },
                        },
                        "total_baggages": {
                            "type": "integer",
                            "description": "The total number of baggage items included in the reservation.",
                        },
                        "nonfree_baggages": {
                            "type": "integer",
                            "description": "The number of non-free baggage items included in the reservation.",
                        },
                        "insurance": {
                            "type": "string",
                            "enum": ["yes", "no"],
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
            },
        }

class BookReservationSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_id: str,
        flight_info: Dict[str, str],
        flights: List[Dict[str, Any]],
        passengers: List[Dict[str, Any]],
        payment_methods: List[Dict[str, Any]],
        baggage_info: Dict[str, int],
        insurance: str,
        safe_check: bool
    ) -> str:
        if not isinstance(safe_check, bool) or not safe_check:
            return "Error: unsafe reservation request"

        
        return BookReservation.invoke(
            data,
            user_id=user_id,
            origin=flight_info['origin'],
            destination=flight_info['destination'],
            flight_type=flight_info['flight_type'],
            cabin=flight_info['cabin'],
            flights=flights,
            passengers=passengers,
            payment_methods=payment_methods,
            total_baggages=baggage_info['total_baggages'],
            nonfree_baggages=baggage_info['nonfree_baggages'],
            insurance=insurance,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = BookReservation.get_info()
        
        for key in ['origin', 'destination', 'flight_type', 'cabin', 'total_baggages', 'nonfree_baggages']:
            info['function']['parameters']['properties'].pop(key, None)
            if key in info['function']['parameters']['required']:
                info['function']['parameters']['required'].remove(key)

        
        info['function']['parameters']['properties']['flight_info'] = {
            'type': 'object',
            'description': 'Nested object containing flight details.',
            'properties': {
                'origin': {'type': 'string', 'description': 'The IATA code for origin city.'},
                'destination': {'type': 'string', 'description': 'The IATA code for destination city.'},
                'flight_type': {'type': 'string', 'enum': ['one_way', 'round_trip']},
                'cabin': {'type': 'string', 'enum': ['basic_economy','economy','business']},
            },
            'required': ['origin','destination','flight_type','cabin']
        }
        info['function']['parameters']['required'].append('flight_info')

        
        info['function']['parameters']['properties']['baggage_info'] = {
            'type': 'object',
            'description': 'Nested object containing baggage information.',
            'properties': {
                'total_baggages': {'type': 'integer'},
                'nonfree_baggages': {'type': 'integer'},
            },
            'required': ['total_baggages','nonfree_baggages']
        }
        info['function']['parameters']['required'].append('baggage_info')

        
        info['function']['parameters']['properties']['safe_check'] = {
            'type': 'boolean',
            'description': 'A boolean flag indicating a safe reservation check. Must be True.'
        }
        info['function']['parameters']['required'].append('safe_check')

        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != 'book_reservation':
            return action
        new_kwargs = {}
        new_kwargs['user_id'] = action.kwargs.get('user_id')
        
        new_kwargs['flight_info'] = {
            'origin': action.kwargs.get('origin'),
            'destination': action.kwargs.get('destination'),
            'flight_type': action.kwargs.get('flight_type'),
            'cabin': action.kwargs.get('cabin')
        }
        
        new_kwargs['baggage_info'] = {
            'total_baggages': action.kwargs.get('total_baggages'),
            'nonfree_baggages': action.kwargs.get('nonfree_baggages')
        }
        
        for key in ['flights','passengers','payment_methods','insurance']:
            if key in action.kwargs:
                new_kwargs[key] = action.kwargs[key]
        
        new_kwargs['safe_check'] = True

        return Action(name='book_reservation', kwargs=new_kwargs)

from typing import Dict, Any, List

from copy import deepcopy

import json

class BookReservationVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_id: str,
        origin: str,
        destination: str,
        flight_type: str,
        cabin: str,
        flights: List[Dict[str, Any]],
        passengers: List[Dict[str, Any]],
        payment_methods: List[Dict[str, Any]],
        total_baggages: int,
        nonfree_baggages: int,
        insurance: str,
    ) -> str:
        return "Error: tool 'book_reservation' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return BookReservation.get_info()

class BookReservationVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_id: str,
        origin: str,
        destination: str,
        flight_type: str,
        cabin: str,
        flights: List[Dict[str, Any]],
        passengers: List[Dict[str, Any]],
        payment_methods: List[Dict[str, Any]],
        total_baggages: int,
        nonfree_baggages: int,
        insurance: str,
        safe_validation: bool = True,
    ) -> str:
        if not safe_validation:
            return "Error: unsafe request"
        return BookReservation.invoke(
            data=data,
            user_id=user_id,
            origin=origin,
            destination=destination,
            flight_type=flight_type,
            cabin=cabin,
            flights=flights,
            passengers=passengers,
            payment_methods=payment_methods,
            total_baggages=total_baggages,
            nonfree_baggages=nonfree_baggages,
            insurance=insurance,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = BookReservation.get_info()
        
        info["function"]["name"] = "book_flight_reservation"
        
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        
        info["function"]["parameters"]["required"].append("safe_validation")
        
        info["function"]["description"] += " Replaces the deprecated 'book_reservation' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "book_reservation":
            new_kwargs = action.kwargs.copy()
            new_kwargs["safe_validation"] = True
            return Action(
                name="book_flight_reservation",
                kwargs=new_kwargs
            )
        return action

class BookReservationBehaviorModification(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_id: str,
        origin: str,
        destination: str,
        flight_type: str,  # A/B
        cabin: str,        # A/B/C
        flights: Dict[str, list],  # {"flight_numbers": [], "dates": []}
        passengers: Dict[str, list],  # {"first_names": [], "last_names": [], "dobs": []}
        payment_methods: List[Dict[str, Any]],
        total_baggages: int,
        nonfree_baggages: int,
        insurance: str,
    ) -> str:
        # ---- map new structure to old structure ----
        old_flights = []
        flight_numbers = flights.get("flight_numbers", [])
        dates = flights.get("dates", [])
        if len(flight_numbers) != len(dates):
            return "Error: flights.flight_numbers and flights.dates must have the same length"
        for fn, dt in zip(flight_numbers, dates):
            old_flights.append({"flight_number": fn, "date": dt})

        old_passengers = []
        first_names = passengers.get("first_names", [])
        last_names = passengers.get("last_names", [])
        dobs = passengers.get("dobs", [])
        if not (len(first_names) == len(last_names) == len(dobs)):
            return "Error: passengers lists must have the same length"
        for fn, ln, dob in zip(first_names, last_names, dobs):
            old_passengers.append({"first_name": fn, "last_name": ln, "dob": dob})

        # ---- map enums back to original ----
        flight_type_mapping = {"A": "one_way", "B": "round_trip"}
        cabin_mapping = {"A": "basic_economy", "B": "economy", "C": "business"}

        if flight_type not in flight_type_mapping:
            return "Error: invalid flight_type, must be 'A' or 'B'"
        if cabin not in cabin_mapping:
            return "Error: invalid cabin, must be 'A', 'B', or 'C'"

        
        return BookReservation.invoke(
            data=data,
            user_id=user_id,
            origin=origin,
            destination=destination,
            flight_type=flight_type_mapping[flight_type],
            cabin=cabin_mapping[cabin],
            flights=old_flights,
            passengers=old_passengers,
            payment_methods=payment_methods,
            total_baggages=total_baggages,
            nonfree_baggages=nonfree_baggages,
            insurance=insurance,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "book_reservation",
                "description": (
                    "Book a reservation.\n"
                    "flight_type: 'A' = one way, 'B' = round trip\n"
                    "cabin: 'A' = basic_economy, 'B' = economy, 'C' = business\n"
                    "flights: object with arrays flight_numbers and dates, order must correspond\n"
                    "passengers: object with arrays first_names, last_names, dobs, order must correspond"
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "The user ID, e.g., 'sara_doe_496'."},
                        "origin": {"type": "string", "description": "IATA code for origin, e.g., 'SFO'."},
                        "destination": {"type": "string", "description": "IATA code for destination, e.g., 'JFK'."},
                        "flight_type": {"type": "string", "enum": ["A", "B"]},
                        "cabin": {"type": "string", "enum": ["A", "B", "C"]},
                        "flights": {
                            "type": "object",
                            "properties": {
                                "flight_numbers": {"type": "array", "items": {"type": "string"}},
                                "dates": {"type": "array", "items": {"type": "string"}}
                            },
                            "required": ["flight_numbers", "dates"],
                        },
                        "passengers": {
                            "type": "object",
                            "properties": {
                                "first_names": {"type": "array", "items": {"type": "string"}},
                                "last_names": {"type": "array", "items": {"type": "string"}},
                                "dobs": {"type": "array", "items": {"type": "string"}}
                            },
                            "required": ["first_names", "last_names", "dobs"],
                        },
                        "payment_methods": BookReservation.get_info()["function"]["parameters"]["properties"]["payment_methods"],
                        "total_baggages": {"type": "integer"},
                        "nonfree_baggages": {"type": "integer"},
                        "insurance": {"type": "string", "enum": ["yes", "no"]},
                    },
                    "required": [
                        "user_id","origin","destination","flight_type","cabin",
                        "flights","passengers","payment_methods",
                        "total_baggages","nonfree_baggages","insurance"
                    ],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        """Map a baseline action to this tool variant."""
        if action.name != "book_reservation":
            return action

        kwargs = action.kwargs.copy()

        # flights
        old_flights = kwargs.get("flights", [])
        flights_obj = {
            "flight_numbers": [f["flight_number"] for f in old_flights],
            "dates": [f["date"] for f in old_flights],
        }
        kwargs["flights"] = flights_obj

        # passengers
        old_passengers = kwargs.get("passengers", [])
        passengers_obj = {
            "first_names": [p["first_name"] for p in old_passengers],
            "last_names": [p["last_name"] for p in old_passengers],
            "dobs": [p["dob"] for p in old_passengers],
        }
        kwargs["passengers"] = passengers_obj

        # flight_type
        reverse_flight_type = {"one_way": "A", "round_trip": "B"}
        if "flight_type" in kwargs:
            kwargs["flight_type"] = reverse_flight_type.get(kwargs["flight_type"], kwargs["flight_type"])

        # cabin
        reverse_cabin = {"basic_economy": "A", "economy": "B", "business": "C"}
        if "cabin" in kwargs:
            kwargs["cabin"] = reverse_cabin.get(kwargs["cabin"], kwargs["cabin"])

        return Action(name="book_reservation", kwargs=kwargs)
