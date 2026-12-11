---
name: tiktok-download
description: Download TikTok videos without watermark or user-id overlay (clean player stream via yt-dlp), or extract audio as MP3. Use when the user sends a TikTok link and wants the video file saved clean.
---

# TikTok download, no watermark

Works with any AI agent that can run shell commands (Claude Code, Codex,
Gemini CLI, Cursor, Muse, or a plain terminal). No agent-specific APIs.

TikTok serves two files per video: the player stream (clean) and the
Save-button export stamped with the logo and @username. yt-dlp exposes
both; format ids starting with `download` are the stamped ones. Always
exclude them and never fall back to a watermarked track.

## Requirements

- Python 3
- yt-dlp (keep it updated; extractors break often)
- ffmpeg (merging / MP3 extraction)

Install yt-dlp if missing: `pipx install yt-dlp` or
`python3 -m pip install --user -U yt-dlp`.

## Run

From this skill's folder:

```bash
python3 scripts/download_tiktok.py "<url>" [output_dir]
python3 scripts/download_tiktok.py --audio "<url>" [output_dir]
```

- Accepts `tiktok.com/@user/video/...` and `vm.`/`vt.` share links.
- Default output: `~/workspace/downloads/tiktok/<video-id>.mp4`
  (filename carries no username).
- The script prints the saved path on the last line; give that file
  back to the user.

No script access? The equivalent one-liner:

```bash
yt-dlp --no-playlist -f "bv*[format_id!^=download]+ba/b[format_id!^=download]" --merge-output-format mp4 -- "<url>"
```

## If it fails

- Update yt-dlp first: `yt-dlp -U` or reinstall the latest release.
- Private, age-gated or region-locked videos may need cookies from a
  logged-in browser session; ask the user before using their cookies.
- Never substitute a watermarked download silently; report the failure.
