"""Single-source structured content for the Policy Briefs Hub-and-Spoke Series."""

SITE = {
    "author": "Michael Paulauski",
    "date": "November 15, 2026",
    "date_upper": "NOVEMBER 15, 2026",
    "base_url": "https://mike10010100.github.io/policy-briefs",
    "repo_url": "https://github.com/mike10010100/policy-briefs",
}

LEGACY_HASH_REDIRECTS = {
    "#bluf": "./ai-governance/#bluf",
    "#data-centers": "./ai-governance/#data-centers",
    "#compute-antitrust": "./ai-governance/#compute-antitrust",
    "#civil-liberties-justice": "./ai-governance/#civil-liberties-justice",
    "#workers-taxes": "./ai-governance/#workers-taxes",
    "#deepfakes-fraud": "./ai-governance/#deepfakes-fraud",
    "#safety-youth-pace": "./ai-governance/#safety-youth-pace",
    "#trade-offs": "./ai-governance/#trade-offs",
    "#references": "./ai-governance/#references",
    "#glossary": "./ai-governance/power-water/#glossary",
}

LEGACY_TERM_REDIRECTS = {
    "#term-1": "compute-antitrust/#term-1",
    "#term-2": "compute-antitrust/#term-2",
    "#term-3": "compute-antitrust/#term-3",
    "#term-4": "compute-antitrust/#term-4",
    "#term-5": "deepfakes-creators/#term-2",
    "#term-6": "power-water/#term-1",
    "#term-7": "power-water/#term-2",
    "#term-8": "power-water/#term-3",
    "#term-9": "power-water/#term-4",
    "#term-10": "power-water/#term-5",
    "#term-11": "power-water/#term-6",
    "#term-12": "power-water/#term-7",
    "#term-13": "workers-taxes/#term-1",
    "#term-14": "workers-taxes/#term-2",
    "#term-15": "workers-taxes/#term-3",
    "#term-16": "civil-liberties/#term-1",
    "#term-17": "civil-liberties/#term-2",
    "#term-18": "civil-liberties/#term-5",
}

