from sys import exit
from bitcoin.core.script import *

from lib.utils import *
from lib.config import (my_private_key, my_public_key, my_address,
                    faucet_address, network_type)
from Q1 import send_from_P2PKH_transaction


######################################################################
# TODO: Complete the scriptPubKey implementation for Exercise 2
Q2a_txout_scriptPubKey = [
        OP_2DUP,
        OP_ADD, 684, OP_EQUALVERIFY,
        OP_SUB, 7872, OP_EQUAL
    ]
######################################################################

if __name__ == '__main__':
    ######################################################################
    # Spend one of your split UTXOs to lock coins with equation constraints
    amount_to_send = 0.00024 # BTC (24,000 sats), leave small fee
    txid_to_spend = (
        'cad0a53a202fdc3cba98264debac37f10638728d96f36abf5e310bc2dce53104')
    utxo_index = 1 # use a different split output than Q1
    ######################################################################

    response = send_from_P2PKH_transaction(
        amount_to_send, txid_to_spend, utxo_index,
        Q2a_txout_scriptPubKey, my_private_key, network_type)
    print(response.status_code, response.reason)
    print(response.text)
