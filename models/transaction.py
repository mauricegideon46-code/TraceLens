"""
STRUCTURAL OVERVIEW

Transaction
│
├── Identity
│   ├── transaction_hash
│   ├── unique_id
│   ├── block_number
│   └── block_timestamp
│
├── Participants
│   ├── sender
│   ├── receiver
│   └── direction
│
├── Asset
│   ├── asset
│   ├── value
│   ├── category
│   ├── contract_value
│   ├── contract_address
│   └── contract_decimals
│
└── Token Metadata
    ├── token_id
    ├── erc721_token_id
    └── erc1155_metadata
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class Transaction:

    # Identity
    transaction_hash: str
    unique_id: str | None
    block_number: int | None
    block_timestamp: datetime | None

    # Participants
    sender: str | None
    receiver: str | None
    direction: str

    # Asset
    asset: str | None
    value: Decimal | None
    category: str | None
    contract_value: Decimal | None
    contract_address: str | None
    contract_decimals: int | None

    # Token-specific
    token_id: str | None
    erc721_token_id: str | None
    erc1155_metadata: list | None