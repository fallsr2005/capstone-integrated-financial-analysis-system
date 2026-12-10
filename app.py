"""Display the shared engines and actual AI evidence; no valuation math here."""
import json
from pathlib import Path
import streamlit as st

from capstone_engine import run_case, standard_stresses, POLICY
from ai_review import build_prompt, run_genai_review, review_receipt, committee_gate, validate_review, load_saved_receipt

st.set_page_config(page_title='Capstone | Target and Portfolio Decision', layout='wide')
st.title('Capstone — Target and Portfolio Decision')
st.caption('AI used: ChatGPT/Codex assisted with code, tests, evidence review and presentation drafts. Purdue GenAI review is separately attributed when actually run. The analysis and the decision are mine.')
st.info('Education only — not investment advice. Frozen coursework replay, not current market analysis.')

BASE_CONTROLS = {'price':153.29, 'margin':0., 'cost':0, 'recent':False, 'reserve':10}

def restore_controls():
    # Assign values explicitly: deleting keys can allow the browser's existing
    # widget values to repopulate them during the next Streamlit rerun.
    for key, value in BASE_CONTROLS.items():
        st.session_state[key] = value

for key, value in BASE_CONTROLS.items():
    if key not in st.session_state:
        st.session_state[key] = value

with st.sidebar:
    st.header('Frozen case and scenarios')
    price = st.number_input('TGT comparison price (USD per share)', min_value=50., max_value=250., value=None, step=1., key='price')
    st.caption('153.29 is the saved October 19 provider daily close. Other entries are hypothetical, not new market observations.')
    margin = st.slider('Future operating-margin shift (percentage points)', -1.5, 1., value=None, step=.1, key='margin')
    st.caption('Changes merchandise-cost share in FY2027–FY2031. Cutoff balances and FY2026 stub remain fixed. Bounds are scenario probes, not validated forecast intervals.')
    cost = st.slider('Annual ETF-core implementation cost (basis points)', 0, 100, value=None, step=5, key='cost')
    recent = st.checkbox('Use last 36 monthly returns for the ETF core', value=False, key='recent')
    reserve = st.slider('Total-portfolio minimum SGOV (%)', 10, 50, value=None, step=5, key='reserve')
    st.button('Restore all base controls', on_click=restore_controls)

try:
    case = run_case(price=price, operating_margin_shift_pp=margin, annual_cost=cost/10000,
                    last_36=recent, minimum_sgov=reserve/100)
except (ValueError, OSError, KeyError) as error:
    st.error('STOP — evidence or input check failed: '+str(error))
    st.stop()

receipt = st.session_state.get('ai_receipts', {}).get(case['snapshot_id'])
saved_receipt = Path(__file__).resolve().parent/'outputs/ai-review/first-review.json'
saved_review_note = None
if receipt is None and saved_receipt.is_file():
    try:
        receipt = load_saved_receipt(saved_receipt, case)
    except (ValueError, KeyError):
        saved_review_note = 'The preserved review does not match these controls or failed its receipt check. It is not applied to this scenario.'
st.subheader('Two decisions')
left, right = st.columns(2)
with left:
    st.metric('Numerical finance screen', case['financial_action'])
    st.write('At the saved reference price, defer Target. A hypothetical candidate position still needs AI evidence challenge, human review and committee authorization.')
with right:
    st.metric('System for actual investment decision use', 'DEFER')
    st.write('Sources are frozen and economic assumptions remain conditional. No claim of current suitability, completed student validation or approval is made.')

st.subheader('Corporate valuation → investment position')
c = case['corporate']['contract']
cols = st.columns(4)
for column, label, key in zip(cols, ['Low case','Base case','High case','Price screen'], ['low_value','base_value','high_value',None]):
    column.metric(label, f"${c[key] if key else case['investment']['review_price']:,.2f}")
