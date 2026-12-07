from __future__ import annotations

import json
import unittest
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parent.parent
GENERATED = ROOT / "assets" / "generated"


class GeneratedAssetTests(unittest.TestCase):
    def test_validation_and_manifest(self) -> None:
        manifest = json.loads(
            (GENERATED / "asset-manifest.json").read_text(encoding="utf-8")
        )
        self.assertTrue(manifest["sourceOnly"])
        self.assertEqual(manifest["canvas"], [320, 320])
        self.assertEqual(
            set(manifest["states"]),
            {
                "idle",
                "hover",
                "dragging",
                "working",
                "bored",
                "permission",
                "completed",
                "failed",
                "closing",
            },
        )
        self.assertEqual(len(manifest["taskThemes"]), 10)

    def test_all_frames_are_transparent_rgba(self) -> None:
        manifest = json.loads(
            (GENERATED / "asset-manifest.json").read_text(encoding="utf-8")
        )
        for state in (*manifest["states"].values(), *manifest["taskThemes"].values()):
            self.assertEqual(len(state["frames"]), len(state["durationsMs"]))
            for relative_path in state["frames"]:
                image = Image.open(GENERATED / relative_path)
                self.assertEqual(image.mode, "RGBA")
                self.assertEqual(image.size, (320, 320))
                self.assertEqual(image.getchannel("A").getextrema()[0], 0)


if __name__ == "__main__":
    unittest.main()
