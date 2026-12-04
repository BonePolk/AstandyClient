import player_message_pb2 as _player_message_pb2
import currency_message_pb2 as _currency_message_pb2
import friends_message_pb2 as _friends_message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ClanType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CLOSED: _ClassVar[ClanType]
    BY_REQUEST: _ClassVar[ClanType]
    OPENED: _ClassVar[ClanType]

class RequestType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NONE_TYPE_REQUEST: _ClassVar[RequestType]
    OPEN_REQUEST: _ClassVar[RequestType]
    CLOSED_REQUEST: _ClassVar[RequestType]

class ClanMemberRolePermission(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHANGE_CLAN_SETTINGS: _ClassVar[ClanMemberRolePermission]
    ACCEPT_MEMBER: _ClassVar[ClanMemberRolePermission]
    INVITE_MEMBER: _ClassVar[ClanMemberRolePermission]
    KICK_MEMBER_LESS: _ClassVar[ClanMemberRolePermission]
    KICK_MEMBER_EQUAL: _ClassVar[ClanMemberRolePermission]
    ASSIGN_ROLE_LESS: _ClassVar[ClanMemberRolePermission]
    ASSIGN_ROLE_EQUAL: _ClassVar[ClanMemberRolePermission]
    CREATE_CLAN_BATTLE: _ClassVar[ClanMemberRolePermission]
    JOIN_CLAN_BATTLE: _ClassVar[ClanMemberRolePermission]
    UPGRADE_CLAN_MEMBERS_COUNT: _ClassVar[ClanMemberRolePermission]

class MessageType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CLANS_NONE_TYPE: _ClassVar[MessageType]
    CHAT_MESSAGE: _ClassVar[MessageType]
    LOG_MESSAGE: _ClassVar[MessageType]

class JoinClanType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BY_ACCEPT_INVITE_REQUEST: _ClassVar[JoinClanType]
    BY_ACCEPT_JOIN_REQUEST: _ClassVar[JoinClanType]
    JOIN_TO_OPEN_CLAN: _ClassVar[JoinClanType]
    NONE_JOIN_TYPE: _ClassVar[JoinClanType]
CLOSED: ClanType
BY_REQUEST: ClanType
OPENED: ClanType
NONE_TYPE_REQUEST: RequestType
OPEN_REQUEST: RequestType
CLOSED_REQUEST: RequestType
CHANGE_CLAN_SETTINGS: ClanMemberRolePermission
ACCEPT_MEMBER: ClanMemberRolePermission
INVITE_MEMBER: ClanMemberRolePermission
KICK_MEMBER_LESS: ClanMemberRolePermission
KICK_MEMBER_EQUAL: ClanMemberRolePermission
ASSIGN_ROLE_LESS: ClanMemberRolePermission
ASSIGN_ROLE_EQUAL: ClanMemberRolePermission
CREATE_CLAN_BATTLE: ClanMemberRolePermission
JOIN_CLAN_BATTLE: ClanMemberRolePermission
UPGRADE_CLAN_MEMBERS_COUNT: ClanMemberRolePermission
CLANS_NONE_TYPE: MessageType
CHAT_MESSAGE: MessageType
LOG_MESSAGE: MessageType
BY_ACCEPT_INVITE_REQUEST: JoinClanType
BY_ACCEPT_JOIN_REQUEST: JoinClanType
JOIN_TO_OPEN_CLAN: JoinClanType
NONE_JOIN_TYPE: JoinClanType

class Clan(_message.Message):
    __slots__ = ("id", "name", "tag", "clanType", "avatarId", "createDate", "mebersCount", "maxMemberCount", "description")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TAG_FIELD_NUMBER: _ClassVar[int]
    CLANTYPE_FIELD_NUMBER: _ClassVar[int]
    AVATARID_FIELD_NUMBER: _ClassVar[int]
    CREATEDATE_FIELD_NUMBER: _ClassVar[int]
    MEBERSCOUNT_FIELD_NUMBER: _ClassVar[int]
    MAXMEMBERCOUNT_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    tag: str
    clanType: ClanType
    avatarId: str
    createDate: int
    mebersCount: int
    maxMemberCount: int
    description: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., tag: _Optional[str] = ..., clanType: _Optional[_Union[ClanType, str]] = ..., avatarId: _Optional[str] = ..., createDate: _Optional[int] = ..., mebersCount: _Optional[int] = ..., maxMemberCount: _Optional[int] = ..., description: _Optional[str] = ...) -> None: ...

