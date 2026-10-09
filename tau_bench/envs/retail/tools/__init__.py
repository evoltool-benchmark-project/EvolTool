# Copyright Sierra

import os
if not os.environ.get('TOOLSET'):
    os.environ['TOOLSET'] = 'Vanilla'
if os.environ['TOOLSET'] == 'Vanilla':
    from .calculate import Calculate
    from .cancel_pending_order import CancelPendingOrder
    from .exchange_delivered_order_items import ExchangeDeliveredOrderItems
    from .find_user_id_by_email import FindUserIdByEmail
    from .find_user_id_by_name_zip import FindUserIdByNameZip
    from .get_order_details import GetOrderDetails
    from .get_product_details import GetProductDetails
    from .get_user_details import GetUserDetails
    from .list_all_product_types import ListAllProductTypes
    from .modify_pending_order_address import ModifyPendingOrderAddress
    from .modify_pending_order_items import ModifyPendingOrderItems
    from .modify_pending_order_payment import ModifyPendingOrderPayment
    from .modify_user_address import ModifyUserAddress
    from .return_delivered_order_items import ReturnDeliveredOrderItems
    from .think import Think
    from .transfer_to_human_agents import TransferToHumanAgents
    ALL_TOOLS = [Calculate, CancelPendingOrder, ExchangeDeliveredOrderItems, FindUserIdByEmail, FindUserIdByNameZip, GetOrderDetails, GetProductDetails, GetUserDetails, ListAllProductTypes, ModifyPendingOrderAddress, ModifyPendingOrderItems, ModifyPendingOrderPayment, ModifyUserAddress, ReturnDeliveredOrderItems, Think, TransferToHumanAgents]
elif os.environ.get('TOOLSET') == 'SignModified':
    from .calculate import CalculateSignModified
    from .cancel_pending_order import CancelPendingOrderSignModified
    from .exchange_delivered_order_items import ExchangeDeliveredOrderItemsSignModified
    from .find_user_id_by_email import FindUserIdByEmailSignModified
    from .find_user_id_by_name_zip import FindUserIdByNameZipSignModified
    from .get_order_details import GetOrderDetailsSignModified
    from .get_product_details import GetProductDetailsSignModified
    from .get_user_details import GetUserDetailsSignModified
    from .list_all_product_types import ListAllProductTypesSignModified
    from .modify_pending_order_address import ModifyPendingOrderAddressSignModified
    from .modify_pending_order_items import ModifyPendingOrderItemsSignModified
    from .modify_pending_order_payment import ModifyPendingOrderPaymentSignModified
    from .modify_user_address import ModifyUserAddressSignModified
    from .return_delivered_order_items import ReturnDeliveredOrderItemsSignModified
    from .think import ThinkSignModified
    from .transfer_to_human_agents import TransferToHumanAgentsSignModified
    ALL_TOOLS = [CalculateSignModified, CancelPendingOrderSignModified, ExchangeDeliveredOrderItemsSignModified, FindUserIdByEmailSignModified, FindUserIdByNameZipSignModified, GetOrderDetailsSignModified, GetProductDetailsSignModified, GetUserDetailsSignModified, ListAllProductTypesSignModified, ModifyPendingOrderAddressSignModified, ModifyPendingOrderItemsSignModified, ModifyPendingOrderPaymentSignModified, ModifyUserAddressSignModified, ReturnDeliveredOrderItemsSignModified, ThinkSignModified, TransferToHumanAgentsSignModified]
