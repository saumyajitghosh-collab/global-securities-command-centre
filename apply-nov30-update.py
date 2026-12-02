#!/usr/bin/env python3
# GSCC weekly data update — 30 Nov 2026 (Edition No. 8, w/e 30 November 2026)
# 1. Replaces the "Weekly update" strip in the six modules.
# 2. India: SEBI 27 Nov FPI physically-settled commodity derivatives (live 1 Jun 2027),
#    FPI KYC review rationalisation in force 1 Dec 2026, two settlement clocks recounted.
# 3. APAC: HKMA CMU Digital Asset Platform launch 25 Nov, BlackRock HKD Digital Liquidity Fund
#    with Standard Chartered servicing the dual register.
# 4. Europe: SGSS EUR 23bn Prologis mandate, BNP Paribas/DNCA active ETF share class,
#    Euroclear European Markets CEO change, BNP Paribas T+1 funding report.
# 5. North America: BNY comment letter on GENIUS Act implementation (30 Nov), SEC custody
#    comments now 5 days out, Q3 servicing read-across (JPM AUC $44.1trn).
# 6. Middle East: Saudi CMA authorisation flow 25-26 Nov, the three dated clocks recounted.
# 7. New Rails: Zodia Custody breach, EU Tokenisation Standards Group nominations closed,
#    Deloitte agentic-AI-in-alternatives paper.
# 8. Rewrites weekly-brief.html as Edition No. 8.
import re, sys

WEEK = 'week of 30 November 2026'
WEEKLY_START = '<div style="margin:0 0 20px;background:#FFFFFF;border:1px solid #D9DFE7;border-left:4px solid #C08A2D;border-radius:10px;padding:20px 24px">'
WEEKLY_END = re.compile(r'<div style="margin-top:12px;padding-top:10px;border-top:1px solid #EDF0F4;font-size:11\.5px;color:#5B6B7E">Sources:.*?</div>\s*</div>', re.S)

FACT = '<span style="font-family:\'IBM Plex Mono\',monospace;font-size:9px;background:#F3E9D4;color:#C08A2D;padding:2px 7px;border-radius:3px">FACT</span>'


def block(items, sources):
    lis = '\n'.join(
        '    <li style="font-size:13.5px;color:#1B2735;padding:9px 0;border-top:1px solid #EDF0F4">' + i + '</li>'
        for i in items)
    return (
      '<div style="margin:0 0 20px;background:#FFFFFF;border:1px solid #D9DFE7;border-left:4px solid #C08A2D;border-radius:10px;padding:20px 24px">\n'
      '  <div style="font-family:\'IBM Plex Mono\',monospace;font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:#C08A2D;margin-bottom:6px">Weekly update &middot; ' + WEEK + '</div>\n'
      '  <div style="font-family:\'Fraunces\',serif;font-size:20px;color:#0E1B2C;margin-bottom:4px">What moved this week</div>\n'
      '  <div style="font-size:12.5px;color:#5B6B7E;margin-bottom:12px">Figures below supersede the Sep&ndash;Oct 2026 baselines in this module. Verify before client use.</div>\n'
      '  <ul style="list-style:none;padding:0;margin:0">\n' + lis + '\n  </ul>\n'
      '  <div style="margin-top:12px;padding-top:10px;border-top:1px solid #EDF0F4;font-size:11.5px;color:#5B6B7E">Sources: ' + sources +
      ' &nbsp;<span style="font-family:\'IBM Plex Mono\',monospace;font-size:9px;letter-spacing:.08em;background:#E2EFED;color:#2C7A74;padding:2px 7px;border-radius:3px">FACT</span></div>\n'
      '</div>')


def swap_strip(html, new):
    i = html.find(WEEKLY_START)
    if i < 0:
        return html, False
    m = WEEKLY_END.search(html, i)
    if not m:
        return html, False
    return html[:i] + new + html[m.end():], True


# ---------------------------------------------------------------- weekly strips
BLOCKS = {}

