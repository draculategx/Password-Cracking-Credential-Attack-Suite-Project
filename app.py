
import streamlit as st
import requests

from breach_checker import check_password_breach
from dictionary_generator import generate_dictionary
from brute_force_simulator import (
    CHARSETS,
    estimate_search_space,
    format_duration,
    simulate_character_search,
    simulate_wordlist,
)
from hash_analyzer import lookup_hash
from audit_report import generate_audit_report

st.set_page_config(
    page_title="Password Security Toolkit",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --navy: #08111f;
        --navy-soft: #101b2d;
        --panel: #ffffff;
        --ink: #172033;
        --muted: #667085;
        --line: #e7ecf3;
        --green: #22c55e;
        --cyan: #25b8b0;
        --blue: #3b82f6;
    }

    html, body, [class*="css"] {
        font-family: "Manrope", sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 85% 0%, rgba(37, 184, 176, 0.09), transparent 24rem),
            #f4f7fb;
        color: var(--ink);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #08111f 0%, #0d192b 100%);
        border-right: 1px solid rgba(255,255,255,0.06);
    }

    [data-testid="stSidebarCollapseButton"],
    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="stSidebarCollapsedControl"] button {
        visibility: visible !important;
        opacity: 1 !important;
    }

    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="stSidebarCollapsedControl"] button {
        border-radius: 8px;
        background: rgba(255,255,255,0.08) !important;
    }

    [data-testid="stSidebarCollapseButton"] button:hover,
    [data-testid="stSidebarCollapsedControl"] button:hover {
        background: rgba(255,255,255,0.16) !important;
    }

    [data-testid="stSidebar"] * {
        color: #dce7f5;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] > label {
        color: #8393aa;
        font-size: 0.72rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 0.4rem;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label {
        border-radius: 10px;
        margin: 3px 0;
        padding: 7px 9px;
        transition: 0.18s ease;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label:hover {
        background: rgba(255,255,255,0.06);
    }

    [data-testid="stSidebar"] [data-baseweb="radio"] div {
        border-color: #5d6b80 !important;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stToolbar"] {
        right: 1rem;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 2.1rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: var(--ink);
        letter-spacing: -0.025em;
    }

    h1 {
        font-size: 2rem !important;
        font-weight: 800 !important;
    }

    h2 {
        font-size: 1.35rem !important;
        font-weight: 750 !important;
    }

    [data-testid="stMetric"] {
        background: var(--panel);
        border: 1px solid var(--line);
        border-radius: 16px;
        padding: 18px 20px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.055);
    }

    [data-testid="stMetric"] [data-testid="stMetricLabel"] {
        color: var(--muted);
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.055em;
    }

    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: var(--ink);
        font-size: 1.55rem;
        font-weight: 800;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 16px;
    }

    [data-testid="stExpander"] {
        border: 1px solid var(--line);
        border-radius: 12px;
        background: white;
        overflow: hidden;
    }

    .stButton > button {
        border-radius: 10px;
        border: 1px solid #dce3ed;
        background: white;
        color: var(--ink);
        font-weight: 750;
        min-height: 43px;
        padding: 0.55rem 1rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        transition: 0.18s ease;
    }

    .stButton > button:hover {
        border-color: #9eb5d1;
        color: #1f5fd6;
        transform: translateY(-1px);
        box-shadow: 0 7px 18px rgba(15, 23, 42, 0.08);
    }

    [data-testid="stDownloadButton"] > button {
        border: 0;
        border-radius: 10px;
        background: linear-gradient(135deg, #1aa59b, #2774d8);
        color: white;
        font-weight: 800;
    }

    [data-baseweb="input"] > div,
    [data-baseweb="textarea"] > div,
    [data-baseweb="select"] > div {
        border-radius: 10px !important;
        border-color: #dfe6ef !important;
        background: white !important;
    }

    [data-testid="stWidgetLabel"] p,
    [data-testid="stRadio"] [role="radiogroup"] label,
    [data-testid="stRadio"] [role="radiogroup"] label p,
    [data-testid="stCheckbox"] label,
    [data-testid="stCheckbox"] label p {
        color: #29364b !important;
        font-weight: 650;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"] textarea,
    [data-testid="stNumberInput"] input,
    [data-baseweb="select"] [role="combobox"] {
        background-color: #ffffff !important;
        color: #172033 !important;
        -webkit-text-fill-color: #172033 !important;
    }

    input::placeholder,
    textarea::placeholder {
        color: #69788e !important;
        opacity: 1 !important;
    }

    [data-testid="stProgress"] > div > div > div > div {
        background: linear-gradient(90deg, #25b8b0, #3b82f6);
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 4px 8px 22px;
        border-bottom: 1px solid rgba(255,255,255,0.08);
        margin-bottom: 18px;
    }

    .brand-mark {
        display: grid;
        place-items: center;
        width: 38px;
        height: 38px;
        border-radius: 11px;
        background: linear-gradient(135deg, #35d3bd, #3b82f6);
        box-shadow: 0 8px 20px rgba(37,184,176,0.22);
        font-size: 19px;
    }

    .brand-name {
        color: white;
        font-size: 0.92rem;
        font-weight: 800;
        line-height: 1.15;
    }

    .brand-name span {
        display: block;
        color: #91a5bf;
        font-size: 0.66rem;
        font-weight: 600;
        letter-spacing: 0.08em;
        margin-top: 4px;
    }

    .topbar {
        display: flex;
        align-items: flex-end;
        justify-content: space-between;
        padding: 4px 0 19px;
        border-bottom: 1px solid var(--line);
        margin-bottom: 24px;
    }

    .topbar-eyebrow {
        color: #15978f;
        font-size: 0.72rem;
        font-weight: 800;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        margin-bottom: 5px;
    }

    .topbar-title {
        color: var(--ink);
        font-size: 1.75rem;
        font-weight: 800;
        letter-spacing: -0.035em;
    }

    .status-pill {
        display: inline-flex;
        align-items: center;
        gap: 7px;
        border: 1px solid #d9eee8;
        border-radius: 999px;
        background: #effaf7;
        color: #247a65;
        font-size: 0.72rem;
        font-weight: 750;
        padding: 8px 12px;
    }

    .status-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #34bd82;
        box-shadow: 0 0 0 4px rgba(52,189,130,0.12);
    }

    .module-card {
        min-height: 150px;
        border: 1px solid var(--line);
        border-radius: 16px;
        background: white;
        padding: 20px;
        box-shadow: 0 8px 24px rgba(15,23,42,0.045);
        transition: 0.2s ease;
    }

    .module-card:hover {
        transform: translateY(-3px);
        border-color: #cad9ea;
        box-shadow: 0 14px 30px rgba(15,23,42,0.09);
    }

    .module-icon {
        display: grid;
        place-items: center;
        width: 42px;
        height: 42px;
        border-radius: 12px;
        background: #edf7f5;
        margin-bottom: 14px;
        font-size: 20px;
    }

    .module-card h3 {
        font-size: 0.95rem;
        margin: 0 0 6px;
    }

    .module-card p {
        color: var(--muted);
        font-size: 0.78rem;
        line-height: 1.55;
        margin: 0;
    }

    .hero {
        position: relative;
        overflow: hidden;
        border-radius: 18px;
        background: linear-gradient(135deg, #0b1730 0%, #10233c 58%, #123f4b 100%);
        padding: 28px 30px;
        margin-bottom: 20px;
        color: white;
    }

    .hero:after {
        content: "";
        position: absolute;
        width: 260px;
        height: 260px;
        right: -85px;
        top: -125px;
        border-radius: 50%;
        border: 38px solid rgba(64,202,184,0.09);
    }

    .hero-kicker {
        color: #68d7c9;
        font-size: 0.7rem;
        font-weight: 800;
        letter-spacing: 0.14em;
        text-transform: uppercase;
    }

    .hero h2 {
        color: white;
        margin: 7px 0 7px;
        font-size: 1.55rem !important;
    }

    .hero p {
        max-width: 590px;
        color: #b9c7d8;
        margin: 0;
        font-size: 0.86rem;
    }

    @media (max-width: 640px) {
        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }
        .topbar {
            align-items: flex-start;
        }
        .status-pill {
            display: none;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.sidebar.markdown(
    """
    <div class="brand">
        <div class="brand-mark">🔐</div>
        <div class="brand-name">
            Security Toolkit
            <span>PASSWORD LAB</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="topbar">
        <div>
            <div class="topbar-eyebrow">Credential security</div>
            <div class="topbar-title">Password Security Toolkit</div>
        </div>
        <div class="status-pill"><span class="status-dot"></span> Local assessment ready</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Sidebar Navigation
st.sidebar.markdown(
    '<div style="color:#71829a;font-size:.68rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;margin:2px 8px 5px;">Workspace</div>',
    unsafe_allow_html=True,
)


def select_module(module):
    st.session_state["module_navigation"] = module


page = st.sidebar.radio(
    "Select Module",
    [
        "🏠 Dashboard",
        "🛡️ Password Strength Analyzer",
        "🌐 Live Breach Checker",
        "📖 Dictionary Generator",
        "⚡ Brute-Force Simulator",
        "🔍 Hash Analyzer",
        "📊 Security Audit Report",
    ],
    key="module_navigation",
    label_visibility="collapsed",
)

if page == "🏠 Dashboard":
    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">Security overview</div>
            <h2>Strengthen every credential.</h2>
            <p>Analyze password resilience, investigate exposures, simulate guessing effort, and produce a clear security audit.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Security Modules", "7")
    col2.metric("Assessment Mode", "Offline")
    col3.metric("Primary Platform", "Windows")

    st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)
    st.subheader("Available modules")

    cards = [
        ("🛡️", "Password Strength", "Evaluate length, complexity, and estimated guessing resistance.", "🛡️ Password Strength Analyzer"),
        ("🌐", "Breach Checker", "Check test passwords against a public breach database.", "🌐 Live Breach Checker"),
        ("📖", "Dictionary Generator", "Build controlled wordlists for authorized assessments.", "📖 Dictionary Generator"),
        ("⚡", "Brute-Force Simulator", "Model capped character and wordlist guessing scenarios.", "⚡ Brute-Force Simulator"),
        ("🔍", "Hash Analyzer", "Identify and investigate hashes through public lookup.", "🔍 Hash Analyzer"),
        ("📊", "Security Audit", "Assess policy compliance and export a text report.", "📊 Security Audit Report"),
    ]

    for row in range(0, 6, 3):
        columns = st.columns(3)
        for card_index, (column, card) in enumerate(
            zip(columns, cards[row:row + 3])
        ):
            icon, title, description, target_page = card
            with column:
                with st.container(border=True):
                    st.markdown(
                        f"""
                        <div class="module-card">
                            <div class="module-icon">{icon}</div>
                            <h3>{title}</h3>
                            <p>{description}</p>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    st.button(
                        "Open module →",
                        key=f"open_module_{row + card_index}",
                        use_container_width=True,
                        on_click=select_module,
                        args=(target_page,),
                    )


elif page == "🛡️ Password Strength Analyzer":

    from password_analyzer import analyze_password

    st.header("Password Strength Analyzer")
    st.write("Test a password against common password patterns.")

    password = st.text_input(
        "Enter a test password",
        type="password"
    )

    if st.button("Analyze Password"):

        if password:

            result = analyze_password(password)

            st.subheader("Analysis Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Strength",
                result["strength"]
            )

            col2.metric(
                "Score",
                f'{result["score"]}/4'
            )

            col3.metric(
                "Estimated Guessing Difficulty",
                result["crack_time"]
            )

            st.progress(result["score"] / 4)

            st.subheader("Security Recommendations")

            if result["warning"]:
                st.warning(result["warning"])

            if result["suggestions"]:
                for suggestion in result["suggestions"]:
                    st.write("•", suggestion)
            else:
                st.success("No additional suggestions from the analyzer.")

            st.caption(
                "Analysis is performed locally. The password is not saved."
            )

        else:
            st.error("Please enter a test password.")



elif page == "📖 Dictionary Generator":

    st.header("📖 Dictionary Generator")

    st.write(
        "Generate synthetic password test dictionaries "
        "for controlled security assessment."
    )

    custom_input = st.text_area(
        "Enter sample words (one per line)",
        placeholder="apple\nsecurity\nwelcome"
    )

    st.subheader("Generation Options")

    include_common = st.checkbox(
        "Include common test passwords",
        value=True
    )

    include_case = st.checkbox(
        "Generate uppercase and lowercase variations",
        value=True
    )

    include_numbers = st.checkbox(
        "Generate numeric suffix variations",
        value=True
    )

    max_results = st.number_input(
        "Maximum generated entries",
        min_value=1,
        max_value=5000,
        value=1000
    )

    if st.button("Generate Dictionary"):

        custom_words = custom_input.splitlines()

        words = generate_dictionary(
            custom_words,
            include_common,
            include_case,
            include_numbers,
            int(max_results)
        )

        st.session_state["generated_words"] = words

        st.success(f"Generated {len(words)} test entries!")

    if "generated_words" in st.session_state:

        words = st.session_state["generated_words"]

        st.subheader("Generated Results")

        st.write("Total entries:", len(words))

        st.code("\n".join(words[:30]))

        file_content = "\n".join(words)

        st.download_button(
            label="Download Wordlist",
            data=file_content,
            file_name="generated_wordlist.txt",
            mime="text/plain"
        )



elif page == "🌐 Live Breach Checker":

    st.header("🌐 Live Password Breach Checker")

    st.write(
        "Check whether a password appears in known "
        "breached-password datasets."
    )

    password = st.text_input(
        "Enter a test password",
        type="password"
    )

    if st.button("Check Password Exposure"):

        if password:

            try:
                with st.spinner("Checking breach database..."):

                    result = check_password_breach(password)

                if result["pwned"]:

                    st.error("⚠️ Password Found in Breach Database!")

                    st.metric(
                        "Exposure Count",
                        f'{result["count"]:,}'
                    )

                    st.warning(
                        "Do not use this password. "
                        "Choose a unique replacement."
                    )

                else:

                    st.success(
                        "No match found in the checked database."
                    )

                    st.info(
                        "This does not guarantee that the password "
                        "has never been exposed."
                    )

            except requests.RequestException as error:
                st.error(f"Network/API error: {error}")

        else:
            st.warning("Please enter a test password.")


elif page == "⚡ Brute-Force Simulator":
    st.header("Brute-Force Simulator")
    st.write(
        "Run a capped, offline simulation to understand how password length "
        "and character variety affect guessing effort."
    )
    st.warning(
        "Educational use only: this module performs local simulated guesses "
        "and does not connect to or attack external services."
    )

    simulation_mode = st.radio(
        "Simulation method",
        ["Character-by-character", "Wordlist"],
        horizontal=True,
    )

    target = st.text_input(
        "Test password",
        type="password",
        key="brute_force_target",
    )

    if simulation_mode == "Character-by-character":
        charset_name = st.selectbox(
            "Character set",
            list(CHARSETS.keys()),
        )
        charset = CHARSETS[charset_name]

        guess_rate = st.number_input(
            "Simulated guesses per second",
            min_value=1,
            max_value=100_000_000,
            value=1000,
            step=100,
        )
        candidate_limit = st.number_input(
            "Maximum candidates to try",
            min_value=100,
            max_value=1_000_000,
            value=100_000,
            step=1000,
        )

        if target:
            search_space = estimate_search_space(len(target), len(charset))
            col1, col2 = st.columns(2)
            col1.metric("Character Set Size", len(charset))
            col2.metric("Search Space", f"{search_space:,}")

            col1, col2 = st.columns(2)
            col1.metric(
                "Average Guess Time",
                format_duration(
                    (search_space / 2) / int(guess_rate)
                ),
            )
            col2.metric(
                "Worst-Case Guess Time",
                format_duration(search_space / int(guess_rate)),
            )

        if st.button("Run Character Simulation"):
            if not target:
                st.error("Please enter a test password.")
            elif any(character not in charset for character in target):
                st.error(
                    "The test password contains characters outside the selected "
                    "character set."
                )
            else:
                result = simulate_character_search(
                    target,
                    charset,
                    int(guess_rate),
                    int(candidate_limit),
                )

                if result["found"]:
                    st.success(
                        f"Match found after {result['attempts']:,} simulated guesses."
                    )
                elif result["candidate_limit_reached"]:
                    st.warning(
                        f"No match found within the {candidate_limit:,}-candidate limit."
                    )
                else:
                    st.error("The target was not found.")

                st.info(
                    f"Estimated simulation time: "
                    f"{format_duration(result['elapsed_seconds'])}"
                )

    else:
        default_wordlist = ""
        if "generated_words" in st.session_state:
            default_wordlist = "\n".join(st.session_state["generated_words"])

        wordlist_text = st.text_area(
            "Wordlist candidates (one per line)",
            value=default_wordlist,
            height=180,
        )

        if st.button("Run Wordlist Simulation"):
            if not target:
                st.error("Please enter a test password.")
            else:
                candidates = [
                    candidate.strip()
                    for candidate in wordlist_text.splitlines()
                    if candidate.strip()
                ]

                if not candidates:
                    st.error("Please provide at least one wordlist candidate.")
                else:
                    result = simulate_wordlist(target, candidates)

                    if result["found"]:
                        st.success(
                            f"Match found at candidate #{result['attempts']:,}."
                        )
                    else:
                        st.warning(
                            f"No match found in {result['attempts']:,} candidates."
                        )

elif page == "🔍 Hash Analyzer":

    st.header("🔍 Hash Intelligence Analyzer")

    st.write(
        "Identify file hashes and search public hash databases."
    )

    hash_input = st.text_input(
        "Enter MD5 / SHA-1 / SHA-256"
    )

    st.warning(
        "Only submit hashes you are authorized to investigate. "
        "The hash will be sent to CIRCL's public lookup service."
    )

    if st.button("Analyze Hash"):

        if not hash_input.strip():

            st.error("Please enter a hash.")

        else:

            with st.spinner("Searching public hash database..."):

                result = lookup_hash(hash_input)

            if not result.get("valid"):

                st.error(result["error"])

            elif result.get("error"):

                st.error(result["error"])

            else:

                st.subheader("Hash Information")

                st.metric(
                    "Algorithm",
                    result["algorithm"]
                )

                st.code(result["hash"])

                if result.get("found"):

                    st.success("Hash found in CIRCL database!")

                    st.write("**Filename:**", result["filename"])
                    st.write("**File Size:**", result["filesize"])
                    st.write("**Database:**", result["database"])

                    st.subheader("Detailed Metadata")

                    st.json(result["metadata"])

                    st.info(
                        "A database match identifies a known file. "
                        "It does not establish that the file is malicious."
                    )

                else:

                    st.warning(
                        "Hash not found in CIRCL database."
                    )

                    st.info(
                        "This does not mean the file is safe. "
                        "It may simply be absent from this database."
                    )

elif page == "📊 Security Audit Report":
    st.header("Security Audit Report")
    st.write(
        "Assess a set of test passwords against a configurable policy "
        "and generate a downloadable report."
    )
    st.warning(
        "The report uses labels instead of storing or including raw passwords."
    )

    password_inventory = st.text_area(
        "Test passwords (one per line)",
        height=180,
        placeholder="password1\nUnique-Test-Password-2026!",
    )

    st.subheader("Policy Requirements")
    col1, col2 = st.columns(2)
    with col1:
        min_length = st.number_input(
            "Minimum length",
            min_value=1,
            max_value=128,
            value=12,
        )
        require_uppercase = st.checkbox("Require uppercase letter", value=True)
        require_lowercase = st.checkbox("Require lowercase letter", value=True)
    with col2:
        require_number = st.checkbox("Require number", value=True)
        require_symbol = st.checkbox("Require symbol", value=True)

    check_breaches = st.checkbox(
        "Check breach exposure for entered passwords",
        value=False,
    )

    if st.button("Generate Security Audit Report"):
        passwords = [
            password.strip()
            for password in password_inventory.splitlines()
            if password.strip()
        ]

        if not passwords:
            st.error("Please enter at least one test password.")
        else:
            breach_results = {}
            if check_breaches:
                progress = st.progress(0)
                for index, password in enumerate(passwords):
                    try:
                        result = check_password_breach(password)
                        breach_results[password] = (
                            result["count"] if result["pwned"] else 0
                        )
                    except requests.RequestException as error:
                        st.error(f"Breach check failed: {error}")
                        breach_results[password] = 0
                    progress.progress((index + 1) / len(passwords))

            policy = {
                "min_length": int(min_length),
                "require_uppercase": require_uppercase,
                "require_lowercase": require_lowercase,
                "require_number": require_number,
                "require_symbol": require_symbol,
            }
            report = generate_audit_report(
                passwords,
                policy=policy,
                breach_results=breach_results,
            )
            st.session_state["security_audit_report"] = report

    if "security_audit_report" in st.session_state:
        report = st.session_state["security_audit_report"]

        st.subheader("Audit Results")
        col1, col2, col3 = st.columns(3)
        col1.metric("Passwords Assessed", report["total"])
        col2.metric("Compliant", report["compliant"])
        col3.metric("Risk Level", report["risk_level"])

        st.progress(
            report["compliant"] / report["total"]
            if report["total"] else 0
        )

        for finding in report["findings"]:
            status = "Compliant" if finding["policy_compliant"] else "Needs Attention"
            with st.expander(f"{finding['label']} - {status}"):
                st.write("Strength:", finding["strength"])
                st.write("Breach exposure:", f"{finding['breach_count']:,}")
                st.write("Estimated difficulty:", finding["crack_time"])
                if finding["policy_failures"]:
                    st.warning(
                        "Missing: " + ", ".join(finding["policy_failures"])
                    )

        st.download_button(
            "Download Audit Report",
            data=report["text"],
            file_name="password_security_audit.txt",
            mime="text/plain",
        )
