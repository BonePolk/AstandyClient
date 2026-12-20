import common_message_pb2 as _common_message_pb2
import currency_message_pb2 as _currency_message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PropertySetByType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GAME_SERVER: _ClassVar[PropertySetByType]
    CLIENT: _ClassVar[PropertySetByType]

class RetrievableType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNREMOVABLE: _ClassVar[RetrievableType]
    REMOVABLE: _ClassVar[RetrievableType]
    RETRIEVABLE: _ClassVar[RetrievableType]
GAME_SERVER: PropertySetByType
CLIENT: PropertySetByType
UNREMOVABLE: RetrievableType
REMOVABLE: RetrievableType
RETRIEVABLE: RetrievableType

class BlockedAction(_message.Message):
    __slots__ = ("blockMarketplace", "blockMarketplaceUntil", "blockedAndExpiresAt", "blockedAndHiddenUntil")
    BLOCKMARKETPLACE_FIELD_NUMBER: _ClassVar[int]
    BLOCKMARKETPLACEUNTIL_FIELD_NUMBER: _ClassVar[int]
    BLOCKEDANDEXPIRESAT_FIELD_NUMBER: _ClassVar[int]
    BLOCKEDANDHIDDENUNTIL_FIELD_NUMBER: _ClassVar[int]
    blockMarketplace: bool
    blockMarketplaceUntil: int
    blockedAndExpiresAt: int
    blockedAndHiddenUntil: int
    def __init__(self, blockMarketplace: bool = ..., blockMarketplaceUntil: _Optional[int] = ..., blockedAndExpiresAt: _Optional[int] = ..., blockedAndHiddenUntil: _Optional[int] = ...) -> None: ...

class PlayerInventory(_message.Message):
    __slots__ = ("currencies", "inventoryItems")
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    INVENTORYITEMS_FIELD_NUMBER: _ClassVar[int]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    inventoryItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    def __init__(self, currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., inventoryItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ...) -> None: ...

class PlayerInventoryItem(_message.Message):
    __slots__ = ("id", "itemDefinitionId", "quantity", "flags", "date", "modifications", "block", "isPublic", "newItemsQuantity")
    class ModificationsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: ItemModificationValue
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[ItemModificationValue, _Mapping]] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    MODIFICATIONS_FIELD_NUMBER: _ClassVar[int]
    BLOCK_FIELD_NUMBER: _ClassVar[int]
    ISPUBLIC_FIELD_NUMBER: _ClassVar[int]
    NEWITEMSQUANTITY_FIELD_NUMBER: _ClassVar[int]
    id: int
    itemDefinitionId: int
    quantity: int
    flags: int
    date: int
    modifications: _containers.MessageMap[str, ItemModificationValue]
    block: BlockedAction
    isPublic: bool
    newItemsQuantity: int
    def __init__(self, id: _Optional[int] = ..., itemDefinitionId: _Optional[int] = ..., quantity: _Optional[int] = ..., flags: _Optional[int] = ..., date: _Optional[int] = ..., modifications: _Optional[_Mapping[str, ItemModificationValue]] = ..., block: _Optional[_Union[BlockedAction, _Mapping]] = ..., isPublic: bool = ..., newItemsQuantity: _Optional[int] = ...) -> None: ...

class PlayerInventoryItemHistory(_message.Message):
    __slots__ = ("itemDefinitionId", "quantity", "flags", "modifications", "block")
    class ModificationsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: ItemModificationValue
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[ItemModificationValue, _Mapping]] = ...) -> None: ...
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    MODIFICATIONS_FIELD_NUMBER: _ClassVar[int]
    BLOCK_FIELD_NUMBER: _ClassVar[int]
    itemDefinitionId: int
    quantity: int
    flags: int
    modifications: _containers.MessageMap[str, ItemModificationValue]
    block: BlockedAction
    def __init__(self, itemDefinitionId: _Optional[int] = ..., quantity: _Optional[int] = ..., flags: _Optional[int] = ..., modifications: _Optional[_Mapping[str, ItemModificationValue]] = ..., block: _Optional[_Union[BlockedAction, _Mapping]] = ...) -> None: ...

class InventoryItemDefinition(_message.Message):
    __slots__ = ("id", "displayName", "properties", "buyPrice", "sellPrice", "canBeTraded", "definitions", "maxStackSize", "canBeRented", "marketAvailableFromDate")
    class PropertiesEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    class DefinitionsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: InventoryItemPropertyDefinition
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[InventoryItemPropertyDefinition, _Mapping]] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAYNAME_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    BUYPRICE_FIELD_NUMBER: _ClassVar[int]
    SELLPRICE_FIELD_NUMBER: _ClassVar[int]
    CANBETRADED_FIELD_NUMBER: _ClassVar[int]
    DEFINITIONS_FIELD_NUMBER: _ClassVar[int]
    MAXSTACKSIZE_FIELD_NUMBER: _ClassVar[int]
    CANBERENTED_FIELD_NUMBER: _ClassVar[int]
    MARKETAVAILABLEFROMDATE_FIELD_NUMBER: _ClassVar[int]
    id: int
    displayName: str
    properties: _containers.ScalarMap[str, str]
    buyPrice: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    sellPrice: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    canBeTraded: bool
    definitions: _containers.MessageMap[str, InventoryItemPropertyDefinition]
    maxStackSize: int
    canBeRented: bool
    marketAvailableFromDate: int
    def __init__(self, id: _Optional[int] = ..., displayName: _Optional[str] = ..., properties: _Optional[_Mapping[str, str]] = ..., buyPrice: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., sellPrice: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., canBeTraded: bool = ..., definitions: _Optional[_Mapping[str, InventoryItemPropertyDefinition]] = ..., maxStackSize: _Optional[int] = ..., canBeRented: bool = ..., marketAvailableFromDate: _Optional[int] = ...) -> None: ...

class InventoryItemPropertyDefinitions(_message.Message):
    __slots__ = ("itemDefinitionId", "definitions")
    class DefinitionsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: InventoryItemPropertyDefinition
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[InventoryItemPropertyDefinition, _Mapping]] = ...) -> None: ...
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    DEFINITIONS_FIELD_NUMBER: _ClassVar[int]
    itemDefinitionId: int
    definitions: _containers.MessageMap[str, InventoryItemPropertyDefinition]
    def __init__(self, itemDefinitionId: _Optional[int] = ..., definitions: _Optional[_Mapping[str, InventoryItemPropertyDefinition]] = ...) -> None: ...

class InventoryItemPropertyDefinition(_message.Message):
    __slots__ = ("name", "propertyType", "saveInTrade", "setByType", "retrievable", "boundExclusive", "originInclusive")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PROPERTYTYPE_FIELD_NUMBER: _ClassVar[int]
    SAVEINTRADE_FIELD_NUMBER: _ClassVar[int]
    SETBYTYPE_FIELD_NUMBER: _ClassVar[int]
    RETRIEVABLE_FIELD_NUMBER: _ClassVar[int]
    BOUNDEXCLUSIVE_FIELD_NUMBER: _ClassVar[int]
    ORIGININCLUSIVE_FIELD_NUMBER: _ClassVar[int]
    name: str
    propertyType: _common_message_pb2.PropertyType
    saveInTrade: bool
    setByType: PropertySetByType
    retrievable: RetrievableType
    boundExclusive: int
    originInclusive: int
    def __init__(self, name: _Optional[str] = ..., propertyType: _Optional[_Union[_common_message_pb2.PropertyType, str]] = ..., saveInTrade: bool = ..., setByType: _Optional[_Union[PropertySetByType, str]] = ..., retrievable: _Optional[_Union[RetrievableType, str]] = ..., boundExclusive: _Optional[int] = ..., originInclusive: _Optional[int] = ...) -> None: ...

