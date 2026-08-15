from organizer.transaction_organizer import organize_transaction
from analysis.transaction_analyzer import analyze_transaction

normalized_data = {
    "Block Number": 240252415,
    "unique_id": "0x271b...:log:39",
    "tx_hash": "0x271b0103152136fabfb72581f356ccf70f8dccde192a0b6c6383259b4ee7e3e7a",

    "from_address": "0xf70da97812cb96acdf810712aa562db8dfa3dbef",
    "to_address": "0xca7ded7e4f4ba8ab3b10009236ae6d1b95094589",

    "value": None,

    "erc721_token_id": None,
    "erc1155_metadata": [],

    "token_id": None,
    "asset": "USDC",
    "category": "erc20",

    "contract_value": None,
    "contract_address": "0xa0b869916218b36c1d19d4a2e9eb0ce3606eb48",
    "contract_decimals": 6,

    "block_timestamp": "16 December 2025, 01:18:11 PM UTC",

    "direction": "incoming"
}


transaction = organize_transaction(normalized_data)
LLM_data = analyze_transaction(transaction)
print(LLM_data)

#print()
#print("Hash:", transaction.transaction_hash)
#print("Block:", transaction.block_number)
#print("Timestamp:", transaction.block_timestamp)
#print("Sender:", transaction.sender)
#print("Receiver:", transaction.receiver)
#print("Asset:", transaction.asset)
#print("Direction:", transaction.direction)