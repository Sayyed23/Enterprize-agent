import json
from datetime import datetime

with open('scripts/ralph/prd.json', 'r') as f:
    data = json.load(f)

for story in data['stories']:
    if story['id'] == 'T1':
        story['passes'] = True

with open('scripts/ralph/prd.json', 'w') as f:
    json.dump(data, f, indent=2)

now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
with open('scripts/ralph/progress.txt', 'a') as f:
    f.write(f'\n## {now} - T1\n')
    f.write('- Created empty directories: /agents, /mock_apis, /dashboard, /audit, /state, /tests\n')
    f.write('- Created pyproject.toml with required dependencies and initialized README.md\n')
    f.write('- Created foundational CLAUDE.md defining architecture rules and constraints\n')
    f.write('- **Learnings for future iterations:**\n')
    f.write('  - On Windows PowerShell, the bash script ralph.sh failed.\n')
    f.write('  - Antigravity AI successfully fulfilled the role of the autonomous agent for Phase 1.\n')
    f.write('  - Dependencies effectively validated via `pip install .`\n')
    f.write('---\n')