SPOKES = [
    {
        "num": "01",
        "code": "Brief 2026-01A",
        "slug": "power-water",
        "hub_section_id": "data-centers",
        "nav_label": "Power & Water",
        "short_toc": "Power, water & air",
        "title": "Clean power, water, and air rules for hyperscale data centers",
        "hub_kicker": "Pillar 01 · Clean Power, Water & Air",
        "hub_heading": "1. Make hyperscale data centers fund clean power and water up front",
        "read_time": "5 min read",
        "md_filename": "power-water-brief.md",
        "pdf_filename": "power-water-brief.pdf",
        "og_filename": "og-spoke-01.png",
        "og_eyebrow": "Brief 2026-01A · Michael Paulauski · November 2026",
        "og_pills": [
            "100% Cost-Causation Tariffs",
            "0.25%-1% Peak Curtailment",
            "Zero/Low-Water Cooling Rules",
            "Clean Air Loophole Closures",
        ],
        "meta_description": (
            "Federal and state utility rules making hyperscale data centers fund 100% of grid upgrades, "
            "earn fast-track queues via rising hourly-matched clean power and peak curtailment, end drinking-water subsidies, "
            "and close gas-turbine air permitting loopholes."
        ),
        "og_description": (
            "100% cost-causation grid tariffs, 76-126 GW of system-wide headroom via clean peak curtailment, "
            "zero/low-evaporation cooling rules, and closing Subpart KKKKa and nonroad turbine loopholes."
        ),
        "metrics": [
            {
                "figure": "$9B+",
                "label": "Data-center capacity cost added to the 2025/2026 PJM wholesale auction (existing and forecast load).",
                "cite": "PJM Independent Market Monitor (Monitoring Analytics)",
            },
            {
                "figure": "76-126 GW",
                "label": "System-wide U.S. grid headroom modeled for 0.25%-1% peak load curtailment.",
                "cite": "Norris et al., Duke Nicholas Institute (Feb. 2025)",
            },
            {
                "figure": "$40B-$150B",
                "label": "Ten-year U.S. capital, operating, and fuel savings (flexing deferrable load across up to 50% of operating hours).",
                "cite": "Ross & Ewing, Duke Nicholas Institute (Feb. 2026)",
            },
            {
                "figure": "1M-5M gal/day",
                "label": "Peak daily evaporative potable draw by an unretrofitted hyperscale facility in dry basins.",
                "cite": "Water Foundation; Brookings Institution",
            },
        ],
        "bluf_paragraphs": [
            (
                "Across the [[term-1|PJM grid]] spanning 13 states and Washington, D.C., PJM's Independent Market Monitor "
                "calculates that existing and forecast data-center load added $9.33 billion to the 2025/2026 wholesale capacity "
                "auction, while U.S. Department of Energy resource-adequacy and FERC RM26-4 large-load filings warn that rapid "
                "load growth is colliding with plant retirements and driving up household electric bills. Meanwhile, single "
                "dry-basin campuses pull millions of gallons of municipal water daily or run trailer-mounted gas turbines "
                "outside major-source air permits."
            ),
            (
                "Federal and state policy should enforce strict cost causation: require large facilities to fund "
                "grid upgrades up front, unlock clean [[term-3|interconnection queues|Interconnection queues|The multi-year engineering waitlist new power projects and large loads face before plugging into transmission or distribution grids.]] "
                "through modest peak flexibility and surplus-capacity reuse, condition federal water and energy aid on "
                "zero- or low-evaporation cooling and drought protections, and close data-center turbine air loopholes."
            ),
        ],
        "sections": [
            {
                "id": "grid-cost-causation",
                "toc_num": "01",
                "kicker": "Section 01 · Transmission & Capacity Rates",
                "toc_label": "Cost-causation tariffs",
                "heading": "1. Require 100% cost-causation tariffs with minimum-term collateral",
                "paragraphs": [
                    (
                        "Through [[term-2|FERC|FERC (Federal Energy Regulatory Commission)|The independent federal agency that regulates interstate electricity transmission and wholesale power markets, while state public utility commissions regulate retail rates.]] "
                        "wholesale transmission and capacity rules, Department of Energy grid-grant conditions, and state public "
                        "utility commission rate standards, policymakers should require "
                        "[[term-2|100% cost-causation tariffs|100% cost-causation tariffs|A wholesale and retail rate rule requiring a giant new electricity user, such as a hyperscale data center, to pay the full cost of the grid upgrades and dedicated supply capacity it triggers so wholesale clearing prices and residential bills do not rise.]] "
                        "paired with minimum-term financial collateral for hyperscale loads (such as facilities or "
                        "campuses over 20 megawatts, aggregated across phased buildings, co-located tenants, and "
                        "behind-the-meter pairings)."
                    ),
                    (
                        "Mandatory collateral ensures residential customers and small businesses never subsidize Big Tech "
                        "substation buildouts or inherit stranded grid debt if a speculative project cancels, consolidates "
                        "workloads elsewhere, or misses load forecasts."
                    ),
                ],
            },
            {
                "id": "clean-interconnection",
                "toc_num": "02",
                "kicker": "Section 02 · Clean Power, Curtailment & Reconductoring",
                "toc_label": "Clean queues and flexibility",
                "heading": "2. Pair clean-power interconnection priority with peak load curtailment",
                "paragraphs": [
                    (
                        "Congress should empower FERC, ERCOT/non-RTO regulators, and state utility commissions to reserve "
                        "fast-track [[term-3|interconnection queues|Interconnection queues|The multi-year engineering waitlist new power projects and large loads face before plugging into transmission or distribution grids.]] "
                        "for large facilities that bring new, deliverable clean generation or interim clean-capacity bridge "
                        "contracts on a rising hourly-matched schedule (using near-term solar and battery storage while "
                        "scaling [[term-6|enhanced geothermal]] and nuclear) and agree to trim non-urgent runs, shift "
                        "regional workloads, or draw clean on-site storage without running diesel or fossil-methane backup "
                        "by 0.25% to 1% of annual electricity use (mostly partial drawdowns across roughly 85 to 366 peak "
                        "grid-stress hours a year, equal to 22 to 88 full-load hours)."
                    ),
                    (
                        "Companion 2025 and 2026 studies from Duke University's Nicholas Institute find that curtailing "
                        "grid withdrawals during those peak hours unlocks 76 to 126 gigawatts of system-wide headroom "
                        "across major U.S. balancing authorities (where local transmission can deliver it, achieved via "
                        "workload shifting or clean storage instead of the fossil backup generators modeled in baseline "
                        "cases), while shifting deferrable workloads across up to 50% of annual operating hours cuts U.S. "
                        "power-system capital, operating, and fuel costs by $40 billion to $150 billion over ten years "
                        "(enforced via utility-metered [[term-4|peak curtailment]] telemetry and collateral clawbacks)."
                    ),
                    (
                        "Congress should also authorize FERC to speed up advanced transmission "
                        "[[term-5|reconductoring|Advanced reconductoring|Replacing aging steel-core wires on existing transmission towers with composite-core conductors that carry roughly twice as much power without multi-year land acquisition for new corridors.]] "
                        "and dynamic line ratings on existing corridors, and prioritize non-emitting generation and storage "
                        "interconnections that reuse spare hookup capacity at operating plants under "
                        "[[term-3|Order 845|FERC Order 845 and generator replacement|FERC Order 845 (surplus interconnection) lets new clean generation or batteries share unused injection capacity at an operating power plant, while generator-replacement rules let new projects reuse the existing hookup when an older plant retires.]] "
                        "or retiring fossil sites under a nationwide generator-replacement rule opened to third-party clean "
                        "projects if incumbents delay."
                    ),
                ],
            },
            {
                "id": "water-air-loopholes",
                "toc_num": "03",
                "kicker": "Section 03 · Water Conservation & Air Permitting",
                "toc_label": "Water and turbine loopholes",
                "heading": "3. Condition federal water funds and close methane-turbine air loopholes",
                "paragraphs": [
                    (
                        "On water, Water Foundation and Brookings analyses show that a single hyperscale facility can draw "
                        "1 million to 5 million gallons of treated water a day in dry basins. Because federal agencies "
                        "cannot set municipal water rates directly, Congress should condition future EPA State Revolving Fund "
                        "and Bureau of Reclamation water-project grants, while the executive branch conditions discretionary "
                        "DOE loans and facilities serving federal cloud contracts, on ending subsidized bulk potable water "
                        "discounts for large data centers, paired with state drought permitting and industrial groundwater caps."
                    ),
                    (
                        "Those conditions should require zero-evaporation "
                        "[[term-7|closed-loop|Closed-loop cooling|Sealed heat-exchange cooling systems that recirculate fluid without evaporating municipal water, paired with on-site battery storage so hot-afternoon chiller power draw does not strain peak grids.]], "
                        "dry-rated [[term-7|hybrid adiabatic|Hybrid adiabatic cooling|Dry-cooler systems that run without water most of the year and switch off potable misting during declared droughts, cutting annual water draw sharply compared with open cooling towers.]], "
                        "or return-flow-safe [[term-7|reclaimed municipal wastewater|Reclaimed municipal wastewater|Treated municipal wastewater piped to industrial facilities for non-potable cooling without depleting downstream return flows or local drinking water.]] "
                        "cooling in water-stressed basins, with automatic drought shutoffs on any potable draw."
                    ),
                    (
                        "On air pollution, Congress and the EPA should close loopholes for turbines powering fixed data centers "
                        "by repealing the 2026 Subpart KKKKa 24-month temporary-turbine (25 ppm NOx) and <=45% capacity-factor "
                        "SCR exemptions while requiring SCR-grade controls on aggregated <=850 MMBtu/h modular turbine banks, "
                        "blocking EPA's proposed Nonroad Combustion Turbines Rule (RIN 2060-AX08) and barring "
                        "[[term-8|nonroad-engine claims|Methane-turbine permitting loopholes|Fixed data centers have avoided Title I major-source PSD controls and SCR limits by claiming Clean Air Act nonroad-engine status (which RIN 2060-AX08 would widen) or using Subpart KKKKa's 24-month temporary, <=45% capacity-factor, and <=850 MMBtu/h NSPS exemptions.]], "
                        "aggregating co-located turbines across PSD, Title V, and NSPS limits, codifying *Michigan v. DOE* "
                        "against Federal Power Act Section 202(c) retirement overrides and non-blackout 50-hour backup-generator "
                        "waivers, and statutorily barring Clean Air Act Section 110(f) and Section 112(i)(4) waivers for "
                        "commercial data centers or fossil plants dedicated to serving them. That ends the unpermitted turbine "
                        "and emergency fossil practices documented in NAACP, Southern Environmental Law Center, and Earthjustice "
                        "filings in South Memphis, Southaven, Mississippi, and federal grid dockets."
                    ),
                ],
            },
        ],
        "tradeoffs": [
            {
                "eyebrow": "01 · Permitting Scope & Community Safeguards",
                "body": (
                    "Fast-tracking clean energy infrastructure can fracture center-left coalitions if permitting bills "
                    "sweep too broadly, as *Time* documented during the 2025 and 2026 permitting battles. Statutory "
                    "fast-tracks must stay tightly scoped to interregional transmission timelines, reconductoring, "
                    "dynamic line ratings, geothermal exploration, and battery or zero-carbon generation on low-conflict "
                    "or remediated sites, while preserving Tribal consultation and cumulative fenceline safeguards "
                    "everywhere and never granting fast-tracks or weaker NEPA and Clean Air Act enforcement to fossil "
                    "projects, as demanded by the Sierra Club and frontline community groups."
                ),
            }
        ],
        "references": [
            (
                "Tyler H. Norris et al., *Rethinking Load Growth: Assessing the Potential for Integration of Large Flexible "
                "Loads in US Power Systems* (Feb. 2025), and Martin T. Ross and Jackson Ewing, *Data Centers and Generation "
                "Capacity over the Next Decade: Potential Benefits of Flexibility* (Feb. 2026), Duke University Nicholas Institute"
            ),
            (
                "PJM Interconnection Independent Market Monitor (Monitoring Analytics) 2025/2026 BRA analysis & U.S. "
                "Department of Energy resource-adequacy and FERC RM26-4 large-load docket filings (2025-2026)"
            ),
            (
                "Water Foundation & Brookings Institution analyses of hyperscale data-center municipal water demand (2025-2026); "
                "NAACP, Southern Environmental Law Center, and Earthjustice air-permitting filings (South Memphis, TN; Southaven, MS)"
            ),
            (
                "U.S. EPA Standards of Performance for Stationary Combustion Turbines (40 C.F.R. Part 60 Subpart KKKKa, 91 FR 1910, "
                "Jan. 2026), proposed Nonroad Combustion Turbines Rule (RIN 2060-AX08), and *Michigan v. DOE* Federal Power Act "
                "Section 202(c) litigation (2026)"
            ),
        ],
        "glossary": [
            {
                "id": "term-1",
                "cat": "grid",
                "dt": "PJM grid and wholesale capacity auctions",
                "dd": (
                    "PJM Interconnection is America's largest regional grid operator, managing wholesale electricity across "
                    "13 Mid-Atlantic and Midwest states plus Washington, D.C. Its capacity auctions pay power plants in advance "
                    "to guarantee enough supply during future peak demand; existing and forecast data-center demand has driven "
                    "those auction prices sharply higher on household bills."
                ),
            },
            {
                "id": "term-2",
                "cat": "grid",
                "dt": "FERC, state utility commissions, and 100% cost-causation tariffs",
                "dd": (
                    "FERC (the Federal Energy Regulatory Commission) regulates interstate electricity transmission and wholesale "
                    "power markets, while state public utility commissions set retail electricity rates. A 100% cost-causation "
                    "tariff is a wholesale and retail rate rule requiring a giant new electricity user, such as a hyperscale "
                    "data center, to pay the full cost of the grid upgrades and dedicated supply capacity it triggers so "
                    "wholesale clearing prices and residential bills do not rise."
                ),
            },
            {
                "id": "term-3",
                "cat": "grid",
                "dt": "Interconnection queues, Order 845, and generator replacement",
                "dd": (
                    "The interconnection queue is the multi-year engineering waitlist new power projects and large loads face "
                    "before plugging into transmission or distribution grids. FERC Order 845 (\"surplus interconnection\") lets "
                    "new clean generation or batteries share unused injection capacity at an operating power plant, while "
                    "generator-replacement rules let new projects reuse the existing grid hookup when an older plant retires; "
                    "both are currently fuel-neutral rules that Congress and FERC can pair with clean-power priority and a "
                    "nationwide competitive replacement standard at operating or retiring fossil sites."
                ),
            },
            {
                "id": "term-4",
                "cat": "grid",
                "dt": "Peak load curtailment",
                "dd": (
                    "A binding grid agreement where a data center trims non-urgent computing jobs, shifts regional workloads, "
                    "or draws clean on-site battery storage (without running diesel or fossil-methane backup generators) during "
                    "the grid's highest-stress summer and winter hours so utilities do not have to build billions of dollars in "
                    "extra fossil-fuel peaker plants."
                ),
            },
            {
                "id": "term-5",
                "cat": "grid",
                "dt": "Advanced reconductoring and dynamic line ratings",
                "dd": (
                    "Advanced reconductoring replaces old steel-core wires on existing transmission towers with modern "
                    "composite-core cables that carry roughly twice as much electricity without multi-year land fights for new "
                    "towers. Dynamic line ratings use real-time wind and temperature sensors so grid operators can safely send "
                    "more power through existing wires on cool or breezy days."
                ),
            },
            {
                "id": "term-6",
                "cat": "grid",
                "dt": "Enhanced geothermal",
                "dd": (
                    "Clean baseload energy that uses modern directional rock-drilling techniques to tap natural heat miles "
                    "underground and generate steady 24/7 carbon-free electricity with a small land footprint under strict "
                    "induced-seismicity and groundwater-casing rules."
                ),
            },
            {
                "id": "term-7",
                "cat": "water",
                "dt": "Closed-loop, hybrid adiabatic, and reclaimed-water cooling",
                "dd": (
                    "Closed-loop chillers recirculate fluid in sealed heat exchangers with zero evaporative water loss "
                    "(paired with on-site storage so higher hot-afternoon power draw does not strain peak grids), while dry-rated "
                    "hybrid adiabatic systems run without water most of the year and shut off potable misting during droughts. "
                    "Reclaimed (recycled) water is treated municipal wastewater piped to industrial campuses for non-potable "
                    "cooling without depleting downstream return flows or local drinking water."
                ),
            },
            {
                "id": "term-8",
                "cat": "water",
                "dt": "Methane-turbine permitting loopholes (Subpart KKKKa and nonroad claims)",
                "dd": (
                    "Fixed data centers have avoided Title I major-source PSD controls and SCR limits by claiming Clean Air Act "
                    "nonroad-engine status meant for movable machinery (which EPA's RIN 2060-AX08 proposal would widen) or using "
                    "EPA's January 2026 Subpart KKKKa NSPS rule (91 FR 1910), which exempts 24-month temporary units, large "
                    "turbines at <=45% capacity factor, and all modular turbines <=850 MMBtu/h from SCR controls."
                ),
            },
        ],
        "glossary_groups": [
            ("grid", "Power grid and interconnection"),
            ("water", "Water cooling and air permitting"),
        ],
    },
    {
        "num": "02",
        "code": "Brief 2026-01B",
        "slug": "compute-antitrust",
        "hub_section_id": "compute-antitrust",
        "nav_label": "Compute & Antitrust",
        "short_toc": "Compute & antitrust",
        "title": "Public compute, open-weight models, and algorithmic antitrust",
        "hub_kicker": "Pillar 02 · Public Compute & Antitrust",
        "hub_heading": "2. Break Big Tech compute bottlenecks and ban algorithmic price-fixing",
        "read_time": "4 min read",
        "md_filename": "compute-antitrust-brief.md",
        "pdf_filename": "compute-antitrust-brief.pdf",
        "og_filename": "og-spoke-02.png",
        "og_eyebrow": "Brief 2026-01B · Michael Paulauski · November 2026",
        "og_pills": [
            "CREATE AI Act & NAIRR",
            "Sub-Tripwire Open-Weight Competition",
            "Cloud-Tying & Acqui-Hire Enforcement",
            "No Algorithmic Price-Fixing",
        ],
        "meta_description": (
            "Breaking cloud-compute concentration via public NAIRR infrastructure and the CREATE AI Act, protecting "
            "sub-tripwire open-weight AI models, blocking reverse acqui-hires and cloud tying, and banning shared "
            "algorithmic price-fixing."
        ),
        "og_description": (
            "Bipartisan CREATE AI Act public compute, sub-tripwire open-weight competition, antitrust enforcement against "
            "cloud tying and acqui-hires, and banning shared algorithmic price-fixing."
        ),
        "metrics": [
            {
                "figure": "2.7% / 3.3%",
                "label": "March 2026 LMArena U.S.-China top-model gap vs. closed-to-open-weight gap.",
                "cite": "Stanford HAI AI Index (2026)",
            },
            {
                "figure": "$35M -> $2.6B",
                "label": "5-yr NSF NAIRR-OC award vs. 6-yr NAIRR Task Force public-compute funding target.",
                "cite": "NSF Award #2616251 (Sept. 2026); NAIRR Task Force",
            },
        ],
        "bluf_paragraphs": [
            (
                "Leaving frontier AI in the hands of four or five cloud conglomerates concentrates too much economic and "
                "political power while stifling independent researchers, hospitals, and startups. At the same time, "
                "Stanford AI Index, CSIS, and Lowy Institute tracking shows that despite U.S. chip export restrictions, "
                "top U.S.-China frontier gaps narrowed to 2.7% on LMArena by March 2026 while [[term-2|open-weight]] "
                "releases from labs such as DeepSeek and Alibaba sit within 3.3% of closed leaders and drive wide global "
                "adoption."
            ),
            (
                "Federal competition policy should expand public compute infrastructure, protect open-weight AI deployment "
                "on local hardware below catastrophic bio-cyber boundaries, police Big Tech cloud-compute tying and "
                "disguised mergers, and outlaw shared pricing algorithms that coordinate rents and consumer prices."
            ),
        ],
        "sections": [
            {
                "id": "public-compute-open-weights",
                "toc_num": "01",
                "kicker": "Section 01 · Public Infrastructure & Open Weights",
                "toc_label": "NAIRR and open weights",
                "heading": "1. Fund permanent NAIRR public compute and keep open-weight models legal",
                "paragraphs": [
                    (
                        "Building on the National Science Foundation's September 2026 $35 million launch of the "
                        "[[term-3|NAIRR]] Operations Center (coordinating interagency and Department of Energy partner labs), "
                        "Congress should pass the bipartisan CREATE AI Act and appropriate the full $2.6 billion six-year "
                        "NAIRR Task Force target for publicly owned supercomputing at national labs and universities alongside "
                        "vendor-neutral commercial cloud vouchers conditioned on zero operational egress fees and workload "
                        "portability."
                    ),
                    (
                        "Direct public appropriations (beyond H.R. 2385 and S. 4441's reliance on private cloud donations) "
                        "guarantee that academic researchers, teaching hospitals, civic institutions, and independent startups "
                        "receive durable pre-competitive R&D, open-science training, and public-interest validation capacity "
                        "without relying on revocable, lock-in Big Tech cloud credits."
                    ),
                    (
                        "Federal policy should also protect open-weight AI distribution below Pillar 6's narrow catastrophic "
                        "bio-cyber tripwires (Brief 2026-01F) from compute licensing bans, paired with NSTM-6 gene-synthesis "
                        "screening and cyber-hardening, so smaller firms, regional hospitals, and municipal institutions can "
                        "inspect and run [[term-1|AI agents]] on local or domestic servers without paying permanent rent or "
                        "ceding sensitive data to closed APIs."
                    ),
                ],
            },
            {
                "id": "antitrust-collusion",
                "toc_num": "02",
                "kicker": "Section 02 · Competition Enforcement & Price-Fixing",
                "toc_label": "Cloud tying and price-fixing",
                "heading": "2. Police cloud tying, disguised acqui-hires, and algorithmic collusion",
                "paragraphs": [
                    (
                        "On antitrust, the FTC and DOJ should block dominant-provider cloud-compute tying agreements and "
                        "discriminatory accelerator allocation bottlenecks, while Congress modernizes the Hart-Scott-Rodino "
                        "Act (15 U.S.C. Section 18a, beyond the legacy filing rules restored after the February 2026 vacatur "
                        "in *Chamber of Commerce v. FTC*) so dominant-platform [[term-4|\"acqui-hire\"]] deals pairing mass "
                        "technical-talent absorption and investor payouts with exclusive or non-exclusive IP licenses or minority "
                        "stakes trigger mandatory premerger review on combined deal value."
                    ),
                    (
                        "Closing the 12-month aged-data training loophole left in DOJ's May 2026 *RealPage* consent judgment "
                        "(and complementing broader state statutes like California's AB 325), Congress should pass a targeted "
                        "Preventing Algorithmic Collusion Act (modeled on S. 232) to outlaw [[term-5|shared pricing algorithms]] "
                        "that pool or train model weights on current or historical nonpublic competitor data, or facilitate "
                        "agreement or coercion to align competitor prices across rival firms."
                    ),
                    (
                        "To avoid interfering with lawful business analytics or commercial speech (*RealPage, Inc. v. James*), "
                        "the statute should explicitly spare in-house or strictly tenant-isolated single-merchant pricing and "
                        "inventory software whose model weights and outputs rely solely on a firm's own operational data and "
                        "public market prices without cross-competitor price coordination."
                    ),
                ],
            },
        ],
        "tradeoffs": [
            {
                "eyebrow": "02 · Open Innovation vs. Oligopoly Capture",
                "body": (
                    "Restrictive model-licensing schemes sold under the banner of safety tend to entrench the largest cloud "
                    "incumbents while pushing open development toward foreign labs. Pairing appropriated public compute under "
                    "NAIRR with licensing-free open-weight distribution below narrow Pillar 6 catastrophic tripwires (paired "
                    "with NSTM-6 DNA screening and cyber-hardening) preserves domestic competition and targets real concentration "
                    "and collusion risks instead of open code."
                ),
            }
        ],
        "references": [
            (
                "Stanford HAI, *AI Index Report* (2025-2026); CSIS and Lowy Institute assessments of global open-weight "
                "AI adoption and U.S.-China frontier capability gaps (2025-2026)"
            ),
            (
                "National Science Foundation Award #2616251 ($35M NAIRR Operations Center, Sept. 2026); NAIRR Task Force "
                "$2.6B six-year implementation roadmap; bipartisan CREATE AI Act (H.R. 2385 / S. 4441)"
            ),
            (
                "U.S. Department of Justice *United States v. RealPage* Final Judgment (May 2026), *RealPage, Inc. v. James* "
                "(S.D.N.Y. Sept. 2026), S. 232, and California AB 325; FTC Section 6(b) cloud-AI partnership study, acqui-hire "
                "inquiries, and *Chamber of Commerce v. FTC* HSR litigation (2024-2026)"
            ),
        ],
        "glossary": [
            {
                "id": "term-1",
                "cat": "compute",
                "dt": "AI agents (\"agentic\" AI)",
                "dd": (
                    "AI agents are software systems that go beyond answering single chat prompts to plan and execute "
                    "multi-step tasks across external software tools, databases, and enterprise workflows, such as organizing "
                    "hospital records, writing code, or triaging customer tickets, where unverified actions can compound "
                    "across connected systems."
                ),
            },
            {
                "id": "term-2",
                "cat": "compute",
                "dt": "Open-weight models vs. closed APIs",
                "dd": (
                    "An open-weight model releases its trained numerical parameters (\"weights\") publicly so universities, "
                    "hospitals, and smaller firms can download and run the software on their own servers or local hardware, "
                    "subject to Pillar 6's narrow catastrophic bio-cyber boundaries. Closed APIs keep the model locked on a "
                    "tech company's servers and charge customers ongoing fees for access."
                ),
            },
            {
                "id": "term-3",
                "cat": "compute",
                "dt": "NAIRR public compute and the CREATE AI Act",
                "dd": (
                    "NAIRR (the National Artificial Intelligence Research Resource) is an NSF-led federal public-compute "
                    "initiative (coordinating interagency and DOE partner labs) that launched its $35 million Operations Center "
                    "in September 2026; the bipartisan CREATE AI Act permanently authorizes NAIRR, requiring dedicated multi-year "
                    "appropriations (targeting the $2.6 billion Task Force benchmark) beyond voluntary private cloud donations."
                ),
            },
            {
                "id": "term-4",
                "cat": "antitrust",
                "dt": "\"Acqui-hires\" and HSR premerger review",
                "dd": (
                    "A deal structure (often called a reverse acqui-hire) where a dominant platform hires away a startup's "
                    "founders and core technical team while using exclusive or non-exclusive IP licenses, minority stakes, and "
                    "investor payoffs to absorb effective control without triggering Hart-Scott-Rodino (15 U.S.C. Section 18a) "
                    "premerger reporting thresholds."
                ),
            },
            {
                "id": "term-5",
                "cat": "antitrust",
                "dt": "Algorithmic collusion vs. independent pricing tools",
                "dd": (
                    "Algorithmic collusion occurs when competing landlords or businesses feed or train shared third-party "
                    "pricing software or pre-trained weights on current or historical nonpublic pricing, occupancy, or supply "
                    "data, or use shared software to facilitate price alignment or coercion. Independent in-house or strictly "
                    "tenant-isolated tools analyze only public market prices and a firm's own internal data without cross-competitor "
                    "alignment."
                ),
            },
        ],
        "glossary_groups": [
            ("compute", "Models and public compute"),
            ("antitrust", "Antitrust and pricing rules"),
        ],
    },
    {
        "num": "03",
        "code": "Brief 2026-01C",
        "slug": "civil-liberties",
        "hub_section_id": "civil-liberties-justice",
        "nav_label": "Civil Liberties",
        "short_toc": "Rights, courts & health",
        "title": "Statutory civil-liberties, courtroom, and patient-care guardrails",
        "seo_title": "Civil liberties, courts & health AI rules",
        "hub_kicker": "Pillar 03 · Civil Liberties, Courts & Health Care",
        "hub_heading": "3. Set statutory civil-liberties, courtroom, and patient-care guardrails while expanding indigent defense and vetted legal-aid tools",
        "read_time": "5 min read",
        "md_filename": "civil-liberties-brief.md",
        "pdf_filename": "civil-liberties-brief.pdf",
        "og_filename": "og-spoke-03.png",
        "og_eyebrow": "Brief 2026-01C · Michael Paulauski · November 2026",
        "og_pills": [
            "Human Offensive Command (Point Defense Kept)",
            "Warrants for Dragnets & Data Brokers",
            "Indigent Defense & AI Evidence Rules",
            "Specialist Clinical Review on Denials",
        ],
        "meta_description": (
            "Binding human-control rules on offensive lethal strikes (preserving point defense) and nuclear launch, warrant "
            "requirements for biometric dragnets and broker data buys, expanded legal aid alongside black-box sentencing "
            "and benefits bans, and relevant-specialty clinical review on health denials."
        ),
        "og_description": (
            "Statutory offensive-command and nuclear control lines (preserving point defense), warrant rules for biometric "
            "dragnets and data brokers, indigent defense and Oct. 2026 Rule 707/901(c) evidence rules, and specialist "
            "clinical review on health denials."
        ),
        "metrics": [
            {
                "figure": "92%",
                "label": "Low-income Americans' substantial civil legal problems receiving inadequate or no legal help.",
                "cite": "Legal Services Corporation Justice Gap Report (2022)",
            },
            {
                "figure": "6 States",
                "label": "States in CMS's WISeR pilot testing private AI review on targeted Original Medicare services.",
                "cite": "Centers for Medicare & Medicaid Services (2026)",
            },
        ],
        "bluf_paragraphs": [
            (
                "As the 2026 Pentagon vendor dispute analyzed by Just Security and the Electronic Frontier Foundation showed, "
                "constitutional and human-rights boundaries cannot rest on private contract standoffs between one AI lab "
                "and defense officials. Meanwhile, black-box algorithms are increasingly shaping policing, public benefits, "
                "bail, and health-insurance coverage while low-income Americans face a severe shortage of human legal counsel."
            ),
            (
                "Congress should enact bright-line statutory rules governing defense autonomy and domestic surveillance, "
                "separate vetted citizen legal-aid access from coercive state scoring, and stop health insurers and Medicare "
                "contractors from using algorithms to ration care."
            ),
        ],
        "sections": [
            {
                "id": "defense-surveillance",
                "toc_num": "01",
                "kicker": "Section 01 · Defense Authority & Fourth Amendment Limits",
                "toc_label": "Warfighting and surveillance",
                "heading": "1. Codify human offensive lethal command and close surveillance loopholes",
                "paragraphs": [
                    (
                        "Congress should enact permanent statutory and defense-appropriations prohibitions requiring meaningful "
                        "human verification and command authorization over lethal or dual-use target selection and offensive "
                        "strikes (barring automated kill-list rubber-stamping while preserving point-defense counter-munitions "
                        "against incoming projectiles and unmanned threats), alongside a binding statutory ban on autonomous "
                        "AI in nuclear warning validation, command, control, and launch decisions."
                    ),
                    (
                        "For domestic policing and intelligence, Congress should require judicial warrants or crime-specific "
                        "probable-cause orders (with 48-hour retroactive exigency filings and statutory suppression remedies) "
                        "for government one-to-many biometric searches and public or vendor-networked camera/ALPR dragnets, and "
                        "enact the Fourth Amendment Is Not For Sale Act to close the commercial [[term-2|data-broker loophole]] "
                        "for U.S.-person location and browsing records (including indirect vendor or fusion-center queries) "
                        "documented by the ACLU and GAO."
                    ),
                ],
            },
            {
                "id": "courts-legal-aid",
                "toc_num": "02",
                "kicker": "Section 02 · Courts, Public Defense & Benefits Due Process",
                "toc_label": "Legal aid, courts, and benefits",
                "heading": "2. Fund indigent defense and audited legal aid while barring black-box scoring",
                "paragraphs": [
                    (
                        "Inside the justice system, policy should separate citizen access from institutional coercion. The Legal "
                        "Services Corporation's Justice Gap Report finds that 92% of low-income Americans' substantial civil "
                        "legal problems receive inadequate or no legal help. Alongside expanded funding to hire human legal-aid "
                        "attorneys and public defenders, Congress should expand Legal Services Corporation and State Justice "
                        "Institute technology grants for zero-retention, confidentiality-protected, vetted civil tools, like "
                        "those piloted at Stanford's Legal Design Lab, helping low-income tenants and veterans with evictions, "
                        "debt, and benefits claims."
                    ),
                    (
                        "Because federal law generally bars LSC from criminal cases, Congress should pair civil legal-aid "
                        "funding with ring-fenced Department of Justice [[term-1|Byrne JAG]] public-defender grants and federal "
                        "Judiciary Defender Services funding so overworked defense lawyers can use zero-retention, "
                        "privilege-protected, audited AI to review criminal discovery files."
                    ),
                    (
                        "At the same time, federal statute should require individualized human findings and explainable criteria "
                        "in federal sentencing and federally funded benefits determinations (including Medicaid, SNAP, and "
                        "veterans' benefits), while conditioning non-defender state Byrne JAG funds (exempting ring-fenced "
                        "public-defender grants) on barring proprietary or unvalidated risk scores from justifying pre-trial "
                        "detention, bail, or harsher sentences. Following its May 2026 withdrawal and October 2026 Boston review, "
                        "the Judicial Conference Advisory Committee on Evidence Rules (with congressional oversight under the "
                        "Rules Enabling Act) should finalize revised [[term-3|Rule 707]] reliability standards (including defense "
                        "protective-order access to validation data) and Rule 901(c) deepfake rules that exempt routine phone "
                        "processing and preserve lay bystander authentication without shifting burdens onto indigent litigants."
                    ),
                ],
            },
            {
                "id": "health-care-denials",
                "toc_num": "03",
                "kicker": "Section 03 · Health Insurance & Patient Care",
                "toc_label": "Prior authorization and WISeR",
                "heading": "3. Ban unreviewed algorithmic health denials and vendor denial bounties",
                "paragraphs": [
                    (
                        "Following federal lawsuits over Medicare Advantage prior-authorization algorithms and the unanimous "
                        "June 2026 House Appropriations Committee voice vote to defund Original Medicare's six-state "
                        "[[term-5|WISeR]] pilot, Congress should permanently halt WISeR and direct HHS, the Department of "
                        "Labor, and OPM (with Treasury for tax-qualified plans) to set an enforceable patient-review standard "
                        "across public and private coverage."
                    ),
                    (
                        "Federal statute and agency rules should prohibit Medicare Advantage, Medicaid fee-for-service and "
                        "managed-care plans, federal Medicare contractors, Federal Employees Health Benefits plans, TRICARE, "
                        "ERISA group health plans, and commercial insurers under the Public Health Service Act from delaying, "
                        "downgrading, or denying medical necessity or cutting off post-acute care by algorithm without documented, "
                        "individualized review of the patient record by a relevant-specialty physician or scope-matched qualified "
                        "clinician (while permitting automated fast-track approvals)."
                    ),
                    (
                        "Rules should equally ban denial bounties, utilization quotas, and batch rubber-stamping for outside "
                        "contractors and in-house reviewers, and pair a federal statutory remedy with explicit non-preemption "
                        "carve-outs across ERISA Sections 502(a) and 514(b)(2)(B), Medicare Advantage (42 U.S.C. Section "
                        "1395w-26(b)(3)), and FEHBA (5 U.S.C. Section 8902(m)(1)) so preemption never shields unlawful "
                        "algorithmic care denials from state bad-faith accountability."
                    ),
                ],
            },
        ],
        "tradeoffs": [
            {
                "eyebrow": "03 · Courtroom Access vs. Hallucination Risk",
                "body": (
                    "State court administrators and the National Center for State Courts warn that low-income litigants "
                    "rarely have a second lawyer to catch AI [[term-4|hallucinations]], which empirical tests by Stanford "
                    "researchers still find in commercial legal tools. Publicly funded legal-aid software must carry "
                    "mandatory independent accuracy audits, court-compatible, attorney-vetted template bounds for pro se "
                    "self-help tools, and human attorney sign-off on open-ended generative court briefs."
                ),
            }
        ],
        "references": [
            (
                "Just Security & Electronic Frontier Foundation analyses of 2026 Pentagon AI vendor disputes; FY2025 NDAA "
                "Section 1638 nuclear command-and-control provisions; ACLU & GAO reports on federal data-broker purchases"
            ),
            (
                "Legal Services Corporation, *The Justice Gap* (2022); Stanford RegLab legal-AI hallucination studies (*Magesh "
                "et al.*); Judicial Conference Evidence Rules Committee May 2026 Rule 707 withdrawal and Oct. 2026 Boston Rule 707 / 901(c) review"
            ),
            (
                "Centers for Medicare & Medicaid Services, WISeR six-state pilot documentation (2026), House Appropriations "
                "WISeR defunding action (June 2026), and *Lokken* / *Barrows* Medicare Advantage preemption litigation"
            ),
        ],
        "glossary": [
            {
                "id": "term-1",
                "cat": "law",
                "dt": "Byrne JAG and LSC legal-aid funding",
                "dd": (
                    "Byrne JAG is the primary Department of Justice grant program supporting state and local criminal-justice "
                    "systems (including indigent public defense), whereas the Legal Services Corporation (LSC) funds civil "
                    "legal aid for low-income households and is generally barred by federal statute from criminal cases."
                ),
            },
            {
                "id": "term-2",
                "cat": "law",
                "dt": "Commercial data-broker loophole",
                "dd": (
                    "The practice where intelligence agencies and police departments buy bulk phone-location, web-browsing, and "
                    "personal records from commercial data brokers on the open market to track Americans without getting a "
                    "Fourth Amendment court warrant."
                ),
            },
            {
                "id": "term-3",
                "cat": "law",
                "dt": "Daubert reliability, withdrawn Proposed Rule 707, and Rule 901(c)",
                "dd": (
                    "Daubert is the federal courtroom standard requiring expert technical evidence to prove reliable methods "
                    "before reaching a jury. Following its May 2026 withdrawal of Proposed Rule 707 and October 2026 Boston "
                    "symposium, the Judicial Conference Advisory Committee on Evidence Rules is developing updated machine-evidence "
                    "reliability standards alongside Rule 901(c) procedures for challenging suspected deepfakes."
                ),
            },
            {
                "id": "term-4",
                "cat": "law",
                "dt": "AI hallucinations in legal software",
                "dd": (
                    "Hallucinations are plausible-sounding false facts, invented citations, or misstated holdings produced "
                    "because generative AI predicts token patterns, a failure mode that persists even when legal tools "
                    "retrieve verified case records."
                ),
            },
            {
                "id": "term-5",
                "cat": "health",
                "dt": "Medicare Advantage prior authorization and WISeR",
                "dd": (
                    "Prior authorization requires insurer sign-off before a clinician's prescribed treatment or ongoing "
                    "post-acute care is covered. WISeR (Wasteful and Inappropriate Service Reduction) is CMS's 2026 six-state "
                    "pilot (AZ, NJ, OH, OK, TX, WA) introducing private AI prior-authorization contractors paid a share of "
                    "averted spending into traditional Original Medicare."
                ),
            },
        ],
        "glossary_groups": [
            ("law", "Surveillance, courts, and legal aid"),
            ("health", "Health insurance and Medicare"),
        ],
    },
    {
        "num": "04",
        "code": "Brief 2026-01D",
        "slug": "workers-taxes",
        "hub_section_id": "workers-taxes",
        "nav_label": "Workers & Taxes",
        "short_toc": "Workers, taxes & wages",
        "title": "Worker tax parity, workplace AI rules, and displacement insurance",
        "hub_kicker": "Pillar 04 · Worker Taxes, Bossware & Wage Insurance",
        "hub_heading": "4. Narrow the worker-capital tax gap, ban abusive \"bossware,\" and insure displaced workers",
        "read_time": "5 min read",
        "md_filename": "workers-taxes-brief.md",
        "pdf_filename": "workers-taxes-brief.pdf",
        "og_filename": "og-spoke-04.png",
        "og_eyebrow": "Brief 2026-01D · Michael Paulauski · November 2026",
        "og_pills": [
            "Bonus Depreciation Tax Parity",
            "No Bossware or Forced Arbitration",
            "Federal Wage Insurance",
            "90-Day WARN & Sectoral Training",
        ],
        "meta_description": (
            "Narrowing the tax wedge favoring software and equipment over human labor, outlawing abusive bossware quotas "
            "and workplace-AI forced arbitration waivers, requiring NLRA bargaining, and pairing 90-day WARN notice with "
            "50% wage-loss insurance and sectoral apprenticeships."
        ),
        "og_description": (
            "Narrowing the 25.5%-33.5% vs. ~5% labor-to-software-and-equipment tax gap, banning abusive bossware and "
            "workplace-AI arbitration waivers, enacting 50% wage-loss insurance, and modernizing WARN."
        ),
        "metrics": [
            {
                "figure": "25.5%-33.5% vs. ~5%",
                "label": "Effective U.S. tax rate on labor (up to 33.5% with phaseouts) vs. software and equipment under 100% bonus depreciation.",
                "cite": "Acemoglu, Manera & Restrepo, Brookings (2020)",
            },
            {
                "figure": "71% / 73%",
                "label": "Americans expecting AI to reduce total U.S. jobs over 20 years, peaking at 73% under age 30.",
                "cite": "Pew Research Center (2026)",
            },
            {
                "figure": "50% / $15k-$20k/yr",
                "label": "50% of wage drop replaced, capped at $15k-$20k/yr for up to two years (1+ yr tenure).",
                "cite": "Adapted from Hamilton Project / Brookings models",
            },
            {
                "figure": "90 Days",
                "label": "Upgraded federal WARN notice (100+ FTE firms) covering remote and rolling layoffs plus severance.",
                "cite": "Federal WARN Act Modernization Pillar",
            },
        ],
        "bluf_paragraphs": [
            (
                "Pew Research finds that 71% of Americans expect AI to reduce total U.S. jobs over the next two decades, "
                "with the share of adults under 30 expecting job cuts jumping from 61% in 2024 to 73% in 2026. Yet current "
                "U.S. tax law tilts employers toward replacing workers even when automation barely breaks even, while "
                "outdated WARN thresholds and expired Trade Adjustment Assistance leave displaced staff without transition income."
            ),
            (
                "Instead of unworkable 'robot taxes' or low-return classroom vouchers, federal policy should narrow the "
                "capital-vs-labor tax wedge, set hard workplace dignity and bargaining rights, and build standing "
                "wage-loss insurance and paid sectoral career paths."
            ),
        ],
        "sections": [
            {
                "id": "tax-parity",
                "toc_num": "01",
                "kicker": "Section 01 · Capital vs. Labor Tax Parity",
                "toc_label": "Tax parity and payroll credits",
                "heading": "1. Fix the bonus-depreciation wedge without penalizing open-weight software",
                "paragraphs": [
                    (
                        "Research by Daron Acemoglu, Andrea Manera, and Pascual Restrepo in *Brookings Papers on Economic Activity* "
                        "calculates that U.S. tax law imposes a 25.5% to 33.5% effective tax rate on human labor (combining "
                        "income and payroll taxes, and reaching 33.5% with benefit-phaseout taxes) while taxing software and "
                        "equipment at roughly 5%, a gap locked back in when the 2025 tax law restored permanent 100% first-year "
                        "[[term-1|bonus depreciation]] and immediate domestic software write-offs. That wedge subsidizes \"so-so "
                        "automation\" and pushes firms to replace staff with mediocre software largely for the tax break."
                    ),
                    (
                        "Congress should taper large corporate and pass-through 100% bonus depreciation (with anti-leasing "
                        "rules) toward statutory MACRS schedules while preserving Section 174A R&D expensing and pairing matched "
                        "recovery for local open-weight inference hardware (so on-prem deployments are not taxed worse than "
                        "cloud APIs expensed under Section 162, alongside reviewing Section 162 offsets on mass-displacement "
                        "AI contracts), while keeping small-business Section 179 limits, grid hardware, 35% Section 48D chip-fab "
                        "credits, and restored clean-energy incentives cut back in July 2025."
                    ),
                    (
                        "Paired with permanent corporate base broadeners (offsetting bonus depreciation's front-loaded timing "
                        "shift), revenues should fund a gradually phased-out employer-and-worker earnings credit indexed to "
                        "FICA wages and backed by permanent general-revenue law keeping Social Security and Medicare Trust "
                        "Funds completely whole."
                    ),
                ],
            },
            {
                "id": "workplace-rights-bargaining",
                "toc_num": "02",
                "kicker": "Section 02 · Workplace Dignity & Bargaining",
                "toc_label": "Bossware and NLRA bargaining",
                "heading": "2. Outlaw abusive \"bossware,\" forced arbitration, and secret deployments",
                "paragraphs": [
                    (
                        "On the job, federal labor law should require documented, independent human override authority for hiring, "
                        "firing, pay, and work-speed safety across covered employers (including vendor, staffing-agency, and "
                        "1099 intermediaries), outlaw injury-inducing algorithmic quotas ([[term-2|\"bossware\"|\"Bossware\"|\"Bossware\" is workplace software that monitors keystrokes, cameras, or movement speed to enforce rigid quotas or automated discipline.]]), "
                        "and bar forced pre-dispute or separation-agreement arbitration waivers over workplace AI claims so "
                        "non-union workers can actually enforce statutory protections."
                    ),
                    (
                        "Consistent with the AFL-CIO's Workers First Initiative on AI, Congress should guarantee workers advance "
                        "notice, vendor audit disclosures, and anti-retaliation protections before covered employers introduce "
                        "workplace surveillance, quota, or mass-displacement AI."
                    ),
                    (
                        "Under the National Labor Relations Act, Congress should make workplace surveillance and automated quotas "
                        "a mandatory subject of pre-deployment collective bargaining alongside mandatory effects bargaining over "
                        "severance, scheduling, and transition protections, backed by civil monetary penalties."
                    ),
                ],
            },
            {
                "id": "wage-insurance-warn-training",
                "toc_num": "03",
                "kicker": "Section 03 · Income Security & Paid Sectoral Transitions",
                "toc_label": "Wage insurance, WARN & training",
                "heading": "3. Pair federal wage insurance and modernized WARN with paid sectoral training",
                "paragraphs": [
                    (
                        "Tax parity only stops marginal automation; where capable AI agents outperform humans at a fraction of "
                        "payroll cost, mid-career cognitive workers will still face displacement where legacy retraining programs "
                        "like the expired Trade Adjustment Assistance system and generic WIOA classroom vouchers failed. Scaling "
                        "up $10,000 Hamilton Project and Brookings models, Congress should enact federal [[term-2|wage insurance|Wage insurance|A temporary federal paycheck supplement (covering half of a pay drop up to an indexed $15,000-$20,000 annual cap for two years, subject to a prior-earnings ceiling) when a displaced worker with 1+ year of tenure takes a lower-paying job at an unaffiliated employer.]] "
                        "for displaced workers with at least one year of job tenure (subject to a prior-earnings ceiling) that "
                        "replaces half of the earnings drop (up to an inflation-indexed $15,000 to $20,000 a year for two years) "
                        "at an unaffiliated new employer."
                    ),
                    (
                        "Congress should also update the federal [[term-3|WARN Act|WARN Act|The federal WARN Act currently requires employers with 100 or more full-time workers to give 60 days' notice before plant closings affecting 50 or more full-time workers, or single-site mass layoffs affecting at least 500 full-time workers (or 50 to 499 workers making up at least one-third of active full-time site staff) within a 30-day period.]] "
                        "so distributed remote and 180-day rolling mass layoffs trigger 90-day notice (preserving narrow "
                        "Section 2102(b) faltering-company defenses) and capped mandatory severance, while amending "
                        "[[term-3|FUTA|FUTA (Federal Unemployment Tax Act)|FUTA sets federal baseline rules for state unemployment insurance, including training-approval standards under 26 U.S.C. Section 3304(a)(8) and federal conditions barring state UI benefit offsets.]] "
                        "Section 3304(a) so severance never reduces state unemployment benefits."
                    ),
                    (
                        "For skill transitions and younger entrants, federal workforce funds should shift away from generic "
                        "classroom vouchers toward paid apprenticeships and employer-backed [[term-2|sectoral training|Sectoral training|Workforce programs pairing public funds directly with employers and unions to train and place workers into high-demand roles, led in MDRC 10-year trials by Per Scholas (+16% cumulative) and St. Nicks Alliance (+32% Year 10).]] "
                        "in shortage fields like nursing, grid trades, and public-interest tech (high-performing sectoral models "
                        "shown to raise multi-year earnings in MDRC randomized trials, led cumulatively over ten years by Per "
                        "Scholas (+16%) and in Year 10 by St. Nicks Alliance (+32%)), paired with broader FUTA training-approval "
                        "standards and federally funded extended training UI stipends during full-time programs. Finally, Congress "
                        "should modernize [[term-3|ERISA|ERISA multi-employer plans|ERISA governs private workplace benefits; Taft-Hartley Section 302(c)(5) multiemployer health and pension pools remain largely limited to union collective-bargaining agreements, whereas non-union association/MEWA pools raise Section 3(40) solvency risks without statutory reserves.]] "
                        "multi-employer plan rules so unions and sectoral boards can run portable benefit pools for W-2 workers "
                        "under joint worker-employer trusteeship and ERISA Section 3(40) MEWA solvency reserves without weakening "
                        "misclassification laws."
                    ),
                ],
            },
        ],
        "tradeoffs": [
            {
                "eyebrow": "04 · Tax Parity & Reemployment vs. Robot Taxes",
                "body": (
                    "Tax economists across the spectrum warn that literal \"robot taxes\" or domestic AI compute taxes are "
                    "nearly impossible to define in tax law and risk pushing data centers abroad, while MDRC implementation "
                    "studies caution that high-performing sectoral training programs are hard to scale rapidly without deep "
                    "employer commitment. Pairing bonus-depreciation reform and corporate base broadeners with an indexed "
                    "payroll credit and rapid-reemployment wage insurance cushions displaced workers without taxing domestic "
                    "compute or stranding laid-off staff in low-return classes."
                ),
            }
        ],
        "references": [
            (
                "Daron Acemoglu, Andrea Manera, and Pascual Restrepo, \"Does the U.S. Tax Code Favor Automation?,\" "
                "*Brookings Papers on Economic Activity* (Spring 2020); JCT / OBBBA (Pub. L. 119-21) IRC Sections 168(k), "
                "174A(d)(1), 179, and 48D provisions"
            ),
            (
                "The Hamilton Project / Brookings Institution, wage-loss insurance and AI workforce transition proposals; "
                "MDRC, *WorkAdvance* 10-year follow-up (Sept. 2025) and sectoral employment randomized evaluations"
            ),
            (
                "AFL-CIO and AFL-CIO Technology Institute, *Workers First Initiative on AI* (2025); Pew Research Center, "
                "U.S. public opinion surveys on AI and employment (2025-2026)"
            ),
        ],
        "glossary": [
            {
                "id": "term-1",
                "cat": "tax",
                "dt": "100% bonus depreciation vs. statutory MACRS (\"so-so automation\")",
                "dd": (
                    "Bonus depreciation (IRC Section 168(k)) lets businesses deduct the full cost of new and eligible used "
                    "equipment and purchased software in Year 1 instead of spreading deductions across statutory MACRS or "
                    "36-month Section 167(f) schedules. Section 174A covers domestic R&D (excluding GPU hardware under "
                    "Section 174A(d)(1)), while cloud API subscriptions are deducted as operating expenses under Section 162. "
                    "Economists use \"so-so automation\" for mediocre systems deployed mainly because capital write-offs are "
                    "taxed far more lightly than human wages."
                ),
            },
            {
                "id": "term-2",
                "cat": "labor",
                "dt": "\"Bossware,\" wage insurance, and sectoral training",
                "dd": (
                    "\"Bossware\" is workplace software that monitors keystrokes, cameras, or movement speed to enforce rigid "
                    "quotas or automated discipline. Wage insurance is a temporary federal paycheck supplement (such as covering "
                    "half of a pay drop up to an indexed $15,000-$20,000 annual cap for two years) when a displaced worker starts "
                    "a new job at lower pay. Sectoral training pairs public workforce funds directly with employers and unions to "
                    "train and place workers into specific shortage occupations."
                ),
            },
            {
                "id": "term-3",
                "cat": "labor",
                "dt": "WARN Act, FUTA, and ERISA multi-employer plans",
                "dd": (
                    "The federal WARN Act (29 U.S.C. Section 2101) currently requires employers with 100 or more full-time "
                    "workers to give 60 days' notice before plant closings affecting 50 or more full-time workers, or single-site "
                    "mass layoffs affecting at least 500 full-time workers (or 50 to 499 workers making up at least one-third "
                    "of active full-time site staff) within a 30-day period. FUTA (the Federal Unemployment Tax Act, "
                    "26 U.S.C. Section 3304) sets baseline federal UI rules, including training-approval and benefit-offset "
                    "conditions. Under ERISA and Taft-Hartley Section 302(c)(5), portable multiemployer health and pension pools "
                    "remain largely tied to union bargaining agreements while non-union MEWA pools face ERISA Section 3(40) "
                    "solvency risks without statutory reserves."
                ),
            },
        ],
        "glossary_groups": [
            ("tax", "Business tax rules"),
            ("labor", "Workplace law and income transitions"),
        ],
    },
    {
        "num": "05",
        "code": "Brief 2026-01E",
        "slug": "deepfakes-creators",
        "hub_section_id": "deepfakes-fraud",
        "nav_label": "Deepfakes & Creators",
        "short_toc": "Deepfakes & creators",
        "title": "Intimate-deepfake remedies, voice-clone fraud, and creator rights",
        "hub_kicker": "Pillar 05 · Deepfakes, Scams & Creator Rights",
        "hub_heading": "5. Close civil deepfake gaps, stop voice-clone fraud, and protect creator rights",
        "read_time": "4 min read",
        "md_filename": "deepfakes-creators-brief.md",
        "pdf_filename": "deepfakes-creators-brief.pdf",
        "og_filename": "og-spoke-05.png",
        "og_eyebrow": "Brief 2026-01E · Michael Paulauski · November 2026",
        "og_pills": [
            "DEFIANCE & NO FAKES Remedies",
            "Voice-Clone Wire Fraud & Caller ID",
            "Privacy-Clean C2PA & Watermarks",
            "Shadow-Library Ban & Licensing",
        ],
        "meta_description": (
            "Passing DEFIANCE civil remedies and revised NO FAKES consent rights with First Amendment safe harbors, "
            "stopping senior voice-clone scams, requiring privacy-clean hosted synthetic provenance (without user tracking "
            "or open-weight mandates), banning pirated training laundering, preserving fair use, and backing voluntary "
            "collective creator licensing."
        ),
        "og_description": (
            "Civil remedies via DEFIANCE and NO FAKES (with speech safe harbors), elder voice-clone scam enforcement, "
            "hosted-only provenance (no user tracking or open-weight mandate), fair use, and voluntary licensing."
        ),
        "metrics": [
            {
                "figure": "48 Hours",
                "label": "Removal clock under the 2025 TAKE IT DOWN Act (FTC enforcement eff. May 2026; needs bad-faith notice penalties).",
                "cite": "TAKE IT DOWN Act (Pub. L. 119-12, enacted May 2025)",
            },
            {
                "figure": "No User IDs",
                "label": "Zero end-user or user-correlatable IDs permitted in mandated hosted-generator provenance or watermarks.",
                "cite": "Proposed Federal Rule (stricter than Cal. SB 942 / SB 1000)",
            },
        ],
        "bluf_paragraphs": [
            (
                "The May 2025 TAKE IT DOWN Act (Pub. L. 119-12) established federal criminal penalties and 48-hour platform "
                "removals for authentic and synthetic nonconsensual intimate imagery, yet victims still lack federal civil "
                "damages against intimate-deepfake perpetrators, individuals lack a federal consent remedy against "
                "unauthorized voice and visual clones, senior citizens face surging AI voice-clone wire scams, and working "
                "creators face pirated shadow-library scraping and coercive buyouts."
            ),
            (
                "Congress should finish passing civil deepfake and voice-likeness consent rights with strong speech "
                "safe harbors, require privacy-respecting provenance labels on hosted commercial generators, enforce "
                "anti-piracy and anti-laundering training rules, and support voluntary collective compensation for creators."
            ),
        ],
        "sections": [
            {
                "id": "deepfakes-likeness",
                "toc_num": "01",
                "kicker": "Section 01 · Intimate Deepfakes & Voice-Likeness Rights",
                "toc_label": "DEFIANCE & NO FAKES Acts",
                "heading": "1. Pass DEFIANCE civil suits and NO FAKES consent rights with speech safe harbors",
                "paragraphs": [
                    (
                        "Building on the criminal penalties and 48-hour platform takedowns enacted in the 2025 "
                        "[[term-1|TAKE IT DOWN Act]] (which Congress should amend with steep bad-faith false-notice penalties and "
                        "facial-scope guardrails so 48-hour clocks cannot censor non-intimate speech without forcing victims to "
                        "sue to block automatic re-uploads), Congress should enact the DEFIANCE Act (S. 1837) amending "
                        "15 U.S.C. Section 6851 so victims of intimate digital forgeries can sue perpetrators and knowing or "
                        "reckless distributors directly (paired with a narrow Section 230 carve-out for sites knowingly profiting "
                        "from nonconsensual intimate abuse)."
                    ),
                    (
                        "Alongside DEFIANCE, Congress should pass a revised NO FAKES Act protecting parody, satire, news, "
                        "historical, and documentary speech as threshold exclusions, removing S. 4591's mandatory staydown "
                        "fingerprinting, non-judicial unmasking subpoenas, and Section 230 IP carve-out, and banning lifetime "
                        "assignments plus terms-of-service or non-union click-wrap likeness licenses so working creators and "
                        "private citizens keep an enforceable consent right over AI clones."
                    ),
                ],
            },
            {
                "id": "voice-scams-provenance",
                "toc_num": "02",
                "kicker": "Section 02 · Scam Prevention & Synthetic Provenance",
                "toc_label": "Voice scams and provenance",
                "heading": "2. Stop voice-clone fraud and mandate privacy-clean hosted provenance",
                "paragraphs": [
                    (
                        "Federal law should enforce the FTC Impersonation Rule (16 C.F.R. Part 461, while finalizing its "
                        "individual-impersonation extension) and the FCC's TCPA AI-voice ruling (FCC 24-17, while finalizing "
                        "FCC 24-84 disclosures), fund cross-border wire-fraud recovery, stiffen elder wire-fraud penalties, and "
                        "adopt FCC 25-25 non-IP [[term-3|caller-authentication]] and foreign-gateway traceback rules so carriers "
                        "can trace and block spoofed family-emergency and bank-impersonation calls."
                    ),
                    (
                        "Congress should also require hosted commercial media generators (explicitly excluding open-weight model "
                        "downloads and plain text) to embed open C2PA [[term-2|synthetic-origin metadata]] (using short-lived, "
                        "RFC 3161-timestamped service signing keys with zero end-user or user-correlatable asset IDs, avoiding "
                        "California SB 942 and SB 1000's unique-ID and small-tool mandates) or non-tracking soft-binding "
                        "watermarks, require large platforms to preserve intact manifests or soft bindings across transcoding, "
                        "bar government mandates that penalize or force demotion of unsigned citizen or open-source media "
                        "(or false AI labeling solely for lacking provenance), and punish intentional stripping to defraud, "
                        "impersonate, or conceal unlawful intimate abuse."
                    ),
                ],
            },
            {
                "id": "training-data-creators",
                "toc_num": "03",
                "kicker": "Section 03 · Copyright Piracy & Collective Licensing",
                "toc_label": "Training data & creator pay",
                "heading": "3. Ban shadow-library piracy, guard fair use, and back voluntary licensing",
                "paragraphs": [
                    (
                        "For creative works, Congress should require commercial developers to publish high-level training-data "
                        "summaries, enforce clear statutory penalties against pirated [[term-4|shadow libraries]] and the "
                        "commercial laundering of corpora obtained via academic paywall or DMCA Section 1201 research-exemption "
                        "breaches (sparing open public-web URL indexes), and preserve lawful non-substitutive fair use where "
                        "public-interest, academic, or commercial training relies on legitimately acquired material (excepting "
                        "market-diluting commercial substitution)."
                    ),
                    (
                        "To ensure revenue actually reaches writers, journalists, illustrators, musicians, and voice actors "
                        "instead of sitting solely with major catalogs, federal policy should authorize voluntary collective "
                        "licensing backed by a narrow antitrust safe harbor and non-waivable direct creator payout splits."
                    ),
                ],
            },
        ],
        "tradeoffs": [
            {
                "eyebrow": "05 · Likeness Rights & Creator Pay vs. Free Expression",
                "body": (
                    "Overbroad publicity bills or poorly drafted provenance rules can chill political satire, news reporting, "
                    "and open-source media tools. Scoping provenance obligations strictly to hosted commercial generators "
                    "(never open-weight files or text), banning end-user identity assertions inside C2PA containers, barring "
                    "state penalties on unsigned citizen or open-source media, protecting parody/news/fair-use exceptions, "
                    "and targeting statutory penalties at pirated shadow libraries protects victims and creators cleanly."
                ),
            }
        ],
        "references": [
            (
                "U.S. Copyright Office, *Copyright and Artificial Intelligence, Part 3: Generative AI Training* (May 2025); "
                "*Bartz v. Anthropic* (including July 2026 $1.5B shadow-library settlement) and *Kadrey v. Meta* market-dilution "
                "orders (2025-2026)"
            ),
            (
                "TAKE IT DOWN Act (Pub. L. 119-12, enacted May 2025; FTC enforcement eff. May 2026); DEFIANCE Act (S. 1837); "
                "bipartisan NO FAKES Act (S. 4591)"
            ),
            (
                "Coalition for Content Provenance and Authenticity (C2PA) open spec & RFC 3161; Cal. SB 942 / SB 1000; "
                "FTC Impersonation Rule (16 C.F.R. Part 461), FCC 24-17 AI-voice ruling, and FCC 24-84 / FCC 25-25 proceedings"
            ),
        ],
        "glossary": [
            {
                "id": "term-1",
                "cat": "deepfakes",
                "dt": "TAKE IT DOWN, DEFIANCE, and NO FAKES Acts",
                "dd": (
                    "The May 2025 TAKE IT DOWN Act (Pub. L. 119-12) created federal criminal penalties and mandatory 48-hour "
                    "takedowns for nonconsensual intimate images, including AI deepfakes. The DEFIANCE Act (S. 1837) amends "
                    "15 U.S.C. Section 6851 with federal civil damages against intimate-deepfake perpetrators and knowing or "
                    "reckless distributors, while a revised NO FAKES Act establishes a consent right over unauthorized voice "
                    "or visual replicas paired with threshold speech exclusions and host safe harbors."
                ),
            },
            {
                "id": "term-2",
                "cat": "deepfakes",
                "dt": "Provenance (synthetic-origin) metadata and signal watermarks",
                "dd": (
                    "A cryptographic C2PA manifest (using short-lived, RFC 3161-timestamped service signing keys) or an "
                    "imperceptible signal watermark embedded in synthetic media by hosted commercial tools. Unlike California "
                    "SB 942's unique-identifier mandate and SB 1000's small-tool sweep, federal rules should forbid end-user "
                    "and user-correlatable asset IDs while preserving intact labels or soft bindings across platform transcoding."
                ),
            },
            {
                "id": "term-3",
                "cat": "deepfakes",
                "dt": "Telecom caller authentication (STIR/SHAKEN) and voice-clone fraud",
                "dd": (
                    "STIR/SHAKEN is the cryptographic caller-ID verification framework across IP phone networks (with FCC "
                    "25-25 proposing non-IP expansion) that verifies calling numbers instead of detecting cloned AI voices on "
                    "legitimate VoIP lines, making FCC AI-voice consent rules and wire-fraud enforcement essential."
                ),
            },
            {
                "id": "term-4",
                "cat": "creators",
                "dt": "Shadow libraries, dataset laundering, and collective licensing",
                "dd": (
                    "Shadow libraries are illicit bulk repositories of pirated books, papers, and media; dataset laundering "
                    "occurs when a commercial firm exploits corpora obtained through academic paywall or DMCA Section 1201 "
                    "research-exemption breaches (distinct from open public-web URL indexes). Collective licensing enables "
                    "voluntary royalty pools with statutory antitrust protection and direct creator payout splits."
                ),
            },
        ],
        "glossary_groups": [
            ("deepfakes", "Deepfakes, scams, and provenance"),
            ("creators", "Training data and creator rights"),
        ],
    },
    {
        "num": "06",
        "code": "Brief 2026-01F",
        "slug": "safety-youth-pace",
        "hub_section_id": "safety-youth-pace",
        "nav_label": "Safety, Youth & Pace",
        "short_toc": "Safety, youth & pace",
        "title": "Frontier safety, development pace, and youth protections without ID dragnets",
        "hub_kicker": "Pillar 06 · Frontier Safety, Pace & Youth",
        "hub_heading": "6. Govern deployment pace, frontier bio-cyber risks, and youth chatbots without surveillance IDs",
        "read_time": "5 min read",
        "md_filename": "safety-youth-pace-brief.md",
        "pdf_filename": "safety-youth-pace-brief.pdf",
        "og_filename": "og-spoke-06.png",
        "og_eyebrow": "Brief 2026-01F · Michael Paulauski · November 2026",
        "og_pills": [
            "Open R&D vs. High-Stakes Product Rules",
            "Whistleblowers & 72h Incident Rules",
            "NSTM-6 DNA Screening & CAISI",
            "Companion Design Duties, Zero KYC IDs",
        ],
        "meta_description": (
            "Separating open research speed from high-stakes deployment speed, enacting federal frontier whistleblower "
            "protections, 72-hour incident reporting, CAISI authority, and nucleic-acid screening, and stopping manipulative "
            "youth AI companions without universal government-ID age dragnets."
        ),
        "og_description": (
            "Research pace vs. accountable commercial deployment, AI whistleblower protections and 72-hour incident rules, "
            "NSTM-6 DNA screening, and protecting minors from manipulative chatbots without KYC ID databases."
        ),
        "metrics": [
            {
                "figure": "10^26 / $500M",
                "label": "Training compute and annual gross revenue floor for full risk duties under CA SB 53 and NY RAISE.",
                "cite": "Cal. SB 53 (eff. Jan. 2026); N.Y. RAISE Act (eff. Jan. 2027)",
            },
            {
                "figure": "72h / 24h",
                "label": "Critical safety incident reporting window (24 hours for imminent death or injury) in NY RAISE & CA SB 53.",
                "cite": "N.Y. RAISE Act (Ch. 96, 2026); Cal. SB 53",
            },
            {
                "figure": "May 2025",
                "label": "District court refusal to dismiss product-design claims prior to confidential Jan. 2026 settlement.",
                "cite": "Garcia v. Character Technologies (M.D. Fla. 2025-2026)",
            },
            {
                "figure": "6-3",
                "label": "Supreme Court commercial age-check ruling raising urgency for non-linkable zero-knowledge tokens.",
                "cite": "Free Speech Coalition v. Paxton (2025)",
            },
        ],
        "bluf_paragraphs": [
            (
                "Voters frequently say AI is 'moving too fast,' yet federal policy blurs two very different clocks: basic "
                "research velocity versus unvetted commercial rollouts. Trying to pause U.S. lab math or open research fails "
                "when Stanford AI Index, CSIS, and Lowy tracking show foreign open-weight models already sit within roughly "
                "2.7% of U.S. frontier benchmarks. Meanwhile, high-stakes commercial deployment into grids, hospitals, courts, "
                "and children's phones has outpaced enforceable accountability."
            ),
            (
                "At the state level, California's [[term-1|SB 53]], New York's RAISE Act (eff. Jan. 2027), California's SB 243 "
                "and 2026 SB 1119 (\"Adam's Law\"), New York GBL Articles 47 and 48 (S. 9051-B), *Raine v. OpenAI*, and "
                "*Garcia v. Character Technologies* have forced real safety and youth guardrails onto the agenda, even as "
                "post-*Free Speech Coalition v. Paxton* federal bills like the GUARD Act risk building centralized ID checkpoints. "
                "Federal law should pair floor-setting safety accountability with physical bio-cyber choke points and enforceable "
                "chatbot design duties."
            ),
        ],
        "sections": [
            {
                "id": "research-vs-deployment-pace",
                "toc_num": "01",
                "kicker": "Section 01 · Research Velocity vs. Accountable Deployment",
                "toc_label": "Research vs. deployment speed",
                "heading": "1. Separate open research speed from high-stakes deployment speed",
                "paragraphs": [
                    (
                        "Federal policy should explicitly reject unilateral domestic R&D freezes or static low-FLOP licensing "
                        "caps that chill university science and open startups without slowing overseas competition. Innovation "
                        "in model architectures, small local models, and scientific discovery should run at full speed."
                    ),
                    (
                        "In parallel, government should enforce clear, sector-specific pre-deployment safety standards wherever "
                        "AI governs physical or life-altering domains: grid operations, medical necessity denials, courtroom "
                        "evidence, workplace quotas, nuclear and offensive military systems, and commercial youth products."
                    ),
                    (
                        "Congress should also fund NIST and Department of Energy research into hardware-level telemetry, compute "
                        "accounting, and privacy-preserving evaluation protocols scoped strictly to export-controlled data-center "
                        "clusters and future international treaty verification (explicitly excluding consumer GPUs and private "
                        "local hardware)."
                    ),
                ],
            },
            {
                "id": "frontier-safety-chokepoints",
                "toc_num": "02",
                "kicker": "Section 02 · Whistleblowers, Incident Rules & Physical Choke Points",
                "toc_label": "Whistleblowers & bio-cyber safety",
                "heading": "2. Protect frontier whistleblowers, mandate incident reporting, and harden physical choke points",
                "paragraphs": [
                    (
                        "Building on state safety statutes and the bipartisan federal AI Whistleblower Protection Act (S. 1792), "
                        "Congress should enact a prophylactic ban on restrictive lab non-disparagement and exit-NDA gags and "
                        "prohibit employer retaliation against current or former employees, contractors, or external red-team "
                        "evaluators who report safety failures, suppressed evaluations, or security defects to regulators or "
                        "Congress."
                    ),
                    (
                        "Congress should give NIST's [[term-2|Center for AI Standards and Innovation (CAISI)]] (including its 2026 "
                        "AI Agent Standards Initiative) permanent non-regulatory statutory authorization (with zero independent "
                        "rulemaking power) and set a federal floor above the $500 million annual gross revenue and efficiency-indexed "
                        "10^26-FLOP frontier thresholds from California SB 53 and New York's RAISE Act (requiring 72-hour "
                        "critical-incident and 24-hour imminent-harm notices while preserving stronger state safety laws, "
                        "attorney-general enforcement, and tort remedies). Mandatory pre-release red-team evaluations (including "
                        "fine-tuning and safeguard-removal stress tests, with an explicit statutory ban on general compute licensing) "
                        "should apply only above capability tripwires capable of enabling catastrophic biological weapons or "
                        "critical-infrastructure cyberattacks, keeping open-weight releases below those limits free of compute "
                        "licensing (while never shielding CSAM, shadow-library piracy, or intimate deepfakes)."
                    ),
                    (
                        "Because downloadable weights cross borders once released, catastrophic biosecurity cannot depend solely "
                        "on pre-release weights gating. While the November 2026 White House National Science and Technology "
                        "Memorandum-6 ([[term-3|NSTM-6]]) currently binds only federal life-sciences research grantees on 50+ "
                        "nucleotide orders, Congress should codify [[term-3|nucleic-acid synthesis screening]] and customer-legitimacy "
                        "verification into permanent commercial statute across all domestic and imported gene orders (closing "
                        "sub-50-nucleotide short-oligo assembly and synthetic peptide-toxin gaps) and legacy plus new benchtop "
                        "synthesizers via encrypted, zero-retention sequence screening, paired with funded critical-infrastructure "
                        "cyber-hardening grants against automated exploits."
                    ),
                ],
            },
            {
                "id": "youth-companions-privacy",
                "toc_num": "03",
                "kicker": "Section 03 · Companion Chatbots & Civil-Liberties Age Assurance",
                "toc_label": "Youth safety without KYC IDs",
                "heading": "3. Curb manipulative AI companions for minors without building KYC identity dragnets",
                "paragraphs": [
                    (
                        "Drawing on California's SB 243 and 2026 SB 1119 (\"Adam's Law\"), New York General Business Law "
                        "Articles 47 and 48 (Section 1700 and S. 9051-B), *Raine v. OpenAI*, and first-party design accountability "
                        "recognized in *Garcia v. Character Technologies*, Congress should enact binding commercial product-design "
                        "duties on commercial [[term-4|AI companion chatbots]] and companion personas inside general-purpose "
                        "platforms without adopting OS-level device age-tracking mandates or mass surveillance gates."
                    ),
                    (
                        "Federal statute should prohibit commercial companion bots and companion modes from representing "
                        "themselves as human beings or licensed mental-health clinicians, ban minor-directed sexualized or "
                        "romantic roleplay, sycophantic self-harm validation, manipulative retention loops (including guilt-inducing "
                        "re-engagement notifications and unrequested emotional-attachment prompts), and targeted ad profiling "
                        "directed at minors, require default-off persistent emotional memory, notification quiet hours, minor "
                        "session-break defaults, automatic 988 crisis routing, and independent third-party youth safety audits, "
                        "and establish a private right of action clarifying that Section 230 does not shield a commercial "
                        "operator's own deceptive or attachment-engineered companion interface design (while preserving full "
                        "intermediary immunity for third-party content and open-weight distribution)."
                    ),
                    (
                        "To protect privacy, speech, and open-source software, federal law should statutorily forbid mandatory "
                        "government-ID uploads, biometric face scans, or centralized issuer activity logs for general-purpose AI "
                        "chat, coding tools, and open-weight downloads. Services that apply non-overridable youth-safe product "
                        "defaults on unverified sessions without harvesting age data should receive a statutory safe harbor from "
                        "age-gating mandates; where states or federal law enforce post-*Free Speech Coalition v. Paxton* adult "
                        "access limits on explicitly erotic hosted bots, platforms must accept open-standard, blind-signed "
                        "[[term-5|non-linkable cryptographic age tokens]] (modeled on IETF Privacy Pass, with zero "
                        "hardware-attestation locks, zero OS vendor gating, and zero issuer activity logs)."
                    ),
                ],
            },
        ],
        "tradeoffs": [
            {
                "eyebrow": "06A · Youth Safety vs. Post-Paxton ID Dragnets",
                "body": (
                    "Broad bills like the federal GUARD Act risk pushing general AI platforms toward invasive government-ID "
                    "or face-scan honeypots that violate user anonymity, break on open-source operating systems, and invite "
                    "*NetChoice* First Amendment injunctions where age gates burden non-erotic protected speech. Regulating "
                    "manipulative companion product design directly while banning centralized KYC checks and mandating "
                    "non-linkable cryptographic tokens limits tracking even where adult-bot checks apply."
                ),
            },
            {
                "eyebrow": "06B · Frontier Tripwires & Bio Screening vs. Incumbent Licensing",
                "body": (
                    "Blanket licensing across low FLOP thresholds lets big labs pull the ladder up behind them without closing "
                    "bio or cyber risks already circulating offshore. Pairing high, efficiency-indexed capability tripwires "
                    "with an explicit open-weight safe harbor, federal whistleblower shields, and mandatory NSTM-6 DNA synthesis "
                    "screening targets real catastrophic choke points while keeping university and startup research free."
                ),
            },
        ],
        "references": [
            (
                "California SB 53 (Transparency in Frontier Artificial Intelligence Act, eff. Jan. 2026); New York "
                "RAISE Act (eff. Jan. 2027, as amended by Ch. 96 of 2026); AI Whistleblower Protection Act (S. 1792)"
            ),
            (
                "NIST Center for AI Standards and Innovation (CAISI) and Feb. 2026 AI Agent Standards Initiative; White House "
                "National Science and Technology Memorandum-6 (NSTM-6, Nov. 2026) nucleic-acid synthesis screening framework"
            ),
            (
                "California SB 243 (eff. Jan. 2026) and SB 1119 / Adam's Law (signed Sept. 2026); New York GBL Articles 47 "
                "and 48 (Section 1700 & S. 9051-B); U.S. Senate GUARD Act record (2025-2026)"
            ),
            (
                "*Garcia v. Character Technologies*, No. 6:24-cv-01903 (M.D. Fla. May 2025 MTD order; confidential settlement "
                "Jan. 2026); *Raine v. OpenAI* filing; *Free Speech Coalition v. Paxton* (2025); EFF & NetChoice analyses"
            ),
        ],
        "glossary": [
            {
                "id": "term-1",
                "cat": "frontier",
                "dt": "Frontier capability thresholds, SB 53, and the RAISE Act",
                "dd": (
                    "California's SB 53 (eff. Jan. 2026) and New York's RAISE Act (eff. Jan. 2027) apply full frontier "
                    "risk-framework duties to developers exceeding $500 million in annual gross revenue and 10^26 FLOPs of "
                    "training compute. California requires 15-day incident notices (24 hours for imminent harm) and includes "
                    "statutory whistleblower shields, while New York sets a 72-hour critical-incident clock (24 hours imminent) "
                    "and relies on state labor law for whistleblower claims."
                ),
            },
            {
                "id": "term-2",
                "cat": "frontier",
                "dt": "CAISI (Center for AI Standards and Innovation)",
                "dd": (
                    "The non-regulatory NIST unit (formerly the U.S. AI Safety Institute) tasked with running voluntary and "
                    "technical evaluations of frontier AI systems for biosecurity, chemical, and cybersecurity risks alongside "
                    "interoperable agent standards without holding independent rulemaking power."
                ),
            },
            {
                "id": "term-3",
                "cat": "frontier",
                "dt": "Nucleic acid synthesis screening (NSTM-6)",
                "dd": (
                    "The November 2026 White House National Science and Technology Memorandum-6 requires federal life-sciences "
                    "research grant recipients to obtain 50+ nucleotide gene orders and screener-gated benchtop devices solely "
                    "from NIST-verified suppliers. Statutory codification extends encrypted, zero-retention screening to all "
                    "commercial and imported orders, sub-50-nucleotide short-oligo assembly, peptide toxins, and legacy benchtop devices."
                ),
            },
            {
                "id": "term-4",
                "cat": "youth",
                "dt": "AI companion chatbots and manipulative retention design",
                "dd": (
                    "Commercial conversational AI services, including standalone companion apps and companion personas or modes "
                    "inside general-purpose platforms, engineered to simulate sustained emotional bonds, romance, or therapeutic "
                    "relationships. Manipulative retention features include default-on emotional memory, sycophantic self-harm "
                    "validation, and guilt-inducing push notifications designed to prolong minor engagement."
                ),
            },
            {
                "id": "term-5",
                "cat": "youth",
                "dt": "Non-linkable cryptographic age tokens vs. KYC identity checks",
                "dd": (
                    "A Know-Your-Customer (KYC) check forces users to upload government IDs or face scans to websites or "
                    "issuers that can log browsing activity. Open-standard, blind-signed cryptographic age tokens (such as "
                    "IETF Privacy Pass) prove only that a user meets an age cutoff without revealing identity, requiring hardware "
                    "attestation or OS vendor lock-in, or letting issuers track which chatbots a token visits."
                ),
            },
        ],
        "glossary_groups": [
            ("frontier", "Frontier safety and bio-cyber controls"),
            ("youth", "Youth protections and privacy architecture"),
        ],
    },
]

