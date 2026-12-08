"""Deterministic valuation-to-position interface for a frozen educational case."""
from copy import deepcopy
from datetime import datetime
import hashlib
import json
from math import floor, isfinite
from pathlib import Path

from reused.corporate.valuation_engine import run_valuation
from reused.investment.portfolio_engine import (
    estimate_from_prices, constrained_portfolio, baseline_portfolios, adjusted_estimates,
    verify_signal_evidence,
)

ROOT = Path(__file__).resolve().parent
CASE_DATE = '2026-10-19T16:00:00-04:00'
POLICY = {
    'margin_of_safety': .20,
    'issuer_cap': .05,
    'issuer_scenario_loss_budget': .005,
    'issuer_grid': .005,
    'minimum_sgov': .10,
    'horizon_months': [12, 24],
}

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, allow_nan=False, separators=(',', ':')).encode()).hexdigest()

def number(value, name, low, high):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value) or not low <= value <= high:
        raise ValueError(f'{name} must be finite and between {low} and {high}.')
    return float(value)

def verify_reuse():
    records = json.loads((ROOT/'data/reuse-provenance.json').read_text(encoding='utf-8'))
    errors = []
    for row in records:
        file = ROOT/row['destination']
        if not file.is_file() or hashlib.sha256(file.read_bytes()).hexdigest() != row['copied_sha256']:
            errors.append(row['destination'])
    if errors:
        raise ValueError('Reused evidence/code changed or missing: '+', '.join(errors))
    return len(records)

def validate_contract(contract):
    expected = {'issuer': 'TGT', 'currency': 'USD', 'value_unit': 'USD per share',
                'as_of': CASE_DATE, 'price_basis': 'unadjusted provider daily close or labeled hypothetical price',
                'version': 'valuation-position-v1'}
    for key, value in expected.items():
        if contract.get(key) != value:
            raise ValueError(f'Corporate/investment interface mismatch: {key}.')
    low = number(contract.get('low_value'), 'low valuation', 0.000001, 100000)
    base = number(contract.get('base_value'), 'base valuation', 0.000001, 100000)
    high = number(contract.get('high_value'), 'high valuation', 0.000001, 100000)
    if not low <= base <= high:
        raise ValueError('Scenario values must be ordered low <= base <= high.')
    number(contract.get('reference_price'), 'reference price', .01, 100000)

def position_from_valuation(contract, *, price=None, annual_cost=0, policy=None):
    """Use a DCF downside scenario as a sizing constraint, never a loss guarantee."""
    validate_contract(contract)
    policy = deepcopy(POLICY if policy is None else policy)
    margin = number(policy['margin_of_safety'], 'margin of safety', 0, .5)
    cap = number(policy['issuer_cap'], 'issuer cap', 0, .10)
    budget = number(policy['issuer_scenario_loss_budget'], 'scenario-loss budget', 0, .02)
    grid = number(policy['issuer_grid'], 'issuer grid', .001, .05)
    reserve = number(policy['minimum_sgov'], 'minimum SGOV', .10, 1)
    price = number(contract['reference_price'] if price is None else price, 'price', 1, 1000)
    cost = number(annual_cost, 'annual cost', 0, .05)
    trigger = contract['base_value'] * (1-margin)
    downside = max(0., 1-contract['low_value']/price)
    upper = min(cap, budget/downside if downside > 0 else cap)
    weight = max(0., floor((upper+1e-12)/grid)*grid) if price <= trigger+1e-12 else 0.
    checks = {
        'Price at or below base valuation less margin of safety': price <= trigger+1e-12,
        'Issuer weight within concentration cap': weight <= cap+1e-12,
        'Issuer scenario loss within NAV budget': weight*downside <= budget+1e-12,
        'Positive grid position available': weight >= grid-1e-12,
    }
    return {'candidate_weight': weight, 'price': price, 'reference_price': contract['reference_price'],
            'price_is_hypothetical': abs(price-contract['reference_price']) > 1e-9,
            'review_price': trigger, 'margin_of_safety': margin, 'issuer_cap': cap,
            'scenario_loss_fraction': downside, 'scenario_loss_contribution': weight*downside,
            'scenario_loss_budget': budget, 'annual_cost': cost, 'minimum_sgov': reserve,
            'checks': checks, 'candidate_action': 'CONSIDER_CONDITIONAL_SLEEVE' if all(checks.values()) else 'DEFER_TARGET',
            'zero_value_loss_contribution': weight,
            'loss_boundary': 'This budgets only the TGT sleeve loss to the low DCF case; other assets can also lose. It is neither total portfolio loss nor a maximum loss guarantee.'}