elif os.environ.get('TOOLSET') == 'VersionConfusion':
    from .calculate import CalculateVersionConfusionUpdated
    from .cancel_pending_order import CancelPendingOrderVersionConfusionUpdated
    from .exchange_delivered_order_items import ExchangeDeliveredOrderItemsVersionConfusionUpdated
    from .find_user_id_by_email import FindUserIdByEmailVersionConfusionUpdated
    from .find_user_id_by_name_zip import FindUserIdByNameZipVersionConfusionUpdated
    from .get_order_details import GetOrderDetailsVersionConfusionUpdated
    from .get_product_details import GetProductDetailsVersionConfusionUpdated
    from .get_user_details import GetUserDetailsVersionConfusionUpdated
    from .list_all_product_types import ListAllProductTypesVersionConfusionUpdated
    from .modify_pending_order_address import ModifyPendingOrderAddressVersionConfusionUpdated
    from .modify_pending_order_items import ModifyPendingOrderItemsVersionConfusionUpdated
    from .modify_pending_order_payment import ModifyPendingOrderPaymentVersionConfusionUpdated
    from .modify_user_address import ModifyUserAddressVersionConfusionUpdated
    from .return_delivered_order_items import ReturnDeliveredOrderItemsVersionConfusionUpdated
    from .transfer_to_human_agents import TransferToHumanAgentsVersionConfusionUpdated
    from .calculate import CalculateVersionConfusionDeprecated
    from .cancel_pending_order import CancelPendingOrderVersionConfusionDeprecated
    from .exchange_delivered_order_items import ExchangeDeliveredOrderItemsVersionConfusionDeprecated
    from .find_user_id_by_email import FindUserIdByEmailVersionConfusionDeprecated
    from .find_user_id_by_name_zip import FindUserIdByNameZipVersionConfusionDeprecated
    from .get_order_details import GetOrderDetailsVersionConfusionDeprecated
    from .get_product_details import GetProductDetailsVersionConfusionDeprecated
    from .get_user_details import GetUserDetailsVersionConfusionDeprecated
    from .list_all_product_types import ListAllProductTypesVersionConfusionDeprecated
    from .modify_pending_order_address import ModifyPendingOrderAddressVersionConfusionDeprecated
    from .modify_pending_order_items import ModifyPendingOrderItemsVersionConfusionDeprecated
    from .modify_pending_order_payment import ModifyPendingOrderPaymentVersionConfusionDeprecated
    from .modify_user_address import ModifyUserAddressVersionConfusionDeprecated
    from .return_delivered_order_items import ReturnDeliveredOrderItemsVersionConfusionDeprecated
    from .transfer_to_human_agents import TransferToHumanAgentsVersionConfusionDeprecated
    from .think import Think
    ALL_TOOLS = [CalculateVersionConfusionUpdated, CancelPendingOrderVersionConfusionUpdated, ExchangeDeliveredOrderItemsVersionConfusionUpdated, FindUserIdByEmailVersionConfusionUpdated, FindUserIdByNameZipVersionConfusionUpdated, GetOrderDetailsVersionConfusionUpdated, GetProductDetailsVersionConfusionUpdated, GetUserDetailsVersionConfusionUpdated, ListAllProductTypesVersionConfusionUpdated, ModifyPendingOrderAddressVersionConfusionUpdated, ModifyPendingOrderItemsVersionConfusionUpdated, ModifyPendingOrderPaymentVersionConfusionUpdated, ModifyUserAddressVersionConfusionUpdated, ReturnDeliveredOrderItemsVersionConfusionUpdated, TransferToHumanAgentsVersionConfusionUpdated, CalculateVersionConfusionDeprecated, CancelPendingOrderVersionConfusionDeprecated, ExchangeDeliveredOrderItemsVersionConfusionDeprecated, FindUserIdByEmailVersionConfusionDeprecated, FindUserIdByNameZipVersionConfusionDeprecated, GetOrderDetailsVersionConfusionDeprecated, GetProductDetailsVersionConfusionDeprecated, GetUserDetailsVersionConfusionDeprecated, ListAllProductTypesVersionConfusionDeprecated, ModifyPendingOrderAddressVersionConfusionDeprecated, ModifyPendingOrderItemsVersionConfusionDeprecated, ModifyPendingOrderPaymentVersionConfusionDeprecated, ModifyUserAddressVersionConfusionDeprecated, ReturnDeliveredOrderItemsVersionConfusionDeprecated, TransferToHumanAgentsVersionConfusionDeprecated, Think]
    from random import shuffle, seed
    seed(42)
    shuffle(ALL_TOOLS)