BLOCKS['india-asset-servicing-briefing.html'] = block([
 '<b style="color:#0E1B2C">SEBI opened physically settled commodity derivatives to FPIs.</b> The circular of <b>27 November</b> (HO/47/16/13(17)2026-MRD-POD1/I/26650/2026) lets FPIs trade non-agricultural contracts that go to delivery &mdash; bullion, base metals &mdash; and indices of them, excluding options in goods. It is not a free pass: no fresh positions that increase exposure from <b>T-3</b> before the tender or staggered delivery period, mandatory square-off or rollover by <b>T-1</b> close, and automatic devolvement of anything left onto a designated TM/TCM at the exchange settlement price. FPIs need a tripartite agreement with clearing and trading member, or bipartite with a TCM, plus a pre-agreed <b>Risk Absorption Charge</b> disclosed at onboarding. Live <b>1 June 2027</b>.',
 '<b style="color:#0E1B2C">FPI KYC refresh cycles were reset &mdash; in force 1 December.</b> The 30 October circular takes effect <b>tomorrow</b>: review periodicity moves to <b>eight years</b> for most categories, two years for high-risk unregistered FPIs, ten for SWAGAT-FI, and GS-FPIs follow their bank-account cycle under RBI rules. Intimation of change at continuance of registration is dispensed with entirely, and fees fall due 15 days before expiry rather than at renewal. Depositories, custodians and DDPs must re-paper systems and investor-charter timelines to match.',
 '<b style="color:#0E1B2C">Two settlement clocks, recounted.</b> FPI net settlement of funds in the cash market is due <b>31 December 2026</b> &mdash; <b>29 days</b> &mdash; with securities still gross. Mutual-fund scheme-level netting follows on <b>1 April 2027</b> (<b>120 days</b>), forbidding any cross-scheme or inter-scheme funding. Custodians run both regimes in parallel for a quarter and must jointly confirm system readiness before the MF go-live.',
 '<b style="color:#0E1B2C">Sell it as:</b> the KYC reset is a cost-to-serve event, not a compliance footnote &mdash; eight-year cycles let you reprice refresh work you have been absorbing annually. Pair it with the June 2027 commodity-derivative build: devolvement monitoring and Risk Absorption Charge billing are new custody-adjacent functions nobody has priced yet. ' + FACT,
], 'SEBI circular HO/47/16/13(17)2026-MRD-POD1/I/26650/2026 (27 Nov 2026); SEBI circular HO/19/34/14(10)2026-AFD-POD3/I/24814/2026 (30 Oct 2026, effective 1 Dec 2026); SEBI circulars (24 Apr &amp; 5 Nov 2026)')

BLOCKS['apac-asset-servicing-kb.html'] = block([
 '<b style="color:#0E1B2C">Hong Kong launched a DLT-based central securities depository.</b> The HKMA opened the <b>CMU Digital Asset Platform</b> on <b>25 November</b>, built and run by CMU OmniClear. It carries the full lifecycle of tokenised debt &mdash; primary issuance, clearing and settlement, coupon, redemption &mdash; on atomic on-chain DvP, with direct interfaces to RTGS and the CBDC platform, 24-hour settlement in <b>HKD, USD, EUR and CNY</b> including e-HKD and e-CNY, and settlement finality under the PSSVF Ordinance. Critically, it gives <b>unified custody</b> of digitally native securities and of conventional CMU paper that is immobilised and tokenised later, and it uses the ICMA bond data taxonomy.',
 '<b style="color:#0E1B2C">Ten banks are direct participants on day one.</b> The first cohort includes <b>HSBC, Standard Chartered, Bank of China (Hong Kong), DBS</b> and six others. CMU OmniClear&rsquo;s roadmap extends CMU DAP beyond debt to <b>funds and real-world assets</b>, and integrates it with tokenised deposits and regulated stablecoins &mdash; the same settlement leg Standard Chartered has been building since November.',
 '<b style="color:#0E1B2C">The tokenised fund arrived in the same week.</b> BlackRock&rsquo;s <b>HKD Digital Liquidity Fund</b> went live on <b>24 November</b> with roughly <b>US$100m</b>, offering conventional and tokenised units of one strategy. <b>Standard Chartered</b> is providing trustee, fund servicing, custody and digital asset services. Two registers, one portfolio, one servicer.',
 '<b style="color:#0E1B2C">Sell it as:</b> the question in a Hong Kong RFP has changed. It is no longer &ldquo;do you support DLT?&rdquo; but &ldquo;can you reconcile a CMU DAP position against my own book, daily, and prove title?&rdquo; Pitch CSD connectivity and dual-register reconciliation as one product, and treat the funds extension of CMU DAP as the 2027 pipeline. ' + FACT,
], 'HKMA press release and CMU Reference Manual Supplement (25 Nov 2026); Ledger Insights and The Block (25 Nov 2026); Global Custodian (25 Nov 2026); The Block (24 Nov 2026)')

