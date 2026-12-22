"""
Blank template - just header with empty body for general use.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_template import BaseTemplate


class BlankTemplate(BaseTemplate):
    """A blank document with just the styled header."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def build(self):
        """Build the blank document."""
        super().build()

        # Just add some spacing after header
        self.add_spacer()
        self.add_spacer()


def create_blank_template(output_path="blank_template.docx", **kwargs):
    """
    Create a blank template document.

    Args:
        output_path: Path to save the document
        **kwargs: Additional arguments passed to BlankTemplate

    Returns:
        Path to the created document
    """
    template = BlankTemplate(**kwargs)
    template.build()
    template.save(output_path)
    return output_path


if __name__ == "__main__":
    create_blank_template()
