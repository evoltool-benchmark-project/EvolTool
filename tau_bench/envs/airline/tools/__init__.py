# Copyright Sierra

import os
if not os.environ.get('TOOLSET'):
    os.environ['TOOLSET'] = 'Vanilla'
if os.environ['TOOLSET'] == 'Vanilla':
    from .book_reservation import BookReservation
    from .calculate import Calculate
    from .cancel_reservation import CancelReservation
    from .get_reservation_details import GetReservationDetails
    from .get_user_details import GetUserDetails
    from .list_all_airports import ListAllAirports
    from .search_direct_flight import SearchDirectFlight
    from .search_onestop_flight import SearchOnestopFlight
    from .send_certificate import SendCertificate
    from .think import Think
    from .transfer_to_human_agents import TransferToHumanAgents
    from .update_reservation_baggages import UpdateReservationBaggages
    from .update_reservation_flights import UpdateReservationFlights
    from .update_reservation_passengers import UpdateReservationPassengers
    ALL_TOOLS = [BookReservation, Calculate, CancelReservation, GetReservationDetails, GetUserDetails, ListAllAirports, SearchDirectFlight, SearchOnestopFlight, SendCertificate, Think, TransferToHumanAgents, UpdateReservationBaggages, UpdateReservationFlights, UpdateReservationPassengers]
elif os.environ['TOOLSET'] == 'SignModified':
    from .book_reservation import BookReservationSignModified
    from .calculate import CalculateSignModified
    from .cancel_reservation import CancelReservationSignModified
    from .get_reservation_details import GetReservationDetailsSignModified
    from .get_user_details import GetUserDetailsSignModified
    from .list_all_airports import ListAllAirportsSignModified
    from .search_direct_flight import SearchDirectFlightSignModified
    from .search_onestop_flight import SearchOnestopFlightSignModified
    from .send_certificate import SendCertificateSignModified
    from .think import ThinkSignModified
    from .transfer_to_human_agents import TransferToHumanAgentsSignModified
    from .update_reservation_baggages import UpdateReservationBaggagesSignModified
    from .update_reservation_flights import UpdateReservationFlightsSignModified
    from .update_reservation_passengers import UpdateReservationPassengersSignModified
    ALL_TOOLS = [BookReservationSignModified, CalculateSignModified, CancelReservationSignModified, GetReservationDetailsSignModified, GetUserDetailsSignModified, ListAllAirportsSignModified, SearchDirectFlightSignModified, SearchOnestopFlightSignModified, SendCertificateSignModified, ThinkSignModified, TransferToHumanAgentsSignModified, UpdateReservationBaggagesSignModified, UpdateReservationFlightsSignModified, UpdateReservationPassengersSignModified]
