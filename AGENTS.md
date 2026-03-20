# AGENTS Guidelines for This Repository

Following these practices ensures that the agent-assisted development workflow stays
fast and dependable.  When in doubt, restart the dev server rather than running the
production build.

# Project Overview
This repository is used for building small automation and data analysis agents.

# Structure
- /src = source code
- /data = input data
- /output = generated results

# Rules
- Use Python
- Keep functions modular and readable
- Add comments explaining logic
- Do not modify files outside /src unless required

# Execution
- Scripts should run from root using: python3 src/main.py
- When errors occur, handle them.

# Output expectations
- Save results to /output
- Print key insights to console

# Before finishing
- Ensure code runs without errors
- Ensure outputs are created