BLOCKS['europe-asset-servicing-kb.html'] = block([
 '<b style="color:#0E1B2C">SGSS took a EUR 23bn real-estate servicing mandate.</b> On <b>25 November</b> Prologis appointed Soci&eacute;t&eacute; G&eacute;n&eacute;rale Securities Services as depositary bank and investor services provider for its Luxembourg and Italian funds &mdash; more than <b>EUR 23bn (USD 25bn)</b> of AuM, including the <b>Prologis European Logistics Fund</b>, an open-ended vehicle of over 800 properties across 12 countries. A single depositary relationship across two domiciles and one very large property book.',
 '<b style="color:#0E1B2C">The active-ETF share class is now a custody product.</b> Also on <b>25 November</b>, BNP Paribas in Luxembourg was appointed custodian and fund administrator for DNCA Finance&rsquo;s new active ETF share class of DNCA Invest Strategic Resources. The wrapper is the point: an ETF share class inside an existing fund lets a manager buy exchange-style distribution without launching a new vehicle &mdash; and it hands the custodian a hybrid mandate that has to serve both NAV and intraday iNAV.',
 '<b style="color:#0E1B2C">T+1 and a leadership change at Euroclear.</b> BNP Paribas published research on <b>24 November</b> warning that Europe&rsquo;s move to <b>T+1 in October 2027</b> will push custodians into funding gaps, FX deadlines and a compressed settlement timetable for fund clients. Separately, Euroclear named a successor as CEO of European Markets on <b>27 November</b>, effective <b>1 January 2027</b>, replacing Bernard Frenay.',
 '<b style="color:#0E1B2C">Sell it as:</b> the T+1 funding gap is the most quotable number in European custody right now &mdash; build a client-specific estimate of overnight funding and FX-slippage cost and take it in. For active-ETF share classes, the pitch is one operations team covering two settlement rhythms, not two mandates. ' + FACT,
], 'Global Custodian and Institutional Asset Manager (25 Nov 2026); Global Custodian (24 &amp; 27 Nov 2026)')

BLOCKS['north-america-asset-servicing-kb.html'] = block([
 '<b style="color:#0E1B2C">BNY told the Fed how stablecoin reserves should be treated.</b> In a comment letter filed <b>30 November</b> on the Board&rsquo;s GENIUS Act rulemaking (Docket R-1899), BNY confirmed it has been <b>reserve custodian for multiple stablecoin issuers since 2022</b> and has extended its digital asset custody platform to <b>USDC and RLUSD</b>. It asked for four things: operational-deposit treatment for stablecoin-related deposits, clear authority for non-PPSI entities to act as principal or agent, a principles-based approach to reserve diversification, and interagency consistency on repo collateral.',
 '<b style="color:#0E1B2C">Five days left on the SEC custody file.</b> Comments on File <b>S7-2026-35</b> close <b>7 December 2026</b>. The live questions are the permitted-custodian definition for crypto assets, the conditions attached to adviser self-custody, and the new Form ADV and N-CEN questions on tokenised private funds and tokenised fund shares.',
 '<b style="color:#0E1B2C">Q3 read-across: the gap is in revenue, not assets.</b> Analysis published <b>29 November</b> puts JPMorgan&rsquo;s assets under custody at <b>US$44.1trn</b>, up 10%, with Securities Services revenue of <b>US$1.6bn</b> in the quarter, up 14%. State Street&rsquo;s servicing fees were about <b>US$1.5bn</b>, up 10%, on organic servicing fee growth of roughly <b>7%</b> &mdash; against BNY&rsquo;s 39% pre-tax margin and 29% ROTCE versus State Street&rsquo;s 34.6% and 25%.',
 '<b style="color:#0E1B2C">Sell it as:</b> BNY is building a second franchise on the reserve side of stablecoins while the SEC decides who may custody the assets themselves. If you are not a reserve custodian, the honest pitch is the control stack &mdash; segregation, control reports, quarterly statements &mdash; which the SEC proposal already treats as the price of admission. ' + FACT,
], 'BNY comment letter to the Federal Reserve, Docket R-1899 (30 Nov 2026); SEC File S7-2026-35 (comments close 7 Dec 2026); Druckfin State Street analysis (29 Nov 2026)')