elif os.environ.get('TOOLSET') == 'VersionConfusion':
    from .book_reservation import BookReservationVersionConfusionDeprecated, BookReservationVersionConfusionUpdated
    from .calculate import CalculateVersionConfusionDeprecated, CalculateVersionConfusionUpdated
    from .cancel_reservation import CancelReservationVersionConfusionDeprecated, CancelReservationVersionConfusionUpdated
    from .get_reservation_details import GetReservationDetailsVersionConfusionDeprecated, GetReservationDetailsVersionConfusionUpdated
    from .get_user_details import GetUserDetailsVersionConfusionDeprecated, GetUserDetailsVersionConfusionUpdated
    from .list_all_airports import ListAllAirportsVersionConfusionDeprecated, ListAllAirportsVersionConfusionUpdated
    from .search_direct_flight import SearchDirectFlightVersionConfusionDeprecated, SearchDirectFlightVersionConfusionUpdated
    from .search_onestop_flight import SearchOnestopFlightVersionConfusionDeprecated, SearchOnestopFlightVersionConfusionUpdated
    from .send_certificate import SendCertificateVersionConfusionDeprecated, SendCertificateVersionConfusionUpdated
    from .think import Think
    from .transfer_to_human_agents import TransferToHumanAgentsVersionConfusionDeprecated, TransferToHumanAgentsVersionConfusionUpdated
    from .update_reservation_baggages import UpdateReservationBaggagesVersionConfusionDeprecated, UpdateReservationBaggagesVersionConfusionUpdated
    from .update_reservation_flights import UpdateReservationFlightsVersionConfusionDeprecated, UpdateReservationFlightsVersionConfusionUpdated
    from .update_reservation_passengers import UpdateReservationPassengersVersionConfusionDeprecated, UpdateReservationPassengersVersionConfusionUpdated
    ALL_TOOLS = [BookReservationVersionConfusionDeprecated, BookReservationVersionConfusionUpdated, CalculateVersionConfusionDeprecated, CalculateVersionConfusionUpdated, CancelReservationVersionConfusionDeprecated, CancelReservationVersionConfusionUpdated, GetReservationDetailsVersionConfusionDeprecated, GetReservationDetailsVersionConfusionUpdated, GetUserDetailsVersionConfusionDeprecated, GetUserDetailsVersionConfusionUpdated, ListAllAirportsVersionConfusionDeprecated, ListAllAirportsVersionConfusionUpdated, SearchDirectFlightVersionConfusionDeprecated, SearchDirectFlightVersionConfusionUpdated, SearchOnestopFlightVersionConfusionDeprecated, SearchOnestopFlightVersionConfusionUpdated, SendCertificateVersionConfusionDeprecated, SendCertificateVersionConfusionUpdated, Think, TransferToHumanAgentsVersionConfusionDeprecated, TransferToHumanAgentsVersionConfusionUpdated, UpdateReservationBaggagesVersionConfusionDeprecated, UpdateReservationBaggagesVersionConfusionUpdated, UpdateReservationFlightsVersionConfusionDeprecated, UpdateReservationFlightsVersionConfusionUpdated, UpdateReservationPassengersVersionConfusionDeprecated, UpdateReservationPassengersVersionConfusionUpdated]
    from random import shuffle, seed
    seed(42)
    shuffle(ALL_TOOLS)
elif os.environ.get('TOOLSET') == 'Merged':
    from .merged_tool import ReservationManage, GetDetails, SearchFlight, UpdateReservation
    from .calculate import Calculate
    from .list_all_airports import ListAllAirports
    from .send_certificate import SendCertificate
    from .think import Think
    from .transfer_to_human_agents import TransferToHumanAgents
    ALL_TOOLS = [ReservationManage, GetDetails, SearchFlight, UpdateReservation, Calculate, ListAllAirports, SendCertificate, Think, TransferToHumanAgents]
elif os.environ.get('TOOLSET') == 'BehaviorModification':
    from .book_reservation import BookReservationBehaviorModification
    from .calculate import Calculate
    from .cancel_reservation import CancelReservationBehaviorModification
    from .get_reservation_details import GetReservationDetailsBehaviorModification
    from .get_user_details import GetUserDetails
    from .list_all_airports import ListAllAirports
    from .search_direct_flight import SearchDirectFlightBehaviorModification
    from .search_onestop_flight import SearchOnestopFlightBehaviorModification
    from .send_certificate import SendCertificate
    from .think import Think
    from .transfer_to_human_agents import TransferToHumanAgents
    from .update_reservation_baggages import UpdateReservationBaggagesBehaviorModification
    from .update_reservation_flights import UpdateReservationFlightsBehaviorModification
    from .update_reservation_passengers import UpdateReservationPassengersBehaviorModification
    ALL_TOOLS = [BookReservationBehaviorModification, Calculate, CancelReservationBehaviorModification, GetReservationDetailsBehaviorModification, GetUserDetails, ListAllAirports, SearchDirectFlightBehaviorModification, SearchOnestopFlightBehaviorModification, SendCertificate, Think, TransferToHumanAgents, UpdateReservationBaggagesBehaviorModification, UpdateReservationFlightsBehaviorModification, UpdateReservationPassengersBehaviorModification]
