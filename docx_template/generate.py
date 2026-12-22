#!/usr/bin/env python3
"""
Document Template Generator CLI

Generate portfolio-styled DOCX templates with various formats.

Usage:
    python generate.py                     # Generate all template samples
    python generate.py blank [output_name]
    python generate.py cotization [output_name] [--sample]
    python generate.py --list
"""

import argparse
import os
import sys
import json

# Add src directory to path
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(ROOT_DIR, "src")
OUTPUT_DIR = os.path.join(ROOT_DIR, "output")
sys.path.insert(0, SRC_DIR)

from templates.blank import BlankTemplate
from templates.cotization import CotizationTemplate, SAMPLE_DATA


TEMPLATES = {
    'blank': {
        'class': BlankTemplate,
        'description': 'Blank document with styled header only',
        'default_name': 'blank_template.docx'
    },
    'cotization': {
        'class': CotizationTemplate,
        'description': 'Service quotation/proposal document',
        'default_name': 'cotization_template.docx'
    }
}


def ensure_output_dir():
    """Ensure the output directory exists."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def list_templates():
    """List all available templates."""
    print("\nAvailable templates:")
    print("-" * 50)
    for name, info in TEMPLATES.items():
        print(f"  {name:15} - {info['description']}")
    print()


def generate_blank(output_path, **kwargs):
    """Generate a blank template."""
    template = BlankTemplate(**kwargs)
    template.build()
    template.save(output_path)
    return output_path


def generate_cotization(output_path, use_sample=False, data_file=None, **kwargs):
    """Generate a cotization template."""
    data = {}

    if use_sample:
        data = SAMPLE_DATA.copy()
    elif data_file:
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

    data.update(kwargs)
    template = CotizationTemplate(**data)
    template.build()
    template.save(output_path)
    return output_path


def main():
    parser = argparse.ArgumentParser(
        description='Generate portfolio-styled DOCX templates',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python generate.py                  # Generate all template samples
  python generate.py blank
  python generate.py blank my_document
  python generate.py cotization --sample
  python generate.py cotization my_quote --data project_data.json
  python generate.py --list

Output files are saved to the 'output/' directory.
        """
    )

    parser.add_argument(
        'template',
        nargs='?',
        choices=list(TEMPLATES.keys()),
        help='Template type to generate'
    )
    parser.add_argument(
        'name',
        nargs='?',
        help='Output file name (without .docx extension)'
    )
    parser.add_argument(
        '--list', '-l',
        action='store_true',
        help='List available templates'
    )
    parser.add_argument(
        '--sample', '-s',
        action='store_true',
        help='Use sample data (for cotization template)'
    )
    parser.add_argument(
        '--data', '-d',
        help='JSON file with template data'
    )
    parser.add_argument(
        '--contact-email',
        default='joaquin.puenteg@outlook.com',
        help='Contact email for header'
    )
    parser.add_argument(
        '--contact-phone',
        default='+502 5882-2503',
        help='Contact phone for header'
    )
    parser.add_argument(
        '--contact-web',
        default='www.joaquinpuente.dev',
        help='Contact website for header'
    )
    parser.add_argument(
        '--first-name',
        default='Joaquin',
        help='First name for header'
    )
    parser.add_argument(
        '--last-name',
        default='Puente',
        help='Last name for header'
    )

    args = parser.parse_args()

    if args.list:
        list_templates()
        return 0

    # Ensure output directory exists
    ensure_output_dir()

    # Build contact info
    contact_info = [
        args.contact_email,
        args.contact_phone,
        args.contact_web
    ]

    common_kwargs = {
        'contact_info': contact_info,
        'first_name': args.first_name,
        'last_name': args.last_name
    }

    # If no template specified, generate all templates
    if not args.template:
        print("\nGenerating all template samples...")
        generated = []

        # Generate blank template
        blank_path = os.path.join(OUTPUT_DIR, TEMPLATES['blank']['default_name'])
        generate_blank(blank_path, **common_kwargs)
        generated.append(blank_path)

        # Generate cotization template with sample data
        cotization_path = os.path.join(OUTPUT_DIR, TEMPLATES['cotization']['default_name'])
        generate_cotization(cotization_path, use_sample=True, **common_kwargs)
        generated.append(cotization_path)

        print(f"\nAll templates generated successfully!")
        print("Output files:")
        for path in generated:
            print(f"  - {path}")
        return 0

    # Determine output path for single template
    if args.name:
        filename = args.name if args.name.endswith('.docx') else f"{args.name}.docx"
    else:
        filename = TEMPLATES[args.template]['default_name']

    output_path = os.path.join(OUTPUT_DIR, filename)

    print(f"\nGenerating {args.template} template...")

    if args.template == 'blank':
        generate_blank(output_path, **common_kwargs)

    elif args.template == 'cotization':
        generate_cotization(
            output_path,
            use_sample=args.sample,
            data_file=args.data,
            **common_kwargs
        )

    print(f"\nTemplate generated successfully!")
    print(f"Output: {output_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
