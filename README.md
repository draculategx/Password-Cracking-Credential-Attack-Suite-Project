[![Project Explanation Video](https://youtube.com)](https://youtu.be/5zEiKkXi2Y0)


PASSWORD SECURITY TOOLKIT NEW SYSTEM SETUP & RUN GUIDE
================================

PURPOSE

This guide explains how to set up and run the Password Security Toolkit
on another Windows or Linux computer. The toolkit is intended for
authorized, local educational password-security assessment and
simulation only.

IMPORTANT

1.  Use synthetic test passwords and hashes only.
2.  Do not test passwords belonging to other people or attempt access to
    external accounts.
3.  The Brute Force Simulator is a capped local simulation. It does not
    attack websites, online accounts, or network services.
4.  Some features may need an internet connection:
    -   CIRCL Hashlookup (hash intelligence lookup)
    -   Have I Been Pwned (HIBP) Pwned Passwords range check Local
        analysis and simulation modules can generally run without these
        services.

A. COPY THE PROJECT FOLDER

Copy the complete project folder to the new computer and keep its folder
structure.

The folder should contain the source files and, if present: - app.py (or
the actual Streamlit entry-point file) - requirements.txt - Python
module files/folders - configuration files required by the project -
assets or static files used by the interface

Do not copy temporary pycache folders. Do not include real passwords,
private hashes, API credentials, or personal data.

B. SOFTWARE REQUIREMENTS

Install: - Python 3.10 or later (use the version specified by the
project, if different) - pip - A modern browser such as Chrome, Edge, or
Firefox

On Windows, enable “Add Python to PATH” during Python installation.

Verify: python –version pip –version

If Windows does not recognise “python”, try: py –version

C. WINDOWS INSTALLATION

1.  Extract the project folder, for example: C:

2.  Open Command Prompt in that folder.

3.  Create a virtual environment: py -m venv .venv

    If “py” is unavailable: python -m venv .venv

4.  Activate it: .venv

5.  Upgrade pip: python -m pip install –upgrade pip

6.  Install dependencies: pip install -r requirements.txt

    If requirements.txt is missing, do not guess dependency names.
    Obtain the dependency list from the project source or maintainer.

7.  Start the application: streamlit run app.py

    Replace app.py with the actual main Streamlit filename if it is
    different.

8.  Open the local URL printed in the terminal, commonly:
    http://localhost:8501

D. LINUX / UBUNTU INSTALLATION

1.  Open Terminal and enter the project folder: cd
    /path/to/PasswordSecurityToolkit

2.  Install Python tools if needed: sudo apt update sudo apt install
    python3 python3-pip python3-venv

3.  Create a virtual environment: python3 -m venv .venv

4.  Activate it: source .venv/bin/activate

5.  Upgrade pip: python -m pip install –upgrade pip

6.  Install dependencies: pip install -r requirements.txt

7.  Start the application: streamlit run app.py

    Replace app.py if the actual entry-point filename is different.

8.  Open the local URL printed in the terminal, commonly:
    http://localhost:8501

E. RUN IT AFTER THE FIRST INSTALLATION

Windows: cd C: .venv streamlit run app.py

Linux: cd /path/to/PasswordSecurityToolkit source .venv/bin/activate
streamlit run app.py

To stop the server, return to the terminal and press Ctrl + C. To leave
the virtual environment, run: deactivate

F. BASIC FUNCTIONAL TEST

After the dashboard opens, perform a safe smoke test:

1.  Password Strength Analyzer: Use a made-up test password. Confirm a
    strength result and recommendations appear.

2.  Dictionary Generator: Enter harmless sample words such as “sample”,
    “training”, and “security”. Generate a small list and verify that
    the download works.

3.  Brute Force Simulator: Use only a short synthetic test password, a
    small character set, and a low candidate limit. Confirm attempts,
    elapsed time, and match status are reported.

4.  Hash Analyzer: Use a synthetic test hash. Confirm supported
    hash-format identification works. Online lookup, if enabled, may
    require internet access.

5.  Breach Checker: Use only a synthetic test password. The HIBP range
    service requires internet. Never submit a real or reused personal
    password for a demonstration.

6.  Security Audit Report: Run an assessment with synthetic test data
    and verify that the report downloads.

G. TROUBLESHOOTING

“python is not recognised” Reinstall Python with “Add Python to PATH”,
or use “py” on Windows.

“streamlit is not recognised” Activate the virtual environment and
install project dependencies: python -m pip install -r requirements.txt
If Streamlit is included in the dependencies, you can also run: python
-m streamlit run app.py

“No module named …” Activate the correct virtual environment and run:
pip install -r requirements.txt

Port 8501 is already in use Use another port: streamlit run app.py
–server.port 8502

Hash lookup or breach check fails Check internet connectivity and
external service availability. Local-only modules may still work. Do not
disable security protections to make an external lookup work.

Application starts but a module fails Read the terminal error. Confirm
that the complete project folder, dependencies, configuration files, and
assets were copied.

H. SECURITY AND PRIVACY

-   Use the toolkit only for authorized training and defensive security
    assessments.
-   Use synthetic passwords and hashes in demonstrations and
    screenshots.
-   Do not store or transmit raw passwords in reports.
-   Do not upload Linux shadow files, Windows SAM files, or real
    credential databases to public lookup services.
-   Keep the application bound to localhost for a single-computer
    demonstration.
-   Do not expose the Streamlit server to the public internet.
-   External lookup services are separate from local simulation
    features.

I. PROJECT-SPECIFIC CHECKLIST

Before distributing the project, verify:

[ ] Exact Python version supported [ ] Actual Streamlit entry-point
filename (app.py or another file) [ ] requirements.txt is present and up
to date [ ] Required configuration and environment variables are
documented [ ] All module files and assets are included [ ] Project
starts in a fresh virtual environment [ ] The smoke tests above pass on
the new computer

This guide follows the common Streamlit setup workflow. The exact
entry-point filename, Python version, dependencies, and configuration
requirements must be confirmed from the project’s actual source folder.

END OF GUIDE