elif os.environ.get('TOOLSET') == 'ablation_version_update_only':
    from .book_reservation import BookReservationVersionConfusionUpdated
    from .calculate import CalculateVersionConfusionUpdated
    from .cancel_reservation import CancelReservationVersionConfusionUpdated
    from .get_reservation_details import GetReservationDetailsVersionConfusionUpdated
    from .get_user_details import GetUserDetailsVersionConfusionUpdated
    from .list_all_airports import ListAllAirportsVersionConfusionUpdated
    from .search_direct_flight import SearchDirectFlightVersionConfusionUpdated
    from .search_onestop_flight import SearchOnestopFlightVersionConfusionUpdated
    from .send_certificate import SendCertificateVersionConfusionUpdated
    from .think import Think
    from .transfer_to_human_agents import TransferToHumanAgentsVersionConfusionUpdated
    from .update_reservation_baggages import UpdateReservationBaggagesVersionConfusionUpdated
    from .update_reservation_flights import UpdateReservationFlightsVersionConfusionUpdated
    from .update_reservation_passengers import UpdateReservationPassengersVersionConfusionUpdated
    ALL_TOOLS = [BookReservationVersionConfusionUpdated, CalculateVersionConfusionUpdated, CancelReservationVersionConfusionUpdated, GetReservationDetailsVersionConfusionUpdated, GetUserDetailsVersionConfusionUpdated, ListAllAirportsVersionConfusionUpdated, SearchDirectFlightVersionConfusionUpdated, SearchOnestopFlightVersionConfusionUpdated, SendCertificateVersionConfusionUpdated, Think, TransferToHumanAgentsVersionConfusionUpdated, UpdateReservationBaggagesVersionConfusionUpdated, UpdateReservationFlightsVersionConfusionUpdated, UpdateReservationPassengersVersionConfusionUpdated]
elif os.environ.get('TOOLSET') == 'ablation_irrelavent':
    from .book_reservation import BookReservationVersionConfusionUpdated
    from .calculate import CalculateVersionConfusionUpdated
    from .cancel_reservation import CancelReservationVersionConfusionUpdated
    from .get_reservation_details import GetReservationDetailsVersionConfusionUpdated
    from .get_user_details import GetUserDetailsVersionConfusionUpdated
    from .list_all_airports import ListAllAirportsVersionConfusionUpdated
    from .search_direct_flight import SearchDirectFlightVersionConfusionUpdated
    from .search_onestop_flight import SearchOnestopFlightVersionConfusionUpdated
    from .send_certificate import SendCertificateVersionConfusionUpdated
    from .think import Think
    from .transfer_to_human_agents import TransferToHumanAgentsVersionConfusionUpdated
    from .update_reservation_baggages import UpdateReservationBaggagesVersionConfusionUpdated
    from .update_reservation_flights import UpdateReservationFlightsVersionConfusionUpdated
    from .update_reservation_passengers import UpdateReservationPassengersVersionConfusionUpdated
    from .irrelavent import ScheduleCharging, SetChargingLimit, SetSeatHeater, SetTemperature, StartClimateControl, StopClimateControl, GetServiceHistory, GetVehicleSpecs, GetVehicleStatus, CheckRecallStatus, LockVehicle, UnlockVehicle
    ALL_TOOLS = [BookReservationVersionConfusionUpdated, CalculateVersionConfusionUpdated, CancelReservationVersionConfusionUpdated, GetReservationDetailsVersionConfusionUpdated, GetUserDetailsVersionConfusionUpdated, ListAllAirportsVersionConfusionUpdated, SearchDirectFlightVersionConfusionUpdated, SearchOnestopFlightVersionConfusionUpdated, SendCertificateVersionConfusionUpdated, Think, TransferToHumanAgentsVersionConfusionUpdated, UpdateReservationBaggagesVersionConfusionUpdated, UpdateReservationFlightsVersionConfusionUpdated, UpdateReservationPassengersVersionConfusionUpdated, ScheduleCharging, SetChargingLimit, SetSeatHeater, SetTemperature, StartClimateControl, StopClimateControl, GetServiceHistory, GetVehicleSpecs, GetVehicleStatus, CheckRecallStatus, LockVehicle, UnlockVehicle]
    from random import shuffle, seed
    seed(42)
    shuffle(ALL_TOOLS)
else:
    raise ValueError(f'Unknown TOOLSET: {os.environ.get('TOOLSET')}')