st.caption('Valuation values are USD per share at the October 19, 2026 cutoff. Low/high are conditional operating scenarios, not a confidence interval or guaranteed floor.')
st.write('The position rule requires price at least 20% below base value, caps Target at 5% of NAV, and limits its loss contribution to the low DCF scenario to 0.5% of NAV on a 0.5-percentage-point weight grid. I accepted the four classroom policy limits and their purposes. They are policy assumptions, not sourced market facts or proven optimal settings.')
st.dataframe([{'Rule': rule, 'Pass': passed} for rule, passed in case['investment']['checks'].items()], hide_index=True, width='stretch')
st.write(f"Candidate Target weight: {case['investment']['candidate_weight']:.1%}; loss to the low DCF case: {case['investment']['scenario_loss_fraction']:.2%}; contribution to NAV loss: {case['investment']['scenario_loss_contribution']:.2%}.")
st.warning(case['investment']['loss_boundary'])
st.caption(f"A complete loss of Target would cost {case['investment']['zero_value_loss_contribution']:.1%} of NAV at the candidate weight, before other assets' losses. The low DCF case is not a worst-case bound.")
st.dataframe([{'Asset': key, 'Combined weight': f'{value:.2%}'} for key, value in case['combined_weights'].items()], hide_index=True, width='stretch')
st.caption('Weights fund the Target sleeve pro rata from the ETF reference core. A failed core, failed accounting case, or breached total SGOV floor blocks the sleeve. No combined expected return or volatility is claimed.')

with st.expander('Reference ETF core and baselines — estimates exclude Target'):
    rows = []
    for name, item in {'Constrained ETF core':case['core'], **case['baselines']}.items():
        if item:
            rows.append({'Portfolio': name, **{t:f'{w:.1%}' for t,w in item['weights'].items()},
                         'Net estimate':f"{item['net_return']:.2%}", 'Volatility':f"{item['volatility']:.2%}",
                         'Verdict':'PASS' if item['passes'] else 'FAIL',
                         'Failed rules':'; '.join(k for k,v in item['checks'].items() if not v)})
    st.dataframe(rows, hide_index=True, width='stretch')
    st.write(f"{case['portfolio_returns_used']} monthly returns. Price labels span {case['portfolio_price_period'][0]} to {case['portfolio_price_period'][1]}; first-of-month labels denote the completed calendar month. Annual arithmetic mean and sample covariance are historical estimates.")
    st.warning('The 6% return hurdle is the reused ETF-core mandate. It is not asserted for the expanded portfolio because Target return/covariance data are absent.')

with st.expander('Valuation bridge, assumptions and actual failure checks'):
    corp = case['corporate']
    bridge = corp['bridge']
    st.write(f"WACC {corp['wacc']:.2%}; terminal growth {corp['terminal_growth']:.1%}; incremental ROIC {corp['terminal_roic']:.1%}; terminal share of EV {corp['terminal_share']:.2%}.")
    st.json({key:bridge[key] for key in ('enterprise_value','estimated_eligible_excess_cash','debt_estimated_at_cutoff','other_claims_and_nonoperating_assets_adjustment','equity_value','estimated_diluted_shares_millions','value_per_share')})
    st.caption('Financial amounts above are USD millions; shares are millions; per-share result is USD. Debt uses carrying-value proxy weights; 6% debt cost is an assumption, not an observed bond yield. WACC sensitivity does not establish its calibration.')
    if corp['failures']:
        st.error('Accounting or financing failure — no allocation may rely on this case.')
        st.dataframe(corp['failures'], hide_index=True)
    else:
        st.success('Reused arithmetic and funding checks passed for all three operating cases. This does not validate the economic assumptions.')
    st.dataframe(corp['sensitivity'], hide_index=True)

st.subheader('Generative-AI evidence challenge')
if saved_review_note:
    st.caption(saved_review_note)
elif receipt and saved_receipt.is_file():
    st.caption('Preserved actual review: '+receipt.get('model_reported','model not recorded')+' · '+receipt.get('captured_at_utc','time not recorded')+'. Original response retained; student disposition remains separate.')