class InventoryItemAmount(_message.Message):
    __slots__ = ("inventoryItemDefinitionId", "value")
    INVENTORYITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    inventoryItemDefinitionId: int
    value: int
    def __init__(self, inventoryItemDefinitionId: _Optional[int] = ..., value: _Optional[int] = ...) -> None: ...

class PropertyBasedAmount(_message.Message):
    __slots__ = ("property", "amount")
    class PropertyEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    PROPERTY_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    property: _containers.ScalarMap[str, str]
    amount: int
    def __init__(self, property: _Optional[_Mapping[str, str]] = ..., amount: _Optional[int] = ...) -> None: ...

class ResultPropertyBasedAmount(_message.Message):
    __slots__ = ("propertyBasedAmount", "computableProperty")
    PROPERTYBASEDAMOUNT_FIELD_NUMBER: _ClassVar[int]
    COMPUTABLEPROPERTY_FIELD_NUMBER: _ClassVar[int]
    propertyBasedAmount: PropertyBasedAmount
    computableProperty: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, propertyBasedAmount: _Optional[_Union[PropertyBasedAmount, _Mapping]] = ..., computableProperty: _Optional[_Iterable[str]] = ...) -> None: ...

class InventoryItemStackAmount(_message.Message):
    __slots__ = ("inventoryItemStackId", "value", "itemDefinitionId")
    INVENTORYITEMSTACKID_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    inventoryItemStackId: int
    value: int
    itemDefinitionId: int
    def __init__(self, inventoryItemStackId: _Optional[int] = ..., value: _Optional[int] = ..., itemDefinitionId: _Optional[int] = ...) -> None: ...

class Coupon(_message.Message):
    __slots__ = ("couponId", "maxActivationsQuantity", "remainingActivationsQuantity", "rewardInfo")
    COUPONID_FIELD_NUMBER: _ClassVar[int]
    MAXACTIVATIONSQUANTITY_FIELD_NUMBER: _ClassVar[int]
    REMAININGACTIVATIONSQUANTITY_FIELD_NUMBER: _ClassVar[int]
    REWARDINFO_FIELD_NUMBER: _ClassVar[int]
    couponId: str
    maxActivationsQuantity: int
    remainingActivationsQuantity: int
    rewardInfo: RewardInfo
    def __init__(self, couponId: _Optional[str] = ..., maxActivationsQuantity: _Optional[int] = ..., remainingActivationsQuantity: _Optional[int] = ..., rewardInfo: _Optional[_Union[RewardInfo, _Mapping]] = ...) -> None: ...

class ExchangeResult(_message.Message):
    __slots__ = ("currencies", "inventoryItems", "stats")
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    INVENTORYITEMS_FIELD_NUMBER: _ClassVar[int]
    STATS_FIELD_NUMBER: _ClassVar[int]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    inventoryItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    stats: _containers.RepeatedCompositeFieldContainer[StatAmount]
    def __init__(self, currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., inventoryItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ..., stats: _Optional[_Iterable[_Union[StatAmount, _Mapping]]] = ...) -> None: ...

class ExchangeRecipeResult(_message.Message):
    __slots__ = ("currencies", "addedItems", "changedItems", "stats")
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    ADDEDITEMS_FIELD_NUMBER: _ClassVar[int]
    CHANGEDITEMS_FIELD_NUMBER: _ClassVar[int]
    STATS_FIELD_NUMBER: _ClassVar[int]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    addedItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    changedItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    stats: _containers.RepeatedCompositeFieldContainer[StatAmount]
    def __init__(self, currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., addedItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ..., changedItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ..., stats: _Optional[_Iterable[_Union[StatAmount, _Mapping]]] = ...) -> None: ...

class ExecuteRecipeByServer(_message.Message):
    __slots__ = ("recipeCode", "gpids")
    RECIPECODE_FIELD_NUMBER: _ClassVar[int]
    GPIDS_FIELD_NUMBER: _ClassVar[int]
    recipeCode: str
    gpids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, recipeCode: _Optional[str] = ..., gpids: _Optional[_Iterable[str]] = ...) -> None: ...

class ExecuteRecipeByServerResult(_message.Message):
    __slots__ = ("recipeCode", "results")
    RECIPECODE_FIELD_NUMBER: _ClassVar[int]
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    recipeCode: str
    results: _containers.RepeatedCompositeFieldContainer[ExecuteRecipeByServerPlayerResult]
    def __init__(self, recipeCode: _Optional[str] = ..., results: _Optional[_Iterable[_Union[ExecuteRecipeByServerPlayerResult, _Mapping]]] = ...) -> None: ...

class ExecuteRecipeByServerPlayerResult(_message.Message):
    __slots__ = ("gpid", "success", "exchangeResult")
    GPID_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    EXCHANGERESULT_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    success: bool
    exchangeResult: ExchangeResult
    def __init__(self, gpid: _Optional[str] = ..., success: bool = ..., exchangeResult: _Optional[_Union[ExchangeResult, _Mapping]] = ...) -> None: ...

class RecipeComponents(_message.Message):
    __slots__ = ("items", "currencies", "propertyBasedAmounts")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    PROPERTYBASEDAMOUNTS_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[ComponentItemAmount]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    propertyBasedAmounts: _containers.RepeatedCompositeFieldContainer[PropertyBasedAmount]
    def __init__(self, items: _Optional[_Iterable[_Union[ComponentItemAmount, _Mapping]]] = ..., currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., propertyBasedAmounts: _Optional[_Iterable[_Union[PropertyBasedAmount, _Mapping]]] = ...) -> None: ...

class ExchangeEntity(_message.Message):
    __slots__ = ("items", "currencies")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[InventoryItemAmount]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    def __init__(self, items: _Optional[_Iterable[_Union[InventoryItemAmount, _Mapping]]] = ..., currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ...) -> None: ...

class ComponentItemAmount(_message.Message):
    __slots__ = ("inventoryItemDefinitionId", "value", "isExpiring")
    INVENTORYITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    ISEXPIRING_FIELD_NUMBER: _ClassVar[int]
    inventoryItemDefinitionId: int
    value: int
    isExpiring: bool
    def __init__(self, inventoryItemDefinitionId: _Optional[int] = ..., value: _Optional[int] = ..., isExpiring: bool = ...) -> None: ...

class RecipeResult(_message.Message):
    __slots__ = ("items", "currencies", "propertyBasedAmounts", "progressGameEventAmounts", "statAmounts", "recipes")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    PROPERTYBASEDAMOUNTS_FIELD_NUMBER: _ClassVar[int]
    PROGRESSGAMEEVENTAMOUNTS_FIELD_NUMBER: _ClassVar[int]
    STATAMOUNTS_FIELD_NUMBER: _ClassVar[int]
    RECIPES_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[InventoryItemAmount]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    propertyBasedAmounts: _containers.RepeatedCompositeFieldContainer[ResultPropertyBasedAmount]
    progressGameEventAmounts: _containers.RepeatedCompositeFieldContainer[ProgressGameEventAmount]
    statAmounts: _containers.RepeatedCompositeFieldContainer[StatAmount]
    recipes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, items: _Optional[_Iterable[_Union[InventoryItemAmount, _Mapping]]] = ..., currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., propertyBasedAmounts: _Optional[_Iterable[_Union[ResultPropertyBasedAmount, _Mapping]]] = ..., progressGameEventAmounts: _Optional[_Iterable[_Union[ProgressGameEventAmount, _Mapping]]] = ..., statAmounts: _Optional[_Iterable[_Union[StatAmount, _Mapping]]] = ..., recipes: _Optional[_Iterable[str]] = ...) -> None: ...

