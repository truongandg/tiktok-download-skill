#!/usr/bin/env python3
"""Download a TikTok video without watermark / user-id overlay.

TikTok serves two files per video: the player stream (clean) and the
Save-button export (stamped with logo + @username). yt-dlp exposes both;
formats whose id starts with "download" are the stamped ones, so we
exclude them and never fall back to a watermarked track.

Usage:
  download_tiktok.py <url> [output_dir]
  download_tiktok.py --audio <url> [output_dir]   # mp3 only
Accepts full tiktok.com/@user/video/... URLs and vm./vt. share links.
Prints the saved file path on the last line.
"""
import os, subprocess, sys, glob

def main():
    args = sys.argv[1:]
    audio = '--audio' in args
    args = [a for a in args if a != '--audio']
    if not args:
        print(__doc__); return 2
    url = args[0]
    outdir = args[1] if len(args) > 1 else os.path.expanduser('~/workspace/downloads/tiktok')
    os.makedirs(outdir, exist_ok=True)
    ytdlp = os.path.expanduser('~/.local/bin/yt-dlp')
    if not os.path.exists(ytdlp):
        ytdlp = 'yt-dlp'
    cmd = [ytdlp, '--no-playlist', '--no-warnings',
           '-o', os.path.join(outdir, '%(id)s.%(ext)s'),
           '--print', 'after_move:filepath']
    if audio:
        cmd += ['-x', '--audio-format', 'mp3', '-f', 'ba/b[format_id!^=download]']
    else:
        cmd += ['-f', 'bv*[format_id!^=download]+ba/b[format_id!^=download]',
                '--merge-output-format', 'mp4']
    cmd += ['--', url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    sys.stdout.write(r.stdout); sys.stderr.write(r.stderr)
    if r.returncode != 0:
        print('FAILED: yt-dlp could not fetch a clean (no-watermark) track. '
              'Try updating yt-dlp; private/age-gated/region-locked videos may need cookies.', file=sys.stderr)
        return r.returncode
    return 0

if __name__ == '__main__':
    sys.exit(main())