class ClanMember(_message.Message):
    __slots__ = ("playerFriend", "clanId", "roleId", "createDate")
    PLAYERFRIEND_FIELD_NUMBER: _ClassVar[int]
    CLANID_FIELD_NUMBER: _ClassVar[int]
    ROLEID_FIELD_NUMBER: _ClassVar[int]
    CREATEDATE_FIELD_NUMBER: _ClassVar[int]
    playerFriend: _friends_message_pb2.PlayerFriend
    clanId: str
    roleId: int
    createDate: int
    def __init__(self, playerFriend: _Optional[_Union[_friends_message_pb2.PlayerFriend, _Mapping]] = ..., clanId: _Optional[str] = ..., roleId: _Optional[int] = ..., createDate: _Optional[int] = ...) -> None: ...

class ClanInviteRequest(_message.Message):
    __slots__ = ("id", "clan", "requestSender", "createDate", "closeDate", "requestType", "invitedPlayer", "sender", "invited")
    ID_FIELD_NUMBER: _ClassVar[int]
    CLAN_FIELD_NUMBER: _ClassVar[int]
    REQUESTSENDER_FIELD_NUMBER: _ClassVar[int]
    CREATEDATE_FIELD_NUMBER: _ClassVar[int]
    CLOSEDATE_FIELD_NUMBER: _ClassVar[int]
    REQUESTTYPE_FIELD_NUMBER: _ClassVar[int]
    INVITEDPLAYER_FIELD_NUMBER: _ClassVar[int]
    SENDER_FIELD_NUMBER: _ClassVar[int]
    INVITED_FIELD_NUMBER: _ClassVar[int]
    id: str
    clan: Clan
    requestSender: _player_message_pb2.Player
    createDate: int
    closeDate: int
    requestType: RequestType
    invitedPlayer: _player_message_pb2.Player
    sender: _friends_message_pb2.PlayerFriend
    invited: _friends_message_pb2.PlayerFriend
    def __init__(self, id: _Optional[str] = ..., clan: _Optional[_Union[Clan, _Mapping]] = ..., requestSender: _Optional[_Union[_player_message_pb2.Player, _Mapping]] = ..., createDate: _Optional[int] = ..., closeDate: _Optional[int] = ..., requestType: _Optional[_Union[RequestType, str]] = ..., invitedPlayer: _Optional[_Union[_player_message_pb2.Player, _Mapping]] = ..., sender: _Optional[_Union[_friends_message_pb2.PlayerFriend, _Mapping]] = ..., invited: _Optional[_Union[_friends_message_pb2.PlayerFriend, _Mapping]] = ...) -> None: ...

class ClanJoinRequest(_message.Message):
    __slots__ = ("id", "clan", "requestSender", "createDate", "closeDate", "requestType", "sender")
    ID_FIELD_NUMBER: _ClassVar[int]
    CLAN_FIELD_NUMBER: _ClassVar[int]
    REQUESTSENDER_FIELD_NUMBER: _ClassVar[int]
    CREATEDATE_FIELD_NUMBER: _ClassVar[int]
    CLOSEDATE_FIELD_NUMBER: _ClassVar[int]
    REQUESTTYPE_FIELD_NUMBER: _ClassVar[int]
    SENDER_FIELD_NUMBER: _ClassVar[int]
    id: str
    clan: Clan
    requestSender: _player_message_pb2.Player
    createDate: int
    closeDate: int
    requestType: RequestType
    sender: _friends_message_pb2.PlayerFriend
    def __init__(self, id: _Optional[str] = ..., clan: _Optional[_Union[Clan, _Mapping]] = ..., requestSender: _Optional[_Union[_player_message_pb2.Player, _Mapping]] = ..., createDate: _Optional[int] = ..., closeDate: _Optional[int] = ..., requestType: _Optional[_Union[RequestType, str]] = ..., sender: _Optional[_Union[_friends_message_pb2.PlayerFriend, _Mapping]] = ...) -> None: ...

