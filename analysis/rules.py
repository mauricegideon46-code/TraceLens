from models.transaction import Transaction

LARGE_TRANSFER_THRESHOLD = 10000

KNOWN_ASSETS = {
    "ETH",
    "USDC",
    "USDT",
    "DAI",
    "WBTC"
}

#TX001 Large Transfer
def is_large_transfer(transaction: Transaction) -> bool:
    if transaction.value is None:
        return False

    return transaction.value >= LARGE_TRANSFER_THRESHOLD


#TX002 Missing Value
def has_missing_value(transaction: Transaction) -> bool:
    return transaction.value is None


#TX003 Unknown Asset
def is_unknown_asset(transaction: Transaction) -> bool:
    if transaction.asset is None:
        return False

    return transaction.asset.upper() not in KNOWN_ASSETS


#TX004 Contract interaction
def is_contract_interaction(transaction: Transaction) -> bool:
    return transaction.contract_address is not None

# TX005 — Large Contract Transfer
def is_large_contract_transfer(transaction: Transaction) -> bool:
    if transaction.contract_address is None:
        return False

    if transaction.value is None:
        return False

    return transaction.value >= LARGE_TRANSFER_THRESHOLD

#Behavioral Rules TX006 - TX0088 have intentionally been temporarily omitted because they require data on past transaction history
#TX006 New Counterparty

#TX007 Rapid repeated activity

#TX008 Behavioural anomaly