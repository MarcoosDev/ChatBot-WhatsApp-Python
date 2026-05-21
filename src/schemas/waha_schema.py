from pydantic import BaseModel, Field
from typing import Optional, Any
from datetime import datetime


class DeviceListMetadata(BaseModel):
    senderKeyHash: Optional[str] = None
    senderTimestamp: Optional[int] = None
    senderAccountType: Optional[int] = None
    receiverAccountType: Optional[int] = None
    recipientKeyHash: Optional[str] = None
    recipientTimestamp: Optional[int] = None


class MessageContextInfo(BaseModel):
    deviceListMetadata: Optional[DeviceListMetadata] = None
    deviceListMetadataVersion: Optional[int] = None
    messageSecret: Optional[str] = None


class Message(BaseModel):
    conversation: Optional[str] = None
    messageContextInfo: Optional[MessageContextInfo] = None


class MsgBotInfo(BaseModel):
    editType: Optional[str] = Field(default=None, alias='EditType')
    editTargetID: Optional[str] = Field(default=None, alias='EditTargetID')
    editSenderTimestampMS: Optional[str] = Field(default=None, alias='EditSenderTimestampMS')


class MsgMetaInfo(BaseModel):
    targetID: Optional[str] = Field(default=None, alias='TargetID')
    targetSender: Optional[str] = Field(default=None, alias='TargetSender')
    targetChat: Optional[str] = Field(default=None, alias='TargetChat')
    deprecatedLIDSession: Optional[Any] = Field(default=None, alias='DeprecatedLIDSession')
    threadMessageID: Optional[str] = Field(default=None, alias='ThreadMessageID')
    threadMessageSenderJID: Optional[str] = Field(default=None, alias='ThreadMessageSenderJID')


class Info(BaseModel):
    chat: Optional[str] = Field(default=None, alias='Chat')
    sender: Optional[str] = Field(default=None, alias='Sender')
    isFromMe: Optional[bool] = Field(default=None, alias='IsFromMe')
    isGroup: Optional[bool] = Field(default=None, alias='IsGroup')
    addressingMode: Optional[str] = Field(default=None, alias='AddressingMode')
    senderAlt: Optional[str] = Field(default=None, alias='SenderAlt')
    recipientAlt: Optional[str] = Field(default=None, alias='RecipientAlt')
    broadcastListOwner: Optional[str] = Field(default=None, alias='BroadcastListOwner')
    broadcastRecipients: Optional[Any] = Field(default=None, alias='BroadcastRecipients')
    id: Optional[str] = Field(default=None, alias='ID')
    serverID: Optional[int] = Field(default=None, alias='ServerID')
    type: Optional[str] = Field(default=None, alias='Type')
    pushName: Optional[str] = Field(default=None, alias='PushName')
    timestamp: Optional[str] = Field(default=None, alias='Timestamp')
    category: Optional[str] = Field(default=None, alias='Category')
    multicast: Optional[bool] = Field(default=None, alias='Multicast')
    mediaType: Optional[str] = Field(default=None, alias='MediaType')
    edit: Optional[str] = Field(default=None, alias='Edit')
    msgBotInfo: Optional[MsgBotInfo] = Field(default=None, alias='MsgBotInfo')
    msgMetaInfo: Optional[MsgMetaInfo] = Field(default=None, alias='MsgMetaInfo')
    verifiedName: Optional[Any] = Field(default=None, alias='VerifiedName')
    deviceSentMeta: Optional[Any] = Field(default=None, alias='DeviceSentMeta')


class Data(BaseModel):
    info: Optional[Info] = Field(default=None, alias='Info')
    message: Optional[Message] = Field(default=None, alias='Message')
    isEphemeral: Optional[bool] = Field(default=None, alias='IsEphemeral')
    isViewOnce: Optional[bool] = Field(default=None, alias='IsViewOnce')
    isViewOnceV2: Optional[bool] = Field(default=None, alias='IsViewOnceV2')
    isViewOnceV2Extension: Optional[bool] = Field(default=None, alias='IsViewOnceV2Extension')
    isDocumentWithCaption: Optional[bool] = Field(default=None, alias='IsDocumentWithCaption')
    isLottieSticker: Optional[bool] = Field(default=None, alias='IsLottieSticker')
    isBotInvoke: Optional[bool] = Field(default=None, alias='IsBotInvoke')
    isEdit: Optional[bool] = Field(default=None, alias='IsEdit')
    sourceWebMsg: Optional[Any] = Field(default=None, alias='SourceWebMsg')
    unavailableRequestID: Optional[str] = Field(default=None, alias='UnavailableRequestID')
    retryCount: Optional[int] = Field(default=None, alias='RetryCount')
    newsletterMeta: Optional[Any] = Field(default=None, alias='NewsletterMeta')
    rawMessage: Optional[Message] = Field(default=None, alias='RawMessage')
    status: Optional[int] = Field(default=None, alias='Status')


class Me(BaseModel):
    id: Optional[str] = None
    pushName: Optional[str] = None
    lid: Optional[str] = None
    jid: Optional[str] = None


class Payload(BaseModel):
    id: Optional[str] = None
    timestamp: Optional[int] = None
    from_: Optional[str] = Field(default=None, alias='from')
    fromMe: Optional[bool] = None
    source: Optional[str] = None
    body: Optional[str] = None
    to: Optional[str] = None
    participant: Optional[Any] = None
    hasMedia: Optional[bool] = None
    media: Optional[Any] = None
    ack: Optional[int] = None
    location: Optional[Any] = None
    vCards: Optional[Any] = None
    ackName: Optional[str] = None
    replyTo: Optional[Any] = None
    data: Optional[Data] = Field(default=None, alias='_data')


class Environment(BaseModel):
    version: Optional[str] = None
    engine: Optional[str] = None
    tier: Optional[str] = None
    browser: Optional[Any] = None
    platform: Optional[str] = None
    worker: Optional[dict[str, Any]] = None


class WhatsAppEvent(BaseModel):
    id: Optional[str] = None
    timestamp: Optional[int] = None
    event: Optional[str] = None
    session: Optional[str] = None
    metadata: Optional[dict] = Field(default_factory=dict)
    me: Optional[Me] = None
    payload: Optional[Payload] = None
    environment: Optional[Environment] = None