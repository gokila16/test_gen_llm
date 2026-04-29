import json
import os
from collections import defaultdict

# Added encoding="utf-8" here
with open("classes_grouped.json", encoding="utf-8") as f:
    classes = json.load(f)

BUCKET_ORDER = {"simple": 0, "medium": 1, "complex": 2}
sorted_classes = sorted(classes, 
                        key=lambda x: BUCKET_ORDER.get(x['bucket'], 1))

os.makedirs("prompts", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

def build_methods_section(methods):
    section = ""
    for m in methods:
        section += f"""
┌─ [{m['test_priority_bucket'].upper()}] {m['signature']}
│  Kind: {m['kind']}
│  Complexity: {m['cyclomatic_complexity']} | LOC: {m['lines_of_code']} | Params: {m['num_parameters']}
│  Body:
{m['body']}
└─{'─'*50}
"""
    return section

def get_package_path(package):
    return package.replace('.', '/')

def build_prompt(entry):
    class_name = entry['class']
    short_name = class_name.split('.')[-1]
    package = entry['methods'][0]['package']
    package_path = get_package_path(package)
    methods_section = build_methods_section(entry['methods'])
    
    # Added encoding="utf-8" here
    with open("prompt.md", encoding="utf-8") as f:
        template = f.read()
    
    return template.format(
        class_name=class_name,
        short_class_name=short_name,
        package=package,
        package_path=package_path,
        methods_section=methods_section
    )

# Generate all prompts
for entry in sorted_classes:
    class_name = entry['class']
    short_name = class_name.split('.')[-1]
    
    prompt = build_prompt(entry)
    prompt_file = f"prompts/{short_name}_prompt.txt"
    
    with open(prompt_file, "w", encoding="utf-8") as f:
        f.write(prompt)

print(f"Generated {len(sorted_classes)} prompts in prompts/")
print("\nBreakdown:")
for bucket in ['simple', 'medium', 'complex']:
    count = sum(1 for c in sorted_classes if c['bucket'] == bucket)
    methods = sum(c['total_methods'] for c in sorted_classes 
                  if c['bucket'] == bucket)
    print(f"  {bucket:10}: {count:4} classes, {methods:5} methods")