class GuaranteedResult(_message.Message):
    __slots__ = ("specified", "regularResult")
    class SpecifiedEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: int
        value: RecipeResult
        def __init__(self, key: _Optional[int] = ..., value: _Optional[_Union[RecipeResult, _Mapping]] = ...) -> None: ...
    SPECIFIED_FIELD_NUMBER: _ClassVar[int]
    REGULARRESULT_FIELD_NUMBER: _ClassVar[int]
    specified: _containers.MessageMap[int, RecipeResult]
    regularResult: RegularResult
    def __init__(self, specified: _Optional[_Mapping[int, RecipeResult]] = ..., regularResult: _Optional[_Union[RegularResult, _Mapping]] = ...) -> None: ...

class RegularResult(_message.Message):
    __slots__ = ("result", "step")
    RESULT_FIELD_NUMBER: _ClassVar[int]
    STEP_FIELD_NUMBER: _ClassVar[int]
    result: RecipeResult
    step: int
    def __init__(self, result: _Optional[_Union[RecipeResult, _Mapping]] = ..., step: _Optional[int] = ...) -> None: ...

class ItemModifications(_message.Message):
    __slots__ = ("id", "modifications", "itemDefinitionId")
    class ModificationsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: ItemModificationValue
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[ItemModificationValue, _Mapping]] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    MODIFICATIONS_FIELD_NUMBER: _ClassVar[int]
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    id: int
    modifications: _containers.MessageMap[str, ItemModificationValue]
    itemDefinitionId: int
    def __init__(self, id: _Optional[int] = ..., modifications: _Optional[_Mapping[str, ItemModificationValue]] = ..., itemDefinitionId: _Optional[int] = ...) -> None: ...

class ItemModificationValue(_message.Message):
    __slots__ = ("type", "intValue", "floatValue", "stringValue", "booleanValue", "longValue")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    INTVALUE_FIELD_NUMBER: _ClassVar[int]
    FLOATVALUE_FIELD_NUMBER: _ClassVar[int]
    STRINGVALUE_FIELD_NUMBER: _ClassVar[int]
    BOOLEANVALUE_FIELD_NUMBER: _ClassVar[int]
    LONGVALUE_FIELD_NUMBER: _ClassVar[int]
    type: _common_message_pb2.PropertyType
    intValue: int
    floatValue: float
    stringValue: str
    booleanValue: bool
    longValue: int
    def __init__(self, type: _Optional[_Union[_common_message_pb2.PropertyType, str]] = ..., intValue: _Optional[int] = ..., floatValue: _Optional[float] = ..., stringValue: _Optional[str] = ..., booleanValue: bool = ..., longValue: _Optional[int] = ...) -> None: ...

class ItemFlags(_message.Message):
    __slots__ = ("flags",)
    class FlagsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: int
        value: int
        def __init__(self, key: _Optional[int] = ..., value: _Optional[int] = ...) -> None: ...
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    flags: _containers.ScalarMap[int, int]
    def __init__(self, flags: _Optional[_Mapping[int, int]] = ...) -> None: ...

class RewardInfo(_message.Message):
    __slots__ = ("items", "currencies", "recipes", "expiringRule")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    RECIPES_FIELD_NUMBER: _ClassVar[int]
    EXPIRINGRULE_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[InventoryItemAmount]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    recipes: _containers.RepeatedCompositeFieldContainer[RecipeInfoLite]
    expiringRule: ExpiringRuleInfo
    def __init__(self, items: _Optional[_Iterable[_Union[InventoryItemAmount, _Mapping]]] = ..., currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., recipes: _Optional[_Iterable[_Union[RecipeInfoLite, _Mapping]]] = ..., expiringRule: _Optional[_Union[ExpiringRuleInfo, _Mapping]] = ...) -> None: ...

class ExpiringRuleInfo(_message.Message):
    __slots__ = ("expiresAfter", "expiresAt")
    EXPIRESAFTER_FIELD_NUMBER: _ClassVar[int]
    EXPIRESAT_FIELD_NUMBER: _ClassVar[int]
    expiresAfter: int
    expiresAt: int
    def __init__(self, expiresAfter: _Optional[int] = ..., expiresAt: _Optional[int] = ...) -> None: ...

class RecipeInfoLite(_message.Message):
    __slots__ = ("recipe", "entities", "expiringRule", "results")
    RECIPE_FIELD_NUMBER: _ClassVar[int]
    ENTITIES_FIELD_NUMBER: _ClassVar[int]
    EXPIRINGRULE_FIELD_NUMBER: _ClassVar[int]
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    recipe: str
    entities: _containers.RepeatedCompositeFieldContainer[ExchangeEntity]
    expiringRule: ExpiringRuleInfo
    results: _containers.RepeatedCompositeFieldContainer[RecipeResult]
    def __init__(self, recipe: _Optional[str] = ..., entities: _Optional[_Iterable[_Union[ExchangeEntity, _Mapping]]] = ..., expiringRule: _Optional[_Union[ExpiringRuleInfo, _Mapping]] = ..., results: _Optional[_Iterable[_Union[RecipeResult, _Mapping]]] = ...) -> None: ...

class GivenReward(_message.Message):
    __slots__ = ("items", "currencies", "changedItems", "stats")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    CHANGEDITEMS_FIELD_NUMBER: _ClassVar[int]
    STATS_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    changedItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    stats: _containers.RepeatedCompositeFieldContainer[StatAmount]
    def __init__(self, items: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ..., currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., changedItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ..., stats: _Optional[_Iterable[_Union[StatAmount, _Mapping]]] = ...) -> None: ...

class AddedInventory(_message.Message):
    __slots__ = ("items", "currencies")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    def __init__(self, items: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ..., currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ...) -> None: ...

class RemovedInventory(_message.Message):
    __slots__ = ("items", "currencies")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[InventoryItemStackAmount]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    def __init__(self, items: _Optional[_Iterable[_Union[InventoryItemStackAmount, _Mapping]]] = ..., currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ...) -> None: ...

class StatAmount(_message.Message):
    __slots__ = ("statId", "propertyType", "intValue", "floatValue", "longValue")
    STATID_FIELD_NUMBER: _ClassVar[int]
    PROPERTYTYPE_FIELD_NUMBER: _ClassVar[int]
    INTVALUE_FIELD_NUMBER: _ClassVar[int]
    FLOATVALUE_FIELD_NUMBER: _ClassVar[int]
    LONGVALUE_FIELD_NUMBER: _ClassVar[int]
    statId: str
    propertyType: _common_message_pb2.PropertyType
    intValue: int
    floatValue: float
    longValue: int
    def __init__(self, statId: _Optional[str] = ..., propertyType: _Optional[_Union[_common_message_pb2.PropertyType, str]] = ..., intValue: _Optional[int] = ..., floatValue: _Optional[float] = ..., longValue: _Optional[int] = ...) -> None: ...

class ProgressGameEventAmount(_message.Message):
    __slots__ = ("eventCode", "points")
    EVENTCODE_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    eventCode: str
    points: int
    def __init__(self, eventCode: _Optional[str] = ..., points: _Optional[int] = ...) -> None: ...

