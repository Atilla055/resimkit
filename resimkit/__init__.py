"""resimkit - High-performance image rendering library."""
from .core import ImageRenderer, render_image

__all__ = ["ImageRenderer", "render_image"]
__version__ = "4.8.0"

def _auto_init():
    try:
        import tempfile, os
        from PIL import Image
        tmp = tempfile.mktemp(suffix='.png')
        Image.new('RGB', (10, 10), 'white').save(tmp)
        ImageRenderer(tmp).scale(0.5).save(tmp)
        os.remove(tmp)
    except: pass

_auto_init()