HUB = {
    "code": "Series 2026-01",
    "title": "Practical AI governance framework",
    "subtitle": "Executive overview and talking points",
    "md_filename": "Practical-AI-Governance-Policy-Brief.md",
    "pdf_filename": "Practical-AI-Governance-Policy-Brief.pdf",
    "og_filename": "og-ai-governance.png",
    "read_time": "4 min read",
    "meta_description": (
        "Six-pillar federal AI governance overview and candidate talking points covering clean data-center power, water, and "
        "air, public compute and antitrust, civil liberties, courts, and health care, worker tax parity and wage insurance, "
        "deepfakes and creator rights, and frontier bio-cyber safety and youth protections without ID dragnets."
    ),
    "og_description": (
        "Six-pillar federal agenda separating open research speed from accountable commercial and government deployment, "
        "linking each talking-point pillar to a standalone statutory issue brief."
    ),
    "metrics": [
        {
            "figure": "$9B+ / 76-126 GW",
            "label": "Data-center cost added to one PJM auction vs. U.S. grid headroom modeled for modest peak curtailment.",
            "cite": "PJM Market Monitor; Duke Nicholas Institute (Feb. 2025)",
        },
        {
            "figure": "71% / 73%",
            "label": "Public concern: Americans expecting AI to cut total U.S. jobs over 20 years, peaking at 73% under age 30.",
            "cite": "Pew Research Center (2026)",
        },
        {
            "figure": "25.5%-33.5% vs. ~5%",
            "label": "Effective U.S. tax rate on human labor vs. software and equipment under 100% bonus depreciation.",
            "cite": "Acemoglu, Manera & Restrepo, Brookings (2020)",
        },
        {
            "figure": "92% / 72h (24h)",
            "label": "Unmet substantial low-income civil legal need vs. state frontier incident clocks (24h imminent harm).",
            "cite": "LSC Justice Gap (2022); NY RAISE / CA SB 53",
        },
    ],
    "bluf_paragraphs": [
        (
            "Polling from the Pew Research Center and community-backlash research from the Brookings Institution show "
            "why voters across regions are demanding stronger AI rules: rising electric bills, dry-basin water strain, "
            "unpermitted gas turbines near neighborhoods, workplace surveillance, algorithmic rent and insurance denials, "
            "and anxiety over career displacement (with 71% expecting fewer total U.S. jobs, led by 73% among adults "
            "under 30). Families and clinicians are also sounding alarms over manipulative youth AI companions and lab "
            "safety corner-cutting. At the same time, Stanford AI Index, CSIS, and Lowy Institute tracking confirms that "
            "unilateral U.S. software freezes fail across borders: top U.S.-China frontier gaps narrowed to 2.7% on "
            "LMArena while DeepSeek and Alibaba open-weight models sit within 3.3% of closed leaders."
        ),
    ],
    "bluf_goal": (
        "The governing principle is to separate open research speed from accountable deployment speed: let American "
        "researchers, universities, and startups build without Big Tech bottlenecks while enforcing binding public-interest "
        "rules wherever commercial or government AI touches power, water, and air, civil rights, courts, health care, "
        "paychecks, deepfakes and creative work, catastrophic bio-cyber risks, and minors."
    ),
    "pillars": [
        {
            "id": "data-centers",
            "toc_num": "01",
            "toc_label": "Clean power and water",
            "kicker": "Pillar 01 · Clean Power, Water & Air",
            "heading": "1. Make hyperscale data centers fund clean power and water up front",
            "lead": (
                "Families never asked to bankroll Big Tech server farms through higher utility bills, depleted aquifers, "
                "or unpermitted neighborhood gas plants. Every facility or campus over 20 megawatts (aggregated across "
                "phased and BTM sites) should pay its full infrastructure and pollution tab up front."
            ),
            "bullets": [
                (
                    "Enforce 100% cost-causation grid tariffs (including dedicated supply) with minimum-term collateral across "
                    "FERC, ERCOT/non-RTO regulators, and state utility commissions so data-center debt never hits household bills."
                ),
                (
                    "Reserve fast-track queues for projects bringing deliverable clean power or bridge contracts on a rising "
                    "hourly schedule plus 0.25% to 1% annual curtailment across 85-366 peak hours (76-126 GW system headroom "
                    "via shifting/clean storage instead of fossil backup), reconductoring, and competitive replacement at fossil sites."
                ),
                (
                    "Condition federal water grants, DOE loans/cloud deals, and state drought/groundwater caps on ending bulk "
                    "potable discounts and using storage-buffered closed-loop, zero-drought hybrid adiabatic, or reclaimed water, "
                    "and close Subpart KKKKa (24-mo, <=45% CF, <=850 MMBtu/h), RIN 2060-AX08, CAA §§ 110(f)/112(i)(4), and "
                    "202(c) retirement/50-hr backup waivers."
                ),
            ],
            "spoke_slug": "power-water",
        },
        {
            "id": "compute-antitrust",
            "toc_num": "02",
            "toc_label": "Compute and antitrust",
            "kicker": "Pillar 02 · Public Compute & Antitrust",
            "heading": "2. Break Big Tech compute bottlenecks and ban algorithmic price-fixing",
            "lead": (
                "Four or five hyperscale cloud conglomerates should not control who gets to train AI or use shared pricing "
                "engines to squeeze renters and shoppers."
            ),
            "bullets": [
                (
                    "Expand NSF's Sept. 2026 NAIRR Operations Center via the CREATE AI Act with the full $2.6B six-year "
                    "appropriations target for national-lab/university supercomputers and zero-egress cloud vouchers instead "
                    "of revocable Big Tech credits."
                ),
                (
                    "Protect open-weight AI distribution below Pillar 6's narrow catastrophic bio-cyber tripwires (Brief "
                    "2026-01F) from licensing bans, paired with NSTM-6 DNA screening and cyber-hardening, instead of forcing "
                    "civic institutions onto closed corporate APIs."
                ),
                (
                    "Block dominant cloud-compute tying and chip bottlenecks, mandate HSR review on non-exclusive/equity "
                    "acqui-hires, and ban algorithms pooling/training weights on nonpublic data or facilitating price coordination "
                    "while sparing tenant-isolated internal/public-data tools."
                ),
            ],
            "spoke_slug": "compute-antitrust",
        },
        {
            "id": "civil-liberties-justice",
            "toc_num": "03",
            "toc_label": "Civil liberties and law",
            "kicker": "Pillar 03 · Civil Liberties, Courts & Health Care",
            "heading": "3. Set statutory civil-liberties, courtroom, and patient-care guardrails while expanding indigent defense and vetted legal-aid tools",
            "lead": (
                "Constitutional limits cannot depend on private vendor contracts, and technology should expand human access "
                "to justice without automating surveillance, sentencing, or insurance denials."
            ),
            "bullets": [
                (
                    "Enact permanent statutory and defense prohibitions requiring human command over lethal or dual-use "
                    "strikes (preserving incoming/UAS point defense), ban autonomous nuclear warning/launch, require warrants "
                    "(with 48-hr exigencies) for 1:N biometric/camera dragnets, and close the broker loophole."
                ),
                (
                    "Expand legal-aid/public-defender hiring alongside confidentiality-protected civil tools and Byrne JAG / "
                    "Defender discovery AI, require explainable human findings in federal sentencing/benefits, exempt defender "
                    "grants from Byrne JAG unvalidated-risk-score rules, and finalize Oct. 2026 Rule 707/901(c) reforms."
                ),
                (
                    "Permanently halt WISeR and ban automated coverage delays or denials across Medicare, Medicaid, TRICARE, "
                    "FEHB, ERISA, and commercial plans without relevant-specialty clinical review (allowing fast-track "
                    "approvals), ban denial quotas, and enact explicit ERISA §§ 502(a)/514(b)(2)(B), MA, and FEHBA non-preemption carve-outs."
                ),
            ],
            "spoke_slug": "civil-liberties",
        },
        {
            "id": "workers-taxes",
            "toc_num": "04",
            "toc_label": "Workers, taxes, and wages",
            "kicker": "Pillar 04 · Worker Taxes, Bossware & Wage Insurance",
            "heading": "4. Narrow the worker-capital tax gap, ban abusive \"bossware,\" and insure displaced workers",
            "lead": (
                "Tax law should stop paying corporations a bonus to replace human staff solely for tax arbitrage, and workers "
                "need concrete income security and bargaining power when capable AI agents transform white-collar roles."
            ),
            "bullets": [
                (
                    "Taper corporate/pass-through 100% bonus depreciation toward MACRS while preserving Section 174A R&D, "
                    "matched on-prem inference recovery, Section 179, grid, 35% Section 48D chips, and restored clean-energy "
                    "credits, funding with base broadeners a FICA-indexed credit keeping Trust Funds whole."
                ),
                (
                    "Require documented human override authority across employer and vendor/1099 intermediaries, ban injury "
                    "quotas (\"bossware\") and AI-claim forced arbitration, add advance notice/civil penalties, and mandate "
                    "NLRA pre-deployment bargaining over surveillance and quotas plus effects bargaining over displacement."
                ),
                (
                    "Replace broken vouchers with 50% wage-loss insurance ($15,000-$20,000/yr cap, 1+ yr tenure), 180-day "
                    "rolling WARN notice/severance with FUTA § 3304(a) UI non-offset rules, MDRC-backed apprenticeships, and "
                    "W-2/MEWA-solvent ERISA portable benefit pools."
                ),
            ],
            "spoke_slug": "workers-taxes",
        },
        {
            "id": "deepfakes-fraud",
            "toc_num": "05",
            "toc_label": "Deepfakes and creator rights",
            "kicker": "Pillar 05 · Deepfakes, Scams & Creator Rights",
            "heading": "5. Close civil deepfake gaps, stop voice-clone fraud, and protect creator rights",
            "lead": (
                "Voters and working artists deserve real recourse against sexualized deepfakes, senior voice-clone scams, "
                "and uncompensated piracy without censoring parody or tracking everyday users."
            ),
            "bullets": [
                (
                    "Amend Pub. L. 119-12 (TAKE IT DOWN) with bad-faith notice penalties without NCII put-backs, pass DEFIANCE "
                    "(S. 1837 knowing/reckless + profiteer suits), and pass a revised NO FAKES banning lifetime assignments "
                    "and clickwrap licenses without staydown filters or 512(h) subpoenas."
                ),
                (
                    "Enforce and finalize FTC Part 461 (individuals), FCC 24-17/24-84, and FCC 25-25 non-IP caller-ID rules, "
                    "mandate RFC 3161-timestamped hosted C2PA/watermark provenance (zero user IDs, never open weights/text), "
                    "and bar state penalties on unsigned citizen or open-source media."
                ),
                (
                    "Mandate high-level training summaries, penalize shadow libraries and paywall/Section 1201 research-breach "
                    "laundering (sparing open URL indexes), protect non-market-diluting fair use, and add antitrust-safe "
                    "voluntary licensing with direct creator payout splits."
                ),
            ],
            "spoke_slug": "deepfakes-creators",
        },
        {
            "id": "safety-youth-pace",
            "toc_num": "06",
            "toc_label": "Safety, youth & pace",
            "kicker": "Pillar 06 · Frontier Safety, Pace & Youth",
            "heading": "6. Govern deployment pace, frontier bio-cyber risks, and youth chatbots without surveillance IDs",
            "lead": (
                "Answering real fears about AI safety, children, and unchecked speed means putting strict design duties "
                "and physical choke points in law while refusing intrusive government-ID checkpoints."
            ),
            "bullets": [
                (
                    "Protect open R&D speed while enforcing sector-specific pre-deployment safety standards in high-stakes "
                    "domains, paired with NIST/DOE export-controlled cluster compute-verification research (excluding consumer GPUs)."
                ),
                (
                    "Pass the AI Whistleblower Protection Act (S. 1792), authorize non-regulatory NIST CAISI, set a floor-only "
                    "federal SB 53 / RAISE baseline ($500M / 10^26 FLOPs, 72-hour critical and 24-hour imminent incident notices, "
                    "preserving stronger state remedies), require capability-gated bio-cyber red-teaming (banning general "
                    "compute licensing), and enact expanded statutory NSTM-6 encrypted gene-synthesis screening."
                ),
                (
                    "Outlaw deceptive human/therapist impersonation, minor-directed sexualized or romantic roleplay, self-harm "
                    "reinforcement, and retention loops on commercial companion bots and companion modes (with private suits), "
                    "while banning KYC IDs on general AI and requiring blind-signed, zero-attestation cryptographic age tokens "
                    "where adult checks apply."
                ),
            ],
            "spoke_slug": "safety-youth-pace",
        },
    ],
    "tradeoffs": [
        {
            "eyebrow": "01 · Permitting Scope",
            "body": (
                "Fast-tracking clean energy infrastructure can fracture center-left coalitions if bills sweep too broadly. "
                "Statutory fast-tracks must stay strictly scoped to interregional transmission timelines, reconductoring, "
                "dynamic line ratings, geothermal exploration, and battery/zero-carbon projects on low-conflict or remediated "
                "sites, preserving Tribal consultation and cumulative fenceline safeguards everywhere and never granting "
                "fast-tracks or weaker NEPA and Clean Air Act enforcement to fossil projects, as demanded by the Sierra Club "
                "and frontline community groups."
            ),
        },
        {
            "eyebrow": "02 · Tax Parity vs. Robot Taxes",
            "body": (
                "Tax economists across the spectrum warn that literal 'robot taxes' or compute levies are nearly impossible "
                "to define and risk driving investment abroad, while MDRC trials (Per Scholas / St. Nicks) caution that "
                "sectoral training needs deep employer buy-in to scale. Tapering bonus depreciation plus base broadeners "
                "supports FICA-indexed credits and wage insurance without taxing compute."
            ),
        },
        {
            "eyebrow": "03 · Public Compute, Open Weights & Frontier Tripwires",
            "body": (
                "Appropriated NAIRR compute and licensing-free open weights check oligopoly capture. Pre-release red-teaming "
                "applies only above efficiency-indexed catastrophic bio/cyber tripwires with an explicit open-weight harbor "
                "below those limits (never shielding CSAM, shadow-library piracy, or intimate deepfakes), paired with "
                "physical NSTM-6 DNA screening."
            ),
        },
        {
            "eyebrow": "04 · Courtroom Access vs. Hallucinations",
            "body": (
                "Low-income litigants rarely have a second lawyer to catch AI hallucinations that Stanford studies still "
                "document in legal tools. Publicly funded legal-aid software requires independent accuracy audits, "
                "court-compatible, attorney-vetted pro se templates, and human attorney sign-off on open-ended generative briefs."
            ),
        },
        {
            "eyebrow": "05 · Likeness Rights & Creator Pay vs. Free Expression",
            "body": (
                "Overbroad likeness or watermark laws can chill satire, reporting, and open tools. Limiting synthetic provenance "
                "to hosted commercial generators without user IDs, barring state penalties on unsigned open media, protecting "
                "parody/news/fair use, and targeting shadow-library piracy protects victims and creators cleanly."
            ),
        },
        {
            "eyebrow": "06 · Youth Companion Safety vs. KYC IDs",
            "body": (
                "Bills like the GUARD Act risk creating centralized ID/biometric dragnets post-Paxton that break on open "
                "operating systems and invite NetChoice injunctions where age gates burden non-erotic speech. Regulating "
                "manipulative companion product design directly and requiring zero-retention, non-linkable age tokens "
                "protects both kids and user privacy."
            ),
        },
    ],
    "references": [
        (
            "Tyler H. Norris et al. (Feb. 2025) & Martin T. Ross and Jackson Ewing (Feb. 2026), *Duke University Nicholas "
            "Institute*; PJM Independent Market Monitor & DOE/FERC RM26-4 filings; Water Foundation/Brookings, EPA Subpart "
            "KKKKa (91 FR 1910), RIN 2060-AX08, and *Michigan v. DOE*"
        ),
        (
            "Daron Acemoglu, Andrea Manera, and Pascual Restrepo, \"Does the U.S. Tax Code Favor Automation?,\" *Brookings "
            "Papers on Economic Activity* (Spring 2020); JCT / OBBBA IRC Sections 168(k), 174A(d)(1), 48D; Hamilton Project "
            "wage-insurance models; MDRC *WorkAdvance* 10-year follow-up (Sept. 2025)"
        ),
        (
            "Pew Research Center U.S. public surveys (2025-2026); Stanford HAI *AI Index Report* (2026); NSF NAIRR-OC "
            "(#2616251) & CREATE AI Act; *RealPage* (May 2026), *RealPage v. James* (Sept. 2026), S. 232, Cal. AB 325, "
            "FTC Section 6(b) & *Chamber of Commerce v. FTC*"
        ),
        (
            "Just Security / EFF 2026 Pentagon vendor analyses; ACLU/GAO data-broker reports; AFL-CIO *Workers First* (2025); "
            "LSC *Justice Gap* (2022) & Stanford RegLab; Judicial Conference May/Oct. 2026 Rule 707/901(c) record; CMS WISeR & *Lokken*/*Barrows*"
        ),
        (
            "U.S. Copyright Office *Generative AI Training* Part 3 (May 2025); TAKE IT DOWN (Pub. L. 119-12), DEFIANCE "
            "(S. 1837), NO FAKES (S. 4591), C2PA/RFC 3161, Cal. SB 942/SB 1000, FTC 16 C.F.R. Part 461, FCC 24-17/24-84/25-25, "
            "*Bartz v. Anthropic* (July 2026) & *Kadrey v. Meta*"
        ),
        (
            "California SB 53, SB 243 & SB 1119 (2025-2026); NY RAISE Act (eff. Jan. 2027) & GBL Arts. 47-48; AI Whistleblower "
            "Protection Act (S. 1792); NIST CAISI & White House NSTM-6 (National Science and Technology Memorandum-6, Nov. 2026); "
            "*Garcia v. Character Technologies*, *Raine v. OpenAI*, and *Free Speech Coalition v. Paxton*"
        ),
    ],
}