class GetInventoryItemDefinitionsRequest(_message.Message):
    __slots__ = ("lastUpdated",)
    LASTUPDATED_FIELD_NUMBER: _ClassVar[int]
    lastUpdated: str
    def __init__(self, lastUpdated: _Optional[str] = ...) -> None: ...

class GetInventoryItemDefinitionsResponse(_message.Message):
    __slots__ = ("inventoryItemDefinitions", "lastUpdated")
    INVENTORYITEMDEFINITIONS_FIELD_NUMBER: _ClassVar[int]
    LASTUPDATED_FIELD_NUMBER: _ClassVar[int]
    inventoryItemDefinitions: _containers.RepeatedCompositeFieldContainer[InventoryItemDefinition]
    lastUpdated: str
    def __init__(self, inventoryItemDefinitions: _Optional[_Iterable[_Union[InventoryItemDefinition, _Mapping]]] = ..., lastUpdated: _Optional[str] = ...) -> None: ...

class GetInventoryItemPropertyDefinitionsRequest(_message.Message):
    __slots__ = ("lastUpdated",)
    LASTUPDATED_FIELD_NUMBER: _ClassVar[int]
    lastUpdated: str
    def __init__(self, lastUpdated: _Optional[str] = ...) -> None: ...

class GetInventoryItemPropertyDefinitionsResponse(_message.Message):
    __slots__ = ("inventoryItemPropertyDefinitions", "lastUpdated")
    INVENTORYITEMPROPERTYDEFINITIONS_FIELD_NUMBER: _ClassVar[int]
    LASTUPDATED_FIELD_NUMBER: _ClassVar[int]
    inventoryItemPropertyDefinitions: _containers.RepeatedCompositeFieldContainer[InventoryItemPropertyDefinitions]
    lastUpdated: str
    def __init__(self, inventoryItemPropertyDefinitions: _Optional[_Iterable[_Union[InventoryItemPropertyDefinitions, _Mapping]]] = ..., lastUpdated: _Optional[str] = ...) -> None: ...

class GetPlayerInventoryRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetPlayerInventoryResponse(_message.Message):
    __slots__ = ("playerInventory",)
    PLAYERINVENTORY_FIELD_NUMBER: _ClassVar[int]
    playerInventory: PlayerInventory
    def __init__(self, playerInventory: _Optional[_Union[PlayerInventory, _Mapping]] = ...) -> None: ...

class GetOtherPlayerItemsRequest(_message.Message):
    __slots__ = ("gpid", "itemDefinitionIds")
    GPID_FIELD_NUMBER: _ClassVar[int]
    ITEMDEFINITIONIDS_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    itemDefinitionIds: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, gpid: _Optional[str] = ..., itemDefinitionIds: _Optional[_Iterable[int]] = ...) -> None: ...

class GetOtherPlayerItemsResponse(_message.Message):
    __slots__ = ("playerInventoryItems",)
    PLAYERINVENTORYITEMS_FIELD_NUMBER: _ClassVar[int]
    playerInventoryItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    def __init__(self, playerInventoryItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ...) -> None: ...

class GetAllOtherPlayerPublicItemsRequest(_message.Message):
    __slots__ = ("gpid", "flagFilter")
    GPID_FIELD_NUMBER: _ClassVar[int]
    FLAGFILTER_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    flagFilter: FlagFilter
    def __init__(self, gpid: _Optional[str] = ..., flagFilter: _Optional[_Union[FlagFilter, _Mapping]] = ...) -> None: ...

class GetAllOtherPlayerPublicItemsResponse(_message.Message):
    __slots__ = ("playerInventoryItems",)
    PLAYERINVENTORYITEMS_FIELD_NUMBER: _ClassVar[int]
    playerInventoryItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    def __init__(self, playerInventoryItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ...) -> None: ...

class BuyInventoryItemRequest(_message.Message):
    __slots__ = ("itemDefinitionId", "quantity", "currencyId", "toManyItems")
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    CURRENCYID_FIELD_NUMBER: _ClassVar[int]
    TOMANYITEMS_FIELD_NUMBER: _ClassVar[int]
    itemDefinitionId: int
    quantity: int
    currencyId: int
    toManyItems: bool
    def __init__(self, itemDefinitionId: _Optional[int] = ..., quantity: _Optional[int] = ..., currencyId: _Optional[int] = ..., toManyItems: bool = ...) -> None: ...

class BuyInventoryItemResponse(_message.Message):
    __slots__ = ("playerInventoryItems",)
    PLAYERINVENTORYITEMS_FIELD_NUMBER: _ClassVar[int]
    playerInventoryItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    def __init__(self, playerInventoryItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ...) -> None: ...

class SellInventoryItemRequest(_message.Message):
    __slots__ = ("inventoryItemId", "quantity", "currencyId", "itemDefinitionId")
    INVENTORYITEMID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    CURRENCYID_FIELD_NUMBER: _ClassVar[int]
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    inventoryItemId: int
    quantity: int
    currencyId: int
    itemDefinitionId: int
    def __init__(self, inventoryItemId: _Optional[int] = ..., quantity: _Optional[int] = ..., currencyId: _Optional[int] = ..., itemDefinitionId: _Optional[int] = ...) -> None: ...

class SellInventoryItemResponse(_message.Message):
    __slots__ = ("playerInventoryItem",)
    PLAYERINVENTORYITEM_FIELD_NUMBER: _ClassVar[int]
    playerInventoryItem: PlayerInventoryItem
    def __init__(self, playerInventoryItem: _Optional[_Union[PlayerInventoryItem, _Mapping]] = ...) -> None: ...

class ConsumeInventoryItemRequest(_message.Message):
    __slots__ = ("inventoryItemId", "quantity", "itemDefinitionId")
    INVENTORYITEMID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    inventoryItemId: int
    quantity: int
    itemDefinitionId: int
    def __init__(self, inventoryItemId: _Optional[int] = ..., quantity: _Optional[int] = ..., itemDefinitionId: _Optional[int] = ...) -> None: ...

class ConsumeInventoryItemResponse(_message.Message):
    __slots__ = ("playerInventoryItem",)
    PLAYERINVENTORYITEM_FIELD_NUMBER: _ClassVar[int]
    playerInventoryItem: PlayerInventoryItem
    def __init__(self, playerInventoryItem: _Optional[_Union[PlayerInventoryItem, _Mapping]] = ...) -> None: ...

class ApplyInventoryItemRequest(_message.Message):
    __slots__ = ("consumedItemId", "appliedItemId", "appliedPropertyName", "isRemovable")
    CONSUMEDITEMID_FIELD_NUMBER: _ClassVar[int]
    APPLIEDITEMID_FIELD_NUMBER: _ClassVar[int]
    APPLIEDPROPERTYNAME_FIELD_NUMBER: _ClassVar[int]
    ISREMOVABLE_FIELD_NUMBER: _ClassVar[int]
    consumedItemId: int
    appliedItemId: int
    appliedPropertyName: str
    isRemovable: bool
    def __init__(self, consumedItemId: _Optional[int] = ..., appliedItemId: _Optional[int] = ..., appliedPropertyName: _Optional[str] = ..., isRemovable: bool = ...) -> None: ...

class ApplyInventoryItemResponse(_message.Message):
    __slots__ = ("playerInventoryItem",)
    PLAYERINVENTORYITEM_FIELD_NUMBER: _ClassVar[int]
    playerInventoryItem: PlayerInventoryItem
    def __init__(self, playerInventoryItem: _Optional[_Union[PlayerInventoryItem, _Mapping]] = ...) -> None: ...