class ClanMemberRole(_message.Message):
    __slots__ = ("id", "name", "level", "descripption", "permissions")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    DESCRIPPTION_FIELD_NUMBER: _ClassVar[int]
    PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    id: int
    name: str
    level: int
    descripption: str
    permissions: _containers.RepeatedScalarFieldContainer[ClanMemberRolePermission]
    def __init__(self, id: _Optional[int] = ..., name: _Optional[str] = ..., level: _Optional[int] = ..., descripption: _Optional[str] = ..., permissions: _Optional[_Iterable[_Union[ClanMemberRolePermission, str]]] = ...) -> None: ...

class ClanSettings(_message.Message):
    __slots__ = ("initialMembersCount", "membersCountLimit", "membercCountUpgradeCost", "changeClanNameOrTagCost", "clanCreateCost")
    INITIALMEMBERSCOUNT_FIELD_NUMBER: _ClassVar[int]
    MEMBERSCOUNTLIMIT_FIELD_NUMBER: _ClassVar[int]
    MEMBERCCOUNTUPGRADECOST_FIELD_NUMBER: _ClassVar[int]
    CHANGECLANNAMEORTAGCOST_FIELD_NUMBER: _ClassVar[int]
    CLANCREATECOST_FIELD_NUMBER: _ClassVar[int]
    initialMembersCount: int
    membersCountLimit: int
    membercCountUpgradeCost: _currency_message_pb2.CurrencyAmount
    changeClanNameOrTagCost: _currency_message_pb2.CurrencyAmount
    clanCreateCost: _currency_message_pb2.CurrencyAmount
    def __init__(self, initialMembersCount: _Optional[int] = ..., membersCountLimit: _Optional[int] = ..., membercCountUpgradeCost: _Optional[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]] = ..., changeClanNameOrTagCost: _Optional[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]] = ..., clanCreateCost: _Optional[_Union[_currency_message_pb2.CurrencyAmount, _Mapping]] = ...) -> None: ...

class ClanUserMessage(_message.Message):
    __slots__ = ("id", "timestamp", "messageType", "chatMessage", "logMessage")
    ID_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    MESSAGETYPE_FIELD_NUMBER: _ClassVar[int]
    CHATMESSAGE_FIELD_NUMBER: _ClassVar[int]
    LOGMESSAGE_FIELD_NUMBER: _ClassVar[int]
    id: str
    timestamp: int
    messageType: MessageType
    chatMessage: ClanChatMessage
    logMessage: ClanLogMessage
    def __init__(self, id: _Optional[str] = ..., timestamp: _Optional[int] = ..., messageType: _Optional[_Union[MessageType, str]] = ..., chatMessage: _Optional[_Union[ClanChatMessage, _Mapping]] = ..., logMessage: _Optional[_Union[ClanLogMessage, _Mapping]] = ...) -> None: ...

class ClanChatMessage(_message.Message):
    __slots__ = ("senderGpid", "message")
    SENDERGPID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    senderGpid: str
    message: str
    def __init__(self, senderGpid: _Optional[str] = ..., message: _Optional[str] = ...) -> None: ...

class ClanLogMessage(_message.Message):
    __slots__ = ("clanLogType", "changedClanType", "changedClanName", "changedClanTag", "primaryMember", "secondaryMember", "changedMaxMemberCount", "assignedRole")
    CLANLOGTYPE_FIELD_NUMBER: _ClassVar[int]
    CHANGEDCLANTYPE_FIELD_NUMBER: _ClassVar[int]
    CHANGEDCLANNAME_FIELD_NUMBER: _ClassVar[int]
    CHANGEDCLANTAG_FIELD_NUMBER: _ClassVar[int]
    PRIMARYMEMBER_FIELD_NUMBER: _ClassVar[int]
    SECONDARYMEMBER_FIELD_NUMBER: _ClassVar[int]
    CHANGEDMAXMEMBERCOUNT_FIELD_NUMBER: _ClassVar[int]
    ASSIGNEDROLE_FIELD_NUMBER: _ClassVar[int]
    clanLogType: int
    changedClanType: int
    changedClanName: str
    changedClanTag: str
    primaryMember: str
    secondaryMember: str
    changedMaxMemberCount: int
    assignedRole: int
    def __init__(self, clanLogType: _Optional[int] = ..., changedClanType: _Optional[int] = ..., changedClanName: _Optional[str] = ..., changedClanTag: _Optional[str] = ..., primaryMember: _Optional[str] = ..., secondaryMember: _Optional[str] = ..., changedMaxMemberCount: _Optional[int] = ..., assignedRole: _Optional[int] = ...) -> None: ...