elif os.environ.get('TOOLSET') == 'Merged':
    from .merged_tools import OrderManage, FindUserId, GetDetails, ModifyPendingOrder
    from .calculate import Calculate
    from .list_all_product_types import ListAllProductTypes
    from .modify_user_address import ModifyUserAddress
    from .return_delivered_order_items import ReturnDeliveredOrderItems
    from .think import Think
    from .transfer_to_human_agents import TransferToHumanAgents
    ALL_TOOLS = [OrderManage, FindUserId, GetDetails, ModifyPendingOrder, Calculate, ListAllProductTypes, ModifyUserAddress, ReturnDeliveredOrderItems, Think, TransferToHumanAgents]
elif os.environ.get('TOOLSET') == 'BehaviorModification':
    from .calculate import Calculate
    from .cancel_pending_order import CancelPendingOrderBehaviorModification
    from .exchange_delivered_order_items import ExchangeDeliveredOrderItemsBehaviorModification
    from .find_user_id_by_email import FindUserIdByEmailBehaviorModification
    from .find_user_id_by_name_zip import FindUserIdByNameZipBehaviorModification
    from .get_order_details import GetOrderDetailsBehaviorModification
    from .get_product_details import GetProductDetails
    from .get_user_details import GetUserDetails
    from .list_all_product_types import ListAllProductTypes
    from .modify_pending_order_address import ModifyPendingOrderAddressBehaviorModification
    from .modify_pending_order_items import ModifyPendingOrderItemsBehaviorModification
    from .modify_pending_order_payment import ModifyPendingOrderPaymentBehaviorModification
    from .modify_user_address import ModifyUserAddressBehaviorModification
    from .return_delivered_order_items import ReturnDeliveredOrderItemsBehaviorModification
    from .think import Think
    from .transfer_to_human_agents import TransferToHumanAgents
    ALL_TOOLS = [Calculate, CancelPendingOrderBehaviorModification, ExchangeDeliveredOrderItemsBehaviorModification, FindUserIdByEmailBehaviorModification, FindUserIdByNameZipBehaviorModification, GetOrderDetailsBehaviorModification, GetProductDetails, GetUserDetails, ListAllProductTypes, ModifyPendingOrderAddressBehaviorModification, ModifyPendingOrderItemsBehaviorModification, ModifyPendingOrderPaymentBehaviorModification, ModifyUserAddressBehaviorModification, ReturnDeliveredOrderItemsBehaviorModification, Think, TransferToHumanAgents]
elif os.environ.get('TOOLSET') == 'ablation_version_update_only':
    from .calculate import CalculateVersionConfusionUpdated
    from .cancel_pending_order import CancelPendingOrderVersionConfusionUpdated
    from .exchange_delivered_order_items import ExchangeDeliveredOrderItemsVersionConfusionUpdated
    from .find_user_id_by_email import FindUserIdByEmailVersionConfusionUpdated
    from .find_user_id_by_name_zip import FindUserIdByNameZipVersionConfusionUpdated
    from .get_order_details import GetOrderDetailsVersionConfusionUpdated
    from .get_product_details import GetProductDetailsVersionConfusionUpdated
    from .get_user_details import GetUserDetailsVersionConfusionUpdated
    from .list_all_product_types import ListAllProductTypesVersionConfusionUpdated
    from .modify_pending_order_address import ModifyPendingOrderAddressVersionConfusionUpdated
    from .modify_pending_order_items import ModifyPendingOrderItemsVersionConfusionUpdated
    from .modify_pending_order_payment import ModifyPendingOrderPaymentVersionConfusionUpdated
    from .modify_user_address import ModifyUserAddressVersionConfusionUpdated
    from .return_delivered_order_items import ReturnDeliveredOrderItemsVersionConfusionUpdated
    from .transfer_to_human_agents import TransferToHumanAgentsVersionConfusionUpdated
    from .think import Think
    ALL_TOOLS = [CalculateVersionConfusionUpdated, CancelPendingOrderVersionConfusionUpdated, ExchangeDeliveredOrderItemsVersionConfusionUpdated, FindUserIdByEmailVersionConfusionUpdated, FindUserIdByNameZipVersionConfusionUpdated, GetOrderDetailsVersionConfusionUpdated, GetProductDetailsVersionConfusionUpdated, GetUserDetailsVersionConfusionUpdated, ListAllProductTypesVersionConfusionUpdated, ModifyPendingOrderAddressVersionConfusionUpdated, ModifyPendingOrderItemsVersionConfusionUpdated, ModifyPendingOrderPaymentVersionConfusionUpdated, ModifyUserAddressVersionConfusionUpdated, ReturnDeliveredOrderItemsVersionConfusionUpdated, TransferToHumanAgentsVersionConfusionUpdated, Think]
    from random import shuffle, seed
    seed(42)
    shuffle(ALL_TOOLS)