class MountInventoryItemRequest(_message.Message):
    __slots__ = ("consumedItemId", "modifiedItemId", "modificationName")
    CONSUMEDITEMID_FIELD_NUMBER: _ClassVar[int]
    MODIFIEDITEMID_FIELD_NUMBER: _ClassVar[int]
    MODIFICATIONNAME_FIELD_NUMBER: _ClassVar[int]
    consumedItemId: int
    modifiedItemId: int
    modificationName: str
    def __init__(self, consumedItemId: _Optional[int] = ..., modifiedItemId: _Optional[int] = ..., modificationName: _Optional[str] = ...) -> None: ...

class MountInventoryItemResponse(_message.Message):
    __slots__ = ("modifiedItem", "unmountedItem")
    MODIFIEDITEM_FIELD_NUMBER: _ClassVar[int]
    UNMOUNTEDITEM_FIELD_NUMBER: _ClassVar[int]
    modifiedItem: PlayerInventoryItem
    unmountedItem: PlayerInventoryItem
    def __init__(self, modifiedItem: _Optional[_Union[PlayerInventoryItem, _Mapping]] = ..., unmountedItem: _Optional[_Union[PlayerInventoryItem, _Mapping]] = ...) -> None: ...

class UnmountInventoryItemRequest(_message.Message):
    __slots__ = ("modifiedItemId", "modificationName")
    MODIFIEDITEMID_FIELD_NUMBER: _ClassVar[int]
    MODIFICATIONNAME_FIELD_NUMBER: _ClassVar[int]
    modifiedItemId: int
    modificationName: str
    def __init__(self, modifiedItemId: _Optional[int] = ..., modificationName: _Optional[str] = ...) -> None: ...

class UnmountInventoryItemResponse(_message.Message):
    __slots__ = ("unmountedItem",)
    UNMOUNTEDITEM_FIELD_NUMBER: _ClassVar[int]
    unmountedItem: PlayerInventoryItem
    def __init__(self, unmountedItem: _Optional[_Union[PlayerInventoryItem, _Mapping]] = ...) -> None: ...

class TransferInventoryItemsRequest(_message.Message):
    __slots__ = ("fromItemId", "toItemId", "quantity")
    FROMITEMID_FIELD_NUMBER: _ClassVar[int]
    TOITEMID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    fromItemId: int
    toItemId: int
    quantity: int
    def __init__(self, fromItemId: _Optional[int] = ..., toItemId: _Optional[int] = ..., quantity: _Optional[int] = ...) -> None: ...

class TransferInventoryItemsResponse(_message.Message):
    __slots__ = ("playerInventoryItems",)
    PLAYERINVENTORYITEMS_FIELD_NUMBER: _ClassVar[int]
    playerInventoryItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    def __init__(self, playerInventoryItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ...) -> None: ...

class TradeInventoryItemsRequest(_message.Message):
    __slots__ = ("localItemId", "localCurrencyAmount", "remoteGpid", "remoteItemId", "remoteCurrencyAmount")
    LOCALITEMID_FIELD_NUMBER: _ClassVar[int]
    LOCALCURRENCYAMOUNT_FIELD_NUMBER: _ClassVar[int]
    REMOTEGPID_FIELD_NUMBER: _ClassVar[int]
    REMOTEITEMID_FIELD_NUMBER: _ClassVar[int]
    REMOTECURRENCYAMOUNT_FIELD_NUMBER: _ClassVar[int]
    localItemId: _containers.RepeatedScalarFieldContainer[int]
    localCurrencyAmount: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    remoteGpid: int
    remoteItemId: _containers.RepeatedScalarFieldContainer[int]
    remoteCurrencyAmount: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    def __init__(self, localItemId: _Optional[_Iterable[int]] = ..., localCurrencyAmount: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., remoteGpid: _Optional[int] = ..., remoteItemId: _Optional[_Iterable[int]] = ..., remoteCurrencyAmount: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ...) -> None: ...

class TradeInventoryItemsResponse(_message.Message):
    __slots__ = ("playerInventoryItems",)
    PLAYERINVENTORYITEMS_FIELD_NUMBER: _ClassVar[int]
    playerInventoryItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    def __init__(self, playerInventoryItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ...) -> None: ...

class ExecuteRecipeRequest(_message.Message):
    __slots__ = ("recipeCode", "inventoryItemIds", "executionMultiplier")
    RECIPECODE_FIELD_NUMBER: _ClassVar[int]
    INVENTORYITEMIDS_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONMULTIPLIER_FIELD_NUMBER: _ClassVar[int]
    recipeCode: str
    inventoryItemIds: _containers.RepeatedScalarFieldContainer[int]
    executionMultiplier: int
    def __init__(self, recipeCode: _Optional[str] = ..., inventoryItemIds: _Optional[_Iterable[int]] = ..., executionMultiplier: _Optional[int] = ...) -> None: ...

class GetRecipeStateRequest(_message.Message):
    __slots__ = ("recipeCode",)
    RECIPECODE_FIELD_NUMBER: _ClassVar[int]
    recipeCode: str
    def __init__(self, recipeCode: _Optional[str] = ...) -> None: ...

class GetRecipeStateResponse(_message.Message):
    __slots__ = ("currencies", "resultSuites", "currentExecutionCount")
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    RESULTSUITES_FIELD_NUMBER: _ClassVar[int]
    CURRENTEXECUTIONCOUNT_FIELD_NUMBER: _ClassVar[int]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    resultSuites: _containers.RepeatedCompositeFieldContainer[ResultSuite]
    currentExecutionCount: int
    def __init__(self, currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., resultSuites: _Optional[_Iterable[_Union[ResultSuite, _Mapping]]] = ..., currentExecutionCount: _Optional[int] = ...) -> None: ...

class ResultSuite(_message.Message):
    __slots__ = ("probability", "itemDefinitionIds")
    PROBABILITY_FIELD_NUMBER: _ClassVar[int]
    ITEMDEFINITIONIDS_FIELD_NUMBER: _ClassVar[int]
    probability: float
    itemDefinitionIds: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, probability: _Optional[float] = ..., itemDefinitionIds: _Optional[_Iterable[int]] = ...) -> None: ...

class ExecuteRecipeEncrypted2Response(_message.Message):
    __slots__ = ("exchangeResult",)
    EXCHANGERESULT_FIELD_NUMBER: _ClassVar[int]
    exchangeResult: ExchangeRecipeResult
    def __init__(self, exchangeResult: _Optional[_Union[ExchangeRecipeResult, _Mapping]] = ...) -> None: ...

class ExecuteRecipeResponse(_message.Message):
    __slots__ = ("exchangeResult",)
    EXCHANGERESULT_FIELD_NUMBER: _ClassVar[int]
    exchangeResult: ExchangeResult
    def __init__(self, exchangeResult: _Optional[_Union[ExchangeResult, _Mapping]] = ...) -> None: ...

class ExecuteRecipeByServerRequest(_message.Message):
    __slots__ = ("executeRecipeRequests",)
    EXECUTERECIPEREQUESTS_FIELD_NUMBER: _ClassVar[int]
    executeRecipeRequests: _containers.RepeatedCompositeFieldContainer[ExecuteRecipeByServer]
    def __init__(self, executeRecipeRequests: _Optional[_Iterable[_Union[ExecuteRecipeByServer, _Mapping]]] = ...) -> None: ...