def run_case(*, price=None, operating_margin_shift_pp=0., annual_cost=0., last_36=False, minimum_sgov=.10):
    """Recompute corporate cash flows, shared contract, and investment rules end to end."""
    verified = verify_reuse()
    shift = number(operating_margin_shift_pp, 'operating margin shift in percentage points', -1.5, 1.)
    annual_cost = number(annual_cost, 'annual implementation cost', 0, .05)
    minimum_sgov = number(minimum_sgov, 'minimum SGOV', .10, .50)
    if type(last_36) is not bool:
        raise ValueError('Window selection must be a boolean.')
    inputs = json.loads((ROOT/'reused/corporate/data/model-inputs-step6.json').read_text(encoding='utf-8'))
    config = json.loads((ROOT/'reused/corporate/data/model-inputs-step7.json').read_text(encoding='utf-8'))
    if inputs['as_of'] != CASE_DATE or config['as_of'] != CASE_DATE:
        raise ValueError('Corporate model dates do not match the frozen case.')
    # A +1pp operating-margin scenario reduces merchandise cost by 1pp.
    # Only full future years change; the common cutoff and near-term stub stay fixed.
    for index in range(1, 6):
        inputs['drivers']['cost_ex_da_rate']['value'][index] -= shift/100
    valuation = run_valuation(inputs, config)
    values = {name: valuation['scenarios'][name]['partial_equity_bridge']['value_per_share'] for name in ('low','base','high')}
    contract = {'issuer': 'TGT', 'currency': 'USD', 'value_unit': 'USD per share', 'as_of': CASE_DATE,
                'price_basis': 'unadjusted provider daily close or labeled hypothetical price', 'version': 'valuation-position-v1',
                'low_value': values['low'], 'base_value': values['base'], 'high_value': values['high'],
                'reference_price': config['market_price']['value'], 'operating_margin_shift_pp': shift}
    policy = dict(POLICY, minimum_sgov=minimum_sgov)
    position = position_from_valuation(contract, price=price, annual_cost=annual_cost, policy=policy)
    estimates = estimate_from_prices(ROOT/'data/prices.csv', last_36=last_36)
    core = constrained_portfolio(estimates, annual_cost, minimum_sgov)
    baselines = baseline_portfolios(estimates, annual_cost, minimum_sgov)
    corporate_failures = [row for row in valuation['checks'] if row['status'] != 'pass']
    for name, scenario in valuation['scenarios'].items():
        corporate_failures += [dict(check, scenario=name) for check in scenario['statement_check_failures']]
    if corporate_failures or core is None or not verify_signal_evidence():
        status = 'STOP'
        executable_weight = 0.
    else:
        status = position['candidate_action']
        executable_weight = position['candidate_weight']
    combined = {'TGT': executable_weight}
    if core:
        combined.update({name: (1-executable_weight)*weight for name, weight in core['weights'].items()})
        if combined['SGOV']+1e-12 < minimum_sgov:
            # Re-check total-NAV reserve after funding the issuer sleeve.
            status = 'STOP'
            executable_weight = 0.
            combined = {'TGT': 0., **core['weights']}
    base_bridge = valuation['scenarios']['base']['partial_equity_bridge']
    result = {
        'schema': 'capstone-v1', 'case_kind': 'frozen educational replay; not a current trade recommendation',
        'corporate_as_of': CASE_DATE, 'portfolio_price_period': [estimates.first_price_date, estimates.last_price_date],
        'portfolio_returns_used': estimates.monthly_return_count, 'verified_reuse_files': verified,
        'controls': {'price': position['price'], 'operating_margin_shift_pp': shift, 'annual_cost': annual_cost,
                     'last_36': last_36, 'minimum_sgov': minimum_sgov},
        'corporate': {'contract': contract, 'wacc': valuation['wacc_components']['wacc'],
                      'terminal_growth': config['terminal_growth']['value'], 'terminal_roic': config['terminal_incremental_roic']['value'],
                      'terminal_share': valuation['scenarios']['base']['dcf']['terminal']['share_of_enterprise_value'],
                      'bridge': base_bridge, 'failures': corporate_failures,
                      'sensitivity': valuation['wacc_growth_sensitivity']},
        'investment': position, 'core': core, 'baselines': baselines, 'combined_weights': combined,
        'financial_action': status,
        'system_recommendation': 'DEFER',
        'system_reasons': ['Frozen sources and estimated corporate inputs do not establish a current investment recommendation.',
                           'A real generative-AI review, its challenge, and student disposition must be preserved.',
                           'The capstone AI-off record, independent cold review, and student judgment must be completed.'],
        'limitations': ['No combined expected return or volatility is estimated: TGT returns/covariances are not supplied.',
                        'The Project 2 6% hurdle applies only to its reference ETF core, not to the expanded portfolio.',
                        'DCF low case is not a statistical quantile or worst-case floor; total TGT loss would cost its full weight.',
                        'Prices and corporate statements use different dated sources; this is not a historical strategy backtest.',
                        'Original price-download timing and third-party redistribution rights remain unverified.',
                        'Debt cost, debt market-value proxy, terminal ROIC, cutoff balances and dilution are assumptions.',
                        'No taxes, trading spreads, turnover, drawdowns, or investor-specific suitability are modeled.'],
    }
    result['snapshot_id'] = digest(result)
    return result

def standard_stresses():
    """Developer validation only; not the student's protected experiment."""
    specs = {
        'frozen_reference': {},
        'hypothetical_price_95': {'price': 95.},
        'margin_down_1pp_at_95': {'price': 95., 'operating_margin_shift_pp': -1.},
        'margin_up_1pp_at_95': {'price': 95., 'operating_margin_shift_pp': 1.},
        'cost_45bp': {'annual_cost': .0045},
        'last_36_returns': {'last_36': True},
        'reserve_20_percent': {'minimum_sgov': .20},
    }
    return {name: run_case(**options) for name, options in specs.items()}

def write_report(path):
    report = {'executed_at_utc': datetime.now().astimezone().isoformat(),
              'description': 'Actual developer execution, not a student AI-off prediction/run.',
              'cases': standard_stresses()}
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    return report

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='outputs/reproduced-results.json')
    args = parser.parse_args()
    report = write_report(args.output)
    for name, case in report['cases'].items():
        print(name, case['financial_action'], case['corporate']['contract']['base_value'], case['combined_weights'])
