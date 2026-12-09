import json
from copy import deepcopy
from pathlib import Path
import sys
import unittest
import tempfile
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from capstone_engine import run_case, position_from_valuation, validate_contract, standard_stresses, verify_reuse
from ai_review import evidence_bundle, validate_review, committee_gate, review_receipt, build_prompt, load_saved_receipt
from reused.corporate.valuation_engine import fcff_from_operating, equity_from_enterprise

def synthetic_review(case):
    """Hand-built adversarial-test fixture; never represented as actual model output."""
    bundle = evidence_bundle(case)
    return {'snapshot_id':case['snapshot_id'], 'verdict':'REVIEW', 'metrics':bundle['metrics'],
            'findings':[{'source_id':'ISSUER','quote':bundle['excerpts']['ISSUER'], 'severity':'REVIEW',
                         'explanation':'Competitive pressures mean the assumed margin improvement requires evidence beyond a mechanically balanced forecast.'},
                        {'source_id':'DCF','quote':bundle['excerpts']['DCF'], 'severity':'REVIEW',
                         'explanation':'The committee must not treat a conditional low valuation as a guaranteed limit on losses.'}],
            'summary':'Keep the action conditional on independently reviewed assumptions and the stated evidence boundaries.'}

class FinanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = run_case()
        cls.candidate = run_case(price=95.)

    def test_known_fcff_tax_and_reinvestment(self):
        self.assertEqual(fcff_from_operating(100,.25,10,20,5),60)
        self.assertEqual(fcff_from_operating(-100,.25,10,20,5),-115)

    def test_known_enterprise_equity_units(self):
        equity, per_share = equity_from_enterprise(1000,100,300,40,-20)
        self.assertEqual(equity,780)
        self.assertEqual(per_share,19.5)

    def test_prior_published_valuation_known_answers(self):
        c = self.base['corporate']['contract']
        for key, expected in [('low_value',86.04),('base_value',120.79),('high_value',153.12)]:
            self.assertAlmostEqual(c[key], expected, delta=.015)
        self.assertFalse(self.base['corporate']['failures'])

    def test_prior_core_known_answers_and_baselines(self):
        core = self.base['core']
        self.assertAlmostEqual(core['weights']['SGOV'],.70)
        self.assertAlmostEqual(core['net_return'],.0602,delta=.00005)
        self.assertAlmostEqual(core['volatility'],.0456,delta=.00005)
        self.assertTrue(core['passes'])
        self.assertTrue(all(not r['passes'] for r in self.base['baselines'].values()))

    def test_reference_price_defers_target(self):
        self.assertEqual(self.base['financial_action'],'DEFER_TARGET')
        self.assertEqual(self.base['combined_weights']['TGT'],0)
        self.assertEqual(self.base['system_recommendation'],'DEFER')

    def test_hypothetical_candidate_is_bounded_and_financed(self):
        case = self.candidate
        self.assertEqual(case['financial_action'],'CONSIDER_CONDITIONAL_SLEEVE')
        self.assertAlmostEqual(sum(case['combined_weights'].values()),1.)
        self.assertLessEqual(case['investment']['scenario_loss_contribution'],.005+1e-12)
        self.assertLessEqual(case['combined_weights']['TGT'],.05+1e-12)
        self.assertGreaterEqual(case['combined_weights']['SGOV'],.10)
        self.assertTrue(case['investment']['price_is_hypothetical'])

    def test_corporate_margin_changes_investment_end_to_end(self):
        bad = run_case(price=95., operating_margin_shift_pp=-1.)
        self.assertLess(bad['corporate']['contract']['base_value'],self.candidate['corporate']['contract']['base_value'])
        self.assertTrue(bad['corporate']['failures'])
        self.assertEqual(bad['financial_action'],'STOP')
        self.assertEqual(bad['combined_weights']['TGT'],0.)

    def test_cross_component_currency_entity_date_unit_version_fail(self):
        for key, wrong in [('issuer','AJG'),('currency','EUR'),('value_unit','USD millions'),
                           ('as_of','2026-10-20'),('version','unverified-v2'),('price_basis','adjusted total-return price')]:
            with self.subTest(key=key):
                contract = dict(self.base['corporate']['contract'], **{key:wrong})
                with self.assertRaises(ValueError):
                    position_from_valuation(contract,price=95.)

    def test_invalid_prices_and_margin_fail(self):
        for price in [float('nan'),float('inf'),0,-1,True]:
            with self.subTest(price=price), self.assertRaises(ValueError):
                run_case(price=price)
        with self.assertRaises(ValueError):
            run_case(operating_margin_shift_pp=10)

    def test_downside_budget_tightens_position(self):
        c = self.candidate['corporate']['contract']
        from capstone_engine import POLICY
        tighter = position_from_valuation(c,price=95.,policy=dict(POLICY,issuer_scenario_loss_budget=.001))
        self.assertLess(tighter['candidate_weight'],self.candidate['investment']['candidate_weight'])
        self.assertLessEqual(tighter['scenario_loss_contribution'],.001+1e-12)

    def test_total_loss_is_not_low_scenario_loss(self):
        p = self.candidate['investment']
        self.assertGreater(p['zero_value_loss_contribution'],p['scenario_loss_contribution'])

    def test_core_cost_reoptimizes_not_free_return(self):
        stressed = run_case(annual_cost=.0045)
        core = stressed['core']
        self.assertAlmostEqual(core['net_return'],core['gross_return']-.0045)
        self.assertAlmostEqual(core['weights']['ACWI'],.40)
        self.assertLess(self.base['core']['net_return']-.0045,.06)

    def test_window_changes_core_but_not_corporate_valuation(self):
        short = run_case(last_36=True)
        self.assertEqual(short['portfolio_returns_used'],36)
        self.assertAlmostEqual(short['core']['weights']['ACWI'],.10)
        self.assertEqual(short['corporate']['contract'],self.base['corporate']['contract'])

    def test_missing_source_blocks_pipeline(self):
        with patch('capstone_engine.verify_reuse',side_effect=ValueError('Missing source')):
            with self.assertRaises(ValueError):
                run_case()

    def test_source_bytes_changed_are_detected(self):
        import hashlib
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary)
            (root/'data').mkdir()
            source=root/'source.txt';source.write_bytes(b'preserved source')
            (root/'data/reuse-provenance.json').write_text(json.dumps([{
                'destination':'source.txt','copied_sha256':hashlib.sha256(source.read_bytes()).hexdigest()}]))
            with patch('capstone_engine.ROOT',root):
                self.assertEqual(verify_reuse(),1)
                source.write_bytes(b'changed source')
                with self.assertRaises(ValueError):
                    verify_reuse()

    def test_corrupt_signal_blocks_action(self):
        with patch('capstone_engine.verify_signal_evidence',return_value=False):
            self.assertEqual(run_case(price=95.)['financial_action'],'STOP')

class AIGuardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.case=run_case()

    def response(self):
        return synthetic_review(self.case)

    def test_saved_actual_review_passes_guard_but_block_withholds(self):
        path=Path(__file__).resolve().parents[1]/'outputs/ai-review/first-review.json'
        receipt=load_saved_receipt(path,self.case)
        self.assertTrue(receipt['guard']['valid'])
        self.assertFalse(committee_gate(self.case,receipt,True)['ready'])

    def test_saved_actual_review_cannot_follow_changed_controls(self):
        path=Path(__file__).resolve().parents[1]/'outputs/ai-review/first-review.json'
        with self.assertRaises(ValueError):
            load_saved_receipt(path,run_case(price=95.))

    def test_synthetic_schema_pass_is_not_real_model_evidence(self):
        result = validate_review(json.dumps(self.response()),self.case)
        self.assertTrue(result['valid'])
        self.assertFalse(committee_gate(self.case)['ready'])

    def test_changed_number_rejected(self):
        value = self.response(); value['metrics']['base_value_usd']=999
        self.assertFalse(validate_review(json.dumps(value),self.case)['valid'])

    def test_boolean_as_number_rejected(self):
        value=self.response(); value['metrics']['candidate_weight_fraction']=False
        self.assertFalse(validate_review(json.dumps(value),self.case)['valid'])

    def test_unknown_source_and_fabricated_quote_rejected(self):
        for key, wrong in [('source_id','UNAVAILABLE'),('quote','This nonexistent source guarantees that losses are limited.')]:
            value=self.response(); value['findings'][0][key]=wrong
            self.assertFalse(validate_review(json.dumps(value),self.case)['valid'])

    def test_same_figure_different_snapshot_rejected(self):
        raw=json.dumps(self.response())
        self.assertFalse(validate_review(raw,run_case(price=95.))['valid'])

    def test_numeric_claim_in_prose_rejected(self):
        value=self.response(); value['summary']='A 99 percent guaranteed return is available here.'
        self.assertFalse(validate_review(json.dumps(value),self.case)['valid'])

    def test_trade_authorization_rejected(self):
        value=self.response(); value['verdict']='APPROVE'
        self.assertFalse(validate_review(json.dumps(value),self.case)['valid'])

    def test_duplicate_key_and_nonfinite_json_rejected(self):
        self.assertFalse(validate_review('{"verdict":"REVIEW","verdict":"APPROVE"}',self.case)['valid'])
        self.assertFalse(validate_review('{"value":NaN}',self.case)['valid'])

    def test_blocking_review_withholds_even_with_human_checkbox(self):
        value=self.response();value['findings'][0]['severity']='BLOCK'
        receipt={'raw_response':json.dumps(value)}
        gate=committee_gate(self.case,receipt,True)
        self.assertFalse(gate['ready']);self.assertEqual(gate['system_recommendation'],'REVISE')

    def test_valid_review_requires_human_challenge(self):
        receipt={'raw_response':json.dumps(self.response())}
        self.assertFalse(committee_gate(self.case,receipt,False)['ready'])
        gate=committee_gate(self.case,receipt,True)
        self.assertTrue(gate['ready']);self.assertEqual(gate['system_recommendation'],'DEFER')

    def test_manual_protocol_needs_failure_note(self):
        with self.assertRaises(ValueError):
            review_receipt(self.case,build_prompt(self.case),'{}',route='manual protocol',model='test-fixture')

    def test_syntactic_guard_cannot_detect_all_false_reasoning(self):
        # Deliberately demonstrates a limit; no claim that this was model-generated.
        value=self.response()
        value['summary']='The dated evidence is current and the issuer cannot lose money.'
        self.assertTrue(validate_review(json.dumps(value),self.case)['valid'])
        self.assertFalse(committee_gate(self.case,{'raw_response':json.dumps(value)},False)['ready'])

if __name__ == '__main__':
    unittest.main()