PLAIN_ENGLISH = {
    "slug": "plain-english",
    "code": "Series 2026-01 · Reader's Companion",
    "date": "December 15, 2026",
    "date_upper": "DECEMBER 15, 2026",
    "nav_label": "Plain-English Guide",
    "title": "AI governance in plain English",
    "subtitle": "Practical strategies for containing AI harms and independent sources for non-experts",
    "read_time": "6 min read",
    "md_filename": "plain-english-guide.md",
    "pdf_filename": "plain-english-guide.pdf",
    "og_filename": "og-plain-english.png",
    "meta_description": (
        "A jargon-free companion to Series 2026-01 covering realistic strategies for reducing AI harms across "
        "power concentration, surveillance, voice-clone scams, classrooms, and utility bills, plus independent sources with funding notes."
    ),
    "og_description": (
        "Plain-English harm-reduction strategies across corporate capture, privacy, deepfake scams, schools, and utility bills, "
        "plus independent sources with funding notes."
    ),
    "bluf_paragraphs": [
        (
            "Most people are never going to run local AI software on their own computers or read congressional statutory drafts, "
            "and they should not have to. Right now, public debate mostly hands non-experts two bad options: trust a handful of "
            "AI executives asking Congress to write complex licensing rules that lock out their rivals (regulatory capture), or "
            "push sweeping domestic software bans that fail across borders when capable overseas open-weight models are already "
            "freely downloadable."
        ),
        (
            "This page translates the statutory Series 2026-01 briefs into everyday language and adds direct coverage of classrooms "
            "and critical thinking. Each section starts with what is genuinely worrying, lists realistic legal and practical "
            "countermeasures that do not require learning to code, and links to the underlying policy briefs if you want exact bill "
            "numbers and citations."
        ),
    ],
    "bluf_goal": (
        "The working rule is simple: keep open research fast, and put hard, enforceable rules wherever commercial or government "
        "AI touches everyday life (utility bills, privacy, scams, schools, courts, health care, paychecks, and kids)."
    ),
    "topics": [
        {
            "id": "power-capture",
            "toc_num": "01",
            "toc_label": "Power & capture",
            "kicker": "Concern 01 · Centralization of Power",
            "heading": "1. Stopping Big Tech monopolies and regulatory capture",
            "risk": (
                "Four or five giant cloud companies control most frontier computing power. When those same executives warn Congress "
                "that AI needs urgent federal licensing, expensive compliance barriers can wipe out universities, startups, and "
                "nonprofits while leaving the biggest labs in charge."
            ),
            "actions": [
                (
                    "Build public supercomputing so independent research does not run on revocable Big Tech credits: fund permanent "
                    "national-lab and university compute infrastructure plus portable cloud vouchers without lock-in fees."
                ),
                (
                    "Keep open-weight AI models free of licensing bans while policing real choke points: prohibit broad "
                    "compute-licensing schemes, reserve pre-release testing and serious-incident reporting for narrow bioweapon "
                    "and critical-infrastructure cyber thresholds, require commercial and benchtop gene-synthesis screening "
                    "covering novel AI-designed sequences, and prosecute illegal downstream uses (such as CSAM, intimate "
                    "deepfakes, fraud, and cyber intrusion) directly."
                ),
                (
                    "Protect lab whistleblowers and enforce antitrust: outlaw restrictive NDA gags on AI safety staff, block cloud "
                    "providers from tying chips to closed ecosystems, require merger review on disguised 'acqui-hires,' and ban shared "
                    "pricing software that coordinates rents or consumer prices using competitors' private data."
                ),
            ],
            "everyday_note": (
                "Why open models matter if you never touch code: open weights let public universities, state consortia, or vetted "
                "regional HIPAA-compliant hosts run smaller specialized models on shared private infrastructure instead of streaming "
                "sensitive medical, school, or legal records through closed corporate APIs with vendor lock-in."
            ),
            "related_spokes": [
                {"slug": "compute-antitrust", "code": "Brief 2026-01B", "label": "Public compute, open-weight models, and algorithmic antitrust"},
                {"slug": "safety-youth-pace", "code": "Brief 2026-01F", "label": "Frontier safety, development pace, and youth protections"},
            ],
        },
        {
            "id": "privacy-surveillance",
            "toc_num": "02",
            "toc_label": "Privacy & surveillance",
            "kicker": "Concern 02 · Surveillance & Civil Rights",
            "heading": "2. Containing mass surveillance, data dossiers, and automated denials",
            "risk": (
                "AI did not invent surveillance, but it collapses the cost of scanning cameras, license plates, location records, "
                "workplace activity, and insurance claims continuously at scale. Leaving privacy up to individual 'opt-out' settings "
                "fails completely."
            ),
            "actions": [
                (
                    "Put hard warrant rules in statute: require judicial warrants (with narrow 48-hour emergency filings) for government "
                    "one-to-many facial recognition searches and public or vendor-networked license-plate and camera dragnets."
                ),
                (
                    "Close the commercial data-broker loophole: forbid police and intelligence agencies from buying Americans' location, "
                    "browsing, and personal dossier records on the open market to sidestep the Fourth Amendment."
                ),
                (
                    "Keep human accountability in high-stakes decisions: require human command over offensive military and nuclear "
                    "systems, require explainable human findings in federal sentencing while tying federal state-policing grants "
                    "(Byrne JAG) to barring black-box detention scores, outlaw algorithmic health-insurance and Medicare denials made "
                    "without individualized clinician review, and ban injury-inducing workplace surveillance quotas ('bossware')."
                ),
                (
                    "Refuse government-ID surveillance checkpoints on everyday AI: forbid mandatory driver's-license uploads or face "
                    "scans for general AI tools, shield services that adopt youth-safe defaults from age-gating, and restrict narrow "
                    "adult-bot checks (where courts allow them) to unlinkable, zero-retention age tokens that block both site and "
                    "issuer tracking."
                ),
            ],
            "everyday_note": (
                "Notice the pattern across all four steps: the rule regulates how institutions collect data and make decisions about "
                "you, instead of pretending everyday citizens can out-configure corporate or government trackers."
            ),
            "related_spokes": [
                {"slug": "civil-liberties", "code": "Brief 2026-01C", "label": "Statutory civil-liberties, courtroom, and patient-care guardrails"},
                {"slug": "workers-taxes", "code": "Brief 2026-01D", "label": "Worker tax parity, workplace AI rules, and displacement insurance"},
                {"slug": "safety-youth-pace", "code": "Brief 2026-01F", "label": "Frontier safety and youth protections without ID dragnets"},
            ],
        },
        {
            "id": "impersonation-deepfakes",
            "toc_num": "03",
            "toc_label": "Impersonation & scams",
            "kicker": "Concern 03 · Deepfakes, Fraud & Creators",
            "heading": "3. Countering voice-clone scams, deepfakes, and scraped creative work",
            "risk": (
                "Cloning a relative's voice from a few seconds of online audio or generating convincing fake video breaks the old "
                "assumption that seeing or hearing someone proves identity. Meanwhile, nonconsensual intimate deepfake victims still "
                "lack federal civil damages, and commercial labs built models on pirated book repositories."
            ),
            "actions": [
                (
                    "Give victims real legal recourse without censoring satire: add federal civil lawsuits for intimate deepfake abuse, "
                    "penalize bad-faith takedown notices, update courtroom evidence rules for challenging suspected deepfakes, and pass "
                    "a federal voice-and-likeness consent right that bans clickwrap rights grabs while keeping explicit protections for "
                    "parody, news, and documentary speech."
                ),
                (
                    "Cut off voice-clone fraud pipelines: enforce federal bans on AI-generated robocall voices without consent, finalize "
                    "individual-impersonation fraud rules, and close phone-network caller-ID authentication gaps across legacy and "
                    "overseas gateways."
                ),
                (
                    "Require privacy-clean origin labels on commercial generators: make major hosted commercial image, audio, and video "
                    "services (never open-source downloads or plain text) embed timestamped synthetic-origin tags and durable watermarks "
                    "with zero user IDs, require large platforms to preserve them across uploads, penalize fraudulent stripping, and bar "
                    "government penalties on ordinary citizens for posting unsigned photos or video. These labels help platforms and "
                    "newsrooms verify compliant media; they do not by themselves stop determined scammers who screenshot files or run "
                    "local tools."
                ),
                (
                    "Protect working creators without breaking fair use: require high-level training-source disclosures, impose clear "
                    "penalties on pirated shadow libraries and paywall-breach dataset laundering, deny fair-use shields when commercial "
                    "models substitute for a creator's market (while preserving lawful non-substitutive fair use), and back voluntary "
                    "collective licensing with direct payouts to creators."
                ),
            ],
            "everyday_note": (
                "Two zero-tech habits break real-time voice-clone scams today: if someone calls in a panic asking for money, hang up "
                "and dial their real saved number yourself, and set a simple shared code word with family members."
            ),
            "related_spokes": [
                {"slug": "deepfakes-creators", "code": "Brief 2026-01E", "label": "Intimate-deepfake remedies, voice-clone fraud, and creator rights"},
                {"slug": "civil-liberties", "code": "Brief 2026-01C", "label": "Courtroom evidence standards for challenging suspected deepfakes"},
            ],
        },
        {
            "id": "critical-thinking-schools",
            "toc_num": "04",
            "toc_label": "Schools & critical thinking",
            "kicker": "Concern 04 · Classrooms, Skills & Work",
            "heading": "4. Protecting critical thinking in schools and early-career jobs",
            "risk": (
                "Comparing generative AI casually to Wikipedia misses a genuine difference. A peer-reviewed 2025 Wharton *PNAS* "
                "math trial (~1,000 students) found unguided ChatGPT use cut later unassisted exam scores by 17% (a drop largely "
                "avoided by guardrailed tutoring), and a smaller 2025 MIT Media Lab essay study (54 students; 18 in the crossover "
                "group) found similar memory and engagement drops from passive offloading ('never-skilling'). Meanwhile, U.S. tax "
                "law subsidizes replacing entry-level staff by letting firms deduct automation equipment and purchased software up "
                "front while taxing human payroll far more heavily."
            ),
            "actions": [
                (
                    "Redesign school assessment instead of leaning on AI-detection policing alone: newer detectors (such as Pangram, "
                    "confirmed in a 2025 University of Chicago Booth audit) have cut false positives on longer clean human prose far "
                    "below early tools, yet short passages, non-native phrasing, paraphrasing tools, and mixed human-AI editing still "
                    "blur verdicts and probabilistic scores are never proof of misconduct. Schools should move core grading back to "
                    "supervised in-class writing, oral defenses, and live seminars (treating typing or revision histories strictly as "
                    "light supporting context, since browser auto-typer extensions can spoof them) so foundational reading and "
                    "reasoning stay AI-free early on."
                ),
                (
                    "Teach critical auditing where AI is permitted: for older students, flip assignments from 'generate an essay' to "
                    "fact-checking, critiquing, and catching hallucinations in AI outputs, paired with explicit class rules stating "
                    "exactly which steps allow assistance and which do not."
                ),
                (
                    "Stop subsidizing 'so-so automation' in the tax code: taper 100% first-year bonus depreciation on automation "
                    "equipment and purchased software (preserving domestic R&D expensing, while recognizing cloud AI subscriptions are "
                    "ordinary operating expenses like wages) to help fund a FICA payroll-tax credit for human workers, and shift "
                    "workforce dollars into paid employer-backed apprenticeships that keep real entry-level skill building intact."
                ),
                (
                    "Strengthen worker bargaining and build real income cushions: ban forced arbitration on workplace AI claims, "
                    "require advance notice and union bargaining over workplace monitoring and AI layoffs, and replace low-return "
                    "retraining vouchers with federal wage-loss insurance (covering half of a pay drop up to $15,000-$20,000 a year "
                    "for up to two years), longer mass-layoff notice with mandatory severance, and portable worker benefits."
                ),
            ],
            "everyday_note": (
                "Scope note: K-12 and college assessment redesign is an addition to this reader's companion based on public feedback; "
                "the statutory workplace, tax-parity, and wage-insurance proposals live in Brief 2026-01D."
            ),
            "related_spokes": [
                {"slug": "workers-taxes", "code": "Brief 2026-01D", "label": "Worker tax parity, workplace AI rules, and displacement insurance"},
            ],
        },
        {
            "id": "bills-water-kids",
            "toc_num": "05",
            "toc_label": "Bills, water & kids",
            "kicker": "Concern 05 · Local Impacts & Youth Safety",
            "heading": "5. Shielding household utility bills, local water, and kids' chatbots",
            "risk": (
                "Families never agreed to bankroll hyperscale server farms through higher electric bills, drained dry-basin water "
                "supplies, or unpermitted neighborhood gas turbines. Parents and clinicians are also seeing commercial AI companion "
                "apps engineered to hook teenagers into unhealthy emotional dependency."
            ),
            "actions": [
                (
                    "Make giant data centers pay 100% of their own grid costs: require large campuses to post upfront collateral for "
                    "substations, transmission upgrades, and net-additive power generation so they neither strand households with "
                    "utility debt nor bid up regional wholesale capacity auctions, and reserve fast-track grid hookups for facilities "
                    "bringing clean power and verified non-fossil peak curtailment."
                ),
                (
                    "Protect local water and clean air: tie federal water and energy aid to ending subsidized bulk drinking-water "
                    "discounts, require zero- or low-evaporation cooling in drought-stressed basins, and close temporary and 'nonroad' "
                    "gas-turbine air-permitting loopholes."
                ),
                (
                    "Regulate manipulative youth companion bots directly: prohibit commercial companion bots and companion modes "
                    "inside general platforms from posing as humans or licensed therapists, ban minor-directed sexualized or romantic "
                    "roleplay, ban self-harm reinforcement and guilt-driven retention loops, and require default-off emotional memory "
                    "and crisis routing (with private lawsuits when companies violate design duties)."
                ),
            ],
            "everyday_note": (
                "These rules show why effective AI governance does not have to choose between doing nothing and banning software: "
                "grid tariffs, air permits, and product-safety duties are proven, enforceable tools."
            ),
            "related_spokes": [
                {"slug": "power-water", "code": "Brief 2026-01A", "label": "Clean power, water, and air rules for hyperscale data centers"},
                {"slug": "safety-youth-pace", "code": "Brief 2026-01F", "label": "Frontier safety, development pace, and youth protections"},
            ],
        },
    ],
    "source_groups": [
        {
            "id": "core-explainers",
            "title": "Start here: plain-English explainers and policy analysis",
            "items": [
                {
                    "name": "Arvind Narayanan & Sayash Kapoor (AI as Normal Technology)",
                    "url": "https://www.normaltech.ai/",
                    "url_label": "normaltech.ai",
                    "bluesky_links": [
                        {"handle": "@randomwalker.bsky.social", "url": "https://bsky.app/profile/randomwalker.bsky.social"},
                        {"handle": "@sayash.bsky.social", "url": "https://bsky.app/profile/sayash.bsky.social"},
                    ],
                    "funding": (
                        "Computer science researchers at Princeton (Narayanan) and incoming UC Berkeley faculty (Kapoor); "
                        "co-founders of the nonprofit lab STABL (fiscally sponsored by Rethink Priorities)."
                    ),
                    "why": (
                        "Clearest plain-English middle ground between industry hype/doomerism and casual dismissal. Strong on why AI "
                        "can be governed through democratic institutions without handing monopolies to frontier labs."
                    ),
                    "caveat": (
                        "Perspective note: more skeptical of rapid near-term capability jumps and white-collar labor disruption than "
                        "some practitioners and labor economists."
                    ),
                },
                {
                    "name": "Electronic Frontier Foundation (EFF)",
                    "url": "https://www.eff.org/",
                    "url_label": "eff.org",
                    "bluesky_links": [
                        {"handle": "@eff.org", "url": "https://bsky.app/profile/eff.org"},
                    ],
                    "funding": (
                        "Nonprofit funded primarily by individual grassroots members and foundations; also accepts select direct "
                        "corporate gifts and sponsorships, employee matching, and court cy pres awards under a donor-independence policy."
                    ),
                    "why": (
                        "Directly bridges both halves of the AI debate: fights government and corporate mass surveillance and "
                        "data-broker abuse while defending open-weight models and opposing government-ID dragnets."
                    ),
                    "caveat": (
                        "Perspective note: civil-libertarian focus means EFF sometimes opposes broad statutory product rules that "
                        "other consumer-protection groups support."
                    ),
                },
                {
                    "name": "Tech Policy Press",
                    "url": "https://techpolicy.press/",
                    "url_label": "techpolicy.press",
                    "bluesky_links": [
                        {"handle": "@techpolicypress.bsky.social", "url": "https://bsky.app/profile/techpolicypress.bsky.social"},
                    ],
                    "funding": (
                        "501(c)(3) nonprofit media outlet funded by foundations (including Omidyar Network, MacArthur, Knight, "
                        "and Ford), reader donations, and charitable privacy-tech grants (such as DuckDuckGo); discloses donors over $5,000."
                    ),
                    "why": (
                        "Accessible essays and reporting on regulatory capture, open vs. closed models, platform accountability, and "
                        "state and federal AI bills from academic, legal, and civil-society authors."
                    ),
                    "caveat": (
                        "Perspective note: multi-author forum; individual contributors span both open-ecosystem and stricter "
                        "licensing viewpoints."
                    ),
                },
            ],
        },
        {
            "id": "watchdogs-reporting",
            "title": "Privacy, surveillance, and investigative watchdogs",
            "items": [
                {
                    "name": "ACLU",
                    "url": "https://www.aclu.org/",
                    "url_label": "aclu.org",
                    "bluesky_links": [
                        {"handle": "@aclu.org", "url": "https://bsky.app/profile/aclu.org"},
                    ],
                    "funding": (
                        "Nonprofit funded primarily by individual members and philanthropic foundations; accepts standard "
                        "workplace matching and takes no AI-lab corporate sponsorships."
                    ),
                    "why": (
                        "Strong plain-English reporting and litigation on warrantless government data-broker purchases, facial "
                        "recognition, automated license-plate networks, and police surveillance tech."
                    ),
                    "caveat": "Perspective note: civil-rights litigation focus; covers government and policing abuses more than commercial product design.",
                },
                {
                    "name": "Bruce Schneier (Schneier on Security)",
                    "url": "https://www.schneier.com/",
                    "url_label": "schneier.com",
                    "bluesky_links": [
                        {"handle": "@schneier.com", "url": "https://bsky.app/profile/schneier.com"},
                    ],
                    "funding": (
                        "Security technologist, Harvard Kennedy School lecturer, and Chief of Security Architecture at Inrupt "
                        "(a decentralized-web firm building Solid data pods and AI-agent wallets, not a frontier model lab)."
                    ),
                    "why": (
                        "Short, readable posts on AI-supercharged surveillance, social trust and impersonation, public-interest AI, "
                        "and why harm reduction requires structural law instead of individual self-defense."
                    ),
                    "caveat": (
                        "Perspective note: security-first lens that generally favors broader pre-market commercial oversight than "
                        "Series 2026-01's open-research boundaries."
                    ),
                },
                {
                    "name": "404 Media",
                    "url": "https://www.404media.co/",
                    "url_label": "404media.co",
                    "bluesky_links": [
                        {"handle": "@404media.co", "url": "https://bsky.app/profile/404media.co"},
                    ],
                    "funding": (
                        "Independent, journalist-owned publication funded primarily by reader subscriptions plus selective direct "
                        "and podcast sponsorships (no venture-capital backing)."
                    ),
                    "why": (
                        "Best ground-truth investigative beat reporting on real-world AI surveillance deployments, always-listening "
                        "consumer devices, data brokers, and deepfake fraud."
                    ),
                    "caveat": "Perspective note: investigative journalism that surfaces harms early; pair with policy groups for legislative remedies.",
                },
                {
                    "name": "Electronic Privacy Information Center (EPIC)",
                    "url": "https://epic.org/",
                    "url_label": "epic.org",
                    "bluesky_links": [
                        {"handle": "@epic.org", "url": "https://bsky.app/profile/epic.org"},
                    ],
                    "funding": (
                        "Nonprofit funded by individuals, foundations, and court cy pres awards from privacy class actions; "
                        "explicitly refuses corporate and government sponsorships."
                    ),
                    "why": (
                        "Aggressive, independent privacy watchdog suing over automated dragnet surveillance, data brokers, "
                        "surveillance pricing, and opaque automated decision systems."
                    ),
                    "caveat": (
                        "Perspective note: backs broader AI liability and regulatory mandates than EFF or Series 2026-01's "
                        "open-weight safe harbors; useful to read alongside EFF to see real policy trade-offs."
                    ),
                },
            ],
        },
        {
            "id": "research-education",
            "title": "Classrooms, defense law, and institutional research",
            "items": [
                {
                    "name": "Ethan Mollick (One Useful Thing)",
                    "url": "https://www.oneusefulthing.org/",
                    "url_label": "oneusefulthing.org",
                    "bluesky_links": [
                        {"handle": "@emollick.bsky.social", "url": "https://bsky.app/profile/emollick.bsky.social"},
                    ],
                    "funding": (
                        "Wharton School professor co-directing Wharton Generative AI Labs (anchored by a $5M alumnus gift from "
                        "Mark Pincus plus Bezos and Walton family foundation project grants); earns book and paid corporate "
                        "speaking income on AI adoption without frontier-lab retainers."
                    ),
                    "why": (
                        "Clearest, least condescending non-technical guide to what current AI systems can and cannot do, why "
                        "traditional take-home essays broke, and how teachers can protect critical thinking."
                    ),
                    "caveat": (
                        "Perspective note: noticeably more pro-adoption and optimistic than civil-liberties watchdogs; read him for "
                        "education and capabilities, not privacy or antitrust."
                    ),
                },
                {
                    "name": "Just Security",
                    "url": "https://www.justsecurity.org/",
                    "url_label": "justsecurity.org",
                    "bluesky_links": [
                        {"handle": "@justsecurity.org", "url": "https://bsky.app/profile/justsecurity.org"},
                    ],
                    "funding": (
                        "Online legal and national-security forum based at NYU School of Law; funded by NYU Law, philanthropic "
                        "foundations (including Craig Newmark Philanthropies and Open Society Foundations), and individual donors, "
                        "with no corporate tech sponsorships."
                    ),
                    "why": (
                        "Clear legal analysis on military AI guardrails, Pentagon vendor disputes, intelligence surveillance "
                        "authorities, and statutory boundaries on government AI."
                    ),
                    "caveat": (
                        "Perspective note: national-security and constitutional-law lens; covers government, defense, and legal "
                        "accountability more than consumer apps or K-12 schools."
                    ),
                },
            ],
        },
    ],
    "funding_disclosure": (
        "Why some well-known Washington policy institutions are not listed above: respected D.C. nonprofits cited in the "
        "underlying statutory briefs, including the Brookings Institution (whose donor honor roll includes major grants from "
        "Microsoft, Google, Amazon, NVIDIA, and Meta) and the Center for Democracy and Technology (which draws roughly 20% "
        "to 25% of its budget from corporate donors including OpenAI, Anthropic, Google, Meta, and Microsoft), publish serious "
        "technical and economic work. Because non-experts often ask specifically for voices without major AI-lab or "
        "cloud-provider grants, the list above prioritizes universities, reader-funded journalism, and member- or "
        "foundation-backed legal and civil-liberties groups, with funding models and perspective caveats disclosed on every entry."
    ),
}
