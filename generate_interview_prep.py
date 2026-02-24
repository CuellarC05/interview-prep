"""
Hibbs Interview Prep App Generator
===================================
This script generates the interview-prep.html file with the embedded logo.
To create a NEW interview prep, just edit the INTERVIEW_DATA section below
and run this script again.
"""
import base64
import os

# ============================================================
# CONFIGURATION — Edit for each new interview
# ============================================================
INTERVIEW_CONFIG = {
    "title": "Childcare Costs, Access & Affordability",
    "subtitle": "TV Interview — February 2026",
    "date": "February 25, 2026",
    "format": "TV set, online audience (general public)",
}

# Key stats that appear in the top banner
STATS_BANNER = [
    {"value": "52%", "label": "TX childcare price increase (2009–2022)"},
    {"value": "51%", "label": "U.S. population in childcare deserts"},
    {"value": "9–13%", "label": "East TX income spent on childcare (benchmark: 7%)"},
    {"value": "39", "label": "Tyler-area zip codes classified as childcare deserts (2025)"},
]

# Topics and speaker notes — one card per interviewer talking point
TOPIC_CARDS = [
    {
        "id": "affordability",
        "label": "Affordability",
        "number": "Talking Point 1",
        "timing": "~90 sec",
        "question": "State of childcare affordability in Texas and compared to other states / the nation",
        "note": """
                <p><b>Open with the big picture:</b><br>
                "Childcare has become one of the <b>largest household expenses in America</b>, often rivaling housing. Nationally, the cost of caring for one infant now exceeds average rent in <span class="key-stat">17 states</span>, and it's higher than in-state public college tuition in <span class="key-stat">38 states</span>. Let that sink in — families are paying more for baby care than for a college education."</p>

                <p><b>Now Texas specifically:</b><br>
                "In Texas, childcare costs have risen even faster than the national average. Between 2009 and 2022, preschool care prices in Texas rose <span class="key-stat">52%</span> — compared to <span class="key-stat">42% nationally</span> and just <span class="key-stat">36% for general inflation</span>. So childcare costs are outpacing not only wages but also the overall cost of living."</p>

                <p><b>Bring it to East Texas:</b><br>
                "Here in East Texas, we developed what we call the Childcare Affordability Index at the Hibbs Institute. The federal benchmark says childcare should cost no more than <span class="key-stat">7% of household income</span>. But across all 23 East Texas counties we studied, <b>not a single county meets that standard</b>. Families here are spending between <span class="key-stat">9% and 13%</span> of their income on childcare — and that's based on median income, meaning lower-income families are stretched even thinner."</p>

                <span class="transition">↳ Transition: "And that brings us to who's feeling this the most…"</span>
        """,
        "source": "Sources: EPI, Hibbs Outlook Feb 2026, National Database of Childcare Prices",
        "tip_do": None,
        "tip_dont": None,
    },
    {
        "id": "impact",
        "label": "Who Is Impacted",
        "number": "Talking Point 2",
        "timing": "~75 sec",
        "question": "Who is most impacted and how",
        "note": """
                <p><b>Start with families:</b><br>
                "The burden falls hardest on <b>lower-income families</b>. Remember, the 9%–13% figure we just discussed is based on median household income. If you earn less than the median — and many families in East Texas do — that share climbs substantially."</p>

                <p><b>Specifically mothers:</b><br>
                "Women, especially mothers, bear a disproportionate impact. A national poll by the Washington Post found that <span class="key-stat">more than three-quarters of mothers</span> and about <span class="key-stat">half of fathers</span> have turned down work opportunities, changed jobs, or left the workforce entirely because they lacked reliable childcare."</p>

                <p><b>Workforce consequences:</b><br>
                "This is not just a family issue — it's a workforce issue. Communities with childcare deserts tend to see <b>lower labor force participation rates</b>, roughly <span class="key-stat">3 percentage points lower</span>, and even more in low-income areas. That means fewer workers, less economic output, and less tax revenue for the entire community."</p>

                <span class="transition">↳ Transition: "And when we talk about these deserts, East Texas has a particularly serious challenge…"</span>
        """,
        "source": "Sources: Washington Post/Pew, Hibbs Outlook, Center for American Progress",
        "tip_do": None,
        "tip_dont": None,
    },
    {
        "id": "deserts",
        "label": "Childcare Deserts",
        "number": "Talking Point 3",
        "timing": "~75 sec",
        "question": "Childcare deserts",
        "note": """
                <p><b>Define it for the audience:</b><br>
                "A childcare desert is a term coined by the Center for American Progress. It means an area where the number of licensed childcare facilities is very low compared to local demand. Think of it like a food desert, but for families needing care for their children."</p>

                <p><b>National scope:</b><br>
                "Nationally, <span class="key-stat">more than half the U.S. population — 51% —</span> lives in a childcare desert. The situation is worse in rural areas, where about <span class="key-stat">three out of five communities</span> lack sufficient childcare options."</p>

                <p><b>East Texas reality:</b><br>
                "Right here in the Tyler area, <span class="key-stat">39 zip codes</span> were classified as childcare deserts in 2025, according to Children at Risk. The COVID-19 pandemic accelerated provider closures, and staffing shortages — driven in part by low wages in the early-childhood workforce — have made it very hard for the system to recover."</p>

                <p>"When parents can't find formal childcare, they're forced into tough choices — they may rely on unlicensed care, lean on family members, or simply <b>leave their jobs</b>. None of those are sustainable solutions."</p>

                <span class="transition">↳ Transition: "So what can actually be done about this…"</span>
        """,
        "source": "Sources: Center for American Progress, Children at Risk, Tyler Morning Telegraph (Dec 2025)",
        "tip_do": None,
        "tip_dont": None,
    },
    {
        "id": "solutions",
        "label": "Solutions",
        "number": "Talking Point 4",
        "timing": "~90 sec",
        "question": "Short-term and long-term solutions",
        "note": """
                <p><b>Frame it as two horizons:</b><br>
                "There's no single fix here — we need both immediate relief and structural change."</p>

                <p><b>Short-term (now):</b></p>
                <p>
                "In the short term, expanding <b>childcare subsidy programs</b> so they reach more working families is critical. Many families earn too much to qualify for current programs but too little to afford full-price care. There's also an opportunity to support the existing childcare workforce — <b>wage supplements or bonuses for childcare workers</b> can slow the staff exodus that's shrinking capacity. The state can also <b>streamline licensing</b> to make it easier for new providers to open, especially in rural areas."</p>

                <p><b>Long-term (systemic):</b></p>
                <p>
                "Longer term, we need to treat childcare like what it really is: <b>economic infrastructure</b> — just like roads or broadband. That means sustained public investment. States that have expanded access to Pre-K or created public-private childcare partnerships have seen <b>stronger female employment growth</b> and broader economic gains. East Texas would benefit from similar models, especially given our rural composition."</p>

                <p>"We also need to invest in the <b>early-childhood education pipeline</b> — training and credentialing programs that make careers in childcare viable and attractive."</p>

                <span class="transition">↳ Transition: "And some of this can start right here, at the local level…"</span>
        """,
        "source": "Sources: Hibbs Outlook analysis, CAP policy recommendations",
        "tip_do": '"Childcare is economic infrastructure — like roads and broadband."',
        "tip_dont": "Don't frame it as just a \"women's issue\" — it's a workforce and economic competitiveness issue.",
    },
    {
        "id": "local",
        "label": "Local Leaders",
        "number": "Talking Point 5",
        "timing": "~75 sec",
        "question": "Is there a way for local elected leaders to provide relief?",
        "note": """
                <p><b>Be practical and concrete:</b><br>
                "Absolutely. Local leaders don't need to wait for state or federal policy. There are things they can do right now."</p>

                <p><b>Actionable examples:</b></p>
                <p>
                "First, <b>zoning and permitting</b> — local governments can review zoning codes to make it easier to open home-based or small-center childcare in residential areas. Many potential providers are blocked by outdated zoning rules."</p>

                <p>"Second, <b>public-private partnerships</b>. Some cities have converted underused public buildings — community centers, closed schools — into childcare spaces. Others offer <b>tax incentives or grants</b> for employers who create on-site or near-site childcare."</p>

                <p>"Third, local leaders can leverage <b>federal and state funding</b> more strategically. Programs like the Child Care and Development Fund exist but require local coordination to maximize their reach. Elected officials can also advocate at the state level for more resources directed to areas classified as childcare deserts."</p>

                <p>"And finally, <b>data matters</b>. As researchers, what we encourage is evidence-based decisions. The Hibbs Institute's work mapping childcare affordability across East Texas counties gives leaders the evidence to target interventions where they will have the greatest impact."</p>

                <span class="transition">↳ Transition: "And this connects to a bigger trend we're watching — birth rates…"</span>
        """,
        "source": "Sources: Hibbs policy analysis, CCDF federal guidelines",
        "tip_do": None,
        "tip_dont": None,
    },
    {
        "id": "births",
        "label": "Birth Rates",
        "number": "Talking Point 6",
        "timing": "~60 sec",
        "question": "How are birth rates affected?",
        "note": """
                <p><b>Connect the dots clearly:</b><br>
                "This is a question that economists and demographers are paying a lot of attention to. There's growing evidence that <b>the cost and availability of childcare influences family formation decisions</b>. When having a child means absorbing an expense that can exceed college tuition — and doing so with limited support — many families delay having children or have fewer than they originally planned."</p>

                <p><b>Frame the cycle:</b><br>
                "It creates a cycle: fewer births mean fewer children entering schools, which affects school funding, which affects community investment, which affects the local economy over time. For a region like East Texas, where population growth is an important part of the economic development story, childcare affordability is directly tied to our <b>long-term demographic and economic health</b>."</p>

                <p><b>Close strong:</b><br>
                "If we want families to choose East Texas — to <b>live here, work here, and grow here</b> — we have to make sure the infrastructure is in place to support them. And childcare is a foundational piece of that infrastructure."</p>
        """,
        "source": "Sources: Demographic research, Hibbs regional analysis",
        "tip_do": '"Childcare isn\'t just about today\'s families — it\'s about whether our region can attract and retain the workforce of tomorrow."',
        "tip_dont": "Don't overstate the birth rate link — say \"growing evidence\" rather than making causal claims.",
    },
]

