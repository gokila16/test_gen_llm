from collections import defaultdict
import json

with open("C:\\Users\\Harini\\Documents\\thesis_research\\test_gen2\\testable_methods_buckets.json") as f:
    methods = json.load(f)

BUCKET_RANK = {"simple": 1, "moderate": 2, "complex": 3}

by_class = defaultdict(list)
for m in methods:
    by_class[m['class']].append(m)

def class_bucket(methods_list):
    """Class priority = highest complexity method in the class"""
    highest = max(methods_list, 
                  key=lambda m: BUCKET_RANK.get(m['test_priority_bucket'], 1))
    return highest['test_priority_bucket']

# Build class-level summary
class_summary = []
for class_name, class_methods in by_class.items():
    bucket = class_bucket(class_methods)
    class_summary.append({
        "class": class_name,
        "bucket": bucket,
        "total_methods": len(class_methods),
        "simple_count": sum(1 for m in class_methods if m['test_priority_bucket'] == 'simple'),
        "moderate_count": sum(1 for m in class_methods if m['test_priority_bucket'] == 'moderate'),
        "complex_count": sum(1 for m in class_methods if m['test_priority_bucket'] == 'complex'),
        "methods": class_methods
    })

# Sort — simple classes first
class_summary.sort(key=lambda x: BUCKET_RANK[x['bucket']])

# Save
with open("classes_grouped.json", "w") as f:
    json.dump(class_summary, f, indent=2)

# Print distribution
print("=== CLASS DISTRIBUTION ===")
for bucket in ['simple', 'moderate', 'complex']:
    count = sum(1 for c in class_summary if c['bucket'] == bucket)
    methods_count = sum(c['total_methods'] for c in class_summary if c['bucket'] == bucket)
    print(f"{bucket:10}: {count:4} classes, {methods_count:5} methods")
print(f"{'TOTAL':10}: {len(class_summary):4} classes, {len(methods):5} methods")