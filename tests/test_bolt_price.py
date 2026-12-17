import unittest
from unittest.mock import patch
from decimal import Decimal
import trades
from assets import MASTER_RAW
from scripts.project_runtime import canonical_address, check_identity, read_project
from pathlib import Path

class BOLTPriceTests(unittest.TestCase):
    def test_dedust_pool_amount_excludes_returned_gas(self):
        wallet='0:'+'1'*64
        tx='a'*64
        proof='b'*64
        def asset(native):
            return {'sum_type':'Native' if native else 'Jetton','jetton':{'workchain_id':0,'address':MASTER_RAW.split(':')[1]}}
        trace={'transaction':{'account':{'address':canonical_address(trades.PRIMARY)},'success':True,'hash':proof,'out_msgs':[{'decoded_op_name':'dedust_swap','op_code':'0x9c610de3','decoded_body':{'asset_in':asset(False),'asset_out':asset(True),'amount_in':'6408471261','amount_out':'99346885','field4':{'sender_addr':wallet}}}]},'children':[]}
        event={'in_progress':False,'timestamp':1797440523,'lt':123570278000001,'actions':[{'type':'JettonSwap','status':'ok','base_transactions':[tx,proof],'JettonSwap':{'dex':'dedust','jetton_master_in':{'address':MASTER_RAW},'jetton_master_out':None,'amount_in':'6408471261','ton_out':'372652199','user_wallet':{'address':wallet}}}]}
        with patch.object(trades,'fetch',return_value=trace):
            row,=trades.swap_rows(event,trades.PRIMARY)
        self.assertEqual(row['ton'],'0.099346885')
        self.assertEqual(row['priceProof'],proof)
        self.assertLess(abs((Decimal(row['ton'])/Decimal(row['tokenAmount'])/(Decimal('0.031173768')/2)-1)*100),1)
        with patch.object(trades,'fetch',return_value={'transaction':dict(trace['transaction'],out_msgs=[]),'children':[]}):
            with self.assertRaises(ValueError):list(trades.swap_rows(event,trades.PRIMARY))
        # Historical buy: TonAPI action shows a lower output than the actual pool event.
        action=event['actions'][0]['JettonSwap']
        action.update(jetton_master_in=None,jetton_master_out={'address':MASTER_RAW},amount_out='6168958030',ton_in='100000000',ton_out=None)
        body=trace['transaction']['out_msgs'][0]['decoded_body']
        body.update(asset_in=asset(True),asset_out=asset(False),amount_in='100000000',amount_out='6199957819')
        with patch.object(trades,'fetch',return_value=trace):
            buy,=trades.swap_rows(event,trades.PRIMARY)
        self.assertEqual(buy['tokenAmount'],'6.199957819')
        self.assertEqual(buy['summaryTokenAmount'],'6.16895803')
        self.assertEqual(buy['ton'],'0.1')
        with patch.object(trades,'fetch',side_effect=AssertionError('cached proof')):
            self.assertEqual(list(trades.swap_rows(event,trades.PRIMARY,{tx:buy})),[buy])
        event['actions'][0]['base_transactions']=[tx]
        with patch.object(trades,'fetch',return_value=trace):
            with self.assertRaises(ValueError):list(trades.swap_rows(event,trades.PRIMARY))
        project=read_project(Path(__file__).resolve().parents[1]); snap={'schema':1,'token':project['master'],'trades':{'rows':[row]}}
        check_identity(snap,project)
        row.pop('priceProof')
        with self.assertRaises(ValueError):check_identity(snap,project)
