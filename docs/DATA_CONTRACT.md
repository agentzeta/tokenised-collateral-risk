# Data contract before empirical use
Required: source URL, licence, acquisition timestamp, asset identifier, chain, venue, timezone-aware quote timestamps, bid/ask and size, stale-feed flags, corporate-action adjustments, redemption eligibility and cutoff calendar, fees and cash-leg instrument. Preserve raw data, transformation version and excluded rows. A last trade is not executable depth. A closed reference market does not imply the token has an observable fair value.

Metrics must declare measurement_type: STOCK, FLOW or COUNT; unit; period; observation_time; perimeter; source; verification status. Never divide daily repo turnover by outstanding token supply and call the ratio market share. DTC entitlements, fund shares and issuer-sponsored equity have different legal structures. A company's product pilot does not validate another venue's redemption availability.

No real dataset accompanies this release. Synthetic demonstrations validate code paths only. The IID scenario is not a weekend-gap estimator or a recommended collateral haircut. The workbench does not fit capital requirements, quantify insurance coverage or approve a legal claim.
