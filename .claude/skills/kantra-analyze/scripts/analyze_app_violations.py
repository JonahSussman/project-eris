import yaml
import argparse
import os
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

with open(yaml_path, "r") as f:
    data = yaml.safe_load(f) or []

print("\n=== VIOLATIONS IN APPLICATION SOURCE CODE ===\n")
print("(Excluding Maven repository dependencies)\n")
print("="*80 + "\n")

for ruleset in data:
    if 'violations' in ruleset and ruleset['violations']:
        app_incidents = []

        for violation_id, violation in ruleset['violations'].items():
            for incident in violation.get('incidents', []):
                uri = incident.get('uri', '')
                # Filter for application source code (not .m2 repository)
                if '/src/' in uri and '.m2/repository' not in uri:
                    app_incidents.append({
                        'violation_id': violation_id,
                        'description': violation.get('description', 'N/A'),
                        'category': violation.get('category', 'N/A'),
                        'effort': violation.get('effort', 0),
                        'uri': uri,
                        'message': incident.get('message', 'N/A'),
                        'lineNumber': incident.get('lineNumber', 'N/A')
                    })

        if app_incidents:
            print(f"RULESET: {ruleset['name']}")
            print(f"Application Source Incidents: {len(app_incidents)}")
            print("-" * 80)

            # Group by violation type
            by_violation = {}
            for inc in app_incidents:
                key = inc['violation_id']
                if key not in by_violation:
                    by_violation[key] = {
                        'description': inc['description'],
                        'category': inc['category'],
                        'effort': inc['effort'],
                        'incidents': []
                    }
                by_violation[key]['incidents'].append(inc)

            for vid, vdata in by_violation.items():
                print(f"\n  [{vdata['category'].upper()}] {vdata['description']}")
                print(f"    Effort: {vdata['effort']} hours | Incidents in app code: {len(vdata['incidents'])}")

                # Show unique files affected
                files = set()
                for inc in vdata['incidents']:
                    # Extract file path from URI
                    uri = inc['uri']
                    if 'file://' in uri:
                        file_path = uri.replace('file://', '')
                        # Get just the filename relative to src
                        if '/src/' in file_path:
                            rel_path = file_path.split('/src/')[1]
                            files.add(f"src/{rel_path}:{inc['lineNumber']}")

                for f in sorted(files)[:10]:  # Show first 10 files
                    print(f"      - {f}")

                if len(files) > 10:
                    print(f"      ... and {len(files) - 10} more")

            print(f"\n{'='*80}\n")