class OnJoinRequestTakenEvent(_message.Message):
    __slots__ = ("requestId", "player")
    REQUESTID_FIELD_NUMBER: _ClassVar[int]
    PLAYER_FIELD_NUMBER: _ClassVar[int]
    requestId: str
    player: _player_message_pb2.Player
    def __init__(self, requestId: _Optional[str] = ..., player: _Optional[_Union[_player_message_pb2.Player, _Mapping]] = ...) -> None: ...

class OnJoinedToClanEvent(_message.Message):
    __slots__ = ("clan",)
    CLAN_FIELD_NUMBER: _ClassVar[int]
    clan: Clan
    def __init__(self, clan: _Optional[_Union[Clan, _Mapping]] = ...) -> None: ...

class OnInviteRequestAcceptedEvent(_message.Message):
    __slots__ = ("player",)
    PLAYER_FIELD_NUMBER: _ClassVar[int]
    player: _player_message_pb2.Player
    def __init__(self, player: _Optional[_Union[_player_message_pb2.Player, _Mapping]] = ...) -> None: ...

class OnMemberJoinedToClanEvent(_message.Message):
    __slots__ = ("clanMember", "joinClanType", "joinRequestAcceptor")
    CLANMEMBER_FIELD_NUMBER: _ClassVar[int]
    JOINCLANTYPE_FIELD_NUMBER: _ClassVar[int]
    JOINREQUESTACCEPTOR_FIELD_NUMBER: _ClassVar[int]
    clanMember: ClanMember
    joinClanType: JoinClanType
    joinRequestAcceptor: str
    def __init__(self, clanMember: _Optional[_Union[ClanMember, _Mapping]] = ..., joinClanType: _Optional[_Union[JoinClanType, str]] = ..., joinRequestAcceptor: _Optional[str] = ...) -> None: ...

class OnKickedMemberEvent(_message.Message):
    __slots__ = ("kickerMemberId", "kickedMemberId")
    KICKERMEMBERID_FIELD_NUMBER: _ClassVar[int]
    KICKEDMEMBERID_FIELD_NUMBER: _ClassVar[int]
    kickerMemberId: str
    kickedMemberId: str
    def __init__(self, kickerMemberId: _Optional[str] = ..., kickedMemberId: _Optional[str] = ...) -> None: ...

class OnInvitedToClanEvent(_message.Message):
    __slots__ = ("requestId", "clan", "player")
    REQUESTID_FIELD_NUMBER: _ClassVar[int]
    CLAN_FIELD_NUMBER: _ClassVar[int]
    PLAYER_FIELD_NUMBER: _ClassVar[int]
    requestId: str
    clan: Clan
    player: _player_message_pb2.Player
    def __init__(self, requestId: _Optional[str] = ..., clan: _Optional[_Union[Clan, _Mapping]] = ..., player: _Optional[_Union[_player_message_pb2.Player, _Mapping]] = ...) -> None: ...

class OnAssignedRoleEvent(_message.Message):
    __slots__ = ("newRoleId", "assignatorMemberId", "assigneeMemberId")
    NEWROLEID_FIELD_NUMBER: _ClassVar[int]
    ASSIGNATORMEMBERID_FIELD_NUMBER: _ClassVar[int]
    ASSIGNEEMEMBERID_FIELD_NUMBER: _ClassVar[int]
    newRoleId: int
    assignatorMemberId: str
    assigneeMemberId: str
    def __init__(self, newRoleId: _Optional[int] = ..., assignatorMemberId: _Optional[str] = ..., assigneeMemberId: _Optional[str] = ...) -> None: ...

