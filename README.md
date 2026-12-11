# TikTok Download Skill

An agent skill (SKILL.md format) to download TikTok videos **without
watermark or user-id overlay**, or extract the audio as MP3.

## How it works

TikTok serves two files per video: the player stream (clean) and the
Save-button export stamped with the logo and @username. yt-dlp exposes
both; format ids starting with `download` are the stamped ones. This
skill excludes them and never falls back to a watermarked track, so the
saved MP4 is the clean stream TikTok itself plays, at source quality.

## Requirements

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) (keep it updated; extractors break often)
- ffmpeg (for merging / MP3 extraction)
- Python 3

## Usage

```bash
python3 scripts/download_tiktok.py "<tiktok-url>" [output_dir]
python3 scripts/download_tiktok.py --audio "<tiktok-url>" [output_dir]
```

Accepts `tiktok.com/@user/video/...` URLs and `vm.`/`vt.` share links.
Default output is `~/workspace/downloads/tiktok/<video-id>.mp4`; the
filename carries no username. The saved path is printed on the last line.

## Notes

- Private, age-gated or region-locked videos may need cookies from a
  logged-in browser session.
- Download only content you have the right to save; respect creators
  and TikTok's terms.

## License

MIT