# Practice mode data
PRACTICE_QUESTIONS = [
    {
        "q": "Can you tell us about the state of childcare affordability in Texas — and how it compares nationally?",
        "points": [
            "Infant care exceeds rent in 17 states, exceeds college tuition in 38 states",
            "Texas preschool costs up 52% (2009–2022) vs. 42% nationally vs. 36% general inflation",
            "East TX: families spend 9–13% of income; federal benchmark is 7%",
            "ZERO East Texas counties meet the affordability standard",
        ]
    },
    {
        "q": "Who is most impacted by this crisis, and how does it affect them?",
        "points": [
            "Lower-income families hit hardest — 9–13% is based on median income, so poorer families pay even more",
            "75%+ of mothers and ~50% of fathers have turned down work or left jobs due to childcare",
            "Childcare deserts reduce labor force participation by ~3 percentage points",
            "It's a workforce issue, not just a family issue",
        ]
    },
    {
        "q": "What exactly is a childcare desert, and how does East Texas fit into this picture?",
        "points": [
            "Coined by Center for American Progress — area with very few licensed providers relative to demand",
            "51% of the U.S. population lives in a childcare desert",
            "3 out of 5 rural communities lack sufficient childcare",
            "39 Tyler-area zip codes classified as deserts in 2025",
            "COVID closures + low wages in early-child workforce worsened the problem",
        ]
    },
    {
        "q": "What are some short-term and long-term solutions to this problem?",
        "points": [
            "Short: expand subsidy eligibility, wage supplements for childcare workers, streamline licensing",
            "Long: treat childcare as economic infrastructure (like roads, broadband)",
            "States that expanded access saw stronger female employment growth",
            "Invest in early-childhood education pipeline — training and credentialing",
        ]
    },
    {
        "q": "Is there anything local elected leaders can do to help?",
        "points": [
            "Update zoning to allow home-based and small-center childcare",
            "Public-private partnerships — convert underused buildings into childcare spaces",
            "Tax incentives for employers offering on-site childcare",
            "Better leverage federal funds like the Child Care and Development Fund",
            "Use data like the Hibbs Affordability Index to target interventions",
        ]
    },
    {
        "q": "How are birth rates connected to childcare costs?",
        "points": [
            "Growing evidence that cost and availability influence family formation decisions",
            "When childcare costs more than college, families delay or reduce children",
            "Fewer births → less school enrollment → less funding → weaker local economy",
            "For East Texas: childcare affordability is tied to long-term demographic health",
            "Close: 'If we want families to grow here, the infrastructure has to be here'",
        ]
    },
]