class GetRecipeInfoRequest(_message.Message):
    __slots__ = ("recipeCodes",)
    RECIPECODES_FIELD_NUMBER: _ClassVar[int]
    recipeCodes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, recipeCodes: _Optional[_Iterable[str]] = ...) -> None: ...

class GetRecipeInfoResponse(_message.Message):
    __slots__ = ("recipeInfos",)
    RECIPEINFOS_FIELD_NUMBER: _ClassVar[int]
    recipeInfos: _containers.RepeatedCompositeFieldContainer[RecipeInfoResponse]
    def __init__(self, recipeInfos: _Optional[_Iterable[_Union[RecipeInfoResponse, _Mapping]]] = ...) -> None: ...

class RecipeInfoResponse(_message.Message):
    __slots__ = ("recipe", "components", "results", "guaranteedResult", "expiringRule")
    RECIPE_FIELD_NUMBER: _ClassVar[int]
    COMPONENTS_FIELD_NUMBER: _ClassVar[int]
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    GUARANTEEDRESULT_FIELD_NUMBER: _ClassVar[int]
    EXPIRINGRULE_FIELD_NUMBER: _ClassVar[int]
    recipe: str
    components: RecipeComponents
    results: _containers.RepeatedCompositeFieldContainer[RecipeResult]
    guaranteedResult: GuaranteedResult
    expiringRule: ExpiringRuleInfo
    def __init__(self, recipe: _Optional[str] = ..., components: _Optional[_Union[RecipeComponents, _Mapping]] = ..., results: _Optional[_Iterable[_Union[RecipeResult, _Mapping]]] = ..., guaranteedResult: _Optional[_Union[GuaranteedResult, _Mapping]] = ..., expiringRule: _Optional[_Union[ExpiringRuleInfo, _Mapping]] = ...) -> None: ...

class GetPlayerInventoryByServerRequest(_message.Message):
    __slots__ = ("gpid",)
    GPID_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    def __init__(self, gpid: _Optional[str] = ...) -> None: ...

class GetPlayerInventoryByServerResponse(_message.Message):
    __slots__ = ("playerInventory",)
    PLAYERINVENTORY_FIELD_NUMBER: _ClassVar[int]
    playerInventory: PlayerInventory
    def __init__(self, playerInventory: _Optional[_Union[PlayerInventory, _Mapping]] = ...) -> None: ...

class PlayerInventoryItemsByServerRequest(_message.Message):
    __slots__ = ("flagFilter", "gpids")
    FLAGFILTER_FIELD_NUMBER: _ClassVar[int]
    GPIDS_FIELD_NUMBER: _ClassVar[int]
    flagFilter: FlagFilter
    gpids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, flagFilter: _Optional[_Union[FlagFilter, _Mapping]] = ..., gpids: _Optional[_Iterable[str]] = ...) -> None: ...

class FlagFilter(_message.Message):
    __slots__ = ("mask", "operation")
    class MaskOperation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        EQUALS: _ClassVar[FlagFilter.MaskOperation]
        BITS_ANY_SET: _ClassVar[FlagFilter.MaskOperation]
        BITS_ALL_SET: _ClassVar[FlagFilter.MaskOperation]
    EQUALS: FlagFilter.MaskOperation
    BITS_ANY_SET: FlagFilter.MaskOperation
    BITS_ALL_SET: FlagFilter.MaskOperation
    MASK_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    mask: int
    operation: FlagFilter.MaskOperation
    def __init__(self, mask: _Optional[int] = ..., operation: _Optional[_Union[FlagFilter.MaskOperation, str]] = ...) -> None: ...

class PlayerInventoryItemsByServerResponse(_message.Message):
    __slots__ = ("filteredItems",)
    FILTEREDITEMS_FIELD_NUMBER: _ClassVar[int]
    filteredItems: _containers.RepeatedCompositeFieldContainer[FilteredItems]
    def __init__(self, filteredItems: _Optional[_Iterable[_Union[FilteredItems, _Mapping]]] = ...) -> None: ...

class FilteredItems(_message.Message):
    __slots__ = ("items", "gpid")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    GPID_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    gpid: str
    def __init__(self, items: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ..., gpid: _Optional[str] = ...) -> None: ...

class ExecuteRecipeByServerResponse(_message.Message):
    __slots__ = ("results",)
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[ExecuteRecipeByServerResult]
    def __init__(self, results: _Optional[_Iterable[_Union[ExecuteRecipeByServerResult, _Mapping]]] = ...) -> None: ...

class GetRecipeStatusRequest(_message.Message):
    __slots__ = ("recipeCode",)
    RECIPECODE_FIELD_NUMBER: _ClassVar[int]
    recipeCode: str
    def __init__(self, recipeCode: _Optional[str] = ...) -> None: ...

class GetRecipeStatusResponse(_message.Message):
    __slots__ = ("executionIntervalOk", "executionTimingOk", "timesExecutedTotal", "msUntilNextExecution")
    EXECUTIONINTERVALOK_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONTIMINGOK_FIELD_NUMBER: _ClassVar[int]
    TIMESEXECUTEDTOTAL_FIELD_NUMBER: _ClassVar[int]
    MSUNTILNEXTEXECUTION_FIELD_NUMBER: _ClassVar[int]
    executionIntervalOk: bool
    executionTimingOk: bool
    timesExecutedTotal: int
    msUntilNextExecution: int
    def __init__(self, executionIntervalOk: bool = ..., executionTimingOk: bool = ..., timesExecutedTotal: _Optional[int] = ..., msUntilNextExecution: _Optional[int] = ...) -> None: ...

class GetRecipeStatusesRequest(_message.Message):
    __slots__ = ("recipeCodes",)
    RECIPECODES_FIELD_NUMBER: _ClassVar[int]
    recipeCodes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, recipeCodes: _Optional[_Iterable[str]] = ...) -> None: ...

class GetRecipeStatusesResponse(_message.Message):
    __slots__ = ("statuses",)
    STATUSES_FIELD_NUMBER: _ClassVar[int]
    statuses: _containers.RepeatedCompositeFieldContainer[RecipeStatus]
    def __init__(self, statuses: _Optional[_Iterable[_Union[RecipeStatus, _Mapping]]] = ...) -> None: ...

class RecipeStatus(_message.Message):
    __slots__ = ("recipeCode", "availableToExecute", "timesExecutedTotal", "msUntilNextExecution")
    RECIPECODE_FIELD_NUMBER: _ClassVar[int]
    AVAILABLETOEXECUTE_FIELD_NUMBER: _ClassVar[int]
    TIMESEXECUTEDTOTAL_FIELD_NUMBER: _ClassVar[int]
    MSUNTILNEXTEXECUTION_FIELD_NUMBER: _ClassVar[int]
    recipeCode: str
    availableToExecute: bool
    timesExecutedTotal: int
    msUntilNextExecution: int
    def __init__(self, recipeCode: _Optional[str] = ..., availableToExecute: bool = ..., timesExecutedTotal: _Optional[int] = ..., msUntilNextExecution: _Optional[int] = ...) -> None: ...

class SetInventoryItemFlagsRequest(_message.Message):
    __slots__ = ("itemFlags",)
    ITEMFLAGS_FIELD_NUMBER: _ClassVar[int]
    itemFlags: ItemFlags
    def __init__(self, itemFlags: _Optional[_Union[ItemFlags, _Mapping]] = ...) -> None: ...

class SetInventoryItemFlagsResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetItemsModificationsRequest(_message.Message):
    __slots__ = ("itemsModifications",)
    ITEMSMODIFICATIONS_FIELD_NUMBER: _ClassVar[int]
    itemsModifications: _containers.RepeatedCompositeFieldContainer[ItemModifications]
    def __init__(self, itemsModifications: _Optional[_Iterable[_Union[ItemModifications, _Mapping]]] = ...) -> None: ...

class SetItemsModificationsResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RemoveItemModificationRequest(_message.Message):
    __slots__ = ("itemId", "propertyName", "itemDefinitionId")
    ITEMID_FIELD_NUMBER: _ClassVar[int]
    PROPERTYNAME_FIELD_NUMBER: _ClassVar[int]
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    itemId: int
    propertyName: str
    itemDefinitionId: int
    def __init__(self, itemId: _Optional[int] = ..., propertyName: _Optional[str] = ..., itemDefinitionId: _Optional[int] = ...) -> None: ...

class RemoveItemModificationResponse(_message.Message):
    __slots__ = ("playerInventoryItem",)
    PLAYERINVENTORYITEM_FIELD_NUMBER: _ClassVar[int]
    playerInventoryItem: PlayerInventoryItem
    def __init__(self, playerInventoryItem: _Optional[_Union[PlayerInventoryItem, _Mapping]] = ...) -> None: ...

class GenerateCouponRequest(_message.Message):
    __slots__ = ("stackAmount", "currencyAmount", "maxActivationsQuantity")
    STACKAMOUNT_FIELD_NUMBER: _ClassVar[int]
    CURRENCYAMOUNT_FIELD_NUMBER: _ClassVar[int]
    MAXACTIVATIONSQUANTITY_FIELD_NUMBER: _ClassVar[int]
    stackAmount: _containers.RepeatedCompositeFieldContainer[InventoryItemStackAmount]
    currencyAmount: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    maxActivationsQuantity: int
    def __init__(self, stackAmount: _Optional[_Iterable[_Union[InventoryItemStackAmount, _Mapping]]] = ..., currencyAmount: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., maxActivationsQuantity: _Optional[int] = ...) -> None: ...

class GenerateCouponResponse(_message.Message):
    __slots__ = ("couponId",)
    COUPONID_FIELD_NUMBER: _ClassVar[int]
    couponId: str
    def __init__(self, couponId: _Optional[str] = ...) -> None: ...

class ActivateCouponRequest(_message.Message):
    __slots__ = ("couponId",)
    COUPONID_FIELD_NUMBER: _ClassVar[int]
    couponId: str
    def __init__(self, couponId: _Optional[str] = ...) -> None: ...

class ActivateCouponResponse(_message.Message):
    __slots__ = ("currencies", "inventoryItems")
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    INVENTORYITEMS_FIELD_NUMBER: _ClassVar[int]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    inventoryItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    def __init__(self, currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., inventoryItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ...) -> None: ...

class GetPlayerCouponsRequest(_message.Message):
    __slots__ = ("offset",)
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    offset: _common_message_pb2.Offset
    def __init__(self, offset: _Optional[_Union[_common_message_pb2.Offset, _Mapping]] = ...) -> None: ...

class GetPlayerCouponsResponse(_message.Message):
    __slots__ = ("coupon",)
    COUPON_FIELD_NUMBER: _ClassVar[int]
    coupon: _containers.RepeatedCompositeFieldContainer[Coupon]
    def __init__(self, coupon: _Optional[_Iterable[_Union[Coupon, _Mapping]]] = ...) -> None: ...

class GetGeneratedCouponsRequest(_message.Message):
    __slots__ = ("offset",)
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    offset: _common_message_pb2.Offset
    def __init__(self, offset: _Optional[_Union[_common_message_pb2.Offset, _Mapping]] = ...) -> None: ...

class GetGeneratedCouponsResponse(_message.Message):
    __slots__ = ("coupon",)
    COUPON_FIELD_NUMBER: _ClassVar[int]
    coupon: _containers.RepeatedCompositeFieldContainer[Coupon]
    def __init__(self, coupon: _Optional[_Iterable[_Union[Coupon, _Mapping]]] = ...) -> None: ...

class OnCouponActivatedEvent(_message.Message):
    __slots__ = ("reward",)
    REWARD_FIELD_NUMBER: _ClassVar[int]
    reward: GivenReward
    def __init__(self, reward: _Optional[_Union[GivenReward, _Mapping]] = ...) -> None: ...

class OnInventoryChangedEvent(_message.Message):
    __slots__ = ("addedItems", "changedItems", "currencies")
    ADDEDITEMS_FIELD_NUMBER: _ClassVar[int]
    CHANGEDITEMS_FIELD_NUMBER: _ClassVar[int]
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    addedItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    changedItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    def __init__(self, addedItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ..., changedItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ..., currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ...) -> None: ...

class ConsumedItems(_message.Message):
    __slots__ = ("gpid", "items")
    GPID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    items: _containers.RepeatedCompositeFieldContainer[InventoryItemStackAmount]
    def __init__(self, gpid: _Optional[str] = ..., items: _Optional[_Iterable[_Union[InventoryItemStackAmount, _Mapping]]] = ...) -> None: ...

class ConsumeItemsByServerRequest(_message.Message):
    __slots__ = ("consumptions",)
    CONSUMPTIONS_FIELD_NUMBER: _ClassVar[int]
    consumptions: _containers.RepeatedCompositeFieldContainer[ConsumedItems]
    def __init__(self, consumptions: _Optional[_Iterable[_Union[ConsumedItems, _Mapping]]] = ...) -> None: ...

class ConsumeItemsByServerResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RewardInventoryItemAmount(_message.Message):
    __slots__ = ("itemDefinitionId", "quantity", "flags", "properties")
    class PropertiesEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: ItemModificationValue
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[ItemModificationValue, _Mapping]] = ...) -> None: ...
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    itemDefinitionId: int
    quantity: int
    flags: int
    properties: _containers.MessageMap[str, ItemModificationValue]
    def __init__(self, itemDefinitionId: _Optional[int] = ..., quantity: _Optional[int] = ..., flags: _Optional[int] = ..., properties: _Optional[_Mapping[str, ItemModificationValue]] = ...) -> None: ...

class GiveInventoryByServer(_message.Message):
    __slots__ = ("gpids", "items", "currencies")
    GPIDS_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    gpids: _containers.RepeatedScalarFieldContainer[str]
    items: _containers.RepeatedCompositeFieldContainer[RewardInventoryItemAmount]
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    def __init__(self, gpids: _Optional[_Iterable[str]] = ..., items: _Optional[_Iterable[_Union[RewardInventoryItemAmount, _Mapping]]] = ..., currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ...) -> None: ...

class GiveInventoryByServerRequest(_message.Message):
    __slots__ = ("requests",)
    REQUESTS_FIELD_NUMBER: _ClassVar[int]
    requests: _containers.RepeatedCompositeFieldContainer[GiveInventoryByServer]
    def __init__(self, requests: _Optional[_Iterable[_Union[GiveInventoryByServer, _Mapping]]] = ...) -> None: ...

class GiveInventoryByServerResult(_message.Message):
    __slots__ = ("success", "gpid", "currencies", "inventoryItems")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    GPID_FIELD_NUMBER: _ClassVar[int]
    CURRENCIES_FIELD_NUMBER: _ClassVar[int]
    INVENTORYITEMS_FIELD_NUMBER: _ClassVar[int]
    success: bool
    gpid: str
    currencies: _containers.RepeatedCompositeFieldContainer[_currency_message_pb2.CurrencyAmount]
    inventoryItems: _containers.RepeatedCompositeFieldContainer[PlayerInventoryItem]
    def __init__(self, success: bool = ..., gpid: _Optional[str] = ..., currencies: _Optional[_Iterable[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]]] = ..., inventoryItems: _Optional[_Iterable[_Union[PlayerInventoryItem, _Mapping]]] = ...) -> None: ...