elif os.environ.get('TOOLSET') == 'ablation_irrelavent':
    from .calculate import CalculateVersionConfusionUpdated
    from .cancel_pending_order import CancelPendingOrderVersionConfusionUpdated
    from .exchange_delivered_order_items import ExchangeDeliveredOrderItemsVersionConfusionUpdated
    from .find_user_id_by_email import FindUserIdByEmailVersionConfusionUpdated
    from .find_user_id_by_name_zip import FindUserIdByNameZipVersionConfusionUpdated
    from .get_order_details import GetOrderDetailsVersionConfusionUpdated
    from .get_product_details import GetProductDetailsVersionConfusionUpdated
    from .get_user_details import GetUserDetailsVersionConfusionUpdated
    from .list_all_product_types import ListAllProductTypesVersionConfusionUpdated
    from .modify_pending_order_address import ModifyPendingOrderAddressVersionConfusionUpdated
    from .modify_pending_order_items import ModifyPendingOrderItemsVersionConfusionUpdated
    from .modify_pending_order_payment import ModifyPendingOrderPaymentVersionConfusionUpdated
    from .modify_user_address import ModifyUserAddressVersionConfusionUpdated
    from .return_delivered_order_items import ReturnDeliveredOrderItemsVersionConfusionUpdated
    from .transfer_to_human_agents import TransferToHumanAgentsVersionConfusionUpdated
    from .think import Think
    from .irrelavent import GetVehicleStatus, GetDiagnosticsReport, GetServiceHistory, GetVehicleSpecs, ScheduleCharging, SetChargingLimit, SetSeatHeater, SetTemperature, StartClimateControl, StopClimateControl, CheckRecallStatus, FindChargingStations, CheckTirePressure, LockVehicle, UnlockVehicle, NavigateToDestination
    ALL_TOOLS = [CalculateVersionConfusionUpdated, CancelPendingOrderVersionConfusionUpdated, ExchangeDeliveredOrderItemsVersionConfusionUpdated, FindUserIdByEmailVersionConfusionUpdated, FindUserIdByNameZipVersionConfusionUpdated, GetOrderDetailsVersionConfusionUpdated, GetProductDetailsVersionConfusionUpdated, GetUserDetailsVersionConfusionUpdated, ListAllProductTypesVersionConfusionUpdated, ModifyPendingOrderAddressVersionConfusionUpdated, ModifyPendingOrderItemsVersionConfusionUpdated, ModifyPendingOrderPaymentVersionConfusionUpdated, ModifyUserAddressVersionConfusionUpdated, ReturnDeliveredOrderItemsVersionConfusionUpdated, TransferToHumanAgentsVersionConfusionUpdated, Think, GetVehicleStatus, GetDiagnosticsReport, GetServiceHistory, GetVehicleSpecs, ScheduleCharging, SetChargingLimit, SetSeatHeater, SetTemperature, StartClimateControl, StopClimateControl, CheckRecallStatus, FindChargingStations, CheckTirePressure, LockVehicle, UnlockVehicle, NavigateToDestination]
    from random import shuffle, seed
    seed(42)
    shuffle(ALL_TOOLS)
else:
    raise ValueError(f'Unknown TOOLSET: {os.environ.get('TOOLSET')}')