class OnAssignedLeaderRoleEvent(_message.Message):
    __slots__ = ("oldLeaderRole", "newLeaderId")
    OLDLEADERROLE_FIELD_NUMBER: _ClassVar[int]
    NEWLEADERID_FIELD_NUMBER: _ClassVar[int]
    oldLeaderRole: int
    newLeaderId: str
    def __init__(self, oldLeaderRole: _Optional[int] = ..., newLeaderId: _Optional[str] = ...) -> None: ...

class OnClanTypeChanged(_message.Message):
    __slots__ = ("newClanType",)
    NEWCLANTYPE_FIELD_NUMBER: _ClassVar[int]
    newClanType: ClanType
    def __init__(self, newClanType: _Optional[_Union[ClanType, str]] = ...) -> None: ...

class OnClanTagAndNameChanged(_message.Message):
    __slots__ = ("newClanTag", "newClanName")
    NEWCLANTAG_FIELD_NUMBER: _ClassVar[int]
    NEWCLANNAME_FIELD_NUMBER: _ClassVar[int]
    newClanTag: str
    newClanName: str
    def __init__(self, newClanTag: _Optional[str] = ..., newClanName: _Optional[str] = ...) -> None: ...

class OnKickedEvent(_message.Message):
    __slots__ = ("kickingReason",)
    KICKINGREASON_FIELD_NUMBER: _ClassVar[int]
    kickingReason: str
    def __init__(self, kickingReason: _Optional[str] = ...) -> None: ...

class OnLeftFromClan(_message.Message):
    __slots__ = ("memberId",)
    MEMBERID_FIELD_NUMBER: _ClassVar[int]
    memberId: str
    def __init__(self, memberId: _Optional[str] = ...) -> None: ...

class OnIncomingClanMessage(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: ClanUserMessage
    def __init__(self, message: _Optional[_Union[ClanUserMessage, _Mapping]] = ...) -> None: ...

class OnClanMaxMembersCountIncreased(_message.Message):
    __slots__ = ("newMembersCountValue",)
    NEWMEMBERSCOUNTVALUE_FIELD_NUMBER: _ClassVar[int]
    newMembersCountValue: int
    def __init__(self, newMembersCountValue: _Optional[int] = ...) -> None: ...

class OnIncomingClanChatMessageEvent(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: ClanUserMessage
    def __init__(self, message: _Optional[_Union[ClanUserMessage, _Mapping]] = ...) -> None: ...

class OnJoinRequestCancelledEvent(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OnInviteRequestCancelledEvent(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OnInviteRequestDeclinedEvent(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OnJoinRequestDeclinedEvent(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OnClanMemberDeclinedRequestEvent(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OnReadClosedInviteRequestEvent(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OnClanAvatarChangedEvent(_message.Message):
    __slots__ = ("avatarId", "avatar")
    AVATARID_FIELD_NUMBER: _ClassVar[int]
    AVATAR_FIELD_NUMBER: _ClassVar[int]
    avatarId: str
    avatar: bytes
    def __init__(self, avatarId: _Optional[str] = ..., avatar: _Optional[bytes] = ...) -> None: ...

class OnClanDescriptionChangedEvent(_message.Message):
    __slots__ = ("description",)
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    description: str
    def __init__(self, description: _Optional[str] = ...) -> None: ...

class OnOnlineStatusChangedEvent(_message.Message):
    __slots__ = ("onlineStatus",)
    ONLINESTATUS_FIELD_NUMBER: _ClassVar[int]
    onlineStatus: _player_message_pb2.PlayerStatus
    def __init__(self, onlineStatus: _Optional[_Union[_player_message_pb2.PlayerStatus, _Mapping]] = ...) -> None: ...

class OnPlayerNameChangedEvent(_message.Message):
    __slots__ = ("gpid", "name")
    GPID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    name: str
    def __init__(self, gpid: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class OnPlayerAvatarChangedEvent(_message.Message):
    __slots__ = ("gpid", "avatarId")
    GPID_FIELD_NUMBER: _ClassVar[int]
    AVATARID_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    avatarId: str
    def __init__(self, gpid: _Optional[str] = ..., avatarId: _Optional[str] = ...) -> None: ...