BLOCKS['middle-east-asset-servicing-kb.html'] = block([
 '<b style="color:#0E1B2C">Saudi licensed managers at pace in a single week.</b> The CMA cleared <b>WBL Capital</b> for managing investments, operating funds and arranging (25 Nov), cleared <b>Azimut MENA</b> for managing investments (25 Nov), granted <b>MoneyDo Arabia</b> a fintech experimental permit for an investment and real-estate fund distribution platform (26 Nov), and approved the public offer of the <b>Al Rajhi Diversified Fund</b> (26 Nov). Four regulatory actions in two days, three of them new capacity.',
 '<b style="color:#0E1B2C">The three dated clocks, recounted.</b> Saudi CMA&rsquo;s account-procedure consultation closes <b>20 December 2026</b> (<b>18 days</b>). UAE onshore firms must regularise under the new Capital Market Authority by <b>31 December 2026</b> (<b>29 days</b>). ADGM foreign fund managers and VCFMs must comply with the new fund rules by <b>31 March 2027</b> (<b>120 days</b>), including an ADGM-licensed administrator, an ADGM corporate service provider and a UAE-resident director.',
 '<b style="color:#0E1B2C">Abu Dhabi keeps issuing virtual-asset permissions.</b> The FSRA register carried <b>29</b> active permissions with a virtual-asset class as at late November, spanning providing custody, arranging custody and managing collective investment funds &mdash; including recent grants to digital-asset managers. Custody permissions are being handed out alongside fund permissions to the same firms.',
 '<b style="color:#0E1B2C">Sell it as:</b> Saudi is licensing managers faster than it is building local fund administration. The proposition that lands is a Saudi-domiciled or ADGM-based administrator with a Riyadh distribution wrapper and a 31 March 2027 date attached &mdash; and for UAE firms, the 31 December regularisation is a reason to call this week, not next. ' + FACT,
], 'Saudi CMA announcements (25 &amp; 26 Nov 2026); UAE Federal Decree-Law 32/2025; ADGM FSRA fund rules (16 Sep 2026); UAE VASP register (verified 25 Nov 2026)')

BLOCKS['new-rails-dlt-ai-apac.html'] = block([
 '<b style="color:#0E1B2C">A digital-asset custodian disclosed a breach.</b> On <b>26 November</b> Zodia Custody reported a security incident in which limited client and employee information was accessed. No client assets were reported lost. It is the first disclosure of its kind from a bank-backed digital-asset custodian, and it lands in the same month that two G-SIBs put tokenised funds into client hands.',
 '<b style="color:#0E1B2C">Europe closed nominations for its tokenisation standards body.</b> The ECB, European Commission and ESMA called for members of the <b>European Tokenisation Standards Group</b>; applications closed <b>27 November</b>. The group is industry-chaired with the authorities as observers, will build a framework for monitoring compliance with agreed standards, and may recommend how the EU should incentivise adoption. This is the body that will decide what &ldquo;interoperable&rdquo; means in a European RFP.',
 '<b style="color:#0E1B2C">Agentic AI moved into the alternatives back office.</b> Deloitte published on <b>23 November</b> on agentic AI in alternative investment operations, framing the shift as moving from assistance to controlled autonomy across reconciliation, reporting and investor servicing &mdash; the same direction BNY has taken with Eliza, where more than 300 enterprise AI solutions are in production and 40% of Q2 2026 code was AI-authored.',
 '<b style="color:#0E1B2C">Sell it as:</b> the breach is the argument. Every tokenisation conversation this quarter should include a wallet-control and incident-disclosure walkthrough, because the buyer&rsquo;s risk committee will ask for one anyway. Pair it with the ETSG timeline: clients who wait for the standard will be two years behind on the controls it assumes. ' + FACT,
], 'Global Custodian (26 Nov 2026); ESMA / ECB / European Commission (9 Nov 2026, nominations closed 27 Nov 2026); Deloitte (23 Nov 2026); BNY (Oct 2026)')

