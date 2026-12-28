"""Open a picture with its real colours. Museum scans often come in Adobe RGB, ProPhoto RGB or a camera profile; reading
the pixels without applying that profile made them duller (or greenish) than the painting (found 28 Dec 2026)."""
import io
from PIL import Image, ImageCms


def open_rgb(path):
    im = Image.open(path); icc = im.info.get("icc_profile")
    if icc and im.mode in ("RGB", "RGBA", "CMYK"):
        try:
            p = ImageCms.ImageCmsProfile(io.BytesIO(icc)); name = ImageCms.getProfileDescription(p).strip()
            if "srgb" not in name.lower():
                if im.mode == "RGBA": im = im.convert("RGB")
                im = ImageCms.profileToProfile(im, p, ImageCms.createProfile("sRGB"), renderingIntent=1, outputMode="RGB",
                                               flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
        except Exception as e: print(f"!! {path}: colour profile not applied ({str(e)[:80]})")   # never stop a build for this
    im = im.convert("RGB"); im.info.pop("icc_profile", None); return im
