"""
Tests for Visual Code Explainer

Phase 1: Basic 3D visualization of code structure
"""

import unittest
from pathlib import Path


class TestVisualizer(unittest.TestCase):
    """Test basic visualization functionality."""
    
    def test_demo_html_exists(self):
        """Demo HTML file should exist."""
        demo_path = Path('demo.html')
        self.assertTrue(demo_path.exists(), "demo.html should exist")
    
    def test_demo_html_has_canvas(self):
        """Demo should use Canvas API."""
        demo_path = Path('demo.html')
        content = demo_path.read_text()
        self.assertIn('<canvas', content, "Should use canvas element")
    
    def test_demo_html_no_external_deps(self):
        """Demo should have no external dependencies."""
        demo_path = Path('demo.html')
        content = demo_path.read_text()
        
        # Check for common external libraries
        self.assertNotIn('three.js', content.lower(), "Should not use Three.js")
        self.assertNotIn('d3.js', content.lower(), "Should not use D3.js")
        self.assertNotIn('cdn.', content.lower(), "Should not use CDN")
        self.assertNotIn('unpkg.com', content.lower(), "Should not use unpkg")
    
    def test_demo_html_has_touch_support(self):
        """Demo should support touch events."""
        demo_path = Path('demo.html')
        content = demo_path.read_text()
        self.assertIn('touch', content.lower(), "Should handle touch events")
    
    def test_demo_html_is_contained(self):
        """Demo should use contained layout (not fullscreen)."""
        demo_path = Path('demo.html')
        content = demo_path.read_text()
        
        # Check that canvas is not 100vw/100vh
        self.assertNotIn('100vw', content, "Should not use fullscreen width")
        self.assertNotIn('100vh', content, "Should not use fullscreen height")


if __name__ == '__main__':
    unittest.main()