# Quick-reference cheat sheet cards
CHEATSHEET_CARDS = [
    {
        "icon": "💰",
        "title": "Cost Comparisons",
        "items": [
            ("Infant care > average rent in", "17 states"),
            ("Infant care > college tuition in", "38 states"),
            ("TX preschool costs up", "52% (2009–22)"),
            ("U.S. preschool costs up", "~42%"),
            ("General inflation (CPI) up", "36%"),
            ("Federal affordability benchmark", "≤ 7% of income"),
            ("East TX families spend", "9–13% of income"),
            ("ET counties meeting 7% benchmark", "0 of 23"),
        ]
    },
    {
        "icon": "🏜️",
        "title": "Childcare Deserts",
        "items": [
            ("U.S. pop. in deserts", "51%"),
            ("Rural communities lacking care", "~3 in 5"),
            ("Tyler-area desert zip codes", "39 (2025)"),
            ("Coined by", "Center for American Progress"),
            ("Like a food desert but for childcare", ""),
        ]
    },
    {
        "icon": "👩‍💼",
        "title": "Workforce Impact",
        "items": [
            ("Mothers who scaled back work", ">75%"),
            ("Fathers who scaled back work", "~50%"),
            ("Labor participation drop in deserts", "~3 pp"),
            ("Worse in low-income areas", ""),
            ("Source", "Washington Post national poll"),
        ]
    },
    {
        "icon": "🏗️",
        "title": "East Texas Context",
        "items": [
            ("COVID accelerated provider closures", ""),
            ("Ongoing staffing shortages", ""),
            ("Low wages in early-child workforce", ""),
            ("Counties studied by Hibbs", "23"),
            ("Data sources", "Children at Risk + Hibbs"),
            ("Also in", "Tyler Today Magazine"),
        ]
    },
    {
        "icon": "🔑",
        "title": "Suggested Sound Bites",
        "items": [
            ('"Childcare is economic infrastructure"', ""),
            ('"More than college tuition for a baby"', ""),
            ('"Not a single East Texas county meets the federal standard"', ""),
            ('"3 out of 5 rural communities lack enough childcare"', ""),
            ('"This is a workforce issue, not just a family issue"', ""),
            ('"If we want families to grow here, the infrastructure has to be here"', ""),
        ]
    },
    {
        "icon": "📚",
        "title": "Source Quick-Ref",
        "items": [
            ("Economic Policy Institute (EPI)", ""),
            ("Center for American Progress (CAP)", ""),
            ("National Database of Childcare Prices", ""),
            ("U.S. Census Bureau ACS (2019–2023)", ""),
            ("Children at Risk (TX closures)", ""),
            ("HHS / CCDF (7% benchmark)", ""),
            ("Hibbs Outlook Feb 2026", ""),
        ]
    },
]