# ---------------------------------------------------------------- weekly brief
BRIEF = '''<div class="kicker">Premium Edition &middot; Published Thursdays</div>
<h1>The Weekly Brief</h1>
<div class="edition">Edition <b>&#8470; 8 &middot; w/e 30 November 2026</b> &middot; Compiled from 7 modules, 4 regions &middot; <b>Professional tier</b></div>
<p class="lede">What actually moved in global securities services this week &mdash; and the one conversation each move should trigger. <b>Every data point carries its label.</b></p>

<article>
<h2><span class="no">01</span>Hong Kong built the rail, then launched the fund, in the same week</h2>
<p>On <b>25 November</b> the HKMA opened the <b>CMU Digital Asset Platform</b>, a DLT-based extension of Hong Kong&rsquo;s central securities depository carrying tokenised debt through its whole life &mdash; issuance, clearing and settlement, coupon, redemption &mdash; on atomic on-chain delivery-versus-payment, with direct interfaces to RTGS and the CBDC platform and 24-hour settlement in HKD, USD, EUR and CNY including e-HKD and e-CNY. Settlement finality sits under the PSSVF Ordinance. The design detail that matters commercially: it holds <b>digitally native securities and conventional CMU paper in one custody book</b>, so a bond issued off-chain in 2019 can be immobilised and tokenised without leaving the CSD.</p>
<p>A day earlier, BlackRock&rsquo;s <b>HKD Digital Liquidity Fund</b> launched with roughly <b>US$100m</b> and a choice of conventional or tokenised units in one strategy, serviced by <b>Standard Chartered</b> as trustee, fund servicer, custodian and digital-asset provider. Ten banks are direct participants on CMU DAP, including HSBC, Standard Chartered, Bank of China (Hong Kong) and DBS, and the roadmap runs from debt into <b>funds and real-world assets</b>, tokenised deposits and regulated stablecoins.</p>
<p><b>Why it matters:</b> the market has spent three years arguing about whether tokenised funds need a tokenised CSD. Hong Kong has now built both and connected them. That converts a strategy debate into a reconciliation requirement: one position, two registers, daily proof of title. It also sets the template other Asian CSDs will copy, which means the connectivity work done for CMU DAP is reusable in Singapore, Japan and Australia.</p>
<div class="read"><b>The servicing read:</b> stop selling &ldquo;DLT readiness&rdquo; and sell a named capability &mdash; CSD connectivity to CMU DAP plus dual-register reconciliation between the on-chain record and your own book of record. The funds extension is the 2027 pipeline; the debt platform is the live reference. <span class="tag fact">FACT</span> <span class="tag assess">ASSESSMENT</span></div>
</article>

<article>
<h2><span class="no">02</span>The week&rsquo;s other movers</h2>
<div class="movers">
<div class="mover"><div class="mv-where">India &middot; Reg</div><div>SEBI let FPIs into <b>physically settled non-agricultural commodity derivatives</b> from <b>1 June 2027</b>, with a T-3 fresh-position bar, automatic devolvement to a designated TM/TCM at T-1, and a pre-agreed <b>Risk Absorption Charge</b>. Separately, FPI KYC review periodicity moves to <b>eight years</b> and continuance-change intimation is dropped, <b>in force 1 December 2026</b>. <span class="tag fact">FACT</span></div></div>
<div class="mover"><div class="mv-where">Europe</div><div><b>SGSS</b> won Prologis&rsquo; depositary and investor services mandate across Luxembourg and Italy &mdash; <b>EUR 23bn (USD 25bn)</b>, including the 800-property Prologis European Logistics Fund. <b>BNP Paribas</b> took custodian and fund administrator roles for DNCA Finance&rsquo;s new active ETF share class. Both <b>25 November</b>. <span class="tag fact">FACT</span></div></div>
<div class="mover"><div class="mv-where">North America</div><div><b>BNY</b> filed on the GENIUS Act (30 Nov), confirming reserve custody for multiple stablecoin issuers and custody for <b>USDC and RLUSD</b>, and asking for operational-deposit treatment and non-PPSI permissibility. SEC custody comments now <b>5 days</b> out. JPMorgan AUC <b>US$44.1trn</b> (+10%), Securities Services revenue <b>US$1.6bn</b> (+14%). <span class="tag fact">FACT</span></div></div>
<div class="mover"><div class="mv-where">Middle East</div><div>Saudi CMA cleared <b>WBL Capital</b> and <b>Azimut MENA</b>, issued <b>MoneyDo Arabia</b> a fund-distribution fintech permit and approved the <b>Al Rajhi Diversified Fund</b> &mdash; four actions in two days. Clocks recounted: Saudi consultation <b>18 days</b>, UAE regularisation <b>29 days</b>, ADGM foreign manager rules <b>120 days</b>. <span class="tag fact">FACT</span></div></div>
<div class="mover"><div class="mv-where">New Rails</div><div><b>Zodia Custody</b> disclosed a breach affecting limited client and employee data (26 Nov). Europe&rsquo;s <b>Tokenisation Standards Group</b> nominations closed (27 Nov), industry-chaired with ECB, Commission and ESMA as observers. <span class="tag fact">FACT</span></div></div>
<div class="mover"><div class="mv-where">Assessment</div><div>The week&rsquo;s signal is that tokenisation has stopped being an asset question and become a records question. A CSD that holds native and tokenised paper in one book, a fund that issues two registers of one portfolio, and a breach at a custodian that holds keys &mdash; all three point at the same purchase: authoritative record-keeping with provable control. <span class="tag assess">ASSESSMENT</span></div></div>
</div>
</article>

<article>
<h2><span class="no">03</span>Data points to refresh in the modules</h2>
<p>Old value &rarr; new value, with the source and label. These are the entries the module pages now carry.</p>
<div class="movers">
<div class="mover"><div class="mv-where">India &middot; Reg</div><div>FPI commodity derivatives <b>cash-settled only &rarr; physically settled non-agri permitted</b>, live <b>1 June 2027</b>; FPI KYC review <b>annual / three-yearly &rarr; eight-year (two for high-risk unregistered)</b> from <b>1 Dec 2026</b>; FPI net settlement countdown <b>30 days &rarr; 29</b>; MF scheme-level netting <b>&rarr; 120 days</b>. SEBI, 27 Nov &amp; 30 Oct 2026. <span class="tag fact">FACT</span></div></div>
<div class="mover"><div class="mv-where">APAC</div><div>Hong Kong tokenised CSD <b>trial issuance &rarr; CMU DAP live 25 Nov 2026</b>; direct participants <b>new &rarr; 10</b> (HSBC, Standard Chartered, BOCHK, DBS and six others); settlement <b>T+2 / RTGS hours &rarr; 24-hour, four currencies</b>; tokenised MMF in HK <b>HSBC unit class &rarr; plus BlackRock HKD fund at ~US$100m</b>. <span class="tag fact">FACT</span></div></div>
<div class="mover"><div class="mv-where">Europe</div><div>Prologis depositary <b>new &rarr; SGSS, EUR 23bn / USD 25bn</b> (25 Nov); Euroclear CEO European Markets <b>Bernard Frenay &rarr; successor effective 1 Jan 2027</b>; Europe T+1 <b>date confirmed &rarr; October 2027</b> with custodian funding-gap exposure. <span class="tag fact">FACT</span></div></div>
<div class="mover"><div class="mv-where">North America</div><div>SEC custody comments <b>13 days &rarr; 5 days</b> (close 7 Dec 2026); JPMorgan AUC <b>&rarr; US$44.1trn (+10%)</b>, Securities Services revenue <b>US$1.6bn (+14%)</b>; State Street servicing fees <b>~US$1.5bn (+10%)</b>, organic servicing fee growth <b>~7%</b>; BNY margin <b>39% / ROTCE 29%</b> vs State Street <b>34.6% / 25%</b>. <span class="tag fact">FACT</span></div></div>
<div class="mover"><div class="mv-where">Middle East</div><div>Saudi authorisations <b>&rarr; 3 licences + 1 fund approval in two days (25&ndash;26 Nov)</b>; ADGM virtual-asset permissions <b>&rarr; 29 active</b> (verified 25 Nov); the three clocks <b>&rarr; 18 / 29 / 120 days</b>. <span class="tag fact">FACT</span></div></div>
<div class="mover"><div class="mv-where">New Rails</div><div>Digital-asset custody incidents <b>none disclosed &rarr; Zodia breach 26 Nov</b>; EU tokenisation standards <b>announced &rarr; nominations closed 27 Nov</b>; BNY AI <b>&rarr; 300+ enterprise solutions, 40% of Q2 code AI-authored</b>. <span class="tag fact">FACT</span></div></div>
<div class="mover"><div class="mv-where">Assessment</div><div>Expect at least one more CSD in Asia to announce a tokenised-debt platform within two quarters, and expect the first serious RFP question on dual-register reconciliation in Hong Kong before mid-2027. Neither is priced into any competitor&rsquo;s public positioning yet. <span class="tag assess">ASSESSMENT</span></div></div>
</div>
</article>

<article>
<h2><span class="no">04</span>What we&rsquo;re watching next</h2>
<ul class="watch">
<li><b>SEC custody comments &mdash; 7 December.</b> Five days. The permitted-custodian definition and the transition clocks that start on adoption are the two lines to read first.</li>
<li><b>SEBI ADF consultation &mdash; 11 December.</b> Whether the additional disclosure framework is deleted outright or softened for offshore-derivative subscribers, and whether the five-day onboarding target arrives with a named service standard.</li>
<li><b>Saudi CMA &mdash; 20 December.</b> Whether the GCC-resident individual category survives consultation, and whether the retail fund rules and the 5%-holder governance overhaul land together.</li>
<li><b>AMFI November data &mdash; early December.</b> Does SIF hold above &#8377;42,670 crore for a second month, and does the SIP discontinuation ratio stay above 100%? The second number matters more for transfer-agency revenue than the AUM headline.</li>
<li><b>Two settlement go-lives &mdash; 31 December 2026 and 1 April 2027.</b> FPI net funding first, then MF scheme-level netting. Watch which custodians publish a funding-benefit number and which stay silent.</li>
<li><b>CMU DAP funds extension &mdash; 2027.</b> The first tokenised fund settled inside a CSD, rather than alongside one, is the moment the dual-register question becomes a line item.</li>
</ul>
</article>

'''

