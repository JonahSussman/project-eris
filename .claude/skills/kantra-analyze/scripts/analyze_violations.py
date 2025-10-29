import argparse
import os
import yaml
import sys

parser = argparse.ArgumentParser(description="Analyze app violations YAML")
parser.add_argument(
    "input",
    nargs="?",
    default=None,
    help="Path to the Kantra output YAML file",
)
args = parser.parse_args()

yaml_path = os.path.expanduser(args.input) if args.input is not None else None
if yaml_path is None or not os.path.isfile(yaml_path):
    print(f"Error: file not found: {yaml_path}", file=sys.stderr)
    sys.exit(1)

with open(yaml_path, "r") as f:
    data = yaml.safe_load(f)

rulesets_with_violations = []
total_violations = 0
total_incidents = 0

for ruleset in data:
    if 'violations' in ruleset and ruleset['violations']:
        violation_count = len(ruleset['violations'])
        total_violations += violation_count

        incident_count = 0
        violations_list = []

        for violation_id, violation in ruleset['violations'].items():
            incidents = len(violation.get('incidents', []))
            incident_count += incidents
            violations_list.append({
                'id': violation_id,
                'description': violation.get('description', 'N/A'),
                'category': violation.get('category', 'N/A'),
                'effort': violation.get('effort', 0),
                'incidents': incidents
            })

        total_incidents += incident_count

        rulesets_with_violations.append({
            'name': ruleset['name'],
            'description': ruleset.get('description', 'N/A'),
            'violation_count': violation_count,
            'incident_count': incident_count,
            'violations': violations_list
        })

print(f"=== KONVEYOR ANALYSIS SUMMARY ===\n")
print(f"Total Rulesets with Violations: {len(rulesets_with_violations)}")
print(f"Total Unique Violations: {total_violations}")
print(f"Total Incidents: {total_incidents}")
print(f"\n{'='*80}\n")

for rs in rulesets_with_violations:
    print(f"RULESET: {rs['name']}")
    print(f"Description: {rs['description']}")
    print(f"Violations: {rs['violation_count']} | Incidents: {rs['incident_count']}")
    print(f"-" * 80)

    for v in rs['violations']:
        effort_str = f"{v['effort']} hours" if isinstance(v['effort'], int) else str(v['effort'])
        print(f"  [{v['category'].upper()}] {v['description']}")
        print(f"    ID: {v['id']}")
        print(f"    Effort: {effort_str} | Incidents: {v['incidents']}")

    print(f"\n{'='*80}\n")