ON_CAMERA_TIPS = [
    'Speak to the <b>camera</b>, not the interviewer — your audience is at home',
    'Keep answers to <b>60–90 seconds max</b> per question',
    'Lead with the <b>headline number</b>, then give context',
    'Use <b>everyday comparisons</b> — "more than college tuition," "more than rent"',
    'Mention <b>"East Texas"</b> and <b>"Tyler area"</b> by name — localize it',
    'End strong: always tie back to <b>what families experience</b>',
    'Avoid jargon — say "share of income" instead of "affordability index"',
    'Have <b>one personal or vivid example</b> ready if the conversation goes long',
]

# ============================================================
# PATHS
# ============================================================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(
    os.path.dirname(SCRIPT_DIR),
    "..", "7. Hibbs Branding", "Logos",
    "utt_rgb_Level_1C_Hibbs_horizontal-white.png"
)
# Fallback absolute path
if not os.path.exists(LOGO_PATH):
    LOGO_PATH = r"C:\Users\ccuel\OneDrive - University of Texas at Tyler\Hibbs Institute UT Tyler\7. Hibbs Branding\Logos\utt_rgb_Level_1C_Hibbs_horizontal-white.png"

OUTPUT_PATH = os.path.join(SCRIPT_DIR, "interview-prep.html")


# ============================================================
# BUILD HTML
# ============================================================
def get_logo_data_uri():
    with open(LOGO_PATH, 'rb') as f:
        b64 = base64.b64encode(f.read()).decode('utf-8')
    return f'data:image/png;base64,{b64}'


def build_stats_banner():
    cards = ""
    for s in STATS_BANNER:
        cards += f'''
        <div class="stat-card">
            <div class="stat-value">{s["value"]}</div>
            <div class="stat-label">{s["label"]}</div>
        </div>'''
    return f'<div class="stats-banner">{cards}\n    </div>'


def build_topic_tabs():
    tabs = '<button class="topic-tab active" onclick="filterTopic(\'all\')">All Questions</button>\n'
    seen = set()
    for card in TOPIC_CARDS:
        if card["id"] not in seen:
            tabs += f'            <button class="topic-tab" onclick="filterTopic(\'{card["id"]}\')">{card["label"]}</button>\n'
            seen.add(card["id"])
    return tabs


def build_question_cards():
    html = ""
    for card in TOPIC_CARDS:
        tips_html = ""
        if card.get("tip_do") or card.get("tip_dont"):
            tips_html = '<div class="tips-grid">'
            if card.get("tip_do"):
                tips_html += f'''
                <div class="tip-do">
                    <strong>✅ Do say</strong>
                    {card["tip_do"]}
                </div>'''
            if card.get("tip_dont"):
                tips_html += f'''
                <div class="tip-dont">
                    <strong>❌ Avoid saying</strong>
                    {card["tip_dont"]}
                </div>'''
            tips_html += '</div>'

        html += f'''
        <div class="question-card" data-topic="{card["id"]}">
            <span class="q-number">{card["number"]}</span>
            <span class="timing">{card["timing"]}</span>
            <div class="q-text">{card["question"]}</div>
            <div class="speaker-note">{card["note"]}
            </div>
            {tips_html}
            <span class="source-tag">{card["source"]}</span>
        </div>
        '''
    return html


def build_practice_js():
    import json
    return json.dumps(PRACTICE_QUESTIONS, indent=8)


def build_cheatsheet():
    html = ""
    for card in CHEATSHEET_CARDS:
        items = ""
        for label, val in card["items"]:
            if val:
                items += f'<li>{label} <span class="cv">{val}</span></li>\n'
            else:
                items += f'<li>{label}</li>\n'
        html += f'''
            <div class="cheat-card">
                <h3>{card["icon"]} {card["title"]}</h3>
                <ul>{items}</ul>
            </div>'''
    return html


def build_camera_tips():
    items = "\n".join(f"                <li>{tip}</li>" for tip in ON_CAMERA_TIPS)
    return items


