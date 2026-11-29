# Tokenised Collateral Risk — research workbench

A transparent scenario and evidence workbench for analysts reviewing tokenised securities. Version 0.3. No live market feed, real-market backtest, lending recommendation, legal opinion or production integration is claimed.

## Run
Python 3.10+; no third-party runtime dependencies.

```sh
python3 -m unittest discover -s tests -v
python3 demo.py
python3 -m http.server 8000
```

From this directory, open http://localhost:8000 for the static demonstration. All bundled results use synthetic inputs.

## What changed
The earlier annualised-volatility “weekend band” and arbitrary readiness score were removed. Price scenarios now declare observation and exposure horizons; exponential bands remain positive. Market, liquidity and redemption discounts are separate inputs. Legal, transfer, oracle, redemption and liquidation evidence remain separate states. UNKNOWN cannot become a passing score. A walk-forward runner computes thresholds without using the current observation.

## Research boundaries
Square-root scaling assumes independent, identically distributed log returns and zero log drift. It misses jumps, closures, price discovery failures and changing regimes. z is a scenario multiplier, not a demonstrated confidence level. Haircuts compound supplied discounts; they are not fitted risk weights. REVIEW_READY means evidence fields passed the caller's checks, not that collateral is safe. Public market data require licence, timestamps, instrument identifiers, corporate-action adjustment and stale-feed flags before meaningful evaluation.

## Next validation
Collect matched issuer terms, redemption cutoffs and token/reference quotes for one instrument. Separate out-of-hours token trading from a stale reference quote. Measure executable depth, fees and redemption completion, not last trade alone. Register a held-out period before fitting; publish exclusions, missingness and adverse gaps. Buyer test: three lending-risk teams must identify a decision the evidence changes before building live integrations.


## Holding-structure taxonomy

Before measuring collateral risk, identify the legal position. `docs/HOLDING_STRUCTURES.md` separates direct register entries, DRS, plan holdings, street-name claims, offshore wrappers, broker entitlement tokens, issuer-sponsored tokens and DTC-tokenised entitlements. A shared ticker does not make these claims equivalent. The evidence gate therefore asks about legal rights, transferability, redemption, oracle and liquidation separately.


## Analysis pipeline

```text
instrument identity → legal-claim evidence → time-aligned observations
        → scenario band → liquidity/redemption discounts → review state
```

The workbench keeps three questions separate: what legal claim is held, what market move is being modelled, and whether liquidation or redemption can actually complete. A numerical haircut cannot cure missing legal or operational evidence.

## Data contract for a real study

A study should publish or reference instrument identifiers, issuer and wrapper terms, venue and oracle timestamps, time zone, corporate-action adjustments, executable depth, fees, redemption cutoff and completion time, stale-feed rules, exclusions and missing observations. Raw licensed data need not be redistributed, but transformation code and derived non-infringing results should be reproducible.

## Output interpretation

| Output | Meaning | Does not mean |
|---|---|---|
| Scenario band | Modelled positive price interval for declared horizons | Statistical confidence without validated assumptions |
| Composite haircut | Mechanical composition of supplied discounts | Recommended prudential risk weight |
| Evidence state | Pass, fail or unknown under caller rules | Legal opinion or collateral approval |
| Walk-forward result | Threshold evaluated without the current observation | Representative performance across instruments or regimes |

## Acceptance gate

Before adding live integrations, one instrument must have a preregistered held-out period and complete provenance for price, depth, redemption and legal-claim inputs. At least three lending-risk practitioners must identify a decision changed by the evidence. Negative and null results remain publishable.

## Contact

Arifa Khan · frontierstack@proton.me