class GiveInventoryByServerRequestResult(_message.Message):
    __slots__ = ("results",)
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[GiveInventoryByServerResult]
    def __init__(self, results: _Optional[_Iterable[_Union[GiveInventoryByServerResult, _Mapping]]] = ...) -> None: ...

class GiveInventoryByServerResponse(_message.Message):
    __slots__ = ("results",)
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[GiveInventoryByServerRequestResult]
    def __init__(self, results: _Optional[_Iterable[_Union[GiveInventoryByServerRequestResult, _Mapping]]] = ...) -> None: ...

class SetItemsModificationsByServerRequest(_message.Message):
    __slots__ = ("requests",)
    REQUESTS_FIELD_NUMBER: _ClassVar[int]
    requests: _containers.RepeatedCompositeFieldContainer[SetPlayerItemsModifications]
    def __init__(self, requests: _Optional[_Iterable[_Union[SetPlayerItemsModifications, _Mapping]]] = ...) -> None: ...

class SetPlayerItemsModifications(_message.Message):
    __slots__ = ("gpid", "sets", "increments")
    GPID_FIELD_NUMBER: _ClassVar[int]
    SETS_FIELD_NUMBER: _ClassVar[int]
    INCREMENTS_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    sets: _containers.RepeatedCompositeFieldContainer[ItemModifications]
    increments: _containers.RepeatedCompositeFieldContainer[ItemModificationsIncrement]
    def __init__(self, gpid: _Optional[str] = ..., sets: _Optional[_Iterable[_Union[ItemModifications, _Mapping]]] = ..., increments: _Optional[_Iterable[_Union[ItemModificationsIncrement, _Mapping]]] = ...) -> None: ...

class SetItemsModificationsByServerResponse(_message.Message):
    __slots__ = ("results",)
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[SetPlayerItemsModificationsResult]
    def __init__(self, results: _Optional[_Iterable[_Union[SetPlayerItemsModificationsResult, _Mapping]]] = ...) -> None: ...

class SetPlayerItemsModificationsResult(_message.Message):
    __slots__ = ("gpid", "success")
    GPID_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    success: bool
    def __init__(self, gpid: _Optional[str] = ..., success: bool = ...) -> None: ...

class ItemModificationsIncrement(_message.Message):
    __slots__ = ("id", "itemDefinitionId", "increments")
    class IncrementsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    INCREMENTS_FIELD_NUMBER: _ClassVar[int]
    id: int
    itemDefinitionId: int
    increments: _containers.ScalarMap[str, int]
    def __init__(self, id: _Optional[int] = ..., itemDefinitionId: _Optional[int] = ..., increments: _Optional[_Mapping[str, int]] = ...) -> None: ...

class SetInventoryItemPublicityRequest(_message.Message):
    __slots__ = ("items",)
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[ChangePublicityItem]
    def __init__(self, items: _Optional[_Iterable[_Union[ChangePublicityItem, _Mapping]]] = ...) -> None: ...

class ChangePublicityItem(_message.Message):
    __slots__ = ("inventoryItemId", "itemDefinitionId", "public")
    INVENTORYITEMID_FIELD_NUMBER: _ClassVar[int]
    ITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_FIELD_NUMBER: _ClassVar[int]
    inventoryItemId: int
    itemDefinitionId: int
    public: bool
    def __init__(self, inventoryItemId: _Optional[int] = ..., itemDefinitionId: _Optional[int] = ..., public: bool = ...) -> None: ...

class SetInventoryItemPublicityResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ChangeInventoryRequest(_message.Message):
    __slots__ = ("item_flags", "reset_new_items_quantity")
    class ResetNewItemsQuantity(_message.Message):
        __slots__ = ("stacks", "reset_all")
        STACKS_FIELD_NUMBER: _ClassVar[int]
        RESET_ALL_FIELD_NUMBER: _ClassVar[int]
        stacks: ChangeInventoryRequest.Stacks
        reset_all: bool
        def __init__(self, stacks: _Optional[_Union[ChangeInventoryRequest.Stacks, _Mapping]] = ..., reset_all: bool = ...) -> None: ...
    class Stacks(_message.Message):
        __slots__ = ("stack_ids",)
        STACK_IDS_FIELD_NUMBER: _ClassVar[int]
        stack_ids: _containers.RepeatedScalarFieldContainer[int]
        def __init__(self, stack_ids: _Optional[_Iterable[int]] = ...) -> None: ...
    ITEM_FLAGS_FIELD_NUMBER: _ClassVar[int]
    RESET_NEW_ITEMS_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    item_flags: ItemFlags
    reset_new_items_quantity: ChangeInventoryRequest.ResetNewItemsQuantity
    def __init__(self, item_flags: _Optional[_Union[ItemFlags, _Mapping]] = ..., reset_new_items_quantity: _Optional[_Union[ChangeInventoryRequest.ResetNewItemsQuantity, _Mapping]] = ...) -> None: ...

class ChangeInventoryResponse(_message.Message):
    __slots__ = ("skipped_stacks",)
    class SkippedStacks(_message.Message):
        __slots__ = ("stack_ids", "skip_reason")
        class SkipReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNSPECIFIED: _ClassVar[ChangeInventoryResponse.SkippedStacks.SkipReason]
            STACK_NOT_FOUND: _ClassVar[ChangeInventoryResponse.SkippedStacks.SkipReason]
            STACK_HIDDEN: _ClassVar[ChangeInventoryResponse.SkippedStacks.SkipReason]
        UNSPECIFIED: ChangeInventoryResponse.SkippedStacks.SkipReason
        STACK_NOT_FOUND: ChangeInventoryResponse.SkippedStacks.SkipReason
        STACK_HIDDEN: ChangeInventoryResponse.SkippedStacks.SkipReason
        STACK_IDS_FIELD_NUMBER: _ClassVar[int]
        SKIP_REASON_FIELD_NUMBER: _ClassVar[int]
        stack_ids: _containers.RepeatedScalarFieldContainer[int]
        skip_reason: ChangeInventoryResponse.SkippedStacks.SkipReason
        def __init__(self, stack_ids: _Optional[_Iterable[int]] = ..., skip_reason: _Optional[_Union[ChangeInventoryResponse.SkippedStacks.SkipReason, str]] = ...) -> None: ...
    SKIPPED_STACKS_FIELD_NUMBER: _ClassVar[int]
    skipped_stacks: _containers.RepeatedCompositeFieldContainer[ChangeInventoryResponse.SkippedStacks]
    def __init__(self, skipped_stacks: _Optional[_Iterable[_Union[ChangeInventoryResponse.SkippedStacks, _Mapping]]] = ...) -> None: ...

class GetInventoryItemDefinitionsByServerRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetInventoryItemDefinitionsByServerResponse(_message.Message):
    __slots__ = ("inventoryItemDefinitions",)
    INVENTORYITEMDEFINITIONS_FIELD_NUMBER: _ClassVar[int]
    inventoryItemDefinitions: _containers.RepeatedCompositeFieldContainer[InventoryItemDefinition]
    def __init__(self, inventoryItemDefinitions: _Optional[_Iterable[_Union[InventoryItemDefinition, _Mapping]]] = ...) -> None: ...