def generate_html():
    logo_uri = get_logo_data_uri()
    config = INTERVIEW_CONFIG

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hibbs Institute — Interview Prep</title>
    <style>
        /* ============================================
           UT TYLER MARKETING COLORS
           Official: Navy #00274C, Blue #003D6B,
           Orange #BF5700, Gold #A6811E
           ============================================ */
        :root {{
            --utt-navy: #00274C;
            --utt-blue: #003D6B;
            --utt-orange: #BF5700;
            --utt-orange-light: #FFF3E8;
            --utt-gold: #A6811E;
            --utt-gold-light: #F9F1DC;
            --blue-accent: #1A5276;
            --blue-light: #E8F0F8;
            --gray-50: #F9FAFB;
            --gray-100: #F3F4F6;
            --gray-200: #E5E7EB;
            --gray-400: #9CA3AF;
            --gray-600: #4B5563;
            --gray-700: #374151;
            --gray-800: #1F2937;
            --green: #059669;
            --green-light: #D1FAE5;
            --red: #DC2626;
            --red-light: #FEE2E2;
        }}

        * {{ margin: 0; padding: 0; box-sizing: border-box; }}

        body {{
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            background: var(--gray-50);
            color: var(--gray-800);
            line-height: 1.6;
        }}

        /* ====== HEADER ====== */
        .header {{
            background: linear-gradient(135deg, var(--utt-navy) 0%, var(--utt-blue) 100%);
            color: white;
            padding: 1.25rem 2rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 1rem;
            box-shadow: 0 2px 10px rgba(0,0,0,0.2);
        }}
        .header-left {{
            display: flex;
            align-items: center;
            gap: 1.25rem;
        }}
        .header-logo {{
            height: 48px;
            width: auto;
            flex-shrink: 0;
        }}
        .header-text h1 {{
            font-size: 1.15rem;
            font-weight: 700;
            letter-spacing: -0.01em;
            line-height: 1.2;
        }}
        .header-text p {{
            color: var(--utt-orange);
            font-size: 0.82rem;
            font-weight: 500;
        }}
        .header-right {{
            display: flex;
            gap: 0.6rem;
            flex-wrap: wrap;
        }}
        .mode-btn {{
            padding: 0.45rem 1rem;
            border: 2px solid var(--utt-orange);
            background: transparent;
            color: var(--utt-orange);
            border-radius: 8px;
            font-size: 0.82rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s;
        }}
        .mode-btn:hover, .mode-btn.active {{
            background: var(--utt-orange);
            color: white;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 1.5rem;
        }}

        /* ====== INTERVIEW INFO BAR ====== */
        .info-bar {{
            background: var(--utt-orange-light);
            border-left: 4px solid var(--utt-orange);
            border-radius: 8px;
            padding: 0.75rem 1.25rem;
            margin-bottom: 1.25rem;
            font-size: 0.85rem;
            color: var(--gray-700);
            display: flex;
            flex-wrap: wrap;
            gap: 1.5rem;
        }}
        .info-bar span {{ font-weight: 600; color: var(--utt-navy); }}

        /* ====== STATS BANNER ====== */
        .stats-banner {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 1rem;
            margin-bottom: 1.5rem;
        }}
        .stat-card {{
            background: white;
            border-radius: 12px;
            padding: 1rem 1.25rem;
            border-left: 4px solid var(--utt-orange);
            box-shadow: 0 1px 3px rgba(0,0,0,0.08);
        }}
        .stat-card .stat-value {{
            font-size: 1.5rem;
            font-weight: 800;
            color: var(--utt-navy);
        }}
        .stat-card .stat-label {{
            font-size: 0.78rem;
            color: var(--gray-600);
            margin-top: 0.15rem;
        }}

        /* ====== TOPIC NAV ====== */
        .topic-nav {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 1.5rem;
        }}
        .topic-tab {{
            padding: 0.45rem 0.9rem;
            border: 1px solid var(--gray-200);
            background: white;
            border-radius: 20px;
            font-size: 0.82rem;
            cursor: pointer;
            transition: all 0.2s;
            color: var(--gray-700);
            font-weight: 500;
        }}
        .topic-tab:hover {{
            border-color: var(--utt-blue);
            color: var(--utt-blue);
        }}
        .topic-tab.active {{
            background: var(--utt-navy);
            color: white;
            border-color: var(--utt-navy);
        }}

        /* ====== QUESTION CARDS ====== */
        .notes-section {{ display: none; }}
        .notes-section.visible {{ display: block; }}

        .question-card {{
            background: white;
            border-radius: 12px;
            padding: 1.5rem 2rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 1px 3px rgba(0,0,0,0.08);
            border-left: 4px solid var(--utt-blue);
        }}
        .question-card .q-number {{
            display: inline-block;
            background: var(--utt-navy);
            color: var(--utt-orange);
            font-size: 0.68rem;
            font-weight: 700;
            padding: 0.2rem 0.6rem;
            border-radius: 5px;
            margin-bottom: 0.5rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}
        .question-card .q-text {{
            font-size: 1.1rem;
            font-weight: 700;
            color: var(--utt-navy);
            margin-bottom: 0.75rem;
        }}
        .speaker-note {{
            color: var(--gray-700);
            font-size: 0.95rem;
            line-height: 1.7;
        }}
        .speaker-note p {{ margin-bottom: 0.75rem; }}
        .speaker-note .key-stat {{
            background: var(--utt-gold-light);
            padding: 0.15rem 0.5rem;
            border-radius: 4px;
            font-weight: 600;
            color: var(--utt-navy);
            white-space: nowrap;
        }}
        .speaker-note .transition {{
            display: block;
            margin-top: 0.75rem;
            font-style: italic;
            color: var(--blue-accent);
            font-size: 0.88rem;
        }}
        .timing {{
            display: inline-block;
            background: var(--blue-light);
            color: var(--utt-blue);
            font-size: 0.73rem;
            font-weight: 600;
            padding: 0.15rem 0.5rem;
            border-radius: 4px;
            margin-left: 0.5rem;
        }}
        .source-tag {{
            display: inline-block;
            background: var(--gray-100);
            color: var(--gray-600);
            font-size: 0.68rem;
            padding: 0.15rem 0.5rem;
            border-radius: 3px;
            margin-top: 0.5rem;
        }}

        .tips-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1rem;
            margin-top: 0.75rem;
        }}
        .tip-do, .tip-dont {{
            padding: 0.75rem 1rem;
            border-radius: 8px;
            font-size: 0.85rem;
        }}
        .tip-do {{ background: var(--green-light); border-left: 3px solid var(--green); }}
        .tip-dont {{ background: var(--red-light); border-left: 3px solid var(--red); }}
        .tip-do strong, .tip-dont strong {{
            display: block; margin-bottom: 0.25rem;
            font-size: 0.73rem; text-transform: uppercase; letter-spacing: 0.05em;
        }}
        .tip-do strong {{ color: var(--green); }}
        .tip-dont strong {{ color: var(--red); }}

        /* ====== ON-CAMERA TIPS ====== */
        .camera-tips {{
            background: white;
            border-radius: 12px;
            padding: 1.25rem 1.75rem;
            margin-bottom: 1.5rem;
            border-left: 4px solid var(--utt-orange);
            box-shadow: 0 1px 3px rgba(0,0,0,0.08);
        }}
        .camera-tips h3 {{
            color: var(--utt-orange);
            margin-bottom: 0.75rem;
            font-size: 1rem;
        }}
        .camera-tips ul {{ columns: 2; column-gap: 2rem; list-style: disc; padding-left: 1.25rem; }}
        .camera-tips li {{ font-size: 0.86rem; margin-bottom: 0.4rem; color: var(--gray-700); }}

        /* ====== PRACTICE MODE ====== */
        .practice-section {{ display: none; }}
        .practice-section.visible {{ display: block; }}
        .practice-card {{
            background: white;
            border-radius: 12px;
            padding: 2rem;
            margin-bottom: 1.5rem;
            box-shadow: 0 1px 3px rgba(0,0,0,0.08);
            text-align: center;
        }}
        .practice-q {{
            font-size: 1.3rem;
            font-weight: 700;
            color: var(--utt-navy);
            margin-bottom: 1.5rem;
            line-height: 1.4;
        }}
        .practice-controls {{
            display: flex;
            gap: 0.75rem;
            justify-content: center;
            flex-wrap: wrap;
            margin-bottom: 1rem;
        }}
        .btn {{
            padding: 0.6rem 1.5rem;
            border-radius: 8px;
            font-size: 0.88rem;
            font-weight: 600;
            cursor: pointer;
            border: none;
            transition: all 0.2s;
        }}
        .btn-primary {{ background: var(--utt-navy); color: white; }}
        .btn-primary:hover {{ background: var(--utt-blue); }}
        .btn-secondary {{
            background: var(--gray-100); color: var(--gray-700);
            border: 1px solid var(--gray-200);
        }}
        .btn-secondary:hover {{ background: var(--gray-200); }}
        .btn-orange {{ background: var(--utt-orange); color: white; }}
        .btn-orange:hover {{ opacity: 0.9; }}

        .reveal-box {{
            display: none; text-align: left;
            background: var(--utt-gold-light);
            border-radius: 10px;
            padding: 1.25rem 1.5rem;
            margin-top: 1rem;
            border-left: 4px solid var(--utt-gold);
        }}
        .reveal-box.show {{ display: block; }}
        .reveal-box h4 {{ color: var(--utt-navy); margin-bottom: 0.5rem; }}
        .reveal-box p, .reveal-box li {{ font-size: 0.9rem; color: var(--gray-700); }}
        .reveal-box ul {{ margin-left: 1.25rem; margin-top: 0.25rem; }}

        .timer-bar {{
            display: flex; align-items: center; justify-content: center;
            gap: 1rem; margin: 1.5rem 0;
        }}
        .timer-display {{
            font-size: 2.5rem; font-weight: 800;
            color: var(--utt-navy); font-variant-numeric: tabular-nums;
        }}
        .timer-label {{ font-size: 0.78rem; color: var(--gray-400); }}

        .progress-bar {{
            width: 100%; height: 6px; background: var(--gray-200);
            border-radius: 3px; margin-bottom: 1.5rem; overflow: hidden;
        }}
        .progress-fill {{
            height: 100%;
            background: linear-gradient(90deg, var(--utt-orange), var(--utt-navy));
            border-radius: 3px; transition: width 0.3s;
        }}

        /* ====== CHEAT SHEET ====== */
        .cheatsheet-section {{ display: none; }}
        .cheatsheet-section.visible {{ display: block; }}
        .cheatsheet-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
            gap: 1rem;
        }}
        .cheat-card {{
            background: white; border-radius: 12px;
            padding: 1.25rem 1.5rem;
            box-shadow: 0 1px 3px rgba(0,0,0,0.08);
        }}
        .cheat-card h3 {{
            color: var(--utt-navy); font-size: 1rem;
            margin-bottom: 0.5rem; padding-bottom: 0.5rem;
            border-bottom: 2px solid var(--utt-gold-light);
        }}
        .cheat-card ul {{ list-style: none; padding: 0; }}
        .cheat-card li {{
            padding: 0.35rem 0; font-size: 0.86rem; color: var(--gray-700);
            border-bottom: 1px solid var(--gray-100);
            display: flex; justify-content: space-between;
        }}
        .cheat-card li:last-child {{ border: none; }}
        .cheat-card li .cv {{ font-weight: 700; color: var(--utt-navy); }}

        /* ====== FOOTER ====== */
        .footer {{
            text-align: center;
            padding: 1.5rem;
            color: var(--gray-400);
            font-size: 0.75rem;
            border-top: 1px solid var(--gray-200);
            margin-top: 2rem;
        }}
        .footer a {{ color: var(--utt-blue); text-decoration: none; }}

        /* ====== PRINT ====== */
        @media print {{
            .header {{ padding: 1rem; }}
            .mode-btn, .practice-section, .timer-bar, .practice-controls {{ display: none !important; }}
            .notes-section {{ display: block !important; }}
            .question-card {{ break-inside: avoid; box-shadow: none; border: 1px solid #ddd; }}
        }}

        /* ====== MOBILE ====== */
        @media (max-width: 768px) {{
            .header {{
                padding: 1rem;
                flex-direction: column;
                text-align: center;
            }}
            .header-left {{
                flex-direction: column;
                gap: 0.5rem;
            }}
            .header-logo {{ height: 36px; }}
            .header-text h1 {{ font-size: 1rem; }}
            .header-right {{
                justify-content: center;
                width: 100%;
            }}
            .mode-btn {{
                padding: 0.4rem 0.7rem;
                font-size: 0.75rem;
                flex: 1;
                min-width: 0;
                text-align: center;
            }}
            .container {{ padding: 0.75rem; }}
            .info-bar {{ flex-direction: column; gap: 0.4rem; font-size: 0.8rem; padding: 0.6rem 1rem; }}
            .stats-banner {{
                grid-template-columns: 1fr 1fr;
                gap: 0.6rem;
            }}
            .stat-card {{ padding: 0.75rem 1rem; }}
            .stat-card .stat-value {{ font-size: 1.2rem; }}
            .stat-card .stat-label {{ font-size: 0.68rem; }}
            .topic-nav {{ gap: 0.35rem; }}
            .topic-tab {{ padding: 0.3rem 0.6rem; font-size: 0.75rem; }}
            .question-card {{ padding: 1rem 1.25rem; }}
            .question-card .q-text {{ font-size: 0.98rem; }}
            .speaker-note {{ font-size: 0.86rem; }}
            .speaker-note .key-stat {{ white-space: normal; font-size: 0.83rem; }}
            .tips-grid {{ grid-template-columns: 1fr; }}
            .camera-tips {{ padding: 1rem; }}
            .camera-tips ul {{ columns: 1; }}
            .cheatsheet-grid {{ grid-template-columns: 1fr; }}
            .practice-card {{ padding: 1.25rem; }}
            .practice-q {{ font-size: 1.1rem; }}
            .timer-display {{ font-size: 2rem; }}
            .btn {{ padding: 0.5rem 1rem; font-size: 0.82rem; }}
        }}

        @media (max-width: 400px) {{
            .stats-banner {{ grid-template-columns: 1fr; }}
            .mode-btn {{ font-size: 0.7rem; padding: 0.35rem 0.5rem; }}
            .header-text h1 {{ font-size: 0.9rem; }}
        }}
    </style>
</head>
<body>

<div class="header">
    <div class="header-left">
        <img src="{logo_uri}" alt="Hibbs Institute" class="header-logo">
        <div class="header-text">
            <h1>Interview Prep</h1>
            <p>{config["title"]} — {config["subtitle"]}</p>
        </div>
    </div>
    <div class="header-right">
        <button class="mode-btn active" onclick="switchMode('notes')">📝 Speaker Notes</button>
        <button class="mode-btn" onclick="switchMode('practice')">🎤 Practice</button>
        <button class="mode-btn" onclick="switchMode('cheatsheet')">📊 Quick Stats</button>
    </div>
</div>

<div class="container">

    <div class="info-bar">
        <div>📅 <span>Date:</span> {config["date"]}</div>
        <div>🎥 <span>Format:</span> {config["format"]}</div>
        <div>📋 <span>Topic:</span> {config["title"]}</div>
    </div>

    {build_stats_banner()}

    <!-- ======== SPEAKER NOTES ======== -->
    <div class="notes-section visible" id="notes-section">
        <div class="camera-tips">
            <h3>🎥 On-Camera Reminders</h3>
            <ul>
{build_camera_tips()}
            </ul>
        </div>

        <div class="topic-nav">
            {build_topic_tabs()}
        </div>

        {build_question_cards()}
    </div>

    <!-- ======== PRACTICE MODE ======== -->
    <div class="practice-section" id="practice-section">
        <div class="progress-bar">
            <div class="progress-fill" id="progress-fill" style="width: 0%"></div>
        </div>
        <div class="timer-bar">
            <div>
                <div class="timer-display" id="timer">0:00</div>
                <div class="timer-label">Response Timer</div>
            </div>
        </div>
        <div class="practice-card" id="practice-card">
            <div class="practice-q" id="practice-q"></div>
            <div class="practice-controls">
                <button class="btn btn-primary" onclick="toggleTimer()" id="timer-btn">▶ Start Timer</button>
                <button class="btn btn-orange" onclick="revealAnswer()">💡 Show Key Points</button>
                <button class="btn btn-secondary" onclick="nextQuestion()">Next Question →</button>
            </div>
            <div class="reveal-box" id="reveal-box"></div>
        </div>
        <p style="text-align:center; color: var(--gray-400); font-size: 0.82rem; margin-top: 1rem;">
            🎯 Target: 60–90 seconds per answer &nbsp;|&nbsp; Practice speaking out loud!
        </p>
    </div>

    <!-- ======== CHEAT SHEET ======== -->
    <div class="cheatsheet-section" id="cheatsheet-section">
        <div class="cheatsheet-grid">
            {build_cheatsheet()}
        </div>
    </div>

</div>

<div class="footer">
    <strong>Cecilia Cuellar, Ph.D.</strong> — Economist | Research Analyst<br>
    <a href="https://www.uttyler.edu/hibbs/" target="_blank">Hibbs Institute for Business &amp; Economic Research</a> — The University of Texas at Tyler<br>
    Generated for interview prep — not for public distribution
</div>

<script>
// ============ MODE SWITCHING ============
function switchMode(mode) {{
    document.querySelectorAll('.mode-btn').forEach(b => b.classList.remove('active'));
    event.target.classList.add('active');
    document.getElementById('notes-section').classList.toggle('visible', mode === 'notes');
    document.getElementById('practice-section').classList.toggle('visible', mode === 'practice');
    document.getElementById('cheatsheet-section').classList.toggle('visible', mode === 'cheatsheet');
    if (mode === 'practice' && currentQ === -1) nextQuestion();
}}

// ============ TOPIC FILTER ============
function filterTopic(topic) {{
    document.querySelectorAll('.topic-tab').forEach(t => t.classList.remove('active'));
    event.target.classList.add('active');
    document.querySelectorAll('.question-card').forEach(card => {{
        card.style.display = (topic === 'all' || card.dataset.topic === topic) ? 'block' : 'none';
    }});
}}

// ============ PRACTICE MODE ============
const practiceData = {build_practice_js()};

let currentQ = -1;
let timerInterval = null;
let seconds = 0;
let timerRunning = false;

function nextQuestion() {{
    currentQ = (currentQ + 1) % practiceData.length;
    const data = practiceData[currentQ];
    document.getElementById('practice-q').textContent = data.q;
    document.getElementById('reveal-box').classList.remove('show');
    document.getElementById('reveal-box').innerHTML = '';
    clearInterval(timerInterval);
    timerRunning = false;
    seconds = 0;
    document.getElementById('timer').textContent = '0:00';
    document.getElementById('timer-btn').textContent = '▶ Start Timer';
    document.getElementById('timer').style.color = 'var(--utt-navy)';
    document.getElementById('progress-fill').style.width =
        ((currentQ + 1) / practiceData.length * 100) + '%';
}}

function toggleTimer() {{
    if (timerRunning) {{
        clearInterval(timerInterval);
        timerRunning = false;
        document.getElementById('timer-btn').textContent = '▶ Resume';
    }} else {{
        timerRunning = true;
        document.getElementById('timer-btn').textContent = '⏸ Pause';
        timerInterval = setInterval(() => {{
            seconds++;
            const m = Math.floor(seconds / 60);
            const s = seconds % 60;
            document.getElementById('timer').textContent = m + ':' + (s < 10 ? '0' : '') + s;
            const el = document.getElementById('timer');
            if (seconds <= 90) el.style.color = 'var(--green)';
            else if (seconds <= 120) el.style.color = 'var(--utt-orange)';
            else el.style.color = 'var(--red)';
        }}, 1000);
    }}
}}

function revealAnswer() {{
    const data = practiceData[currentQ];
    let html = '<h4>🎯 Key Points to Hit:</h4><ul>';
    data.points.forEach(p => html += '<li>' + p + '</li>');
    html += '</ul>';
    const box = document.getElementById('reveal-box');
    box.innerHTML = html;
    box.classList.add('show');
}}
</script>

</body>
</html>'''
    return html


if __name__ == "__main__":
    html = generate_html()
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"✅ Interview prep generated: {OUTPUT_PATH}")
    print(f"   Topic: {INTERVIEW_CONFIG['title']}")
    print(f"   Date: {INTERVIEW_CONFIG['date']}")
    print(f"   Questions: {len(TOPIC_CARDS)}")
