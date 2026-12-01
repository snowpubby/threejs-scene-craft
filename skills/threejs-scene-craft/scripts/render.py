"""Capture a scene with window.renderFrame(seconds), then encode its canvas as H.264."""
import argparse
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("output", type=Path)
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--height", type=int, default=1080)
    parser.add_argument("--channel", help="Installed browser channel, e.g. msedge")
    parser.add_argument("--selector", default="canvas", help="Scene canvas or composited container")
    args = parser.parse_args()
    if min(args.frames, args.fps, args.width, args.height) <= 0 or args.width % 2 or args.height % 2:
        parser.error("Use positive values and even pixel dimensions for H.264.")
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as folder, sync_playwright() as pw:
        staged = Path(folder) / "video.mp4"
        browser = pw.chromium.launch(channel=args.channel, args=["--enable-unsafe-swiftshader"])
        page = browser.new_page(viewport={"width": args.width, "height": args.height}, device_scale_factor=1)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(args.url)
        page.wait_for_function("typeof window.renderFrame === 'function'")
        scene = page.locator(args.selector)
        scene.wait_for(state="visible")
        bounds = scene.bounding_box()
        if (bounds["width"], bounds["height"]) != (args.width, args.height):
            raise ValueError("Set the capture element's CSS size to the requested frame dimensions.")
        command = ["ffmpeg", "-v", "error", "-f", "image2pipe", "-framerate", str(args.fps),
                   "-c:v", "png", "-i", "pipe:0", "-an", "-c:v", "libx264", "-crf", "18",
                   "-pix_fmt", "yuv420p", "-map_metadata", "-1", "-movflags", "+faststart", str(staged)]
        with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
            try:
                for frame in range(args.frames):
                    page.evaluate("t => window.renderFrame(t)", frame / args.fps)
                    if errors:
                        raise RuntimeError(errors[0])
                    encoder.stdin.write(scene.screenshot(type="png"))
            finally:
                encoder.stdin.close()
            if encoder.wait():
                raise RuntimeError("FFmpeg failed.")
        browser.close()
        staged.replace(output)


if __name__ == "__main__":
    main()