ARCHIVE = ('<div class="archive"><b>Archive:</b> Edition &#8470; 7 &middot; 23 November 2026 &mdash; SEBI&rsquo;s 20 November FPI disclosure consultation, HSBC&rsquo;s tokenised unit class and Standard Chartered&rsquo;s cross-border tokenised deposits, Allianz GI&rsquo;s depositary move to BNY, the SEC&rsquo;s 7 December clock, State Street&ndash;Emirates NBD and ADGM CP 8/2026. '
           'Edition &#8470; 6 &middot; 16 November 2026 &mdash; AMFI October data (AUM &#8377;83.39 lakh crore, SIF &#8377;42,669.52 crore), BUIDL as collateral at Standard Chartered, Securitize&ndash;Ethena&rsquo;s $100m 24/7 facility, the Global Layer One Organisation, AIFMD II&rsquo;s transposition patchwork and Saudi CMA&rsquo;s 20 December consultation. '
           'Edition &#8470; 5 &middot; 26 October 2026 &mdash; the SEC&rsquo;s custody rewrite and crypto framework, Q3 servicing results (BNY $63.4trn, State Street $59.2trn), SIF crossing &#8377;38,287 crore, HKEX T+1 for H2 2028 and Standard Chartered&rsquo;s Zodia acquisition. '
           'Edition &#8470; 4 &middot; 12 October 2026 &mdash; fund-admin consolidation (UBS &rarr; Northern Trust, CACEIS &rarr; Edmond de Rothschild, KKR &rarr; Gen II), BNY&rsquo;s EU MiCA custody launch and ESMA&rsquo;s stablecoin warning to CASPs. '
           'Edition &#8470; 3 &middot; 5 October 2026 &mdash; the SEC custody-rule proposal, State Street&rsquo;s US RIA re-entry, HKEX IFP and SIF concentration. '
           'Edition &#8470; 2 &middot; 24 September 2026 &mdash; the Abakkus/Fokkus SIF entry reframed as a servicing segment, plus the September data refresh. '
           'Edition &#8470; 1 &middot; 21 September 2026 &mdash; the launch-week brief (India MF AUM record, ETF records, HSBC-RLAM, Citi-Aegon, ADGM rules, Saudi MMF cap).</div>')

# ---------------------------------------------------------------- run
ok = True
def load(f):
    return open(f, encoding='utf-8').read()

def save(f, c):
    open(f, 'w', encoding='utf-8').write(c)

for f, new in BLOCKS.items():
    c = load(f)
    c2, done = swap_strip(c, new)
    if not done:
        print('FAIL strip:', f); ok = False; continue
    save(f, c2); print('strip replaced:', f)

# Weekly brief rewrite
c = load('weekly-brief.html')
c2, k = re.subn(r'<div class="kicker">Premium Edition.*?(?=<article>\s*<h2><span class="no">05</span>)',
                BRIEF, c, flags=re.S)
if k != 1:
    print('FAIL: brief body', k); ok = False
c = c2
c2, k = re.subn(r'<div class="archive">.*?</div>', ARCHIVE, c, flags=re.S)
if k != 1:
    print('FAIL: archive', k); ok = False
save('weekly-brief.html', c2)
print('weekly-brief.html rewritten: Edition 8')

sys.exit(0 if ok else 1)
