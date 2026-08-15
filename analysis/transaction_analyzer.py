from models.transaction import Transaction
from analysis.findings import Finding

from analysis.rules import (
    is_large_transfer,
    has_missing_value,
    is_unknown_asset,
    is_contract_interaction,
    is_large_contract_transfer
)


def analyze_transaction(transaction: Transaction) -> list[Finding]:
    findings = []

    if is_large_transfer(transaction):
        findings.append(
            Finding(
                rule_id="TX001",
                title="Large Transfer",
                severity="medium",
                confidence="confirmed",
                description="A large asset transfer was detected.",
                evidence={
                    "transaction_hash": transaction.transaction_hash,
                    "asset": transaction.asset,
                    "value": str(transaction.value)
                }
            )
        )

    if has_missing_value(transaction):
        findings.append(
            Finding(
                rule_id="TX002",
                title="Missing Transaction Value",
                severity="low",
                confidence="confirmed",
                description="The transaction does not contain a recorded asset value.",
                evidence={
                    "transaction_hash": transaction.transaction_hash
                }
            )
        )

    if is_unknown_asset(transaction):
        findings.append(
            Finding(
                rule_id="TX003",
                title="Unknown Asset",
                severity="low",
                confidence="confirmed",
                description="The transaction involves an asset that is not currently recognized by the analysis engine.",
                evidence={
                    "transaction_hash": transaction.transaction_hash,
                    "asset": transaction.asset
                }
            )
        )

    if is_contract_interaction(transaction):
        findings.append(
            Finding(
                rule_id="TX004",
                title="Contract Interaction",
                severity="low",
                confidence="confirmed",
                description="The transaction interacted with a smart contract.",
                evidence={
                    "transaction_hash": transaction.transaction_hash,
                    "contract_address": transaction.contract_address
                }
            )
        )

    if is_large_contract_transfer(transaction):
        findings.append(
            Finding(
                rule_id="TX005",
                title="Large Contract Transfer",
                severity="medium",
                confidence="confirmed",
                description="A large asset transfer involving a smart contract was detected.",
                evidence={
                    "transaction_hash": transaction.transaction_hash,
                    "contract_address": transaction.contract_address,
                    "asset": transaction.asset,
                    "value": str(transaction.value)
                }
            )
        )

    return findings