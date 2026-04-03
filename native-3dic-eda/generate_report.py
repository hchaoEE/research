#!/usr/bin/env python3
"""
Research Report Generator for native 3DIC EDA
"""
import json
import os
import re
from pathlib import Path

# Configuration
TOPIC = "native 3DIC EDA"
OUTPUT_DIR = "D:/repo/research/native-3dic-eda/results"
FIELDS_FILE = "D:/repo/research/native-3dic-eda/fields.yaml"
REPORT_FILE = "D:/repo/research/native-3dic-eda/report.md"

# Fields to display in TOC
TOC_FIELDS = ["vendor", "release_year", "integration_type", "target_applications"]

CATEGORY_ORDER = [
    "basic_info",
    "technical",
    "application",
    "ecosystem"
]

CATEGORY_NAMES = {
    "basic_info": "基本信息",
    "technical": "技术特性",
    "application": "应用场景",
    "ecosystem": "生态系统"
}

def load_json_files(directory):
    """Load all JSON result files."""
    results = []
    for file in Path(directory).glob("*.json"):
        with open(file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            data['_source_file'] = file.name
            results.append(data)
    return results

def slugify(text):
    """Convert text to anchor slug."""
    return re.sub(r'[^\w\s-]', '', text).strip().lower().replace(' ', '-')

def format_value(value, field_name=None):
    """Format field value for display."""
    if value is None or value == "" or value == "[不确定]":
        return None

    if isinstance(value, list):
        if len(value) == 0:
            return None
        # Check if list contains dicts
        if isinstance(value[0], dict):
            lines = []
            for item in value:
                item_str = " | ".join([f"{k}: {v}" for k, v in item.items()])
                lines.append(item_str)
            return "<br>".join(lines)
        else:
            # Simple list
            if len(value) <= 3:
                return ", ".join(str(v) for v in value)
            else:
                return "<br>" + "<br>".join(str(v) for v in value)

    if isinstance(value, dict):
        lines = []
        for k, v in value.items():
            lines.append(f"{k}: {v}")
        return "<br>".join(lines)

    # String value - check length
    text = str(value)
    if len(text) > 100:
        # Split into chunks for readability
        return text.replace(", ", ",<br>")
    return text

def generate_toc(data_list):
    """Generate table of contents with summary fields."""
    toc = ["## 目录", ""]

    for i, item in enumerate(data_list, 1):
        name = item.get('tool_name', 'Unknown')
        anchor = slugify(name)

        # Build summary string
        summary_parts = []
        for field in TOC_FIELDS:
            value = item.get(field, '')
            if value and value != '[不确定]' and field == 'vendor':
                summary_parts.append(f"**{value}**")
            elif value and value != '[不确定]':
                summary_parts.append(str(value))

        summary = " | ".join(summary_parts)
        toc.append(f"{i}. [{name}](#{anchor}) - {summary}")

    toc.append("")
    return "\n".join(toc)

def categorize_fields(data, fields_yaml_path):
    """Categorize fields based on fields.yaml."""
    categories = {
        "basic_info": [],
        "technical": [],
        "application": [],
        "ecosystem": [],
        "other": [],
        "uncertain": []
    }

    # Read uncertain fields from JSON
    uncertain_fields = data.get('uncertain', [])

    # Parse fields.yaml for categories
    field_categories = {}
    if os.path.exists(fields_yaml_path):
        with open(fields_yaml_path, 'r', encoding='utf-8') as f:
            content = f.read()
            current_category = None
            current_name = None

            for line in content.split('\n'):
                line = line.strip()
                if line.startswith('category:'):
                    current_category = line.split(':', 1)[1].strip()
                elif line.startswith('- name:'):
                    current_name = line.split(':', 1)[1].strip()
                    if current_name and current_category:
                        field_categories[current_name] = current_category

    # Categorize each field
    for key, value in data.items():
        if key.startswith('_') or key == 'uncertain':
            continue

        if key in uncertain_fields or value == '[不确定]':
            categories["uncertain"].append((key, value))
        elif key in field_categories:
            cat = field_categories[key]
            if cat in categories:
                categories[cat].append((key, value))
            else:
                categories["other"].append((key, value))
        else:
            categories["other"].append((key, value))

    return categories

def generate_detail_section(item, fields_yaml_path):
    """Generate detailed section for one item."""
    name = item.get('tool_name', 'Unknown')
    anchor = slugify(name)

    lines = [f"## {name}", ""]

    categories = categorize_fields(item, fields_yaml_path)

    # Output by category
    for cat_key in CATEGORY_ORDER:
        fields = categories.get(cat_key, [])
        if not fields:
            continue

        cat_name = CATEGORY_NAMES.get(cat_key, cat_key)
        lines.append(f"### {cat_name}")
        lines.append("")

        for field_name, value in fields:
            formatted = format_value(value, field_name)
            if formatted:
                lines.append(f"**{field_name}**: {formatted}")
                lines.append("")

    # Output other fields
    if categories["other"]:
        lines.append("### 其他信息")
        lines.append("")
        for field_name, value in categories["other"]:
            formatted = format_value(value, field_name)
            if formatted:
                lines.append(f"**{field_name}**: {formatted}")
                lines.append("")

    # Output uncertain fields
    if categories["uncertain"]:
        lines.append("### 不确定字段")
        lines.append("")
        lines.append("以下字段信息尚不确定：")
        lines.append("")
        for field_name, value in categories["uncertain"]:
            if value == "[不确定]":
                lines.append(f"- {field_name}")
        lines.append("")

    lines.append("---")
    lines.append("")

    return "\n".join(lines)

def generate_report():
    """Main report generation function."""
    # Load all results
    data_list = load_json_files(OUTPUT_DIR)

    if not data_list:
        print("No JSON files found in output directory!")
        return

    print(f"Loaded {len(data_list)} items from {OUTPUT_DIR}")

    # Start building report
    report_lines = []

    # Title
    report_lines.append(f"# {TOPIC} 调研报告")
    report_lines.append("")
    report_lines.append(f"> 共调研 {len(data_list)} 个工具/平台")
    report_lines.append("")

    # TOC
    report_lines.append(generate_toc(data_list))

    # Detail sections
    for item in data_list:
        report_lines.append(generate_detail_section(item, FIELDS_FILE))

    # Write report
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write("\n".join(report_lines))

    print(f"Report generated: {REPORT_FILE}")

if __name__ == "__main__":
    generate_report()
