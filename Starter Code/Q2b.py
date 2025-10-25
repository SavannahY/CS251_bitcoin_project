from sys import exit
from bitcoin.core.script import *

from lib.utils import *
from lib.config import (my_private_key, my_public_key, my_address,
                    faucet_address, network_type)
from Q1 import P2PKH_scriptPubKey
from Q2a import Q2a_txout_scriptPubKey


######################################################################
# Redeem the Q2a output and send back to faucet
amount_to_send = 0.000235 # leave small fee
txid_to_spend = (
    'fa0bf032718db7fb57f186cba60e84a31d4735fb8dd8039663e5517c128b4cb4')
utxo_index = 0
######################################################################

txin_scriptPubKey = Q2a_txout_scriptPubKey
######################################################################
# Minimal scriptSig: push integers x and y solving the system
# x + y = 684 and x - y = 7872 => x = 4278, y = -3594
txin_scriptSig = [4278, -3594]
######################################################################
txout_scriptPubKey = P2PKH_scriptPubKey(faucet_address)

response = send_from_custom_transaction(
    amount_to_send, txid_to_spend, utxo_index,
    txin_scriptPubKey, txin_scriptSig, txout_scriptPubKey, network_type)
print(response.status_code, response.reason)
print(response.text)
