from datetime import datetime
from models.transaction import Transaction


REQUIRED_FIELDS = [
    "tx_hash",
    "direction"
]


def validate_transaction_data(data: dict) -> None:
    missing_fields = [
        field for field in REQUIRED_FIELDS
        if field not in data
    ]

    if missing_fields:
        raise ValueError(
            f"Missing required transaction fields: {missing_fields}"
        )


def parse_formatted_timestamp(timestamp: str | None) -> datetime | None:
    if timestamp is None:
        return None

    return datetime.strptime(
        timestamp,
        "%d %B %Y, %I:%M:%S %p UTC"
    )


def organize_transaction(data: dict) -> Transaction:
    validate_transaction_data(data)

    return Transaction(
        # Identity
        transaction_hash=data["tx_hash"],
        unique_id=data.get("unique_id"),
        block_number=data.get("Block Number"),
        block_timestamp=parse_formatted_timestamp(
            data.get("block_timestamp")
        ),

        # Participants
        sender=data.get("from_address"),
        receiver=data.get("to_address"),
        direction=data["direction"],

        # Asset
        asset=data.get("asset"),
        value=data.get("value"),
        category=data.get("category"),
        contract_value=data.get("contract_value"),
        contract_address=data.get("contract_address"),
        contract_decimals=data.get("contract_decimals"),

        # Token-specific
        token_id=data.get("token_id"),
        erc721_token_id=data.get("erc721_token_id"),
        erc1155_metadata=data.get("erc1155_metadata")
    )