st.write('The model challenges whether the committee prose overclaims what valuation and allocation establish. Code checks the copied metrics, snapshot and evidence quotes. A missing, invalid, blocking or unreviewed response withholds the decision packet. A guard pass cannot certify sound reasoning.')
st.download_button('Download exact prompt for this input snapshot', build_prompt(case), file_name='capstone-ai-prompt.txt')
if st.button('Run actual Purdue GenAI review'):
    try:
        with st.spinner('Requesting an actual model response…'):
            receipt = run_genai_review(case)
        st.session_state.setdefault('ai_receipts', {})[case['snapshot_id']] = receipt
    except Exception as error:
        # Do not log request headers or response bodies; no secret input widgets.
        st.error(str(error) if isinstance(error, ValueError) else 'Purdue request failed. Preserve a brief failure note; do not expose credentials or request headers.')

with st.expander('Manual protocol — only when API access/request failed'):
    st.write('Use the exact downloaded prompt in Purdue GenAI Studio. Preserve its actual output and attribution. Do not paste API keys, personal information or private data.')
    failure = st.text_input('Actual API access/failure note')
    model = st.text_input('Model name/ID actually shown in Studio')
    raw = st.text_area('Paste the actual JSON model response', height=180)
    if st.button('Validate and retain this actual manual response'):
        if not failure.strip() or not model.strip():
            st.error('Supply the actual failure/access note and model attribution.')
        else:
            receipt = review_receipt(case, build_prompt(case), raw, route='manual protocol', model=model, failure_note=failure)
            st.session_state.setdefault('ai_receipts', {})[case['snapshot_id']] = receipt

reviewed = False
if receipt:
    checked = validate_review(receipt['raw_response'], case)
    st.json(checked)
    st.download_button('Download actual prompt/output/guard receipt', json.dumps(receipt, indent=2), file_name='ai-review-receipt.json')
    reviewed = st.checkbox('I independently checked the reasoning and documented my disposition; this is only a classroom review.', key='reviewed_'+case['snapshot_id'])
gate = committee_gate(case, receipt, reviewed)
st.warning(f"Packet gate: {gate['action']}. {gate['reason']}")

with st.expander('Standard developer stresses — separate from your AI-off exercise'):
    if st.button('Run standard developer stress suite'):
        runs = standard_stresses()
        st.dataframe([{'Case': name, 'Base DCF value': r['corporate']['contract']['base_value'],
                       'Price':r['investment']['price'], 'Target candidate':r['investment']['candidate_weight'],
                       'Action':r['financial_action'], 'Corporate failures':len(r['corporate']['failures'])} for name,r in runs.items()], hide_index=True)
        st.download_button('Download actual stress outputs', json.dumps(runs, indent=2), file_name='developer-stress-results.json')

with st.expander('Sources, boundaries and committee ask', expanded=True):
    st.markdown('[Target FY2025 10-K](https://www.sec.gov/Archives/edgar/data/27419/000002741926000016/tgt-20260131.htm) · [Target Q2 FY2026 10-Q](https://www.sec.gov/Archives/edgar/data/27419/000002741926000042/tgt-20260801.htm)')
    st.write('Original source HTML and copy hashes are included. The October cutoff includes estimated August-to-October balances, stale carrying-value claims and a provider daily close. The ETF core uses the saved September-ending history. DGS10 is a separately frozen November monitoring snapshot, not a valuation input or historical backtest input.')
    for item in case['limitations']:
        st.write('• '+item)
    st.write('Proposed committee ask: defer a real Target investment and defer production use. Permit only a classroom evaluation after independent review. Reassess when price/valuation crosses the margin screen, losses breach the stated scenario budget, sources fail, accounting fails, the core becomes infeasible, or AI evidence is invalid or unresolved.')

st.download_button('Download this actual numeric case', json.dumps(case, indent=2, allow_nan=False), file_name='capstone-case.json')
st.caption('Snapshot '+case['snapshot_id'][:16]+' · My independent AI-off record and final submission status are tracked in docs/submission-checklist.md.')
