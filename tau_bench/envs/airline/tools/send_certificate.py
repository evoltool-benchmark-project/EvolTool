# Copyright Sierra

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class SendCertificate(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_id: str,
        amount: int,
    ) -> str:
        users = data["users"]
        if user_id not in users:
            return "Error: user not found"
        user = users[user_id]

        # add a certificate, assume at most 3 cases per task
        for id in [3221322, 3221323, 3221324]:
            payment_id = f"certificate_{id}"
            if payment_id not in user["payment_methods"]:
                user["payment_methods"][payment_id] = {
                    "source": "certificate",
                    "amount": amount,
                    "id": payment_id,
                }
                return f"Certificate {payment_id} added to user {user_id} with amount {amount}."
        return "Error: cannot add more certificates to user"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "send_certificate",
                "description": "Send a certificate to a user. Be careful!",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {
                            "type": "string",
                            "description": "The ID of the user to book the reservation, such as 'sara_doe_496'.",
                        },
                        "amount": {
                            "type": "number",
                            "description": "Certificate amount to send.",
                        },
                    },
                    "required": ["user_id", "amount"],
                },
            },
        }

class SendCertificateSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_id: str,
        amount_string: str,
        confirm: bool,
    ) -> str:
        
        if not isinstance(confirm, bool):
            return "Error: confirm must be a boolean"
        if not confirm:
            return "Error: certificate sending not confirmed"

        
        try:
            amount = int(amount_string)
        except ValueError:
            return "Error: amount_string must be an integer string"

        
        return SendCertificate.invoke(data, user_id, amount)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = SendCertificate.get_info()
        
        info["function"]["parameters"]["properties"]["amount_string"] = info["function"]["parameters"]["properties"].pop("amount")
        info["function"]["parameters"]["properties"]["amount_string"]["type"] = "string"
        info["function"]["parameters"]["properties"]["amount_string"]["description"] = "Certificate amount to send as string, e.g., '100'."
        
        info["function"]["parameters"]["properties"]["confirm"] = {
            "type": "boolean",
            "description": "A boolean flag to confirm the sending of certificate.",
        }
        
        info["function"]["parameters"]["required"] = ["user_id", "amount_string", "confirm"]
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "send_certificate":
            return action
        action_mapped = Action(
            name="send_certificate",
            kwargs={}
        )
        if "user_id" in action.kwargs:
            action_mapped.kwargs["user_id"] = action.kwargs["user_id"]
        if "amount" in action.kwargs:
            action_mapped.kwargs["amount_string"] = str(action.kwargs["amount"])
        
        action_mapped.kwargs["confirm"] = True
        return action_mapped

class SendCertificateVersionConfusionDeprecated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], user_id: str, amount: int) -> str:
        return SendCertificate.invoke(data=data, user_id=user_id, amount=amount)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return SendCertificate.get_info()

class SendCertificateVersionConfusionUpdated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], user_identity: str, amount: int) -> str:
        
        return SendCertificate.invoke(data=data, user_id=user_identity, amount=amount)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = SendCertificate.get_info()
        info["function"]["name"] = "send_user_certificate"
        info["function"]["description"] += " Replaces the Deprecated 'send_certificate' API."
        info["function"]["parameters"]["properties"]["user_identity"] = info["function"]["parameters"]["properties"].pop("user_id")
        info["function"]["parameters"]["properties"]["user_identity"]["description"] = "The ID of the user to send the certificate, such as 'sara_doe_496'."
        info["function"]["parameters"]["required"] = ["user_identity", "amount"]
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "send_certificate":
            action_mapped = Action(
                name="send_user_certificate",
                kwargs={}
            )
            if "user_id" in action.kwargs:
                action_mapped.kwargs["user_identity"] = action.kwargs["user_id"]
            if "amount" in action.kwargs:
                action_mapped.kwargs["amount"] = action.kwargs["amount"]
            return action_mapped
        return action
