---
name: tiktok-download
description: Download TikTok videos without watermark or user-id overlay (clean player stream via yt-dlp), or extract audio as MP3. Use when An sends a TikTok link and wants the video file saved clean.
---

# TikTok download, no watermark

TikTok serves two files per video: the player stream (clean) and the
Save-button export stamped with the logo and @username. yt-dlp exposes
both; format ids starting with `download` are the stamped ones. Always
exclude them and never fall back to a watermarked track.

## Run

```bash
python3 scripts/download_tiktok.py "<url>" [output_dir]
python3 scripts/download_tiktok.py --audio "<url>" [output_dir]
```

- Accepts `tiktok.com/@user/video/...` and `vm.`/`vt.` share links.
- Default output: `~/workspace/downloads/tiktok/<video-id>.mp4`
  (filename carries no username).
- The script prints the saved path on the last line; attach that file
  to the reply so An gets it directly.
- yt-dlp lives at `~/.local/bin/yt-dlp`; ffmpeg is required for merging.

## If it fails

- Update yt-dlp first (extractors break often):
  `python3 -m pip install --user --break-system-packages -U yt-dlp`
  or download the standalone binary from the yt-dlp GitHub releases.
- Private, age-gated or region-locked videos may need cookies from a
  logged-in browser session; ask An before using his account cookies.
- Never substitute a watermarked download silently; report the failure.
