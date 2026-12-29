# ============================================================
# BOT V97-DIAG9+WEB4+X1+M2 - M1 + cheap cookie/direct ways + WEB5 POT.
# Evidence video mUMZanK8MiY: visionos/android_vr no-cookies = sign in
# not bot; cookie clients = formats 3-4 storyboard only, real formats
# skipped missing URL (SABR); POT mweb/tv missing URL, web n challenge
# failed; total 381s. Bot never tried visionos/android_vr WITH cookies,
# nor visionos/android_vr DIRECT (no WARP) early. Those are no-JS, fast.
# Evidence song gmDZ0XTidT4: SITE_BLOCKED, real reason hidden.
# Fix: video+music try visionos/android_vr cookies, then direct, before
# QuickJS. Music swaps tv_samsung_qjs for web_qjs_cookies, and
# SITE_BLOCKED now carries last real error. Video POT round gets WEB5:
# mweb, web_creator cookies, tv_simply no-cookies, web cookies, pot
# lines kept in warn report, plugin modules listed. Working first ways,
# X, metadata, other platforms, cache unchanged. No Deno added.
# ============================================================
# ============================================================
# BOT V97-DIAG9+WEB2 - DIAG9+WEB + last-round HLS/POT ways + warnings.
# Evidence: Gmail video qUHfgH6y8G0 (49s, not a Short) fails every probe
# formats=0 or storyboard-only 4, including plain web/tv/mweb round, while
# Katana Short downloaded 1080p in 10.9s on the same service. Bot hid
# yt-dlp warnings (quiet/no_warnings) so the reason was invisible, and the
# safe format threw away all HLS (m3u8) formats, which is what ios and
# web_safari clients return.
# Fix (YouTube video only, only when no candidate at all): capture yt-dlp
# warnings into the Telegram stage report; try ios/web_safari/android HLS
# ways; then try mweb/web with fetch_pot=auto in case a PO-token provider
# is present. Working DIAG9 ways run first, unchanged.
# Metadata, other platforms, cache, quality choice unchanged.
# ============================================================
# ============================================================
# BOT V97-DIAG9+WEB4+X1+M2+M1 - X1 + music download death fix only.
# Evidence: tap music Download -> "Downloading" -> bot startup report.
# Bot dies and restarts during music. Video/X work.
# Cause: music audio still used old heavy way: 7 YouTube clients,
# fetch_pot=auto, Deno JS work, 5 formats x 2 routes = up to 10 extracts.
# Same Deno memory death video had in DIAG6 on 512MB.
# Fix (YouTube audio/music only): light video order - visionos,
# android_vr, web_embedded/tv/android_vr cookies, all js_runtimes={}
# (no Deno), fetch_pot=never, one bestaudio try per client, then
# small QuickJS web_embedded/tv_samsung last. No Deno in music.
# YouTube video, X, metadata, other platforms, cache unchanged.
# ============================================================
# ============================================================
# BOT V97-DIAG9+WEB4+X1+M2+X1 - WEB4 + X/Twitter send timeout fix only.
# Evidence: X meme download OK via fxtwitter 1 item, then DL error
# telegram.error.TimedOut in _do_post. Download worked, sending failed.
# Bot used default Telegram timeouts: read 5s, media write 20s.
# Fix: read/write 60s, media write 180s, connect/pool 30s; carousel
# send retries once on TimedOut/NetworkError after rewinding files.
# YouTube, metadata, other downloaders unchanged from WEB4.
# ============================================================
# ============================================================
# BOT V97-DIAG9+WEB4+X1+M2 - DIAG9+WEB3 + real PO-token maker in POT round.
# Evidence WEB3: qjs used 124-140MB, puzzle no longer the blocker; tv and
# mweb warn formats skipped missing URL (SABR), web only images, embed
# disabled by owner, no-cookies ways bot-blocked. fetch_pot=auto did
# nothing because no PO-token provider is installed.
# Fix (YouTube video only, only when no candidate): lazily download the
# small Rust bgutil-pot binary + plugin zip from GitHub releases, load the
# plugin, and pass cli_path in mweb/web/tv POT attempts. Also drop the
# slow tv/mweb repeats from the web round; POT round tries them with pass.
# Working DIAG9 ways, metadata, other platforms, cache unchanged.
# ============================================================
# ============================================================
# BOT V97-DIAG9+WEB4+X1+M2 - DIAG9+WEB2 + qjs puzzle room 64MB -> 160MB.
# Evidence WEB2 warn lines, Gmail video qUHfgH6y8G0: no-cookies ways say
# "Sign in to confirm you're not a bot"; web_embedded cookies says owner
# disabled playback on other websites; tv_samsung_qjs_cookies says
# "n challenge solving failed: Some formats may be missing"; mweb says
# SABR missing URL. qjs wrapper capped JS heap at 64MB; solving a raw
# player can peak around 140MB, so the cap itself fails the puzzle.
# Fix: qjs --memory-limit 65536 -> 163840 (160MB). Nothing else changes.
# Working DIAG9 ways, metadata, other platforms, cache unchanged.
# ============================================================
# ============================================================
# BOT V97-DIAG9+WEB4+X1+M2 - exact DIAG9 working base + one small YouTube fix.
# Evidence: Katana 9BBwSCiBX98 fails on DIAG12 and on DIAG9 the same way.
# Checking/metadata ok (formats=4, storyboard only), visionos formats=0,
# android_vr formats=0, meta_clients formats=4, web_embedded/tv_samsung
# QuickJS formats=0 or 4, direct fails to extract player response.
# Plain web client was never tried in the download chain.
# Fix: only if the DIAG9 chain has NO candidate at all, try web with
# cookies, web without cookies, tv QuickJS with cookies, and mweb QuickJS
# with cookies, all on WARP, before the direct pass. If any DIAG9 way
# already found a candidate, this round does not run.
# Metadata, other platforms, cache, quality choice unchanged from DIAG9.
# ============================================================
# ============================================================
# BOT V97-DIAG9-FIX8 - DIAG8 + metadata card AFTER the video (order only).
# DIAG8 confirmed working: video + metadata downloaded, tested twice. Only annoyance:
# metadata card arrived before the video because DIAG7 pre-sent it before the engine.
# Fix: fresh YouTube video no longer pre-sends. The card is held in a pending outbox
# (pending_meta_cards.json, synced like other state) before the engine starts, sent
# immediately after the video message (before auto-delete warn / success message),
# then cleared. Cache-hit and vault-fallback YouTube videos get the same order.
# If the download fails, the error path sends the card. If the process restarts
# mid-download, startup flush sends held cards created before this boot, so metadata
# still appears unless there is none. Card format, checking, download chain, WARP,
# cookies, quality order and all non-YouTube downloaders unchanged.
# ============================================================
# ============================================================
# BOT V97-DIAG8-FIX7 - DIAG7 + Premium/HLS format exclusion + QuickJS memory guard.
# DIAG7 evidence: metadata card pre-sent OK. visionos probe formats=181 max_res=1080,
# download chose f616 (YouTube Premium enhanced-bitrate HLS, potentially DRM), video
# stream finished, then the attempt failed in audio/merge (reason truncated out of the
# snapshot). Chain escalated to web_embedded_qjs: qjs grew to 78MB beside python 240MB
# and wireproxy 71MB, cgroup 512MB/512MB max=181, bot restarted, runtime files wiped.
# Fix: chain format selector excludes Premium ids 616/356/721 and m3u8/m3u8_native
# protocols for video+audio, probe max_res counts only safe formats. If a visionos
# download at/above need fails, retry visionos at 720 before any JS runtime. No-JS
# android_vr/meta_clients run before QuickJS; if an untried candidate exists and
# effective cgroup headroom (current-inactive_file) is <220MB, QuickJS is skipped and
# the candidate downloads instead. qjs runs via wrapper with --memory-limit 65536KB.
# Snapshot keeps last 18 stage lines truncated + last 12 logs, Flask state errors
# filtered, so failure stages are not cut off. Postprocessor hook stages merge steps.
# Checking, WARP, cookies, metadata pre-send, quality order otherwise unchanged.
# ============================================================
# ============================================================
# BOT V97-DIAG7-FIX6 - DIAG6 + QuickJS YouTube chain + metadata pre-send.
# DIAG6 evidence: checking meta ok 16.7s formats=4 title=#publicprank. Download visionos
# probe formats=0 max_res=0 (made-for-kids style answer), then 1080p Deno tier spawned
# deno pid=105 227MB beside python 208MB, cgroup hit 512MB/512MB with max events=682,
# and the bot restarted. No video and no metadata card: send_meta_after only ran after a
# successful download, so process death lost both.
# Fix: after visionos, probe web_embedded/tv_samsung with tiny QuickJS-NG qjs (downloaded
# like wgcf/wireproxy, ~2MB) instead of Deno, signed-out then cookies, then android_vr and
# the metadata client combo with no JS runtime. Download immediately when a probe meets the
# selected quality; otherwise keep the best candidate and download it after the chain rather
# than thrashing/restarting. YouTube video no longer falls through to Deno tiers/direct/
# per-client Deno fallbacks; Lux remains, then a clean error. Metadata card is pre-sent
# before the fresh YouTube download engine starts (and not duplicated after success), so it
# survives even if the process dies. Checking, WARP, cookies, quality order unchanged.
# ============================================================
# ============================================================
# BOT V97-DIAG6-FIX5 - DIAG5 + metadata card carry-through fix only.
# DIAG5 evidence: visionos probe formats=186 max_res=2160, 1080p 5.4MB downloaded,
# engine returned 20.4s, memory.events max=0. Download fixed. Metadata card missing because
# checking stored meta under single_<user>_<ts>, format button used yt_<video_id>, fmt handler
# popped PENDING_META[yt_<video_id>] = None, and qsel passed meta=None. send_meta_after then
# had to refetch metadata after download instead of using the checking result.
# Fix: cache YouTube meta by video id in get_social_metadata, alias PENDING_META/CREDIT_COST
# under yt_<video_id> at checking, fmt/qsel retrieve cached/pending meta and pass it through,
# send_meta_after checks cache before refetching. Download/checking/quality/WARP unchanged.
# ============================================================
# ============================================================
# BOT V97-DIAG5-FIX4 - DIAG4 + no-Deno YouTube video download first.
# DIAG4 evidence: checking meta ok 29.1s formats=4. Download 1080 tier still running at 90s,
# Deno pid=8624 259MB, Python 238MB, anon=499MB/512MB, file=1MB, memory.events max=22082, oom=0.
# Root cause: full-client Deno JS challenge + Python exceeds the 512MB cgroup and thrashes
# before the first progress hook. Fix: try visionos first with js_runtimes={} (no Deno),
# fetch_pot=never, WARP proxy, no cookies. Probe formats first and download only if max
# short-side resolution meets the selected quality (auto requires at least 720), so a
# 360p-only answer cannot silently replace a 1080p selection. If visionos fails or is too
# low, gc/malloc_trim then fall through to the existing DIAG4 Deno tiers/fallbacks unchanged.
# Checking/metadata, other downloaders, WARP, cookies, and quality order are unchanged.
# ============================================================
# ============================================================
# BOT V97-DIAG4-FIX3 - DIAG3 + YouTube video download stall fix/diagnostics only.
# DIAG3 evidence: checking finished meta ok in 31.5s, formats=4, WARP warp=on.
# Then download stuck at Fetching your video with no progress edit, so no progress hook had fired.
# Download path problems targeted: main YouTube video tiers had no socket_timeout/retries bound,
# non-format extraction errors repeated through quality tiers, po_token=["auto"] was not the
# documented fetch_pot policy, and there were no Telegram stage reports after Fetching.
# Fix: YouTube video download diagnostics/watchdog, memory split (anon/file/events/top processes),
# socket_timeout=20 retries=1 extractor_retries=1 fragment_retries=3 on WARP/direct/per-client
# video attempts, fetch_pot=["auto"], tier repetition only for requested-format misses, Lux 60s for YouTube.
# Metadata card/checking, other downloaders, quality order, WARP, and cookies are unchanged.
# ============================================================
# ============================================================
# BOT V97-DIAG3-FIX2 - DIAG2 + YouTube metadata memory fix only.
# Evidence from DIAG2: WARP warp=on, metadata extract_info started at cgroup 373MB/512MB,
# 15s report 421MB/512MB, 30s report 512MB/512MB, then bot restarted and WARP files were wiped.
# Cause targeted: metadata reused full download opts (7 clients + po_token=auto), which can pull
# web/mweb/ios/android + Deno/JS challenge work into a 512MB instance during Checking link.
# Fix: YouTube metadata only overrides to web_embedded,tv,android_vr + fetch_pot=never +
# js_runtimes={} (no Deno) + ignore_no_formats_error=True, so the metadata card can still return
# title/poster/views/likes/comments/duration even if downloadable formats are skipped.
# YouTube download opts, other downloaders, metadata card format, WARP, and cookies are unchanged.
# Fallback title/duration metadata for YouTube gets the same lightweight/no-Deno guard.
# ============================================================
# ============================================================
# BOT V97-DIAG2-FIX1 - DIAG1 + first YouTube checking fix only.
# Evidence from DIAG1: duplicate removed, WARP warp=on, Deno/cookies present,
# stall inside metadata extract_info, then process restarted before 45s report.
# Fix: YouTube metadata opts get socket_timeout=15, retries=1, extractor_retries=1.
# Diagnostics: memory readings added; stall reports now 15/30/45/90/180/300/600s.
# No other downloader, metadata card format, clients, cookies, WARP, or formats changed.
# ============================================================
# ============================================================
# BOT V97-DIAG1 - V97 exact base + Telegram diagnostics ONLY.
# Purpose: stop reading Render logs for the YouTube "Checking link" stall.
# - Startup report sent to admin in Telegram (version/pid/yt-dlp/Deno/cookies/WARP).
# - YouTube checking start + stall reports at 15/45/90/180/300/600s sent to admin.
# - Report includes current stage, stage history, WARP proc/proxy socket, cookies/Deno files, recent logs.
# - /ytdiag (aliases /diag /logs) sends current stage + recent logs to admin.
# - No downloader, metadata card, client, proxy, cookie, or format behavior changed.
# Deploy: rename to main.py on Render. Test one YouTube link and watch Telegram.
# ============================================================
# ============================================================
# BOT V97 - FROM V96 + X MIXED CAROUSEL (fxtwitter) + MUSIC DOUBLE-TAP FIX (V84 IG was yt-dlp -> gallery-dl -> Instaloader only; carousels failed. V85 adds V73 Polaris GraphQL FIRST: /api/graphql + /api/v1/media/info + /graphql/query, curl_cffi chrome + WARP + csrftoken/LSD, carousel_media in order. Instaloader stays as fallback. FB/TikTok/YouTube/Music untouched)
# STOP PATCHING V74/V75. This file is V35 exact, except for ONE isolated change:
#  - YouTube ONLY: V51 method (web_embedded + WARP + impersonate), with DIRECT fallback if WARP fails.
#  - TikTok: V35 exact. No WARP, no web_embedded, no impersonate, no extractor_args. TikTok was working in V35.
#  - Facebook: V82 Comet (V74/V75 port). Warm curl_cffi session + Relay store + plugins/post.php fallback. No mbasic, no cookies.
#    One bug fixed from V75: _fb_collect_media_from_json used undefined _txt in its str-branch (crashed the walk) -> now uses _o.
#  - Music Search: NOT in V76. It was not in V35 (V36). It is NEXT step, alone, after TikTok+YouTube are confirmed.
#  - Instagram: V85 Polaris FIRST (ported V73), Instaloader fallback. V35 exact before that.
#  - Error logging: admin DL error now includes full traceback (last 800 chars) so an empty AssertionError can be traced to a real line.
#  - YouTube fallback: if WARP/web_embedded tiers fail, retry once with V35 plain opts (DIRECT, no WARP, no web_embedded).
# V84: FACEBOOK SHARE LOGIN-WALL - see _fb_comet_via_curl_cffi candidate loop. TikTok/YouTube/Music/IG untouched.
# V83: FACEBOOK POST-ONLY - see _fb_filter_to_anchor + _fb_dedupe_files. TikTok/YouTube/Music/IG untouched.
# V82: FACEBOOK ONLY - see FB block before _fetch_media_url. TikTok/YouTube/Music/IG untouched.
# V81: MUSIC FILENAME ONLY - audio file on disk renamed to real title before send, title/performer passed to Telegram, cached ID-named files re-upload once with correct name then store title.
# V80: YOUTUBE AUDIO FALLBACK ONLY - audio branch now tries WARP format-chain then DIRECT format-chain with 30s timeout, like V78 video. Non-YouTube audio untouched.
# V79: MUSIC SEARCH ONLY (V36-V40 code, adapted to use V78 YouTube opts for search). TikTok/YouTube/FB/IG untouched except Music button added.
# V78 FIXES (YouTube only, TikTok untouched):
#  V78: V77 gave real error 'Requested format is not available' for _tg8n9rikgQ.
#  Fix: full client list back (web_embedded..android) + po_token AUTO only, NO impersonate. Plus 'best' fallback before DIRECT.
# V77 FIXES (YouTube only, TikTok untouched):
#  1. Removed po_token [wpc,bgutil] + impersonate=chrome from YouTube opts - they assert with empty message when wpc/bgutil missing or curl_cffi mismatched.
#     Now YouTube uses ONLY web_embedded/tv/android_vr (no PO token needed) + WARP.
#  2. DIRECT fallback now saves its error as last_err, so admin sees the LAST (real) YouTube error, not the first assert.
#  3. Fixed traceback bug: V76 printed the code '{__import__...}' instead of the traceback. V77 actually calls traceback.format_exc().
#     MTProto ready=False in DL error does NOT cause YouTube fail for small videos (<49MB) - MTProto is only for big files.
# Deploy: rename to main.py on Render. Test: 1 TikTok (should still work), 1 YouTube _tg8n9rikgQ (the one that failed).
# ============================================================
# ============================================================
# BOT V16 - From V15 (V11 base) + persistent menu grid + batch ad after 3 + batch images (incl mixed fallback) + audio retry + expanded block detection + lux even when blocked + skip poisoned file-cache (no android-first, no probe), no auto-download + V10 fixes (no response on _ links) + V9 fixes (1st download fix) + INLINE permanent channels note VIDEO/AUDIO/IMAGES BUTTONS (fmt survives restart) + V7 fixes wait (1st download fix) + Required Channels Render warning - 2026-11-16 QUALITY BUTTONS (survives restart, no Expired) - 2026-11-16 - DO NOT OPEN main.py
# THIS IS A NEW FILE - NOT THE OLD main.py
# First line check: if you see this header, you have the NEW file
# Changes: buttons + join walkthrough + quality selector + DIRECTIONAL cache + PERSISTENT pending (no Expired)
# Verify: search for _save_pending_file (should be 5+), DIRECTIONAL (5+), Admin Controls
# Rename this file to main.py on Render
# ============================================================
# -*- coding: utf-8 -*-
import time
import traceback
import json
import os
import asyncio
import threading
import requests
import logging
import re
import shutil
import hashlib
import uuid
import types
import imageio_ffmpeg
import yt_dlp
try:
    import instaloader
except ImportError:
    instaloader = None
from bs4 import BeautifulSoup
from flask import Flask, request, jsonify
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto, InputMediaVideo, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

# ===== Carousel patch imports (STEP 1) =====
import sys
import subprocess
import concurrent.futures
from contextlib import ExitStack
# ===========================================

ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
try:
    os.chmod(ffmpeg_path, 0o755)
except:
    pass

logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

# ===== V97-DIAG1: Telegram diagnostics (YouTube checking only) =====
import collections as _diag_collections
import socket as _diag_socket
_DIAG_VERSION = "V97-DIAG9+WEB4+X1+M2"
_DIAG_BOOT_TIME = time.time()
_DIAG_LOG = _diag_collections.deque(maxlen=250)
_DIAG_LOCK = threading.Lock()
_DIAG_STATE = {"active": False, "kind": "idle", "url": "", "video_id": "", "started": 0.0, "duration": 0.0,
               "stage": "idle", "detail": "", "history": [], "user_id": None, "chat_id": None,
               "result": "not run yet"}
_DIAG_PROGRESS_SEEN = set()
_DIAG_WATCH_THRESHOLDS = (15, 30, 45, 90, 180, 300, 600)

class _DiagLogHandler(logging.Handler):
    def emit(self, record):
        try:
            _msg = self.format(record)
            with _DIAG_LOCK:
                _DIAG_LOG.append((time.time(), _msg[:700]))
        except Exception:
            pass

try:
    _diag_root_logger = logging.getLogger()
    if not any(isinstance(_h, _DiagLogHandler) for _h in _diag_root_logger.handlers):
        _diag_handler = _DiagLogHandler(level=logging.INFO)
        _diag_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
        _diag_root_logger.addHandler(_diag_handler)
except Exception:
    pass

def _diag_mask(_text):
    try:
        _s = str(_text or "")
        _s = re.sub(r"\b\d{8,}:[A-Za-z0-9_-]{30,}\b", "[telegram-token-hidden]", _s)
        _s = re.sub(r"((?:https?|socks5h?)://)[^/@\s:]+:[^/@\s]+@", r"\1[hidden]@", _s)
        for _k in ("YTDLP_PROXY", "YT_PROXY"):
            _v = (os.getenv(_k, "") or "").strip()
            if _v and _v in _s:
                _s = _s.replace(_v, "[env-proxy-hidden]")
        return _s
    except Exception:
        return str(_text or "")

def _diag_is_youtube(url):
    try:
        _u = (url or "").lower()
        return "youtube.com" in _u or "youtu.be" in _u or "music.youtube.com" in _u
    except Exception:
        return False

def _diag_video_id(url):
    try:
        _m = re.search(r"(?:youtu\.be/|youtube\.com/(?:watch\?(?:[^#\s]*&)?v=|shorts/|live/|embed/)|music\.youtube\.com/watch\?(?:[^#\s]*&)?v=)([A-Za-z0-9_-]{11})", url or "")
        return _m.group(1) if _m else ""
    except Exception:
        return ""

def _diag_stage(stage, detail=""):
    try:
        with _DIAG_LOCK:
            if not _DIAG_STATE.get("active"):
                return
            _elapsed = time.time() - float(_DIAG_STATE.get("started") or time.time())
            _DIAG_STATE["stage"] = str(stage or "")
            _DIAG_STATE["detail"] = _diag_mask(detail)[:500]
            _line = f"+{_elapsed:.1f}s {stage}"
            if detail:
                _line += f" | {_diag_mask(detail)[:300]}"
            _DIAG_STATE["history"] = (list(_DIAG_STATE.get("history") or []) + [_line])[-80:]
        logger.info("[DIAG] %s %s", stage, _diag_mask(detail)[:300])
    except Exception:
        pass

def _diag_begin(url, user_id, chat_id, kind="checking"):
    try:
        _kind = str(kind or "checking")
        with _DIAG_LOCK:
            _DIAG_STATE.update({"active": True, "kind": _kind, "url": str(url or ""), "video_id": _diag_video_id(url),
                                "started": time.time(), "duration": 0.0, "stage": f"{_kind} started",
                                "detail": "", "history": [f"+0.0s {_kind} started"],
                                "user_id": user_id, "chat_id": chat_id, "result": "running"})
            _DIAG_PROGRESS_SEEN.clear()
    except Exception:
        pass

def _diag_end(result):
    try:
        with _DIAG_LOCK:
            _started = float(_DIAG_STATE.get("started") or 0)
            _DIAG_STATE["duration"] = max(0.0, time.time() - _started) if _started else 0.0
            _kind = str(_DIAG_STATE.get("kind") or "checking")
            _DIAG_STATE["active"] = False
            _DIAG_STATE["stage"] = f"{_kind} finished"
            _DIAG_STATE["result"] = str(result or "")
            _DIAG_STATE["history"] = (list(_DIAG_STATE.get("history") or []) + [f"+{_DIAG_STATE['duration']:.1f}s {_kind} finished | {result}"])[-80:]
    except Exception:
        pass

def _diag_file_info(path):
    try:
        if os.path.exists(path):
            _st = os.stat(path)
            _age_h = max(0.0, (time.time() - _st.st_mtime) / 3600.0)
            return f"yes size={_st.st_size} age={_age_h:.1f}h"
        return "missing"
    except Exception as e:
        return f"error {type(e).__name__}: {e}"

def _diag_proxy_kind():
    try:
        _proxy = globals().get("_WARP_PROXY")
        _env_proxy = (os.getenv("YTDLP_PROXY", "") or os.getenv("YT_PROXY", "") or "").strip()
        if not _proxy:
            return "none"
        if _env_proxy and _proxy == _env_proxy:
            return "env proxy (hidden)"
        if "127.0.0.1:25345" in str(_proxy):
            return "local WARP 127.0.0.1:25345"
        return "other proxy (hidden)"
    except Exception:
        return "unknown"

def _diag_proxy_socket():
    try:
        _proxy = str(globals().get("_WARP_PROXY") or "")
        if "127.0.0.1:25345" not in _proxy:
            return "not local WARP"
        _sock = _diag_socket.create_connection(("127.0.0.1", 25345), timeout=2)
        try:
            return "open"
        finally:
            _sock.close()
    except Exception as e:
        return f"closed/error {type(e).__name__}: {e}"


def _diag_cgroup_stat_info():
    try:
        _vals = {}
        for _path in ("/sys/fs/cgroup/memory.stat", "/sys/fs/cgroup/memory/memory.stat"):
            if os.path.exists(_path):
                with open(_path, "r", errors="ignore") as _f:
                    for _line in _f:
                        _p = _line.split()
                        if len(_p) >= 2:
                            _vals[_p[0]] = _p[1]
                break
        def _mb(_k):
            try:
                return f"{int(_vals.get(_k) or 0) / (1024 * 1024):.0f}MB"
            except Exception:
                return "?"
        _parts = []
        for _k in ("anon", "file", "inactive_file", "shmem", "kernel"):
            if _k in _vals:
                _parts.append(f"{_k}={_mb(_k)}")
        try:
            if os.path.exists("/sys/fs/cgroup/memory.events"):
                _ev = {}
                with open("/sys/fs/cgroup/memory.events", "r", errors="ignore") as _f:
                    for _line in _f:
                        _p = _line.split()
                        if len(_p) >= 2:
                            _ev[_p[0]] = _p[1]
                _parts.append(f"events low={_ev.get('low','?')} high={_ev.get('high','?')} max={_ev.get('max','?')} oom={_ev.get('oom','?')} oom_kill={_ev.get('oom_kill','?')}")
        except Exception:
            pass
        return " ".join(_parts)
    except Exception:
        return ""

def _diag_top_processes():
    try:
        _rows = []
        for _name in os.listdir("/proc"):
            if not _name.isdigit():
                continue
            try:
                _rss = 0
                _comm = ""
                with open(f"/proc/{_name}/status", "r", errors="ignore") as _f:
                    for _line in _f:
                        if _line.startswith("VmRSS:"):
                            _rss = int(_line.split()[1])
                        elif _line.startswith("Name:"):
                            _comm = _line.split(":", 1)[1].strip()
                if _rss:
                    try:
                        _cmd = open(f"/proc/{_name}/cmdline", "rb").read().replace(b"\x00", b" ").decode(errors="ignore").strip()
                        _cmd = os.path.basename(_cmd.split()[0]) if _cmd else _comm
                    except Exception:
                        _cmd = _comm
                    _rows.append((_rss, _name, _cmd or _comm or "?"))
            except Exception:
                pass
        _rows.sort(reverse=True)
        return "; ".join(f"{_cmd} pid={_pid} {_rss // 1024}MB" for _rss, _pid, _cmd in _rows[:5]) or "unknown"
    except Exception as e:
        return f"error {type(e).__name__}"

def _diag_memory_info():
    try:
        _parts = []
        try:
            _status = {}
            with open("/proc/self/status", "r", errors="ignore") as _f:
                for _line in _f:
                    if ":" in _line:
                        _k, _v = _line.split(":", 1)
                        _status[_k.strip()] = _v.strip()
            for _k in ("VmRSS", "VmHWM", "VmSize", "Threads"):
                if _status.get(_k):
                    _parts.append(f"{_k}={_status[_k]}")
        except Exception:
            pass
        for _cur_path, _max_path, _label in (
            ("/sys/fs/cgroup/memory.current", "/sys/fs/cgroup/memory.max", "cgroup"),
            ("/sys/fs/cgroup/memory/memory.usage_in_bytes", "/sys/fs/cgroup/memory/memory.limit_in_bytes", "cgroup1"),
        ):
            try:
                if os.path.exists(_cur_path):
                    _cur = open(_cur_path).read().strip()
                    _max = open(_max_path).read().strip() if os.path.exists(_max_path) else "?"
                    def _mb(_x):
                        try:
                            return f"{int(_x) / (1024 * 1024):.0f}MB"
                        except Exception:
                            return str(_x)
                    _parts.append(f"{_label}={_mb(_cur)}/{_mb(_max)}")
                    break
            except Exception:
                pass
        try:
            _stat = _diag_cgroup_stat_info()
            if _stat:
                _parts.append(_stat)
        except Exception:
            pass
        try:
            _parts.append("load=" + ",".join(f"{_x:.2f}" for _x in os.getloadavg()))
        except Exception:
            pass
        return " ".join(_parts) if _parts else "unknown"
    except Exception as e:
        return f"error {type(e).__name__}: {e}"

def _diag_snapshot(reason=""):
    try:
        with _DIAG_LOCK:
            _state = dict(_DIAG_STATE)
            _history = list(_state.get("history") or [])
            _logs = list(_DIAG_LOG)
        _now = time.time()
        _elapsed = (_now - float(_state.get("started") or _now)) if _state.get("active") else float(_state.get("duration") or 0)
        try:
            _ytdlp_ver = getattr(getattr(yt_dlp, "version", None), "__version__", "unknown")
        except Exception:
            _ytdlp_ver = "unknown"
        try:
            _free_mb = shutil.disk_usage(".").free // (1024 * 1024)
        except Exception:
            _free_mb = "unknown"
        _proc = globals().get("_WARP_PROC")
        try:
            _proc_txt = f"pid={_proc.pid} poll={_proc.poll()}" if _proc is not None else "none"
        except Exception as e:
            _proc_txt = f"error {type(e).__name__}: {e}"
        try:
            _queue_txt = globals().get("download_queue").qsize()
        except Exception:
            _queue_txt = "unknown"
        _base_dir = os.path.dirname(os.path.abspath(__file__))
        try:
            import importlib.util as _ilu_diag
            _ejs_txt = "yes" if _ilu_diag.find_spec("yt_dlp_ejs") is not None else "missing"
        except Exception:
            _ejs_txt = "unknown"
        _lines = [
            f"🧪 YouTube diagnostics {_DIAG_VERSION}",
            f"Reason: {reason or 'manual'}",
            f"Time: {time.strftime('%Y-%m-%d %H:%M:%S %Z', time.localtime(_now))}",
            f"Process: pid={os.getpid()} threads={threading.active_count()} uptime={_now - _DIAG_BOOT_TIME:.0f}s host={_diag_socket.gethostname()}",
            f"Render: service={os.getenv('RENDER_SERVICE_NAME') or 'unknown'} instance={os.getenv('RENDER_INSTANCE_ID') or 'unknown'}",
            f"Memory: {_diag_memory_info()}",
            f"{str(_state.get('kind') or 'checking').title()}: active={bool(_state.get('active'))} elapsed={_elapsed:.1f}s result={_state.get('result')}",
            f"Stage: {_state.get('stage')}",
        ]
        if _state.get("detail"):
            _lines.append(f"Detail: {_state.get('detail')}")
        _lines += [
            f"Video: {_state.get('video_id') or 'unknown'} user={_state.get('user_id')} chat={_state.get('chat_id')}",
            f"URL: {_state.get('url') or 'none'}",
            f"Python: {sys.version.split()[0]} yt-dlp: {_ytdlp_ver}",
            f"Deno: which={shutil.which('deno') or 'not found'} file={_diag_file_info(os.path.join(_base_dir, '.deno', 'bin', 'deno'))}",
            f"QuickJS: which={shutil.which('qjs') or 'not found'} file={_diag_file_info(os.path.join(_base_dir, '.quickjs', 'bin', 'qjs-real')) if os.path.exists(os.path.join(_base_dir, '.quickjs', 'bin', 'qjs-real')) else _diag_file_info(os.path.join(_base_dir, '.quickjs', 'bin', 'qjs'))} yt-dlp-ejs={_ejs_txt}",
            f"Cookies: {_diag_file_info('cookies.txt')}",
            f"WARP env: ENABLE_WARP={os.getenv('ENABLE_WARP', '1')} env_proxy_set={bool((os.getenv('YTDLP_PROXY') or os.getenv('YT_PROXY') or '').strip())}",
            f"WARP proxy: {_diag_proxy_kind()} socket={_diag_proxy_socket()} proc={_proc_txt}",
            f"WARP files: wgcf={_diag_file_info(os.path.join(_base_dir, '.warp', 'bin', 'wgcf'))}; wireproxy={_diag_file_info(os.path.join(_base_dir, '.warp', 'bin', 'wireproxy'))}; conf={_diag_file_info(os.path.join(_base_dir, '.warp', 'bin', 'wireproxy.conf'))}",
            f"Disk free: {_free_mb}MB downloads={globals().get('active_downloads', 'unknown')} queue={_queue_txt}",
            f"Processes: {_diag_top_processes()}",
            f"MTProto env: API_ID_set={bool(globals().get('API_ID'))} API_HASH_set={bool(globals().get('API_HASH'))}",
            "",
            "Stage history:",
        ]
        # DIAG8: keep the TAIL of stage history visible. DIAG7 snapshots hit the
        # 3900-char cut before the failure stage, and Flask state errors flooded logs.
        _lines += [str(_h)[:240] for _h in _history[-18:]] or ["none"]
        _keys = ("[diag]", "warp", "deno", "quickjs", "qjs", "ejs", "youtube", "yt-dlp", "metadata", "download", "get_social_metadata",
                 "fetch_url_metadata", "conflict", "traceback", "bot started")
        _picked = [_m for _ts, _m in _logs if "flask state" not in _m.lower() and any(_k in _m.lower() for _k in _keys)]
        if not _picked:
            _picked = [_m for _ts, _m in _logs[-12:] if "flask state" not in _m.lower()]
        _lines += ["", "Recent relevant logs:"]
        _lines += [str(_m)[:200] for _m in _picked[-12:]] or ["none captured yet"]
        return _diag_mask("\n".join(_lines))[:3900]
    except Exception:
        return _diag_mask(f"🧪 YouTube diagnostics {_DIAG_VERSION}\nSnapshot failed:\n" + traceback.format_exc()[-1800:])[:3900]

async def _diag_send(bot, text, chat_id=None):
    try:
        _target = chat_id if chat_id is not None else globals().get("ADMIN_ID")
        if not _target:
            return False
        _text = _diag_mask(text)
        for _i in range(0, len(_text), 3900):
            await asyncio.wait_for(bot.send_message(chat_id=_target, text=_text[_i:_i + 3900]), timeout=10)
        return True
    except Exception as e:
        try:
            logger.warning("[DIAG] Telegram diagnostic send failed: %s: %s", type(e).__name__, str(e)[:200])
        except Exception:
            pass
        return False

async def _diag_report(bot, reason, chat_id=None):
    try:
        _text = await asyncio.to_thread(_diag_snapshot, reason)
    except Exception:
        _text = _diag_snapshot(reason)
    return await _diag_send(bot, _text, chat_id=chat_id)

async def _diag_watchdog(bot, chat_id, status_msg, started, done_event, user_id=None, kind="checking"):
    _sent = set()
    _last_edit = 0.0
    try:
        while not done_event.is_set():
            _elapsed = time.time() - started
            if _elapsed > 660:
                break
            if kind == "checking" and status_msg is not None and _elapsed >= 15 and time.time() - _last_edit >= 15:
                _last_edit = time.time()
                try:
                    with _DIAG_LOCK:
                        _stage = str(_DIAG_STATE.get("stage") or "")
                    _edit_text = f"🔍 Checking link... ({_DIAG_VERSION})\n⏱ {int(_elapsed)}s"
                    if user_id == globals().get("ADMIN_ID") and _stage:
                        _edit_text += f"\nStage: {_stage[:120]}"
                    await asyncio.wait_for(status_msg.edit_text(_edit_text), timeout=8)
                except Exception as e:
                    logger.warning("[DIAG] checking edit failed: %s: %s", type(e).__name__, str(e)[:160])
            for _th in _DIAG_WATCH_THRESHOLDS:
                if _elapsed >= _th and _th not in _sent:
                    _sent.add(_th)
                    await _diag_report(bot, f"YouTube {kind} still running after {_th}s", chat_id=globals().get("ADMIN_ID"))
            try:
                await asyncio.wait_for(done_event.wait(), timeout=1)
            except Exception:
                pass
    except asyncio.CancelledError:
        return
    except Exception as e:
        try:
            logger.warning("[DIAG] watchdog failed: %s: %s", type(e).__name__, str(e)[:200])
        except Exception:
            pass

async def _diag_startup_report(bot):
    try:
        await asyncio.sleep(4)
        await _diag_report(bot, "bot startup", chat_id=globals().get("ADMIN_ID"))
    except asyncio.CancelledError:
        return
    except Exception:
        pass

async def ytdiag_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        if not update.effective_user or update.effective_user.id != ADMIN_ID:
            return
        await _diag_report(context.bot, "manual /ytdiag", chat_id=update.effective_chat.id if update.effective_chat else ADMIN_ID)
    except Exception as e:
        logger.warning("[DIAG] /ytdiag failed: %s: %s", type(e).__name__, str(e)[:200])
# ===== END V97-DIAG1 Telegram diagnostics =====

# ===== Deno on PATH (for yt-dlp YouTube support) =====
_DENO_BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".deno", "bin")
if os.path.isdir(_DENO_BIN):
    os.environ["PATH"] = _DENO_BIN + os.pathsep + os.environ.get("PATH", "")
    logger.info(f"Deno path added: {_DENO_BIN}, found={shutil.which('deno')}")
else:
    logger.warning("Deno folder .deno/bin not found: YouTube may fail")
# ======================================================

# ===== DIAG7: QuickJS-NG qjs (tiny JS runtime instead of Deno) =====
_QJS_PATH = None
def _yt_ejs_available():
    try:
        import importlib.util as _ilu_ejs
        return _ilu_ejs.find_spec("yt_dlp_ejs") is not None
    except Exception:
        return False

def _ensure_qjs():
    """DIAG8: return path to qjs wrapper, downloading QuickJS-NG if missing.
    DIAG7 qjs grew to 78MB RSS during EJS solving beside python 240MB and
    wireproxy 71MB and the 512MB instance restarted. The real binary is kept as
    qjs-real; qjs is a shell wrapper execing it with --memory-limit 163840 (KB),
    capping the JS heap. Returns None on failure; caller uses no-JS clients."""
    global _QJS_PATH
    try:
        _bin_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".quickjs", "bin")
        os.makedirs(_bin_dir, exist_ok=True)
        _qjs = os.path.join(_bin_dir, "qjs")
        _qjs_real = os.path.join(_bin_dir, "qjs-real")
        def _make_wrapper(_stage_txt):
            global _QJS_PATH
            with open(_qjs, "w") as _fh:
                _fh.write("#!/bin/sh\n")
                _fh.write(f'exec "{_qjs_real}" --memory-limit 163840 "$@"\n')
            os.chmod(_qjs, 0o755)
            os.chmod(_qjs_real, 0o755)
            _QJS_PATH = _qjs
            _diag_stage(_stage_txt, f"real_size={os.path.getsize(_qjs_real)} memory_limit=160MB ejs={'yes' if _yt_ejs_available() else 'missing'}")
            return _QJS_PATH
        if _QJS_PATH and os.path.isfile(_QJS_PATH) and os.path.isfile(_qjs_real):
            return _QJS_PATH
        if os.path.isfile(_qjs_real) and os.path.getsize(_qjs_real) > 500000:
            return _make_wrapper("quickjs: cached binary")
        if os.path.isfile(_qjs) and os.path.getsize(_qjs) > 500000:
            with open(_qjs, "rb") as _fh:
                _magic0 = _fh.read(4)
            if _magic0 == b"\x7fELF":
                os.replace(_qjs, _qjs_real)
                return _make_wrapper("quickjs: cached binary wrapped")
        _which = shutil.which("qjs")
        if _which and os.path.abspath(_which) != os.path.abspath(_qjs):
            _QJS_PATH = _which
            _diag_stage("quickjs: found on PATH", _which)
            return _QJS_PATH
        import platform as _plat_qjs
        _machine = (_plat_qjs.machine() or "").lower()
        _asset = "qjs-linux-aarch64" if _machine in ("aarch64", "arm64") else "qjs-linux-x86_64"
        _url = f"https://github.com/quickjs-ng/quickjs/releases/download/v0.18.0/{_asset}"
        _diag_stage("quickjs: downloading", f"asset={_asset} machine={_machine or 'unknown'}")
        _tmp = _qjs_real + ".tmp"
        with requests.get(_url, stream=True, timeout=30) as _resp:
            _resp.raise_for_status()
            with open(_tmp, "wb") as _fh:
                for _chunk in _resp.iter_content(chunk_size=65536):
                    if _chunk:
                        _fh.write(_chunk)
        with open(_tmp, "rb") as _fh:
            _magic = _fh.read(4)
        if _magic != b"\x7fELF" or os.path.getsize(_tmp) <= 500000:
            _diag_stage("quickjs: download invalid", f"magic={_magic!r} size={os.path.getsize(_tmp) if os.path.exists(_tmp) else 0}")
            try: os.remove(_tmp)
            except Exception: pass
            return None
        os.replace(_tmp, _qjs_real)
        os.chmod(_qjs_real, 0o755)
        try:
            _ver = subprocess.run([_qjs_real, "--help"], capture_output=True, text=True, timeout=5)
            _ver_txt = ((_ver.stdout or "") + (_ver.stderr or "")).strip().splitlines()
            _ver_txt = _ver_txt[0][:120] if _ver_txt else "no version output"
        except Exception as _ve:
            _ver_txt = f"version check failed {type(_ve).__name__}: {_ve}"
        _diag_stage("quickjs: downloaded", _ver_txt)
        return _make_wrapper("quickjs: ready")
    except Exception as e:
        logger.warning(f"DIAG8: _ensure_qjs failed: {e}")
        _diag_stage("quickjs: ensure failed", f"{type(e).__name__}: {str(e)[:300]}")
        return None
# ===== DIAG9+WEB4: small Rust PO-token maker (bgutil-pot) =====
_BGUTIL_POT_PATH = None
def _ensure_bgutil_pot():
    """Download bgutil-pot binary + yt-dlp plugin zip if missing, load the
    plugin, return binary path or None. Only called in the POT round."""
    global _BGUTIL_POT_PATH
    try:
        if _BGUTIL_POT_PATH and os.path.isfile(_BGUTIL_POT_PATH):
            return _BGUTIL_POT_PATH
        import platform as _plat_pot
        if (_plat_pot.machine() or "").lower() not in ("x86_64", "amd64"):
            _diag_stage("bgutil: unsupported machine", _plat_pot.machine() or "unknown")
            return None
        _base = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".bgutil_pot")
        _bin = os.path.join(_base, "bgutil-pot")
        _plugin_root = os.path.join(_base, "plugin")
        os.makedirs(_base, exist_ok=True)
        if not (os.path.isfile(_bin) and os.path.getsize(_bin) > 1000000):
            _diag_stage("bgutil: downloading binary", "bgutil-pot-linux-x86_64")
            _tmp = _bin + ".tmp"
            with requests.get("https://github.com/jim60105/bgutil-ytdlp-pot-provider-rs/releases/latest/download/bgutil-pot-linux-x86_64", stream=True, timeout=60) as _resp:
                _resp.raise_for_status()
                with open(_tmp, "wb") as _fh:
                    for _chunk in _resp.iter_content(chunk_size=65536):
                        if _chunk:
                            _fh.write(_chunk)
            if os.path.getsize(_tmp) <= 1000000:
                _diag_stage("bgutil: binary download invalid", f"size={os.path.getsize(_tmp)}")
                try: os.remove(_tmp)
                except Exception: pass
                return None
            os.replace(_tmp, _bin)
        os.chmod(_bin, 0o755)
        def _find_plugin_parent():
            for _root, _dirs, _files in os.walk(_plugin_root):
                if os.path.basename(_root) == "yt_dlp_plugins":
                    return os.path.dirname(_root)
            return None
        _parent = _find_plugin_parent() if os.path.isdir(_plugin_root) else None
        if not _parent:
            _diag_stage("bgutil: downloading plugin", "bgutil-ytdlp-pot-provider-rs.zip")
            _zip_path = os.path.join(_base, "plugin.zip")
            with requests.get("https://github.com/jim60105/bgutil-ytdlp-pot-provider-rs/releases/latest/download/bgutil-ytdlp-pot-provider-rs.zip", stream=True, timeout=60) as _resp:
                _resp.raise_for_status()
                with open(_zip_path, "wb") as _fh:
                    for _chunk in _resp.iter_content(chunk_size=65536):
                        if _chunk:
                            _fh.write(_chunk)
            import zipfile as _zip_pot
            os.makedirs(_plugin_root, exist_ok=True)
            with _zip_pot.ZipFile(_zip_path) as _zf:
                _zf.extractall(_plugin_root)
            _parent = _find_plugin_parent()
            if not _parent:
                _diag_stage("bgutil: plugin layout not found", _plugin_root)
                return None
        if _parent not in sys.path:
            sys.path.insert(0, _parent)
        import importlib as _ilu_pot
        for _mod in [m for m in list(sys.modules) if m == "yt_dlp_plugins" or m.startswith("yt_dlp_plugins.")]:
            del sys.modules[_mod]
        _ilu_pot.invalidate_caches()
        import yt_dlp.plugins as _yt_plugins
        _yt_plugins.load_all_plugins()
        _ver = subprocess.run([_bin, "--version"], capture_output=True, text=True, timeout=15)
        _ver_txt = ((_ver.stdout or "") + (_ver.stderr or "")).strip().splitlines()
        _plug_mods = ",".join(sorted(m for m in sys.modules if m.startswith("yt_dlp_plugins."))) or "none"
        _diag_stage("bgutil: ready", f"bin_size={os.path.getsize(_bin)} plugin_parent={_parent} version={_ver_txt[0][:100] if _ver_txt else 'unknown'} plugin_modules={_plug_mods}")
        _BGUTIL_POT_PATH = _bin
        return _BGUTIL_POT_PATH
    except Exception as e:
        logger.warning(f"DIAG9+WEB4: _ensure_bgutil_pot failed: {e}")
        _diag_stage("bgutil: ensure failed", f"{type(e).__name__}: {str(e)[:300]}")
        return None
# ======================================================

_WARP_PROC = None
_WARP_PROXY = None

def _ensure_warp():
    """V51: Start free Cloudflare WARP proxy if ENABLE_WARP=1 (default ON). Returns proxy URL or None."""
    global _WARP_PROC, _WARP_PROXY
    if _WARP_PROXY:
        _diag_stage("warp: cached proxy returned", f"kind={'local' if '127.0.0.1' in str(_WARP_PROXY) else 'env/other'} proc_poll={_WARP_PROC.poll() if _WARP_PROC else None}")
        return _WARP_PROXY
    try:
        if os.getenv("ENABLE_WARP", "1").strip() not in ("1", "true", "yes", "on"):
            logger.info("V51: WARP disabled via ENABLE_WARP=0")
            _diag_stage("warp: disabled by ENABLE_WARP")
            return None
        # If user set a paid residential proxy, it takes priority over WARP
        _user_proxy = (os.getenv("YTDLP_PROXY", "") or os.getenv("YT_PROXY", "") or "").strip()
        if _user_proxy:
            logger.info(f"V51: Using user proxy YTDLP_PROXY, skipping WARP")
            _diag_stage("warp: env proxy selected")
            _WARP_PROXY = _user_proxy
            return _WARP_PROXY
        import subprocess as _sp3, urllib.request, tarfile
        _bin_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".warp", "bin")
        os.makedirs(_bin_dir, exist_ok=True)
        _wgcf = os.path.join(_bin_dir, "wgcf")
        _wireproxy = os.path.join(_bin_dir, "wireproxy")
        # Download wgcf + wireproxy if missing (pinned versions from search: wgcf 2.2.31, wireproxy 1.1.2)
        if not os.path.isfile(_wgcf):
            try:
                logger.info("V51: Downloading wgcf for WARP...")
                _diag_stage("warp: downloading wgcf")
                urllib.request.urlretrieve("https://github.com/ViRb3/wgcf/releases/download/v2.2.31/wgcf_2.2.31_linux_amd64", _wgcf)
                os.chmod(_wgcf, 0o755)
            except Exception as e:
                logger.warning(f"V51: wgcf download failed: {e}")
                _diag_stage("warp: wgcf download failed", f"{type(e).__name__}: {e}")
                return None
        if not os.path.isfile(_wireproxy):
            try:
                logger.info("V51: Downloading wireproxy for WARP...")
                _diag_stage("warp: downloading wireproxy")
                _tgz = os.path.join(_bin_dir, "wireproxy.tar.gz")
                urllib.request.urlretrieve("https://github.com/windtf/wireproxy/releases/download/v1.1.2/wireproxy_linux_amd64.tar.gz", _tgz)
                with tarfile.open(_tgz, "r:gz") as _tf:
                    _tf.extractall(_bin_dir)
                try: os.remove(_tgz)
                except Exception: pass
                if os.path.isfile(_wireproxy):
                    os.chmod(_wireproxy, 0o755)
            except Exception as e:
                logger.warning(f"V51: wireproxy download failed: {e}")
                _diag_stage("warp: wireproxy download failed", f"{type(e).__name__}: {e}")
                return None
        # Generate WARP profile if missing
        _conf = os.path.join(_bin_dir, "wireproxy.conf")
        if not os.path.isfile(_conf):
            try:
                logger.info("V51: Registering free WARP identity (wgcf register)...")
                _diag_stage("warp: wgcf register starting")
                _env = dict(os.environ); _env["WGCF_PROFILE"] = os.path.join(_bin_dir, "wgcf-profile.conf")
                # wgcf register creates account + profile
                _r1 = _sp3.run([_wgcf, "register", "--accept-tos"], capture_output=True, text=True, timeout=60, cwd=_bin_dir)
                _diag_stage("warp: wgcf register returned", f"rc={_r1.returncode} stderr={(_r1.stderr or '')[:160]}")
                _diag_stage("warp: wgcf generate starting")
                _r2 = _sp3.run([_wgcf, "generate"], capture_output=True, text=True, timeout=60, cwd=_bin_dir)
                _diag_stage("warp: wgcf generate returned", f"rc={_r2.returncode} stderr={(_r2.stderr or '')[:160]}")
                _prof = os.path.join(_bin_dir, "wgcf-profile.conf")
                if os.path.isfile(_prof):
                    with open(_prof) as _f: _pc = _f.read()
                    with open(_conf, "w") as _f:
                        _f.write(_pc)
                        _f.write("\n[Socks5]\nBindAddress = 127.0.0.1:25344\n\n[http]\nBindAddress = 127.0.0.1:25345\n")
                    logger.info("V51: WARP profile generated")
                    _diag_stage("warp: profile generated")
                else:
                    logger.warning(f"V51: wgcf generate failed: {_r2.stdout[:200]} {_r2.stderr[:200]}")
                    _diag_stage("warp: profile missing after generate")
                    return None
            except Exception as e:
                logger.warning(f"V51: WARP register failed: {e}")
                _diag_stage("warp: register/generate failed", f"{type(e).__name__}: {e}")
                return None
        # Start wireproxy in background
        try:
            if _WARP_PROC is None or _WARP_PROC.poll() is not None:
                _diag_stage("warp: starting wireproxy")
                _WARP_PROC = _sp3.Popen([_wireproxy, "-c", _conf], stdout=_sp3.DEVNULL, stderr=_sp3.DEVNULL)
                import time as _t3
                _t3.sleep(2)
                _diag_stage("warp: wireproxy started, testing proxy", f"pid={_WARP_PROC.pid} poll={_WARP_PROC.poll()}")
                # Test proxy works: try to fetch via proxy
                try:
                    import requests as _rq3
                    _test = _rq3.get("https://www.cloudflare.com/cdn-cgi/trace", proxies={"http": "http://127.0.0.1:25345", "https": "http://127.0.0.1:25345"}, timeout=10)
                    if _test.status_code == 200 and "warp=on" in _test.text.lower():
                        logger.info("V51: WARP ON - egress via Cloudflare WARP, warp=on")
                        _diag_stage("warp: proxy test warp=on")
                    else:
                        logger.info(f"V51: WARP proxy responding, trace warp check: {_test.text[:200]}")
                        _diag_stage("warp: proxy test responded without warp=on", f"status={_test.status_code} body={_test.text[:160]}")
                except Exception as _e3:
                    logger.warning(f"V51: WARP proxy test failed: {_e3} - will still try yt-dlp via proxy")
                    _diag_stage("warp: proxy test failed, proxy still set", f"{type(_e3).__name__}: {_e3}")
                _WARP_PROXY = "http://127.0.0.1:25345"
                _diag_stage("warp: local proxy returned", f"proc_poll={_WARP_PROC.poll() if _WARP_PROC else None}")
                return _WARP_PROXY
        except Exception as e:
            logger.warning(f"V51: wireproxy start failed: {e}")
            _diag_stage("warp: wireproxy start failed", f"{type(e).__name__}: {e}")
            return None
    except Exception as e:
        logger.warning(f"V51: _ensure_warp failed: {e}")
        _diag_stage("warp: ensure failed", f"{type(e).__name__}: {e}")
    return None

def _yt_proxy():
    """V51: proxy for yt-dlp: YTDLP_PROXY env first, else WARP, else None (direct)."""
    try:
        _up = (os.getenv("YTDLP_PROXY", "") or os.getenv("YT_PROXY", "") or "").strip()
        if _up:
            return _up
        return _ensure_warp()
    except Exception:
        return None

def _yt_ydl_opts_for_youtube(base_opts=None, _diag_label=None):
    """V51: Search proved datacenter IP is root cause, not cookies/PO token.
    Two fixes we never tried:
    1) web_embedded + tv + android_vr clients need NO PO token (per yt-dlp PO Token Guide: web/mweb/tv_simply need GVS token, tv/web_embedded/android_vr don't).
       web_embedded serves itag 251 Opus audio and works from datacenter IP.
    2) WARP proxy: route yt-dlp via free Cloudflare WARP so egress looks like home connection, not Render datacenter.
    Order: web_embedded -> tv -> android_vr -> web -> mweb -> ios -> android. Proxy = WARP if available."""
    o = dict(base_opts or {})
    # V51: web_embedded first - no PO token needed, most reliable from datacenter IP.
    # V78: V77 was too narrow - web_embedded/tv/android_vr alone have NO format for _tg8n9rikgQ -> "Requested format is not available".
    # Put back full client list: web_embedded/tv/android_vr (no PO token) first, then web/mweb/ios/android.
    # po_token: AUTO only (not wpc/bgutil) - wpc/bgutil missing is what asserted in V51.
    # impersonate: STILL OFF - impersonate=chrome + curl_cffi is what asserted with empty message.
    o.update({
        "extractor_args": {"youtube": {"player_client": ["web_embedded", "tv", "android_vr", "web", "mweb", "ios", "android"], "fetch_pot": ["auto"]}},
        "quiet": True, "no_warnings": True,
    })
    # V51: WARP proxy for yt-dlp (if available) - fixes datacenter IP block
    _diag_stage("youtube opts: resolving proxy", _diag_label or "clients=web_embedded,tv,android_vr,web,mweb,ios,android fetch_pot=auto")
    try:
        _proxy = _yt_proxy()
        if _proxy:
            o["proxy"] = _proxy
            _diag_stage("youtube opts: proxy set", "local WARP" if "127.0.0.1" in str(_proxy) else "env/other proxy")
        else:
            _diag_stage("youtube opts: no proxy, direct")
    except Exception as _diag_e:
        _diag_stage("youtube opts: proxy resolve failed", f"{type(_diag_e).__name__}: {_diag_e}")
        pass
    return o

BOT_TOKEN = os.getenv("TELEGRAM_TOKEN", "").strip()
ADMIN_ID = 6248570946
DETECTED_CHANNEL_ID = -1004347828512
PRIVATE_CHANNEL_ID = -1004347828512
VIDEO_VAULT_ID = -1004324594855
TUTORIAL_MESSAGE_ID = 108
WEB_BASE_URL = "https://michaelbbc.pythonanywhere.com"
BRIDGE_URL = f"{WEB_BASE_URL}/bridge"
PUBLIC_CHANNEL_URL = "https://t.me/booksaufio"
PUBLIC_CHANNEL_USERNAME = "@booksaufio"
HELP_CHANNEL_URL = "https://t.me/faqandaupport"

API_SECRET = os.getenv("API_SECRET", "change-me")
API_HEADERS = {"X-Api-Secret": API_SECRET}
PROXY_URL = None 

CHANNELS_FILE = "user_channels.json"
LINKING_STATE_FILE = "linking_states.json"
LANG_FILE = "user_languages.json"
UPLOADS_FILE = "fan_uploads.json" 
UPLOAD_LIMITS_FILE = "upload_limits.json"
DRIP_FILE = "active_drip.json"
DRIP_STATE_FILE = "drip_states.json"
SUPPORT_STATES_FILE = "support_states.json"
CONFIG_FILE = "bot_config.json"
ACTIVITY_FILE = "user_activity.json"
CACHE_FILE = "download_cache.json"
FLOOD_FILE = "flood_control.json"
BANNED_FILE = "banned_users.json"
REWARD_FILE = "reward_config.json"
FILE_LINKS_FILE = "file_links.json"
FILE_LINK_STATE_FILE = "file_link_states.json"
FILE_LINK_STORAGE_ID = -1003906423952

# ===== PART 10 + PART 1/2/4/6 shared constants (10-part update) =====
BOT_SETTINGS_FILE = "bot_settings.json"
# PART 2: on-disk file cache (separate from the Telegram file_id vault cache in download_cache.json).
# Keyed ONLY by normalised link URL (+ download type, so audio/video never collide).
# Quality is deliberately NOT part of the key.
CACHE_FOLDER = "./download_cache/"
# PART 4: defaults — overridden per-platform by bot_settings.json
DEFAULT_MIN_LIMIT = 10
DEFAULT_MB_LIMIT = 200
BATCH_AD_AFTER = 3  # Show a batch ad after every 3 successful batch links
MAX_USER_CREDITS = 5  # Hard cap for both normal and batch credit balances
THRESHOLD_3CREDIT_MB = 100
# PART 6: pending /setbatchchannel state (user_id -> True while waiting for a forwarded channel msg)
USER_PENDING_BATCH_CHANNEL = {}
# PART 1: live yt-dlp progress state (download_key -> {normal, admin, status})
_PROGRESS_STATE = {}
# PART 9: restore must NEVER overwrite live settings
SAFE_RESTORE_KEYS = ["vault_data", "posts_data", "arcade_save"]
RESTORE_BLOCKLIST = {"bot_settings.json", "bot_config.json"}
# PART 7/8: credit cost of the pending single-link download (payload_key -> 1 or 3)
PENDING_CREDIT_COST = {}
PENDING_QUALITY_SELECT = {}
# V86: all four pending dicts MUST exist BEFORE _load_pending_file() runs, or the
# startup restore of pending_single.json dies with NameError (swallowed by its
# except) and every pending link/quality button "forgets" after a restart.
PENDING_META = {}
_YT_META_CACHE = {}
def _yt_meta_cache_put(url_or_id, meta):
    try:
        if not meta:
            return
        _vid = _diag_video_id(url_or_id) or (str(url_or_id or "") if len(str(url_or_id or "")) == 11 else "")
        if _vid:
            _YT_META_CACHE[_vid] = dict(meta)
            if len(_YT_META_CACHE) > 200:
                for _old_vid in list(_YT_META_CACHE.keys())[:-200]:
                    _YT_META_CACHE.pop(_old_vid, None)
    except Exception:
        pass
def _yt_meta_cache_get(url_or_id):
    try:
        _vid = _diag_video_id(url_or_id) or (str(url_or_id or "") if len(str(url_or_id or "")) == 11 else "")
        _meta = _YT_META_CACHE.get(_vid) if _vid else None
        return dict(_meta) if isinstance(_meta, dict) else _meta
    except Exception:
        return None
pending_single_links = {}
PENDING_FILE = "pending_single.json"
def _load_pending_file():
    try:
        d = load_json_file(PENDING_FILE)
        if isinstance(d, dict):
            pending_single_links.update(d.get("links", {}) or {})
            PENDING_CREDIT_COST.update(d.get("costs", {}) or {})
            PENDING_META.update(d.get("meta", {}) or {})
            PENDING_QUALITY_SELECT.update(d.get("quality", {}) or {})
    except Exception:
        pass
def _save_pending_file():
    try:
        save_json_file(PENDING_FILE, {"links": dict(pending_single_links), "costs": dict(PENDING_CREDIT_COST), "meta": dict(PENDING_META), "quality": dict(PENDING_QUALITY_SELECT)})
    except Exception:
        pass
_load_pending_file()
PREF_QUALITY = {}


# ADDED arcade_backup.json HERE
BACKUP_FILES = [
    CHANNELS_FILE, LANG_FILE, CONFIG_FILE, ACTIVITY_FILE, CACHE_FILE,
    UPLOADS_FILE, UPLOAD_LIMITS_FILE, DRIP_FILE, FLOOD_FILE, BANNED_FILE,
    FILE_LINKS_FILE, FILE_LINK_STATE_FILE, "arcade_backup.json",
    "flask_tokens_backup.json",
    BOT_SETTINGS_FILE,
    # V96: linking/support/drip_states were NOT here, so the startup warm-up
    # never healed them. They are loaded on EVERY text message (menu buttons
    # are reply-keyboard text), so a missing one hit Flask on every press.
    LINKING_STATE_FILE, SUPPORT_STATES_FILE, DRIP_STATE_FILE,
]

active_batch_sessions = {}
pending_batch_payloads = {}
paused_batches = {}
# FIX - batch Adsterra: track kind so pause/out claim gives +1 Batch (not +1 Downloads)
AD_KIND_BY_USER = {}
# V79 MUSIC SEARCH (V36-V40, alone): waiting flag, last results, retry after ad
MUSIC_WAITING = {}
MUSIC_RESULTS = {}
MUSIC_RETRY = {}
MUSIC_DOWNLOADING = set()  # V97: (user_id, video_id) currently downloading - 2nd tap waits, no duplicate
MUSIC_SEARCHING = {}  # V40 fix: was used but never defined -> NameError killed button

MAX_CONCURRENT_SHORT = 3
MIN_FREE_DISK_MB = 150
MTPROTO_MAX_MB = 300
active_downloads = 0
download_lock = asyncio.Lock()
download_queue = asyncio.Queue()

FLOOD_LIMIT = 3
FLOOD_WINDOW = 60
FLOOD_COOLDOWN = 30

# --- 100% COMPLETE 10-LANGUAGE DICTIONARY ---
LANGUAGES = {
    "en": {
        "welcome": "🚀 **WELCOME TO MICHAELBBC VAULT - ALL MEDIA DOWNLOADER!**\n\n🔥 WHAT I CAN DO:\n🎬 VIDEOS HD No Watermark!\n🎵 AUDIO MP3 192kbps!\n🖼️ IMAGES Scrape ALL!\n📝 SUBTITLES Auto!\n📦 BATCH 100+ Links!\n⚡ CACHE 1 Sec!\n💎 VAULT Forever!\n📤 UPLOAD FILES!\n🔗 FILE-TO-LINK: Create shareable links!\n\n👉 PASTE LINK TO START! 👇",
        "btn_video": "🎬 Video (MP4)", "btn_audio": "🎵 Audio (MP3)", "btn_image": "🖼️ Images", "btn_sub": "📝 Subtitles (SRT)",
        "ask_format": "👇 **AWESOME! What format you want? Pick below!**",
        "fetching": "📥 **Fetching your {}... Hang tight! ⏳✨**",
        "error_generic": "❌ Oops! Failed! 😢 Link private/blocked. Try public link!",
        "error_50mb": "❌ Too Big! 😅 This video is over 300MB. Try a shorter one!", 
        "error_no_img": "❌ No images found! 😢 Try another link!",
        "images_received": "⏳ **{} Images received.**",
        "select_lang": "🌍 Select your language! Choose below! 👇", 
        "lang_set": "✅ Language set! Enjoy! 🎉✨",
        "batch_detected": "📦 **Batch Detected ({} links)**\nWhat format?",
        "batch_dest": "📦 **Where to send?**",
        "btn_chat": "📥 In Chat", "btn_chan": "📢 To Channel",
        "limit_reached": "⚠️ **Limit Reached!** You used 4 FREE! Watch 20s ad → Get +3 downloads!",
        "refill_btn": "🔓 Open Link & Refill +3",
        "join_btn": "📢 Join Channel", "check_btn": "💜 Check Balance",
        "limit_batch": "⚠️ **Batch Limit Reached at {} of {}**\nWatch 20s ad → +3 downloads to continue.",
        "batch_start": "📦 **Batch Started:** {} **{} files**\n⏳ Processing...",
        "batch_done": "🏁 **Done!** ✅ {} ❌ {}\n📥 {} files here.",
        "batch_done_chan": "🏁 **Done!** ✅ {} ❌ {}\n📢 {} files forwarded!",
        "dl_video": "📥 Downloading video...", "dl_audio": "📥 Extracting audio...", "dl_image": "📥 Scraping images...", "dl_sub": "📥 Fetching subtitles...",
        "failed_50": "❌ >300MB", "failed_blocked": "❌ Blocked/private", "failed_generic": "❌ Failed",
        "menu_lang": "🌍 Language", "menu_stats": "📊 My Stats", "menu_help": "💬 Support / FAQ", "menu_join": "📢 Join Channel",
        "menu_uploads": "🍿 Fan Uploads", "menu_upload": "📤 Upload File",
        "admin_upload_prompt": "📂 **Fan Uploads Inbox**",
        "user_upload_prompt": "📤 **Upload File**\nSend video/image/file to Admin. Limit 5/24h.",
        "upload_success_user": "✅ Sent to Admin!",
        "upload_limit_reached": "⚠️ Upload limit 5/24h reached.",
        "no_uploads": "📭 No uploads yet.",
        "stats_msg": "📊 **Your Stats:**\n• Downloads Left: {}\n• Batch Left: {}",
        "change_channel_prompt": "🔄 **Change Batch Channel**\n1. Make sure I am an admin in the new channel.\n2. Forward any message from that channel here.",
        "disk_config_prompt": "💾 **Disk Config**\nCurrent min free disk: **{}MB**\nTo change: `/setdisk <value>`",
        "mtproto_config_prompt": "⚡ **MTProto Config**\nCurrent max upload: **{}MB**\nTo change: `/setmtproto <value>`",
        "free_panel_prompt": "📦 FREE DOWNLOADS\nCurrent free per day: {}",
        "reward_panel_prompt": "🎁 REWARD PANEL\nCurrent: +{} download per 20s ad",
        "ad_panel_prompt": "⚙️ Ad Panel\nCurrent: {}",
        "password_saved": "🔐 Password saved.",
    "password_removed": "🔓 Password removed.",
        "password_too_long": "Password must be 64 chars or fewer.",
        "file_to_link_prompt": "🔗 **File-to-Link**\nSend the file(s) you want to share.",
        "link_invalid_expired": "❌ This link is invalid or expired.",
        "link_limit_reached": "⛔ This link reached its usage limit.",
        "link_password_protected": "🔐 This link is password protected. Send the password.",
        "files_sent": "✅ Your files have been sent.",
        "file_added": "📥 Added file #{}. Send more, or tap Create Link.",
        "fl_cancelled": "File-to-Link cancelled",
        "fl_start_again": "Start File-to-Link again with /filetolink",
        "fl_choose_expiry": "Choose link expiry:",
        "fl_expiry_updated": "Expiry updated",
        "fl_choose_max_uses": "Choose max successful deliveries:",
        "fl_uses_updated": "Usage limit updated",
        "fl_set_password": "Send a password, or /clearpassword to remove.",
        "fl_link_created": "Link created",
        "fl_link_ready": "🔗 Your link is ready:\n{}\nFiles: {}\nCost: 1 free daily download",
        "fl_daily_limit": "Daily free limit reached. Watch an ad to earn more.",
        "fl_ad_busy": "⚠️ Ad server busy.",
        "admin_skipped": "✅ Skipped!",
        "admin_bypassed": "✅ Bypassed",
        "free_set": "✅ Free set to {}!",
        "free_updated": "✅ Free Downloads updated to {}!",
        "reward_set": "✅ Reward set to +{}!",
        "reward_updated": "✅ Reward updated to +{}!",
        "mode_updated": "✅ Mode: {}",
        "support_opened": "✍️ Send message/photo/video/file below.",
        "admin_reply_mode": "✍️ Reply to {}:",
        "user_reply_mode": "✍️ Type follow-up below",
        "support_closed": "🔒 Closed",
        "drop_cancelled": "❌ Cancelled",
        "drop_no_items": "⚠️ No items!",
        "drop_timer_set": "{} set!",
        "drop_broadcasting": "🚀 Broadcasting {} items to {}...",
        "drop_flash_text": "🚨 FLASH DROP!\nAuto-deletes in {}\nTap to claim:",
        "drop_done": "✅ Broadcast done to {}",
        "age_expired": "⏳ Expired!",
        "age_claimed": "❌ Already claimed!",
        "age_verified": "Verified!",
        "age_denied": "❌ Denied. Must be 18+",
        "lang_updated": "Updated!",
        "batch_expired": "Expired",
        "batch_loading": "Loading...",
        "batch_no_channel": "No channel linked!",
        "batch_setup_prompt": "📦 Setup: Make bot admin in channel and forward a message here",
        "batch_mode_activated": "Mode activated!",
        "batch_change_dest": "🔄 **Change Destination Channel**\nMake bot admin in new channel, then forward a message here.",
        "join_channel_first_alert": "Join channel first! 📢 Must join!",
        "join_channel_first": "Join channel first! 📢",
        "watch_timer_first": "⏰ Open the link and watch the 20s timer first!",
        "test_ad_verified": "✅ Test Ad Verified! +1",
        "test_ad_verified_msg": "✅ **TEST AD VERIFIED!**\nReward: +1 download refilled!",
        "finish_timer_first": "⏰ Finish 20s timer first!",
        "verified_added": "Verified! +1 added",
        "resume_prompt": "✅ Verified! Refilled +1. Resume?",
        "refilled_download": "✅ Refilled +1! Download again.",
        "fetching_bundle": "✅ Verified! Fetching bundle...",
        "outdated_button": "This button is outdated. Send your link again.",
        "stopping": "Stopping...",
        "stopped": "🛑 Stopped",
        "resuming": "Resuming...",
        "checking_vault": "Checking vault & server load...",
        "server_busy": "⏳ **Server Busy**\nActive: {}/{}\nFree: {}MB\nQueue: #{}\nWill start auto!",
        "simulated": "🛠 Simulated! Now tap Check & Get +1",
        "server_unreachable": "❌ Server unreachable",
        "monetag_failed_twice": "Complete two failed Monetag attempts first.",
        "monetag_fallback_prompt": "🌐 Monetag failed twice. Continue with Adsterra:",
        "adsterra_ready": "Adsterra fallback ready",
        "finish_monetag": "📺 Finish the Monetag ad in Mini App, then check again.",
        "monetag_failed_use_adsterra": "Monetag failed twice. Use Adsterra fallback below.",
        "ad_link_expired": "Ad link expired. Send your link again.",
        "ad_verified_added": "✅ Ad verified! +{} added",
        "test_ad_completed": "✅ TEST AD VERIFIED\nReward credited: +{} download.",
        "sponsor_viewed": "✅ Sponsor viewed! +{} added",
        "refilled_send_again": "✅ Refilled +{}! Send your link again.",
        "queued": "⏳ Queued #{}",
        "banned": "🚫 You are banned.",
        "no_links": "❌ No links found.",
        "batch_count": "📦 Batch {} links",
        "restore_invalid_json": "❌ Restore failed: **{}** is not valid JSON.",
        "restore_failed": "❌ Restore failed: {}",
        "restore_success": "✅ **Restore Successful!**\nFile: **{}**\nRestored **{}** entries.",
        "admin_edit_welcome_prompt": "✏️ Send the new Welcome Message. Use `{bot_name}` for bot username.",
        "admin_welcome_updated": "✅ Welcome message updated!",
        "menu_edit_welcome": "✏️ Edit Welcome Msg",
        "cached_instant_video": "⚡ Cached Instant [{}] {} {}",
        "cached_instant_audio": "⚡ **Cached Instant** `{}`",
        "cached_instant_image": "⚡ **Cached Instant** `{}`",
        "auto_delete_9m": "⏳ Auto-deletes in 9 mins",
        "download_success": "✅ Download successful!"
    },
    "hi": {
        "welcome": "🚀 **MICHAELBBC VAULT में स्वागत है - ऑल मीडिया डाउनलोडर!**\n\n🔥 मैं क्या कर सकता हूँ:\n🎬 वीडियो HD नो वॉटरमार्क!\n🎵 ऑडियो MP3 192kbps!\n🖼️ इमेजेस स्क्रेप ALL!\n📝 सबटाइटल्स ऑटो!\n📦 बैच 100+ लिंक्स!\n⚡ कैश 1 सेकंड!\n💎 वॉल्ट फॉरेवर!\n📤 फाइलें अपलोड करें!\n🔗 फाइल-टू-लिंक: शेयर लिंक बनाएं!\n\n👉 शुरू करने के लिए लिंक पेस्ट करें! 👇",
        "btn_video": "🎬 वीडियो (MP4)", "btn_audio": "🎵 ऑडियो (MP3)", "btn_image": "🖼️ इमेजेस", "btn_sub": "📝 सबटाइटल्स (SRT)",
        "ask_format": "👇 **शानदार! कौन सा फॉर्मेट चाहते हैं? नीचे चुनें!**",
        "fetching": "📥 **आपका {} लाया जा रहा है... रुके रहें! ⏳✨**",
        "error_generic": "❌ ओह! विफल! 😢 लिंक प्राइवेट/ब्लॉक है। पब्लिक लिंक आज़माएं!",
        "error_50mb": "❌ बहुत बड़ा! 😅 यह वीडियो 300MB से अधिक है। छोटा वाला आज़माएं!", 
        "error_no_img": "❌ कोई इमेज नहीं मिली! 😢 दूसरा लिंक आज़माएं!",
        "images_received": "⏳ **{} इमेजेस प्राप्त हुईं।**",
        "select_lang": "🌍 अपनी भाषा चुनें! नीचे चुनें! 👇", 
        "lang_set": "✅ भाषा सेट हो गई! आनंद लें! 🎉✨",
        "batch_detected": "📦 **बैच डिटेक्ट हुआ ({} लिंक्स)**\nकौन सा फॉर्मेट?",
        "batch_dest": "?? **कहाँ भेजें?**",
        "btn_chat": "📥 चैट में", "btn_chan": "📢 चैनल में",
        "limit_reached": "⚠️ **लिमिट पूरी हो गई!** आपने 4 फ्री इस्तेमाल कर लिए! 20 सेकंड का विज्ञापन देखें → +1 डाउनलोड पाएं!",
        "refill_btn": "🔓 लिंक खोलें और +1 रिफिल करें",
        "join_btn": "📢 चैनल जॉइन करें", "check_btn": "💜 बैलेंस चेक करें",
        "limit_batch": "⚠️ **बैच लिमिट {} में से {} पर पहुँच गई**\nजारी रखने के लिए 20 सेकंड का विज्ञापन देखें → +1 डाउनलोड।",
        "batch_start": "📦 **बैच शुरू:** {} **{} फाइलें**\n⏳ प्रोसेसिंग...",
        "batch_done": "🏁 **हो गया!** ✅ {} ❌ {}\n📥 {} फाइलें यहाँ हैं।",
        "batch_done_chan": "🏁 **हो गया!** ✅ {} ❌ {}\n📢 {} फाइलें फॉरवर्ड की गईं!",
        "dl_video": "📥 वीडियो डाउनलोड हो रहा है...", "dl_audio": "📥 ऑडियो निकाला जा रहा है...", "dl_image": "📥 इमेजेस स्क्रेप हो रही हैं...", "dl_sub": "📥 सबटाइटल्स लाए जा रहे हैं...",
        "failed_50": "❌ >300MB", "failed_blocked": "❌ ब्लॉक/प्राइवेट", "failed_generic": "❌ विफल",
        "menu_lang": "🌍 भाषा", "menu_stats": "📊 मेरे आंकड़े", "menu_help": "💬 सपोर्ट / FAQ", "menu_join": "📢 चैनल जॉइन करें",
        "menu_uploads": "🍿 फैन अपलोड्स", "menu_upload": "📤 फाइल अपलोड करें",
        "admin_upload_prompt": "📂 **फैन अपलोड्स इनबॉक्स**",
        "user_upload_prompt": "📤 **फाइल अपलोड करें**\nएडमिन को वीडियो/इमेज/फाइल भेजें। लिमिट 5/24घंटे।",
        "upload_success_user": "✅ एडमिन को भेज दिया गया!",
        "upload_limit_reached": "⚠️ अपलोड लिमिट 5/24घंटे पूरी हो गई।",
        "no_uploads": "📭 अभी तक कोई अपलोड नहीं।",
        "stats_msg": "📊 **आपके आंकड़े:**\n• डाउनलोड बचे: {}\n• बैच बचे: {}",
        "change_channel_prompt": "🔄 **बैच चैनल बदलें**\n1. सुनिश्चित करें कि मैं नए चैनल में एडमिन हूँ।\n2. उस चैनल से कोई भी मैसेज यहाँ फॉरवर्ड करें।",
        "disk_config_prompt": "💾 **डिस्क कॉन्फ़िगरेशन**\nवर्तमान न्यूनतम फ्री डिस्क: **{}MB**\nबदलने के लिए: `/setdisk <value>`",
        "mtproto_config_prompt": "⚡ **MTProto कॉन्फ़िगरेशन**\nवर्तमान अधिकतम अपलोड: **{}MB**\nबदलने के लिए: `/setmtproto <value>`",
        "free_panel_prompt": "📦 फ्री डाउनलोड्स\nवर्तमान फ्री प्रति दिन: {}",
        "reward_panel_prompt": "🎁 रिवॉर्ड पैनल\nवर्तमान: +{} डाउनलोड प्रति 20 सेकंड विज्ञापन",
        "ad_panel_prompt": "⚙️ विज्ञापन पैनल\nवर्तमान: {}",
        "password_saved": "🔐 पासवर्ड सेव हो गया।",
        "password_too_long": "पासवर्ड 64 अक्षरों से कम होना चाहिए।",
        "file_to_link_prompt": "🔗 **फाइल-टू-लिंक**\nवह फाइल(ें) भेजें जिन्हें आप शेयर करना चाहते हैं।",
        "link_invalid_expired": "❌ यह लिंक अमान्य है या समाप्त हो गया है।",
        "link_limit_reached": "⛔ इस लिंक ने अपनी उपयोग सीमा पार कर ली है।",
        "link_password_protected": "🔐 यह लिंक पासवर्ड से सुरक्षित है। पासवर्ड भेजें।",
        "files_sent": "✅ आपकी फाइलें भेज दी गई हैं।",
        "file_added": "📥 फाइल #{} जोड़ी गई। और भेजें, या 'Create Link' टैप करें।",
        "fl_cancelled": "फाइल-टू-लिंक रद्द किया गया",
        "fl_start_again": "/filetolink के साथ फिर से शुरू करें",
        "fl_choose_expiry": "लिंक समाप्ति चुनें:",
        "fl_expiry_updated": "समाप्ति अपडेट हो गई",
        "fl_choose_max_uses": "अधिकतम सफल डिलीवरी चुनें:",
        "fl_uses_updated": "उपयोग सीमा अपडेट हो गई",
        "fl_set_password": "पासवर्ड भेजें, या हटाने के लिए /clearpassword भेजें।",
        "fl_link_created": "लिंक बनाया गया",
        "fl_link_ready": "🔗 आपका लिंक तैयार है:\n{}\nफाइलें: {}\nलागत: 1 फ्री दैनिक डाउनलोड",
        "fl_daily_limit": "दैनिक फ्री लिमिट पूरी हो गई। अधिक कमाने के लिए विज्ञापन देखें।",
        "fl_ad_busy": "⚠️ विज्ञापन सर्वर व्यस्त है।",
        "admin_skipped": "✅ छोड़ दिया गया!",
        "admin_bypassed": "✅ बायपास किया गया",
        "free_set": "✅ फ्री {} पर सेट किया गया!",
        "free_updated": "✅ फ्री डाउनलोड्स {} पर अपडेट किए गए!",
        "reward_set": "✅ रिवॉर्ड +{} पर सेट किया गया!",
        "reward_updated": "✅ रिवॉर्ड +{} पर अपडेट किया गया!",
        "mode_updated": "✅ मोड: {}",
        "support_opened": "✍️ नीचे मैसेज/फोटो/वीडियो/फाइल भेजें।",
        "admin_reply_mode": "✍️ {} को रिप्लाई करें:",
        "user_reply_mode": "✍️ नीचे फॉलो-अप टाइप करें",
        "support_closed": "🔒 बंद किया गया",
        "drop_cancelled": "❌ रद्द किया गया",
        "drop_no_items": "⚠️ कोई आइटम नहीं!",
        "drop_timer_set": "{} सेट किया गया!",
        "drop_broadcasting": "🚀 {} आइटम {} को ब्रॉडकास्ट किया जा रहा है...",
        "drop_flash_text": "🚨 फ्लैश ड्रॉप!\n{} में ऑटो-डिलीट होगा\nक्लेम करने के लिए टैप करें:",
        "drop_done": "✅ {} को ब्रॉडकास्ट हो गया",
        "age_expired": "⏳ समाप्त हो गया!",
        "age_claimed": "❌ पहले ही क्लेम किया जा चुका है!",
        "age_verified": "सत्यापित!",
        "age_denied": "❌ अस्वीकृत। 18+ होना चाहिए",
        "lang_updated": "अपडेट किया गया!",
        "batch_expired": "समाप्त हो गया",
        "batch_loading": "लोड हो रहा है...",
        "batch_no_channel": "कोई चैनल लिंक नहीं किया गया!",
        "batch_setup_prompt": "📦 सेटअप: चैनल में बॉट को एडमिन बनाएं और यहाँ एक मैसेज फॉरवर्ड करें",
        "batch_mode_activated": "मोड सक्रिय किया गया!",
        "batch_change_dest": "🔄 **डेस्टिनेशन चैनल बदलें**\nनए चैनल में बॉट को एडमिन बनाएं, फिर यहाँ मैसेज फॉरवर्ड करें।",
        "join_channel_first_alert": "पहले चैनल जॉइन करें! 📢 जॉइन करना आवश्यक है!",
        "join_channel_first": "पहले चैनल जॉइन करें! 📢",
        "watch_timer_first": "⏰ पहले लिंक खोलें और 20 सेकंड का टाइमर देखें!",
        "test_ad_verified": "✅ टेस्ट विज्ञापन सत्यापित! +1",
        "test_ad_verified_msg": "✅ **टेस्ट विज्ञापन सत्यापित!**\nरिवॉर्ड: +1 डाउनलोड रिफिल किया गया!",
        "finish_timer_first": "⏰ पहले 20 सेकंड का टाइमर पूरा करें!",
        "verified_added": "सत्यापित! +1 जोड़ा गया",
        "resume_prompt": "✅ सत्यापित! +1 रिफिल किया गया। फिर से शुरू करें?",
        "refilled_download": "✅ +1 रिफिल किया गया! फिर से डाउनलोड करें।",
        "fetching_bundle": "✅ सत्यापित! बंडल लाया जा रहा है...",
        "outdated_button": "यह बटन पुराना है। अपना लिंक फिर से भेजें।",
        "stopping": "रोका जा रहा है...",
        "stopped": "🛑 रुक गया",
        "resuming": "फिर से शुरू हो रहा है...",
        "checking_vault": "वॉल्ट और सर्वर लोड चेक किया जा रहा है...",
        "server_busy": "⏳ **सर्वर व्यस्त है**\nसक्रिय: {}/{}\nफ्री: {}MB\nकतार: #{}\nऑटो शुरू होगा!",
        "simulated": "🛠 सिम्युलेट किया गया! अब चेक करें और +1 प्राप्त करें",
        "server_unreachable": "❌ सर्वर पहुँच से बाहर है",
        "monetag_failed_twice": "पहले दो विफल Monetag प्रयास पूरे करें।",
        "monetag_fallback_prompt": "🌐 Monetag दो बार विफल रहा। Adsterra के साथ जारी रखें:",
        "adsterra_ready": "Adsterra फॉलबैक तैयार है",
        "finish_monetag": "📺 Mini App में Monetag विज्ञापन पूरा करें, फिर चेक करें।",
        "monetag_failed_use_adsterra": "Monetag दो बार विफल रहा। नीचे दिए गए Adsterra फॉलबैक का उपयोग करें।",
        "ad_link_expired": "विज्ञापन लिंक समाप्त हो गया है। अपना लिंक फिर से भेजें।",
        "ad_verified_added": "✅ विज्ञापन सत्यापित! +{} जोड़ा गया",
        "test_ad_completed": "✅ टेस्ट विज्ञापन सत्यापित\nरिवॉर्ड जमा किया गया: +{} डाउनलोड।",
        "sponsor_viewed": "✅ स्पॉन्सर देखा गया! +{} जोड़ा गया",
        "refilled_send_again": "✅ +{} रिफिल किया गया! अपना लिंक फिर से भेजें।",
        "queued": "⏳ कतार #{}",
        "banned": "🚫 आप बैन कर दिए गए हैं।",
        "no_links": "❌ कोई लिंक नहीं मिला।",
        "batch_count": "📦 बैच {} लिंक्स",
        "restore_invalid_json": "❌ रिस्टोर विफल: **{}** मान्य JSON नहीं है।",
        "restore_failed": "❌ रिस्टोर विफल: {}",
        "restore_success": "✅ **रिस्टोर सफल!**\nफाइल: **{}**\n**{}** एंट्रीज रिस्टोर की गईं।",
        "admin_edit_welcome_prompt": "✏️ नया वेलकम मैसेज भेजें। बॉट यूजरनेम के लिए `{bot_name}` का उपयोग करें।",
        "admin_welcome_updated": "✅ वेलकम मैसेज अपडेट हो गया!",
        "menu_edit_welcome": "✏️ वेलकम मैसेज एडिट करें",
        "cached_instant_video": "⚡ कैश किया गया तात्कालिक [{}] {} {}",
        "cached_instant_audio": "⚡ **कैश किया गया तात्कालिक** `{}`",
        "cached_instant_image": "⚡ **कैश किया गया तात्कालिक** `{}`",
        "auto_delete_9m": "⏳ 9 मिनट में ऑटो-डिलीट",
        "download_success": "✅ डाउनलोड सफल!"
    },
    "es": {
        "welcome": "🚀 **BIENVENIDO A MICHAELBBC VAULT - DESCARGADOR DE MEDIOS!**\n\n🔥 QUÉ PUEDO HACER:\n🎬 VIDEOS HD Sin Marca de Agua!\n🎵 AUDIO MP3 192kbps!\n🖼️ IMÁGENES Scraping TOTAL!\n📝 SUBTÍTULOS Auto!\n📦 LOTES 100+ Enlaces!\n⚡ CACHE 1 Seg!\n💎 VAULT Para Siempre!\n📤 SUBIR ARCHIVOS!\n🔗 ARCHIVO-A-ENLACE: Crea enlaces compartibles!\n\n👉 PEGA UN ENLACE PARA EMPEZAR! 👇",
        "btn_video": "🎬 Video (MP4)", "btn_audio": "🎵 Audio (MP3)", "btn_image": "🖼️ Imágenes", "btn_sub": "📝 Subtítulos (SRT)",
        "ask_format": "👇 **GENIAL! ¿Qué formato quieres? Elige abajo!**",
        "fetching": "📥 **Obteniendo tu {}... Espera un momento! ⏳✨**",
        "error_generic": "❌ Ups! Falló! 😢 Enlace privado/bloqueado. Prueba un enlace público!",
        "error_50mb": "❌ Demasiado grande! 😅 Este video supera los 300MB. Prueba uno más corto!", 
        "error_no_img": "❌ No se encontraron imágenes! 😢 Prueba otro enlace!",
        "images_received": "⏳ **{} Imágenes recibidas.**",
        "select_lang": "🌍 Selecciona tu idioma! Elige abajo! 👇", 
        "lang_set": "✅ Idioma configurado! Disfruta! 🎉✨",
        "batch_detected": "📦 **Lote Detectado ({} enlaces)**\n¿Qué formato?",
        "batch_dest": "📦 **Dónde enviar?**",
        "btn_chat": "📥 En Chat", "btn_chan": "📢 Al Canal",
        "limit_reached": "⚠️ **Límite Alcanzado!** Usaste 4 GRATIS! Mira un anuncio de 20s → Obtén +1 descarga!",
        "refill_btn": "🔓 Abrir Enlace y Recargar +1",
        "join_btn": "📢 Unirse al Canal", "check_btn": "💜 Verificar Saldo",
        "limit_batch": "⚠️ **Límite de Lote Alcanzado en {} de {}**\nMira un anuncio de 20s → +1 descarga para continuar.",
        "batch_start": "📦 **Lote Iniciado:** {} **{} archivos**\n⏳ Procesando...",
        "batch_done": "🏁 **Listo!** ✅ {} ❌ {}\n📥 {} archivos aquí.",
        "batch_done_chan": "🏁 **Listo!** ✅ {} ❌ {}\n📢 {} archivos reenviados!",
        "dl_video": "📥 Descargando video...", "dl_audio": "📥 Extrayendo audio...", "dl_image": "📥 Obteniendo imágenes...", "dl_sub": "📥 Obteniendo subtítulos...",
        "failed_50": "❌ >300MB", "failed_blocked": "❌ Bloqueado/privado", "failed_generic": "❌ Falló",
        "menu_lang": "🌍 Idioma", "menu_stats": "📊 Mis Estadísticas", "menu_help": "💬 Soporte / FAQ", "menu_join": "📢 Unirse al Canal",
        "menu_uploads": "🍿 Subidas de Fans", "menu_upload": "📤 Subir Archivo",
        "admin_upload_prompt": "📂 **Bandeja de Subidas de Fans**",
        "user_upload_prompt": "📤 **Subir Archivo**\nEnvía video/imagen/archivo al Admin. Límite 5/24h.",
        "upload_success_user": "✅ Enviado al Admin!",
        "upload_limit_reached": "⚠️ Límite de subidas 5/24h alcanzado.",
        "no_uploads": "📭 Aún no hay subidas.",
        "stats_msg": "📊 **Tus Estadísticas:**\n• Descargas Restantes: {}\n• Lotes Restantes: {}",
        "change_channel_prompt": "🔄 **Cambiar Canal de Lotes**\n1. Asegúrate de que soy admin en el nuevo canal.\n2. Reenvía cualquier mensaje de ese canal aquí.",
        "disk_config_prompt": "💾 **Config de Disco**\nMin disco libre actual: **{}MB**\nPara cambiar: `/setdisk <valor>`",
        "mtproto_config_prompt": "⚡ **Config MTProto**\nMax subida actual: **{}MB**\nPara cambiar: `/setmtproto <valor>`",
        "free_panel_prompt": "📦 DESCARGAS GRATIS\nGratis actuales por día: {}",
        "reward_panel_prompt": "🎁 PANEL DE RECOMPENSAS\nActual: +{} descarga por anuncio de 20s",
        "ad_panel_prompt": "⚙️ Panel de Anuncios\nActual: {}",
        "password_saved": "🔐 Contraseña guardada.",
        "password_too_long": "La contraseña debe tener 64 caracteres o menos.",
        "file_to_link_prompt": "🔗 **Archivo-a-Enlace**\nEnvía el/los archivo(s) que quieres compartir.",
        "link_invalid_expired": "❌ Este enlace es inválido o expiró.",
        "link_limit_reached": "⛔ Este enlace alcanzó su límite de uso.",
        "link_password_protected": "🔐 Este enlace está protegido con contraseña. Envía la contraseña.",
        "files_sent": "✅ Tus archivos han sido enviados.",
        "file_added": "📥 Archivo #{} añadido. Envía más o toca Crear Enlace.",
        "fl_cancelled": "Archivo-a-Enlace cancelado",
        "fl_start_again": "Inicia Archivo-a-Enlace de nuevo con /filetolink",
        "fl_choose_expiry": "Elige la expiración del enlace:",
        "fl_expiry_updated": "Expiración actualizada",
        "fl_choose_max_uses": "Elige el máximo de entregas exitosas:",
        "fl_uses_updated": "Límite de uso actualizado",
        "fl_set_password": "Envía una contraseña, o /clearpassword para eliminar.",
        "fl_link_created": "Enlace creado",
        "fl_link_ready": "🔗 Tu enlace está listo:\n{}\nArchivos: {}\nCosto: 1 descarga diaria gratis",
        "fl_daily_limit": "Límite diario gratis alcanzado. Mira un anuncio para ganar más.",
        "fl_ad_busy": "⚠️ Servidor de anuncios ocupado.",
        "admin_skipped": "✅ Omitido!",
        "admin_bypassed": "✅ Omitido",
        "free_set": "✅ Gratis configurado a {}!",
        "free_updated": "✅ Descargas Gratis actualizadas a {}!",
        "reward_set": "✅ Recompensa configurada a +{}!",
        "reward_updated": "✅ Recompensa actualizada a +{}!",
        "mode_updated": "✅ Modo: {}",
        "support_opened": "✍️ Envía mensaje/foto/video/archivo abajo.",
        "admin_reply_mode": "✍️ Responder a {}:",
        "user_reply_mode": "✍️ Escribe el seguimiento abajo",
        "support_closed": "🔒 Cerrado",
        "drop_cancelled": "❌ Cancelado",
        "drop_no_items": "⚠️ Sin elementos!",
        "drop_timer_set": "{} configurado!",
        "drop_broadcasting": "🚀 Transmitiendo {} elementos a {}...",
        "drop_flash_text": "🚨 FLASH DROP!\nAuto-elimina en {}\nToca para reclamar:",
        "drop_done": "✅ Transmisión hecha a {}",
        "age_expired": "⏳ Expirado!",
        "age_claimed": "❌ Ya reclamado!",
        "age_verified": "Verificado!",
        "age_denied": "❌ Denegado. Debe ser 18+",
        "lang_updated": "Actualizado!",
        "batch_expired": "Expirado",
        "batch_loading": "Cargando...",
        "batch_no_channel": "Ningún canal vinculado!",
        "batch_setup_prompt": "📦 Configuración: Haz bot admin en el canal y reenvía un mensaje aquí",
        "batch_mode_activated": "Modo activado!",
        "batch_change_dest": "🔄 **Cambiar Canal de Destino**\nHaz bot admin en el nuevo canal, luego reenvía un mensaje aquí.",
        "join_channel_first_alert": "Únete al canal primero! 📢 Debes unirte!",
        "join_channel_first": "Únete al canal primero! 📢",
        "watch_timer_first": "⏰ Abre el enlace y mira el temporizador de 20s primero!",
        "test_ad_verified": "✅ Anuncio de Prueba Verificado! +1",
        "test_ad_verified_msg": "✅ **ANUNCIO DE PRUEBA VERIFICADO!**\nRecompensa: +1 descarga recargada!",
        "finish_timer_first": "⏰ Termina el temporizador de 20s primero!",
        "verified_added": "Verificado! +1 añadido",
        "resume_prompt": "✅ Verificado! Recargado +1. ¿Reanudar?",
        "refilled_download": "✅ Recargado +1! Descarga de nuevo.",
        "fetching_bundle": "✅ Verificado! Obteniendo paquete...",
        "outdated_button": "Este botón está desactualizado. Envía tu enlace de nuevo.",
        "stopping": "Deteniendo...",
        "stopped": "🛑 Detenido",
        "resuming": "Reanudando...",
        "checking_vault": "Verificando vault y carga del servidor...",
        "server_busy": "⏳ **Servidor Ocupado**\nActivos: {}/{}\nLibre: {}MB\nCola: #{}\nIniciará auto!",
        "simulated": "🛠 Simulado! Ahora toca Verificar y Obtener +1",
        "server_unreachable": "❌ Servidor inalcanzable",
        "monetag_failed_twice": "Completa dos intentos fallidos de Monetag primero.",
        "monetag_fallback_prompt": "🌐 Monetag falló dos veces. Continúa con Adsterra:",
        "adsterra_ready": "Fallback de Adsterra listo",
        "finish_monetag": "📺 Termina el anuncio de Monetag en Mini App, luego verifica.",
        "monetag_failed_use_adsterra": "Monetag falló dos veces. Usa el fallback de Adsterra abajo.",
        "ad_link_expired": "Enlace de anuncio expirado. Envía tu enlace de nuevo.",
        "ad_verified_added": "✅ Anuncio verificado! +{} añadido",
        "test_ad_completed": "✅ ANUNCIO DE PRUEBA VERIFICADO\nRecompensa acreditada: +{} descarga.",
        "sponsor_viewed": "✅ Patrocinador visto! +{} añadido",
        "refilled_send_again": "✅ Recargado +{}! Envía tu enlace de nuevo.",
        "queued": "⏳ En cola #{}",
        "banned": "🚫 Estás prohibido.",
        "no_links": "❌ No se encontraron enlaces.",
        "batch_count": "📦 Lote {} enlaces",
        "restore_invalid_json": "❌ Restauración fallida: **{}** no es JSON válido.",
        "restore_failed": "❌ Restauración fallida: {}",
        "restore_success": "✅ **Restauración Exitosa!**\nArchivo: **{}**\nRestauradas **{}** entradas.",
        "admin_edit_welcome_prompt": "✏️ Envía el nuevo Mensaje de Bienvenida. Usa `{bot_name}` para el nombre de usuario.",
        "admin_welcome_updated": "✅ Mensaje de bienvenida actualizado!",
        "menu_edit_welcome": "✏️ Editar Mensaje de Bienvenida",
        "cached_instant_video": "⚡ Caché Instantánea [{}] {} {}",
        "cached_instant_audio": "⚡ **Caché Instantánea** `{}`",
        "cached_instant_image": "⚡ **Caché Instantánea** `{}`",
        "auto_delete_9m": "⏳ Auto-elimina en 9 mins",
        "download_success": "✅ ¡Descarga exitosa!"
    },
    "ar": {
        "welcome": "🚀 **مرحباً بك في MICHAELBBC VAULT - محمل الوسائط الشامل!**\n\n🔥 ماذا يمكنني أن أفعل:\n🎬 فيديوهات HD بدون علامة مائية!\n🎵 صوت MP3 192kbps!\n🖼️ سحب جميع الصور!\n📝 ترجمات تلقائية!\n📦 دفعات 100+ رابط!\n⚡ ذاكرة تخزين مؤقت 1 ثانية!\n💎 خزنة للأبد!\n📤 رفع الملفات!\n🔗 ملف-إلى-رابط: إنشاء روابط قابلة للمشاركة!\n\n👉 الصق رابطاً للبدء! 👇",
        "btn_video": "🎬 فيديو (MP4)", "btn_audio": "🎵 صوت (MP3)", "btn_image": "🖼️ صور", "btn_sub": "📝 ترجمات (SRT)",
        "ask_format": "👇 **رائع! ما التنسيق الذي تريده؟ اختر أدناه!**",
        "fetching": "📥 **جاري جلب {}... انتظر قليلاً! ⏳✨**",
        "error_generic": "❌ عذراً! فشل! 😢 الرابط خاص/محظور. جرب رابطاً عاماً!",
        "error_50mb": "❌ كبير جداً! 😅 هذا الفيديو يتجاوز 300 ميجابايت. جرب فيديو أقصر!", 
        "error_no_img": "❌ لم يتم العثور على صور! 😢 جرب رابطاً آخر!",
        "images_received": "⏳ **تم استلام {} صورة.**",
        "select_lang": "🌍 اختر لغتك! اختر أدناه! 👇", 
        "lang_set": "✅ تم تعيين اللغة! استمتع! 🎉✨",
        "batch_detected": "📦 **تم اكتشاف دفعة ({} روابط)**\nما التنسيق؟",
        "batch_dest": "📦 **أين نرسل؟**",
        "btn_chat": "📥 في الدردشة", "btn_chan": "📢 إلى القناة",
        "limit_reached": "⚠️ **تم الوصول للحد الأقصى!** استخدمت 4 مجاناً! شاهد إعلان 20 ثانية → احصل على +1 تحميل!",
        "refill_btn": "🔓 افتح الرابط وأعد التعبئة +1",
        "join_btn": "📢 انضم للقناة", "check_btn": "💜 تحقق من الرصيد",
        "limit_batch": "⚠️ **تم الوصول لحد الدفعة عند {} من {}**\nشاهد إعلان 20 ثانية → +1 تحميل للمتابعة.",
        "batch_start": "📦 **بدأت الدفعة:** {} **{} ملفات**\n⏳ جاري المعالجة...",
        "batch_done": "🏁 **تم!** ✅ {} ❌ {}\n📥 {} ملفات هنا.",
        "batch_done_chan": "🏁 **تم!** ✅ {} ❌ {}\n📢 تم إعادة توجيه {} ملفات!",
        "dl_video": "📥 جاري تحميل الفيديو...", "dl_audio": "📥 جاري استخراج الصوت...", "dl_image": "📥 جاري سحب الصور...", "dl_sub": "📥 جاري جلب الترجمات...",
        "failed_50": "❌ >300MB", "failed_blocked": "❌ محظور/خاص", "failed_generic": "❌ فشل",
        "menu_lang": "🌍 اللغة", "menu_stats": "📊 إحصائياتي", "menu_help": "💬 الدعم / الأسئلة الشائعة", "menu_join": "📢 انضم للقناة",
        "menu_uploads": "🍿 رفع المعجبين", "menu_upload": "📤 رفع ملف",
        "admin_upload_prompt": "📂 **صندوق وارد رفع المعجبين**",
        "user_upload_prompt": "📤 **رفع ملف**\nأرسل فيديو/صورة/ملف للمسؤول. الحد 5/24 ساعة.",
        "upload_success_user": "✅ تم الإرسال للمسؤول!",
        "upload_limit_reached": "⚠️ تم الوصول لحد الرفع 5/24 ساعة.",
        "no_uploads": "📭 لا توجد عمليات رفع بعد.",
        "stats_msg": "📊 **إحصائياتك:**\n• التحميلات المتبقية: {}\n• الدفعات المتبقية: {}",
        "change_channel_prompt": "🔄 **تغيير قناة الدفعات**\n1. تأكد من أنني مسؤول في القناة الجديدة.\n2. أعد توجيه أي رسالة من تلك القناة إلى هنا.",
        "disk_config_prompt": "💾 **إعدادات القرص**\nالحد الأدنى الحالي للمساحة الحرة: **{} ميجابايت**\nللتغيير: `/setdisk <value>`",
        "mtproto_config_prompt": "⚡ **إعدادات MTProto**\nالحد الأقصى الحالي للرفع: **{} ميجابايت**\nللتغيير: `/setmtproto <value>`",
        "free_panel_prompt": "📦 التحميلات المجانية\nالمجاني الحالي يومياً: {}",
        "reward_panel_prompt": "🎁 لوحة المكافآت\nالحالي: +{} تحميل لكل إعلان 20 ثانية",
        "ad_panel_prompt": "⚙️ لوحة الإعلانات\nالحالي: {}",
        "password_saved": "🔐 تم حفظ كلمة المرور.",
        "password_too_long": "يجب أن تكون كلمة المرور 64 حرفاً أو أقل.",
        "file_to_link_prompt": "🔗 **ملف-إلى-رابط**\nأرسل الملف(ات) التي تريد مشاركتها.",
        "link_invalid_expired": "❌ هذا الرابط غير صالح أو منتهي الصلاحية.",
        "link_limit_reached": "⛔ وصل هذا الرابط إلى حد الاستخدام.",
        "link_password_protected": "🔐 هذا الرابط محمي بكلمة مرور. أرسل كلمة المرور.",
        "files_sent": "✅ تم إرسال ملفاتك.",
        "file_added": "📥 تمت إضافة الملف #{}. أرسل المزيد، أو اضغط على إنشاء رابط.",
        "fl_cancelled": "تم إلغاء ملف-إلى-رابط",
        "fl_start_again": "ابدأ ملف-إلى-رابط مرة أخرى باستخدام /filetolink",
        "fl_choose_expiry": "اختر انتهاء صلاحية الرابط:",
        "fl_expiry_updated": "تم تحديث الانتهاء",
        "fl_choose_max_uses": "اختر الحد الأقصى للتسليمات الناجحة:",
        "fl_uses_updated": "تم تحديث حد الاستخدام",
        "fl_set_password": "أرسل كلمة مرور، أو /clearpassword للإزالة.",
        "fl_link_created": "تم إنشاء الرابط",
        "fl_link_ready": "🔗 رابطك جاهز:\n{}\nالملفات: {}\nالتكلفة: 1 تحميل يومي مجاني",
        "fl_daily_limit": "تم الوصول للحد اليومي المجاني. شاهد إعلاناً لكسب المزيد.",
        "fl_ad_busy": "⚠️ خادم الإعلانات مشغول.",
        "admin_skipped": "✅ تم التخطي!",
        "admin_bypassed": "✅ تم التجاوز",
        "free_set": "✅ تم تعيين المجاني إلى {}!",
        "free_updated": "✅ تم تحديث التحميلات المجانية إلى {}!",
        "reward_set": "✅ تم تعيين المكافأة إلى +{}!",
        "reward_updated": "✅ تم تحديث المكافأة إلى +{}!",
        "mode_updated": "✅ الوضع: {}",
        "support_opened": "✍️ أرسل رسالة/صورة/فيديو/ملف أدناه.",
        "admin_reply_mode": "✍️ الرد على {}:",
        "user_reply_mode": "✍️ اكتب المتابعة أدناه",
        "support_closed": "🔒 مغلق",
        "drop_cancelled": "❌ ملغي",
        "drop_no_items": "⚠️ لا توجد عناصر!",
        "drop_timer_set": "تم تعيين {}!",
        "drop_broadcasting": "🚀 جاري البث {} عناصر إلى {}...",
        "drop_flash_text": "🚨 FLASH DROP!\nحذف تلقائي في {}\nاضغط للمطالبة:",
        "drop_done": "✅ تم البث إلى {}",
        "age_expired": "⏳ منتهي الصلاحية!",
        "age_claimed": "❌ تمت المطالبة به بالفعل!",
        "age_verified": "تم التحقق!",
        "age_denied": "❌ مرفوض. يجب أن يكون 18+",
        "lang_updated": "تم التحديث!",
        "batch_expired": "منتهي الصلاحية",
        "batch_loading": "جاري التحميل...",
        "batch_no_channel": "لا توجد قناة مرتبطة!",
        "batch_setup_prompt": "📦 الإعداد: اجعل البوت مسؤولاً في القناة وأعد توجيه رسالة إلى هنا",
        "batch_mode_activated": "تم تفعيل الوضع!",
        "batch_change_dest": "🔄 **تغيير قناة الوجهة**\nاجعل البوت مسؤولاً في القناة الجديدة، ثم أعد توجيه رسالة إلى هنا.",
        "join_channel_first_alert": "انضم للقناة أولاً! 📢 يجب الانضمام!",
        "join_channel_first": "انضم للقناة أولاً! 📢",
        "watch_timer_first": "⏰ افتح الرابط وشاهد المؤقت لمدة 20 ثانية أولاً!",
        "test_ad_verified": "✅ تم التحقق من إعلان الاختبار! +1",
        "test_ad_verified_msg": "✅ **تم التحقق من إعلان الاختبار!**\nالمكافأة: تم إعادة تعبئة +1 تحميل!",
        "finish_timer_first": "⏰ أنهٍ مؤقت 20 ثانية أولاً!",
        "verified_added": "تم التحقق! تمت إضافة +1",
        "resume_prompt": "✅ تم التحقق! تمت إعادة التعبئة +1. استئناف؟",
        "refilled_download": "✅ تمت إعادة التعبئة +1! حمل مرة أخرى.",
        "fetching_bundle": "✅ تم التحقق! جاري جلب الحزمة...",
        "outdated_button": "هذا الزر قديم. أرسل رابطك مرة أخرى.",
        "stopping": "جاري الإيقاف...",
        "stopped": "🛑 تم الإيقاف",
        "resuming": "جاري الاستئناف...",
        "checking_vault": "جاري فحص الخزنة وحمل الخادم...",
        "server_busy": "⏳ **الخادم مشغول**\nنشط: {}/{}\nحر: {} ميجابايت\nقائمة الانتظار: #{}\nسيبدأ تلقائياً!",
        "simulated": "🛠 تمت المحاكاة! اضغط الآن على تحقق واحصل على +1",
        "server_unreachable": "❌ الخادم غير متاح",
        "monetag_failed_twice": "أكمل محاولتين فاشلتين لـ Monetag أولاً.",
        "monetag_fallback_prompt": "🌐 فشل Monetag مرتين. تابع مع Adsterra:",
        "adsterra_ready": "بديل Adsterra جاهز",
        "finish_monetag": "📺 أنهٍ إعلان Monetag في التطبيق المصغر، ثم تحقق مرة أخرى.",
        "monetag_failed_use_adsterra": "فشل Monetag مرتين. استخدم بديل Adsterra أدناه.",
        "ad_link_expired": "انتهت صلاحية رابط الإعلان. أرسل رابطك مرة أخرى.",
        "ad_verified_added": "✅ تم التحقق من الإعلان! تمت إضافة +{}",
        "test_ad_completed": "✅ تم التحقق من إعلان الاختبار\nتم اعتماد المكافأة: +{} تحميل.",
        "sponsor_viewed": "✅ تمت مشاهدة الراعي! تمت إضافة +{}",
        "refilled_send_again": "✅ تمت إعادة التعبئة +{}! أرسل رابطك مرة أخرى.",
        "queued": "⏳ في قائمة الانتظار #{}",
        "banned": "🚫 أنت محظور.",
        "no_links": "❌ لم يتم العثور على روابط.",
        "batch_count": "📦 دفعة {} روابط",
        "restore_invalid_json": "❌ فشل الاستعادة: **{}** ليس JSON صالحاً.",
        "restore_failed": "❌ فشل الاستعادة: {}",
        "restore_success": "✅ **نجاح الاستعادة!**\nالملف: **{}**\nتمت استعادة **{}** إدخالات.",
        "admin_edit_welcome_prompt": "✏️ أرسل رسالة الترحيب الجديدة. استخدم `{bot_name}` لاسم مستخدم البوت.",
        "admin_welcome_updated": "✅ تم تحديث رسالة الترحيب!",
        "menu_edit_welcome": "✏️ تحرير رسالة الترحيب",
        "cached_instant_video": "⚡ ذاكرة تخزين مؤقت فورية [{}] {} {}",
        "cached_instant_audio": "⚡ **ذاكرة تخزين مؤقت فورية** `{}`",
        "cached_instant_image": "⚡ **ذاكرة تخزين مؤقت فورية** `{}`",
        "auto_delete_9m": "⏳ حذف تلقائي في 9 دقائق",
        "download_success": "✅ تم التحميل بنجاح!"
    },
    "ru": {
        "welcome": "🚀 **ДОБРО ПОЖАЛОВАТЬ В MICHAELBBC VAULT - УНИВЕРСАЛЬНЫЙ ЗАГРУЗЧИК!**\n\n🔥 ЧТО Я УМЕЮ:\n🎬 ВИДЕО HD Без Водяных Знаков!\n🎵 АУДИО MP3 192kbps!\n🖼️ ИЗОБРАЖЕНИЯ Скачивание ВСЕХ!\n📝 СУБТИТРЫ Авто!\n📦 ПАКЕТЫ 100+ Ссылок!\n⚡ КЭШ 1 Сек!\n💎 ХРАНИЛИЩЕ Навсегда!\n📤 ЗАГРУЗКА ФАЙЛОВ!\n🔗 ФАЙЛ-В-ССЫЛКУ: Создавайте ссылки для обмена!\n\n👉 ВСТАВЬТЕ ССЫЛКУ, ЧТОБЫ НАЧАТЬ! 👇",
        "btn_video": "🎬 Видео (MP4)", "btn_audio": "🎵 Аудио (MP3)", "btn_image": "🖼️ Изображения", "btn_sub": "📝 Субтитры (SRT)",
        "ask_format": "👇 **ОТЛИЧНО! Какой формат вы хотите? Выберите ниже!**",
        "fetching": "📥 **Получение вашего {}... Подождите! ⏳✨**",
        "error_generic": "❌ Ой! Ошибка! 😢 Ссылка приватная/заблокирована. Попробуйте публичную!",
        "error_50mb": "❌ Слишком большой! 😅 Это видео больше 300 МБ. Попробуйте короче!", 
        "error_no_img": "❌ Изображения не найдены! 😢 Попробуйте другую ссылку!",
        "images_received": "⏳ **Получено {} изображений.**",
        "select_lang": "🌍 Выберите ваш язык! Выберите ниже! 👇", 
        "lang_set": "✅ Язык установлен! Наслаждайтесь! 🎉✨",
        "batch_detected": "📦 **Обнаружен пакет ({} ссылок)**\nКакой формат?",
        "batch_dest": "📦 **Куда отправить?**",
        "btn_chat": "📥 В чат", "btn_chan": "📢 В канал",
        "limit_reached": "⚠️ **Лимит достигнут!** Вы использовали 4 БЕСПЛАТНЫХ! Посмотрите 20-сек рекламу → Получите +1 загрузку!",
        "refill_btn": "🔓 Открыть ссылку и пополнить +1",
        "join_btn": "📢 Присоединиться к каналу", "check_btn": "💜 Проверить баланс",
        "limit_batch": "⚠️ **Лимит пакета достигнут на {} из {}**\nПосмотрите 20-сек рекламу → +1 загрузка для продолжения.",
        "batch_start": "📦 **Пакет запущен:** {} **{} файлов**\n⏳ Обработка...",
        "batch_done": "🏁 **Готово!** ✅ {} ❌ {}\n📥 {} файлов здесь.",
        "batch_done_chan": "🏁 **Готово!** ✅ {} ❌ {}\n📢 {} файлов переслано!",
        "dl_video": "📥 Загрузка видео...", "dl_audio": "📥 Извлечение аудио...", "dl_image": "📥 Скачивание изображений...", "dl_sub": "📥 Получение субтитров...",
        "failed_50": "❌ >300MB", "failed_blocked": "❌ Заблокировано/приватно", "failed_generic": "❌ Ошибка",
        "menu_lang": "🌍 Язык", "menu_stats": "📊 Моя статистика", "menu_help": "💬 Поддержка / FAQ", "menu_join": "📢 Присоединиться к каналу",
        "menu_uploads": "🍿 Загрузки фанатов", "menu_upload": "📤 Загрузить файл",
        "admin_upload_prompt": "📂 **Входящие загрузки фанатов**",
        "user_upload_prompt": "📤 **Загрузить файл**\nОтправьте видео/изображение/файл Админу. Лимит 5/24ч.",
        "upload_success_user": "✅ Отправлено Админу!",
        "upload_limit_reached": "⚠️ Достигнут лимит загрузок 5/24ч.",
        "no_uploads": "📭 Загрузок пока нет.",
        "stats_msg": "📊 **Ваша статистика:**\n• Осталось загрузок: {}\n• Осталось пакетов: {}",
        "change_channel_prompt": "🔄 **Изменить канал для пакетов**\n1. Убедитесь, что я админ в новом канале.\n2. Перешлите любое сообщение из этого канала сюда.",
        "disk_config_prompt": "💾 **Настройка диска**\nТекущий мин. свободный диск: **{} МБ**\nЧтобы изменить: `/setdisk <значение>`",
        "mtproto_config_prompt": "⚡ **Настройка MTProto**\nТекущий макс. размер загрузки: **{} МБ**\nЧтобы изменить: `/setmtproto <значение>`",
        "free_panel_prompt": "📦 БЕСПЛАТНЫЕ ЗАГРУЗКИ\nТекущие бесплатные в день: {}",
        "reward_panel_prompt": "🎁 ПАНЕЛЬ НАГРАД\nТекущая: +{} загрузка за 20-сек рекламу",
        "ad_panel_prompt": "⚙️ Панель рекламы\nТекущая: {}",
        "password_saved": "🔐 Пароль сохранен.",
        "password_too_long": "Пароль должен быть не более 64 символов.",
        "file_to_link_prompt": "🔗 **Файл-в-ссылку**\nОтправьте файл(ы), которыми хотите поделиться.",
        "link_invalid_expired": "❌ Эта ссылка недействительна или истекла.",
        "link_limit_reached": "⛔ Эта ссылка достигла лимита использования.",
        "link_password_protected": "🔐 Эта ссылка защищена паролем. Отправьте пароль.",
        "files_sent": "✅ Ваши файлы отправлены.",
        "file_added": "📥 Добавлен файл #{}. Отправьте еще или нажмите Создать ссылку.",
        "fl_cancelled": "Файл-в-ссылку отменен",
        "fl_start_again": "Начните Файл-в-ссылку заново с /filetolink",
        "fl_choose_expiry": "Выберите срок действия ссылки:",
        "fl_expiry_updated": "Срок действия обновлен",
        "fl_choose_max_uses": "Выберите макс. количество успешных доставок:",
        "fl_uses_updated": "Лимит использования обновлен",
        "fl_set_password": "Отправьте пароль или /clearpassword для удаления.",
        "fl_link_created": "Ссылка создана",
        "fl_link_ready": "🔗 Ваша ссылка готова:\n{}\nФайлов: {}\nСтоимость: 1 бесплатная загрузка в день",
        "fl_daily_limit": "Дневной бесплатный лимит достигнут. Посмотрите рекламу, чтобы заработать больше.",
        "fl_ad_busy": "⚠️ Рекламный сервер занят.",
        "admin_skipped": "✅ Пропущено!",
        "admin_bypassed": "✅ Обойдено",
        "free_set": "✅ Бесплатно установлено на {}!",
        "free_updated": "✅ Бесплатные загрузки обновлены до {}!",
        "reward_set": "✅ Награда установлена на +{}!",
        "reward_updated": "✅ Награда обновлена до +{}!",
        "mode_updated": "✅ Режим: {}",
        "support_opened": "✍️ Отправьте сообщение/фото/видео/файл ниже.",
        "admin_reply_mode": "✍️ Ответить {}:",
        "user_reply_mode": "✍️ Введите продолжение ниже",
        "support_closed": "🔒 Закрыто",
        "drop_cancelled": "❌ Отменено",
        "drop_no_items": "⚠️ Нет элементов!",
        "drop_timer_set": "{} установлено!",
        "drop_broadcasting": "🚀 Трансляция {} элементов для {}...",
        "drop_flash_text": "🚨 FLASH DROP!\nАвтоудаление через {}\nНажмите, чтобы забрать:",
        "drop_done": "✅ Трансляция выполнена для {}",
        "age_expired": "⏳ Истекло!",
        "age_claimed": "❌ Уже забрано!",
        "age_verified": "Проверено!",
        "age_denied": "❌ Отказано. Должно быть 18+",
        "lang_updated": "Обновлено!",
        "batch_expired": "Истекло",
        "batch_loading": "Загрузка...",
        "batch_no_channel": "Канал не привязан!",
        "batch_setup_prompt": "📦 Настройка: Сделайте бота админом в канале и перешлите сообщение сюда",
        "batch_mode_activated": "Режим активирован!",
        "batch_change_dest": "🔄 **Изменить канал назначения**\nСделайте бота админом в новом канале, затем перешлите сообщение сюда.",
        "join_channel_first_alert": "Сначала присоединитесь к каналу! 📢 Обязательно!",
        "join_channel_first": "Сначала присоединитесь к каналу! 📢",
        "watch_timer_first": "⏰ Сначала откройте ссылку и посмотрите 20-сек таймер!",
        "test_ad_verified": "✅ Тестовая реклама проверена! +1",
        "test_ad_verified_msg": "✅ **ТЕСТОВАЯ РЕКЛАМА ПРОВЕРЕНА!**\nНаграда: +1 загрузка пополнена!",
        "finish_timer_first": "⏰ Сначала завершите 20-сек таймер!",
        "verified_added": "Проверено! +1 добавлено",
        "resume_prompt": "✅ Проверено! Пополнено +1. Возобновить?",
        "refilled_download": "✅ Пополнено +1! Загрузите снова.",
        "fetching_bundle": "✅ Проверено! Получение пакета...",
        "outdated_button": "Эта кнопка устарела. Отправьте ссылку снова.",
        "stopping": "Остановка...",
        "stopped": "🛑 Остановлено",
        "resuming": "Возобновление...",
        "checking_vault": "Проверка хранилища и нагрузки сервера...",
        "server_busy": "⏳ **Сервер занят**\nАктивных: {}/{}\nСвободно: {} МБ\nОчередь: #{}\nЗапустится автоматически!",
        "simulated": "🛠 Симулировано! Теперь нажмите Проверить и получить +1",
        "server_unreachable": "❌ Сервер недоступен",
        "monetag_failed_twice": "Сначала завершите две неудачные попытки Monetag.",
        "monetag_fallback_prompt": "🌐 Monetag не сработал дважды. Продолжить с Adsterra:",
        "adsterra_ready": "Резервный вариант Adsterra готов",
        "finish_monetag": "📺 Завершите рекламу Monetag в Mini App, затем проверьте снова.",
        "monetag_failed_use_adsterra": "Monetag не сработал дважды. Используйте резервный вариант Adsterra ниже.",
        "ad_link_expired": "Срок действия рекламной ссылки истек. Отправьте ссылку снова.",
        "ad_verified_added": "✅ Реклама проверена! +{} добавлено",
        "test_ad_completed": "✅ ТЕСТОВАЯ РЕКЛАМА ПРОВЕРЕНА\nНаграда начислена: +{} загрузка.",
        "sponsor_viewed": "✅ Спонсор просмотрен! +{} добавлено",
        "refilled_send_again": "✅ Пополнено +{}! Отправьте ссылку снова.",
        "queued": "⏳ В очереди #{}",
        "banned": "🚫 Вы заблокированы.",
        "no_links": "❌ Ссылки не найдены.",
        "batch_count": "📦 Пакет {} ссылок",
        "restore_invalid_json": "❌ Ошибка восстановления: **{}** не является допустимым JSON.",
        "restore_failed": "❌ Ошибка восстановления: {}",
        "restore_success": "✅ **Восстановление успешно!**\nФайл: **{}**\nВосстановлено **{}** записей.",
        "admin_edit_welcome_prompt": "✏️ Отправьте новое приветственное сообщение. Используйте `{bot_name}` для имени пользователя бота.",
        "admin_welcome_updated": "✅ Приветственное сообщение обновлено!",
        "menu_edit_welcome": "✏️ Изменить приветственное сообщение",
        "cached_instant_video": "⚡ Мгновенный кэш [{}] {} {}",
        "cached_instant_audio": "⚡ **Мгновенный кэш** `{}`",
        "cached_instant_image": "⚡ **Мгновенный кэш** `{}`",
        "auto_delete_9m": "⏳ Автоудаление через 9 мин",
        "download_success": "✅ Загрузка успешна!"
    },
    "pt": {
        "welcome": "🚀 **BEM-VINDO AO MICHAELBBC VAULT - BAIXADOR DE MÍDIA COMPLETO!**\n\n🔥 O QUE POSSO FAZER:\n🎬 VÍDEOS HD Sem Marca D'água!\n🎵 ÁUDIO MP3 192kbps!\n??️ IMAGENS Extração TOTAL!\n📝 LEGENDAS Auto!\n📦 LOTES 100+ Links!\n⚡ CACHE 1 Seg!\n💎 COFRE Para Sempre!\n📤 ENVIAR ARQUIVOS!\n🔗 ARQUIVO-PARA-LINK: Crie links compartilháveis!\n\n👉 COLE UM LINK PARA COMEÇAR! 👇",
        "btn_video": "🎬 Vídeo (MP4)", "btn_audio": "🎵 Áudio (MP3)", "btn_image": "🖼️ Imagens", "btn_sub": "📝 Legendas (SRT)",
        "ask_format": "👇 **INCRÍVEL! Qual formato você quer? Escolha abaixo!**",
        "fetching": "📥 **Buscando seu {}... Aguarde! ⏳✨**",
        "error_generic": "❌ Ops! Falhou! 😢 Link privado/bloqueado. Tente um link público!",
        "error_50mb": "❌ Muito grande! 😅 Este vídeo tem mais de 300MB. Tente um mais curto!", 
        "error_no_img": "❌ Nenhuma imagem encontrada! 😢 Tente outro link!",
        "images_received": "⏳ **{} Imagens recebidas.**",
        "select_lang": "🌍 Selecione seu idioma! Escolha abaixo! 👇", 
        "lang_set": "✅ Idioma definido! Aproveite! 🎉✨",
        "batch_detected": "📦 **Lote Detectado ({} links)**\nQual formato?",
        "batch_dest": "📦 **Para onde enviar?**",
        "btn_chat": "📥 No Chat", "btn_chan": "📢 Para o Canal",
        "limit_reached": "⚠️ **Limite Atingido!** Você usou 4 GRÁTIS! Assista a um anúncio de 20s → Ganhe +1 download!",
        "refill_btn": "🔓 Abrir Link e Recarregar +1",
        "join_btn": "📢 Entrar no Canal", "check_btn": "💜 Verificar Saldo",
        "limit_batch": "⚠️ **Limite do Lote Atingido em {} de {}**\nAssista a um anúncio de 20s → +1 download para continuar.",
        "batch_start": "📦 **Lote Iniciado:** {} **{} arquivos**\n⏳ Processando...",
        "batch_done": "🏁 **Concluído!** ✅ {} ❌ {}\n📥 {} arquivos aqui.",
        "batch_done_chan": "🏁 **Concluído!** ✅ {} ❌ {}\n📢 {} arquivos encaminhados!",
        "dl_video": "📥 Baixando vídeo...", "dl_audio": "📥 Extraindo áudio...", "dl_image": "📥 Extraindo imagens...", "dl_sub": "📥 Buscando legendas...",
        "failed_50": "❌ >300MB", "failed_blocked": "❌ Bloqueado/privado", "failed_generic": "❌ Falhou",
        "menu_lang": "🌍 Idioma", "menu_stats": "📊 Minhas Estatísticas", "menu_help": "💬 Suporte / FAQ", "menu_join": "📢 Entrar no Canal",
        "menu_uploads": "🍿 Envios de Fãs", "menu_upload": "📤 Enviar Arquivo",
        "admin_upload_prompt": "📂 **Caixa de Entrada de Envios de Fãs**",
        "user_upload_prompt": "📤 **Enviar Arquivo**\nEnvie vídeo/imagem/arquivo para o Admin. Limite 5/24h.",
        "upload_success_user": "✅ Enviado para o Admin!",
        "upload_limit_reached": "⚠️ Limite de envios 5/24h atingido.",
        "no_uploads": "📭 Nenhum envio ainda.",
        "stats_msg": "📊 **Suas Estatísticas:**\n• Downloads Restantes: {}\n• Lotes Restantes: {}",
        "change_channel_prompt": "🔄 **Alterar Canal de Lotes**\n1. Certifique-se de que sou admin no novo canal.\n2. Encaminhe qualquer mensagem desse canal para cá.",
        "disk_config_prompt": "💾 **Config de Disco**\nMínimo de disco livre atual: **{}MB**\nPara alterar: `/setdisk <valor>`",
        "mtproto_config_prompt": "⚡ **Config MTProto**\nMax de upload atual: **{}MB**\nPara alterar: `/setmtproto <valor>`",
        "free_panel_prompt": "📦 DOWNLOADS GRÁTIS\nGrátis atuais por dia: {}",
        "reward_panel_prompt": "🎁 PAINEL DE RECOMPENSAS\nAtual: +{} download por anúncio de 20s",
        "ad_panel_prompt": "⚙️ Painel de Anúncios\nAtual: {}",
        "password_saved": "🔐 Senha salva.",
        "password_too_long": "A senha deve ter 64 caracteres ou menos.",
        "file_to_link_prompt": "🔗 **Arquivo-para-Link**\nEnvie o(s) arquivo(s) que deseja compartilhar.",
        "link_invalid_expired": "❌ Este link é inválido ou expirou.",
        "link_limit_reached": "⛔ Este link atingiu seu limite de uso.",
        "link_password_protected": "🔐 Este link está protegido por senha. Envie a senha.",
        "files_sent": "✅ Seus arquivos foram enviados.",
        "file_added": "📥 Arquivo #{} adicionado. Envie mais ou toque em Criar Link.",
        "fl_cancelled": "Arquivo-para-Link cancelado",
        "fl_start_again": "Inicie Arquivo-para-Link novamente com /filetolink",
        "fl_choose_expiry": "Escolha a expiração do link:",
        "fl_expiry_updated": "Expiração atualizada",
        "fl_choose_max_uses": "Escolha o máximo de entregas bem-sucedidas:",
        "fl_uses_updated": "Limite de uso atualizado",
        "fl_set_password": "Envie uma senha ou /clearpassword para remover.",
        "fl_link_created": "Link criado",
        "fl_link_ready": "🔗 Seu link está pronto:\n{}\nArquivos: {}\nCusto: 1 download diário grátis",
        "fl_daily_limit": "Limite diário grátis atingido. Assista a um anúncio para ganhar mais.",
        "fl_ad_busy": "⚠️ Servidor de anúncios ocupado.",
        "admin_skipped": "✅ Ignorado!",
        "admin_bypassed": "✅ Ignorado",
        "free_set": "✅ Grátis definido para {}!",
        "free_updated": "✅ Downloads Grátis atualizados para {}!",
        "reward_set": "✅ Recompensa definida para +{}!",
        "reward_updated": "✅ Recompensa atualizada para +{}!",
        "mode_updated": "✅ Modo: {}",
        "support_opened": "✍️ Envie mensagem/foto/vídeo/arquivo abaixo.",
        "admin_reply_mode": "✍️ Responder a {}:",
        "user_reply_mode": "✍️ Digite o acompanhamento abaixo",
        "support_closed": "🔒 Fechado",
        "drop_cancelled": "❌ Cancelado",
        "drop_no_items": "⚠️ Sem itens!",
        "drop_timer_set": "{} definido!",
        "drop_broadcasting": "🚀 Transmitindo {} itens para {}...",
        "drop_flash_text": "🚨 FLASH DROP!\nAuto-exclui em {}\nToque para reivindicar:",
        "drop_done": "✅ Transmissão feita para {}",
        "age_expired": "⏳ Expirado!",
        "age_claimed": "❌ Já reivindicado!",
        "age_verified": "Verificado!",
        "age_denied": "❌ Negado. Deve ser 18+",
        "lang_updated": "Atualizado!",
        "batch_expired": "Expirado",
        "batch_loading": "Carregando...",
        "batch_no_channel": "Nenhum canal vinculado!",
        "batch_setup_prompt": "📦 Configuração: Torne o bot admin no canal e encaminhe uma mensagem aqui",
        "batch_mode_activated": "Modo ativado!",
        "batch_change_dest": "🔄 **Alterar Canal de Destino**\nTorne o bot admin no novo canal, depois encaminhe uma mensagem aqui.",
        "join_channel_first_alert": "Entre no canal primeiro! 📢 Deve entrar!",
        "join_channel_first": "Entre no canal primeiro! 📢",
        "watch_timer_first": "⏰ Abra o link e assista ao temporizador de 20s primeiro!",
        "test_ad_verified": "✅ Anúncio de Teste Verificado! +1",
        "test_ad_verified_msg": "✅ **ANÚNCIO DE TESTE VERIFICADO!**\nRecompensa: +1 download recarregado!",
        "finish_timer_first": "⏰ Termine o temporizador de 20s primeiro!",
        "verified_added": "Verificado! +1 adicionado",
        "resume_prompt": "✅ Verificado! Recarregado +1. Retomar?",
        "refilled_download": "✅ Recarregado +1! Baixe novamente.",
        "fetching_bundle": "✅ Verificado! Buscando pacote...",
        "outdated_button": "Este botão está desatualizado. Envie seu link novamente.",
        "stopping": "Parando...",
        "stopped": "🛑 Parado",
        "resuming": "Retomando...",
        "checking_vault": "Verificando cofre e carga do servidor...",
        "server_busy": "⏳ **Servidor Ocupado**\nAtivos: {}/{}\nLivre: {}MB\nFila: #{}\nIniciará auto!",
        "simulated": "🛠 Simulado! Agora toque em Verificar e Obter +1",
        "server_unreachable": "❌ Servidor inacessível",
        "monetag_failed_twice": "Complete duas tentativas falhas de Monetag primeiro.",
        "monetag_fallback_prompt": "🌐 Monetag falhou duas vezes. Continue com Adsterra:",
        "adsterra_ready": "Fallback de Adsterra pronto",
        "finish_monetag": "📺 Termine o anúncio Monetag no Mini App, depois verifique.",
        "monetag_failed_use_adsterra": "Monetag falhou duas vezes. Use o fallback de Adsterra abaixo.",
        "ad_link_expired": "Link de anúncio expirado. Envie seu link novamente.",
        "ad_verified_added": "✅ Anúncio verificado! +{} adicionado",
        "test_ad_completed": "✅ ANÚNCIO DE TESTE VERIFICADO\nRecompensa creditada: +{} download.",
        "sponsor_viewed": "✅ Patrocinador visto! +{} adicionado",
        "refilled_send_again": "✅ Recarregado +{}! Envie seu link novamente.",
        "queued": "⏳ Na fila #{}",
        "banned": "🚫 Você está banido.",
        "no_links": "❌ Nenhum link encontrado.",
        "batch_count": "📦 Lote {} links",
        "restore_invalid_json": "❌ Falha na restauração: **{}** não é JSON válido.",
        "restore_failed": "❌ Falha na restauração: {}",
        "restore_success": "✅ **Restauração Bem-sucedida!**\nArquivo: **{}**\nRestauradas **{}** entradas.",
        "admin_edit_welcome_prompt": "✏️ Envie a nova Mensagem de Boas-vindas. Use `{bot_name}` para o nome de usuário.",
        "admin_welcome_updated": "✅ Mensagem de boas-vindas atualizada!",
        "menu_edit_welcome": "✏️ Editar Mensagem de Boas-vindas",
        "cached_instant_video": "⚡ Cache Instantâneo [{}] {} {}",
        "cached_instant_audio": "⚡ **Cache Instantâneo** `{}`",
        "cached_instant_image": "⚡ **Cache Instantâneo** `{}`",
        "auto_delete_9m": "⏳ Auto-exclui em 9 mins",
        "download_success": "✅ Download bem-sucedido!"
    },
    "id": {
        "welcome": "🚀 **SELAMAT DATANG DI MICHAELBBC VAULT - PENGUNDUH MEDIA LENGKAP!**\n\n🔥 APA YANG BISA SAYA LAKUKAN:\n🎬 VIDEO HD Tanpa Watermark!\n🎵 AUDIO MP3 192kbps!\n🖼️ GAMBAR Ekstraksi SEMUA!\n📝 SUBTITLE Otomatis!\n📦 BATCH 100+ Link!\n⚡ CACHE 1 Detik!\n💎 BRANKAS Selamanya!\n📤 UNGGAH FILE!\n🔗 FILE-KE-LINK: Buat link yang bisa dibagikan!\n\n👉 TEMPEL LINK UNTUK MEMULAI! 👇",
        "btn_video": "🎬 Video (MP4)", "btn_audio": "🎵 Audio (MP3)", "btn_image": "🖼️ Gambar", "btn_sub": "📝 Subtitle (SRT)",
        "ask_format": "👇 **KEREN! Format apa yang Anda inginkan? Pilih di bawah!**",
        "fetching": "📥 **Mengambil {} Anda... Tunggu sebentar! ⏳✨**",
        "error_generic": "❌ Ups! Gagal! 😢 Link pribadi/diblokir. Coba link publik!",
        "error_50mb": "❌ Terlalu besar! 😅 Video ini lebih dari 300MB. Coba yang lebih pendek!", 
        "error_no_img": "❌ Tidak ada gambar ditemukan! 😢 Coba link lain!",
        "images_received": "⏳ **{} Gambar diterima.**",
        "select_lang": "🌍 Pilih bahasa Anda! Pilih di bawah! 👇", 
        "lang_set": "✅ Bahasa diatur! Nikmati! 🎉✨",
        "batch_detected": "📦 **Batch Terdeteksi ({} link)**\nFormat apa?",
        "batch_dest": "📦 **Kirim ke mana?**",
        "btn_chat": "📥 Di Chat", "btn_chan": "📢 Ke Channel",
        "limit_reached": "⚠️ **Batas Tercapai!** Anda menggunakan 4 GRATIS! Tonton iklan 20d → Dapatkan +1 unduhan!",
        "refill_btn": "🔓 Buka Link & Isi Ulang +1",
        "join_btn": "📢 Gabung Channel", "check_btn": "💜 Cek Saldo",
        "limit_batch": "⚠️ **Batas Batch Tercapai pada {} dari {}**\nTonton iklan 20d → +1 unduhan untuk melanjutkan.",
        "batch_start": "📦 **Batch Dimulai:** {} **{} file**\n⏳ Memproses...",
        "batch_done": "🏁 **Selesai!** ✅ {} ❌ {}\n📥 {} file di sini.",
        "batch_done_chan": "🏁 **Selesai!** ✅ {} ❌ {}\n📢 {} file diteruskan!",
        "dl_video": "📥 Mengunduh video...", "dl_audio": "📥 Mengekstrak audio...", "dl_image": "📥 Mengekstrak gambar...", "dl_sub": "📥 Mengambil subtitle...",
        "failed_50": "❌ >300MB", "failed_blocked": "❌ Diblokir/pribadi", "failed_generic": "❌ Gagal",
        "menu_lang": "🌍 Bahasa", "menu_stats": "📊 Statistik Saya", "menu_help": "💬 Dukungan / FAQ", "menu_join": "📢 Gabung Channel",
        "menu_uploads": "🍿 Unggahan Penggemar", "menu_upload": "📤 Unggah File",
        "admin_upload_prompt": "📂 **Kotak Masuk Unggahan Penggemar**",
        "user_upload_prompt": "📤 **Unggah File**\nKirim video/gambar/file ke Admin. Batas 5/24jam.",
        "upload_success_user": "✅ Terkirim ke Admin!",
        "upload_limit_reached": "⚠️ Batas unggahan 5/24jam tercapai.",
        "no_uploads": "📭 Belum ada unggahan.",
        "stats_msg": "📊 **Statistik Anda:**\n• Sisa Unduhan: {}\n• Sisa Batch: {}",
        "change_channel_prompt": "🔄 **Ubah Channel Batch**\n1. Pastikan saya adalah admin di channel baru.\n2. Teruskan pesan apa pun dari channel tersebut ke sini.",
        "disk_config_prompt": "💾 **Konfigurasi Disk**\nMin disk bebas saat ini: **{}MB**\nUntuk mengubah: `/setdisk <nilai>`",
        "mtproto_config_prompt": "⚡ **Konfigurasi MTProto**\nMax unggah saat ini: **{}MB**\nUntuk mengubah: `/setmtproto <nilai>`",
        "free_panel_prompt": "📦 UNDUHAN GRATIS\nGratis saat ini per hari: {}",
        "reward_panel_prompt": "🎁 PANEL HADIAH\nSaat ini: +{} unduhan per iklan 20d",
        "ad_panel_prompt": "⚙️ Panel Iklan\nSaat ini: {}",
        "password_saved": "🔐 Kata sandi disimpan.",
        "password_too_long": "Kata sandi harus 64 karakter atau kurang.",
        "file_to_link_prompt": "🔗 **File-ke-Link**\nKirim file yang ingin Anda bagikan.",
        "link_invalid_expired": "❌ Link ini tidak valid atau kedaluwarsa.",
        "link_limit_reached": "⛔ Link ini mencapai batas penggunaan.",
        "link_password_protected": "🔐 Link ini dilindungi kata sandi. Kirim kata sandi.",
        "files_sent": "✅ File Anda telah dikirim.",
        "file_added": "📥 File #{} ditambahkan. Kirim lebih banyak, atau ketuk Buat Link.",
        "fl_cancelled": "File-ke-Link dibatalkan",
        "fl_start_again": "Mulai File-ke-Link lagi dengan /filetolink",
        "fl_choose_expiry": "Pilih kedaluwarsa link:",
        "fl_expiry_updated": "Kedaluwarsa diperbarui",
        "fl_choose_max_uses": "Pilih max pengiriman berhasil:",
        "fl_uses_updated": "Batas penggunaan diperbarui",
        "fl_set_password": "Kirim kata sandi, atau /clearpassword untuk menghapus.",
        "fl_link_created": "Link dibuat",
        "fl_link_ready": "🔗 Link Anda siap:\n{}\nFile: {}\nBiaya: 1 unduhan harian gratis",
        "fl_daily_limit": "Batas harian gratis tercapai. Tonton iklan untuk mendapatkan lebih banyak.",
        "fl_ad_busy": "⚠️ Server iklan sibuk.",
        "admin_skipped": "✅ Dilewati!",
        "admin_bypassed": "✅ Dilewati",
        "free_set": "✅ Gratis diatur ke {}!",
        "free_updated": "✅ Unduhan Gratis diperbarui ke {}!",
        "reward_set": "✅ Hadiah diatur ke +{}!",
        "reward_updated": "✅ Hadiah diperbarui ke +{}!",
        "mode_updated": "✅ Mode: {}",
        "support_opened": "✍️ Kirim pesan/foto/video/file di bawah.",
        "admin_reply_mode": "✍️ Balas ke {}:",
        "user_reply_mode": "✍️ Ketik tindak lanjut di bawah",
        "support_closed": "🔒 Ditutup",
        "drop_cancelled": "❌ Dibatalkan",
        "drop_no_items": "⚠️ Tidak ada item!",
        "drop_timer_set": "{} diatur!",
        "drop_broadcasting": "🚀 Menyiarakan {} item ke {}...",
        "drop_flash_text": "🚨 FLASH DROP!\nHapus otomatis dalam {}\nKetuk untuk klaim:",
        "drop_done": "✅ Siaran selesai ke {}",
        "age_expired": "⏳ Kedaluwarsa!",
        "age_claimed": "❌ Sudah diklaim!",
        "age_verified": "Terverifikasi!",
        "age_denied": "❌ Ditolak. Harus 18+",
        "lang_updated": "Diperbarui!",
        "batch_expired": "Kedaluwarsa",
        "batch_loading": "Memuat...",
        "batch_no_channel": "Tidak ada channel yang ditautkan!",
        "batch_setup_prompt": "📦 Pengaturan: Jadikan bot admin di channel dan teruskan pesan ke sini",
        "batch_mode_activated": "Mode diaktifkan!",
        "batch_change_dest": "🔄 **Ubah Channel Tujuan**\nJadikan bot admin di channel baru, lalu teruskan pesan ke sini.",
        "join_channel_first_alert": "Gabung channel dulu! 📢 Wajib gabung!",
        "join_channel_first": "Gabung channel dulu! 📢",
        "watch_timer_first": "⏰ Buka link dan tonton timer 20d dulu!",
        "test_ad_verified": "✅ Iklan Uji Terverifikasi! +1",
        "test_ad_verified_msg": "✅ **IKLAN UJI TERVERIFIKASI!**\nHadiah: +1 unduhan diisi ulang!",
        "finish_timer_first": "⏰ Selesaikan timer 20d dulu!",
        "verified_added": "Terverifikasi! +1 ditambahkan",
        "resume_prompt": "✅ Terverifikasi! Diisi ulang +1. Lanjutkan?",
        "refilled_download": "✅ Diisi ulang +1! Unduh lagi.",
        "fetching_bundle": "✅ Terverifikasi! Mengambil paket...",
        "outdated_button": "Tombol ini kedaluwarsa. Kirim link Anda lagi.",
        "stopping": "Menghentikan...",
        "stopped": "🛑 Berhenti",
        "resuming": "Melanjutkan...",
        "checking_vault": "Memeriksa brankas & beban server...",
        "server_busy": "⏳ **Server Sibuk**\nAktif: {}/{}\nBebas: {}MB\nAntrian: #{}\nAkan mulai otomatis!",
        "simulated": "🛠 Disimulasikan! Sekarang ketuk Periksa & Dapatkan +1",
        "server_unreachable": "❌ Server tidak dapat dijangkau",
        "monetag_failed_twice": "Selesaikan dua upaya Monetag yang gagal terlebih dahulu.",
        "monetag_fallback_prompt": "🌐 Monetag gagal dua kali. Lanjutkan dengan Adsterra:",
        "adsterra_ready": "Fallback Adsterra siap",
        "finish_monetag": "📺 Selesaikan iklan Monetag di Mini App, lalu periksa lagi.",
        "monetag_failed_use_adsterra": "Monetag gagal dua kali. Gunakan fallback Adsterra di bawah.",
        "ad_link_expired": "Link iklan kedaluwarsa. Kirim link Anda lagi.",
        "ad_verified_added": "✅ Iklan terverifikasi! +{} ditambahkan",
        "test_ad_completed": "✅ IKLAN UJI TERVERIFIKASI\nHadiah dikreditkan: +{} unduhan.",
        "sponsor_viewed": "✅ Sponsor dilihat! +{} ditambahkan",
        "refilled_send_again": "✅ Diisi ulang +{}! Kirim link Anda lagi.",
        "queued": "⏳ Dalam antrian #{}",
        "banned": "🚫 Anda dibanned.",
        "no_links": "❌ Tidak ada link ditemukan.",
        "batch_count": "📦 Batch {} link",
        "restore_invalid_json": "❌ Gagal memulihkan: **{}** bukan JSON yang valid.",
        "restore_failed": "❌ Gagal memulihkan: {}",
        "restore_success": "✅ **Pemulihan Berhasil!**\nFile: **{}**\nDipulihkan **{}** entri.",
        "admin_edit_welcome_prompt": "✏️ Kirim Pesan Selamat Datang baru. Gunakan `{bot_name}` untuk username bot.",
        "admin_welcome_updated": "✅ Pesan selamat datang diperbarui!",
        "menu_edit_welcome": "✏️ Edit Pesan Selamat Datang",
        "cached_instant_video": "⚡ Cache Instan [{}] {} {}",
        "cached_instant_audio": "⚡ **Cache Instan** `{}`",
        "cached_instant_image": "⚡ **Cache Instan** `{}`",
        "auto_delete_9m": "⏳ Hapus otomatis dalam 9 menit",
        "download_success": "✅ Unduhan berhasil!"
    },
    "fr": {
        "welcome": "🚀 **BIENVENUE SUR MICHAELBBC VAULT - TÉLÉCHARGEUR DE MÉDIAS COMPLET!**\n\n🔥 CE QUE JE PEUX FAIRE:\n🎬 VIDÉOS HD Sans Filigrane!\n🎵 AUDIO MP3 192kbps!\n🖼️ IMAGES Extraction TOTALE!\n📝 SOUS-TITRES Auto!\n📦 LOTS 100+ Liens!\n⚡ CACHE 1 Sec!\n💎 COFFRE Pour Toujours!\n📤 TÉLÉVERSER DES FICHIERS!\n🔗 FICHIER-VERS-LIEN: Créez des liens partageables!\n\n👉 COLLEZ UN LIEN POUR COMMENCER! 👇",
        "btn_video": "🎬 Vidéo (MP4)", "btn_audio": "🎵 Audio (MP3)", "btn_image": "🖼️ Images", "btn_sub": "📝 Sous-titres (SRT)",
        "ask_format": "👇 **GÉNIAL! Quel format voulez-vous? Choisissez ci-dessous!**",
        "fetching": "📥 **Récupération de votre {}... Patientez! ⏳✨**",
        "error_generic": "❌ Oups! Échec! 😢 Lien privé/bloqué. Essayez un lien public!",
        "error_50mb": "❌ Trop grand! 😅 Cette vidéo dépasse 300 Mo. Essayez une plus courte!", 
        "error_no_img": "❌ Aucune image trouvée! 😢 Essayez un autre lien!",
        "images_received": "⏳ **{} Images reçues.**",
        "select_lang": "🌍 Sélectionnez votre langue! Choisissez ci-dessous! 👇", 
        "lang_set": "✅ Langue définie! Profitez-en! 🎉✨",
        "batch_detected": "📦 **Lot Détecté ({} liens)**\nQuel format?",
        "batch_dest": "📦 **Où envoyer?**",
        "btn_chat": "📥 Dans le Chat", "btn_chan": "📢 Vers le Canal",
        "limit_reached": "⚠️ **Limite Atteinte!** Vous avez utilisé 4 GRATUITS! Regardez une pub de 20s → Obtenez +1 téléchargement!",
        "refill_btn": "🔓 Ouvrir le Lien et Recharger +1",
        "join_btn": "📢 Rejoindre le Canal", "check_btn": "💜 Vérifier le Solde",
        "limit_batch": "⚠️ **Limite du Lot Atteinte à {} sur {}**\nRegardez une pub de 20s → +1 téléchargement pour continuer.",
        "batch_start": "📦 **Lot Démarré:** {} **{} fichiers**\n⏳ Traitement...",
        "batch_done": "🏁 **Terminé!** ✅ {} ❌ {}\n📥 {} fichiers ici.",
        "batch_done_chan": "🏁 **Terminé!** ✅ {} ❌ {}\n📢 {} fichiers transférés!",
        "dl_video": "📥 Téléchargement de la vidéo...", "dl_audio": "📥 Extraction de l'audio...", "dl_image": "📥 Extraction des images...", "dl_sub": "📥 Récupération des sous-titres...",
        "failed_50": "❌ >300MB", "failed_blocked": "❌ Bloqué/privé", "failed_generic": "❌ Échec",
        "menu_lang": "🌍 Langue", "menu_stats": "📊 Mes Statistiques", "menu_help": "💬 Support / FAQ", "menu_join": "📢 Rejoindre le Canal",
        "menu_uploads": "🍿 Téléversements des Fans", "menu_upload": "📤 Téléverser un Fichier",
        "admin_upload_prompt": "📂 **Boîte de Réception des Téléversements des Fans**",
        "user_upload_prompt": "📤 **Téléverser un Fichier**\nEnvoyez vidéo/image/fichier à l'Admin. Limite 5/24h.",
        "upload_success_user": "✅ Envoyé à l'Admin!",
        "upload_limit_reached": "⚠️ Limite de téléversement 5/24h atteinte.",
        "no_uploads": "📭 Aucun téléversement pour le moment.",
        "stats_msg": "📊 **Vos Statistiques:**\n• Téléchargements Restants: {}\n• Lots Restants: {}",
        "change_channel_prompt": "🔄 **Changer de Canal pour les Lots**\n1. Assurez-vous que je suis admin dans le nouveau canal.\n2. Transférez n'importe quel message de ce canal ici.",
        "disk_config_prompt": "💾 **Config du Disque**\nMin disque libre actuel: **{} Mo**\nPour changer: `/setdisk <valeur>`",
        "mtproto_config_prompt": "⚡ **Config MTProto**\nMax téléversement actuel: **{} Mo**\nPour changer: `/setmtproto <valeur>`",
        "free_panel_prompt": "📦 TÉLÉCHARGEMENTS GRATUITS\nGratuits actuels par jour: {}",
        "reward_panel_prompt": "🎁 PANNEAU DE RÉCOMPENSES\nActuel: +{} téléchargement par pub de 20s",
        "ad_panel_prompt": "⚙️ Panneau des Pubs\nActuel: {}",
        "password_saved": "🔐 Mot de passe enregistré.",
        "password_too_long": "Le mot de passe doit faire 64 caractères ou moins.",
        "file_to_link_prompt": "🔗 **Fichier-vers-Lien**\nEnvoyez le(s) fichier(s) que vous souhaitez partager.",
        "link_invalid_expired": "❌ Ce lien est invalide ou a expiré.",
        "link_limit_reached": "⛔ Ce lien a atteint sa limite d'utilisation.",
        "link_password_protected": "🔐 Ce lien est protégé par mot de passe. Envoyez le mot de passe.",
        "files_sent": "✅ Vos fichiers ont été envoyés.",
        "file_added": "📥 Fichier #{} ajouté. Envoyez-en plus ou appuyez sur Créer un Lien.",
        "fl_cancelled": "Fichier-vers-Lien annulé",
        "fl_start_again": "Recommencez Fichier-vers-Lien avec /filetolink",
        "fl_choose_expiry": "Choisissez l'expiration du lien:",
        "fl_expiry_updated": "Expiration mise à jour",
        "fl_choose_max_uses": "Choisissez le max de livraisons réussies:",
        "fl_uses_updated": "Limite d'utilisation mise à jour",
        "fl_set_password": "Envoyez un mot de passe, ou /clearpassword pour supprimer.",
        "fl_link_created": "Lien créé",
        "fl_link_ready": "🔗 Votre lien est prêt:\n{}\nFichiers: {}\nCoût: 1 téléchargement quotidien gratuit",
        "fl_daily_limit": "Limite quotidienne gratuite atteinte. Regardez une pub pour en gagner plus.",
        "fl_ad_busy": "⚠️ Serveur de publicités occupé.",
        "admin_skipped": "✅ Ignoré!",
        "admin_bypassed": "✅ Contourné",
        "free_set": "✅ Gratuit défini à {}!",
        "free_updated": "✅ Téléchargements Gratuits mis à jour à {}!",
        "reward_set": "✅ Récompense définie à +{}!",
        "reward_updated": "✅ Récompense mise à jour à +{}!",
        "mode_updated": "✅ Mode: {}",
        "support_opened": "✍️ Envoyez message/photo/vidéo/fichier ci-dessous.",
        "admin_reply_mode": "✍️ Répondre à {}:",
        "user_reply_mode": "✍️ Tapez le suivi ci-dessous",
        "support_closed": "🔒 Fermé",
        "drop_cancelled": "❌ Annulé",
        "drop_no_items": "⚠️ Aucun élément!",
        "drop_timer_set": "{} défini!",
        "drop_broadcasting": "🚀 Diffusion de {} éléments à {}...",
        "drop_flash_text": "🚨 FLASH DROP!\nAuto-suppression dans {}\nAppuyez pour réclamer:",
        "drop_done": "✅ Diffusion terminée pour {}",
        "age_expired": "⏳ Expiré!",
        "age_claimed": "❌ Déjà réclamé!",
        "age_verified": "Vérifié!",
        "age_denied": "❌ Refusé. Doit être 18+",
        "lang_updated": "Mis à jour!",
        "batch_expired": "Expiré",
        "batch_loading": "Chargement...",
        "batch_no_channel": "Aucun canal lié!",
        "batch_setup_prompt": "📦 Configuration: Rendez le bot admin dans le canal et transférez un message ici",
        "batch_mode_activated": "Mode activé!",
        "batch_change_dest": "🔄 **Changer de Canal de Destination**\nRendez le bot admin dans le nouveau canal, puis transférez un message ici.",
        "join_channel_first_alert": "Rejoignez le canal d'abord! 📢 Obligatoire!",
        "join_channel_first": "Rejoignez le canal d'abord! 📢",
        "watch_timer_first": "⏰ Ouvrez le lien et regardez le minuteur de 20s d'abord!",
        "test_ad_verified": "✅ Pub de Test Vérifiée! +1",
        "test_ad_verified_msg": "✅ **PUB DE TEST VÉRIFIÉE!**\nRécompense: +1 téléchargement rechargé!",
        "finish_timer_first": "⏰ Terminez le minuteur de 20s d'abord!",
        "verified_added": "Vérifié! +1 ajouté",
        "resume_prompt": "✅ Vérifié! Rechargé +1. Reprendre?",
        "refilled_download": "✅ Rechargé +1! Téléchargez à nouveau.",
        "fetching_bundle": "✅ Vérifié! Récupération du paquet...",
        "outdated_button": "Ce bouton est obsolète. Envoyez votre lien à nouveau.",
        "stopping": "Arrêt...",
        "stopped": "🛑 Arrêté",
        "resuming": "Reprise...",
        "checking_vault": "Vérification du coffre et de la charge du serveur...",
        "server_busy": "⏳ **Serveur Occupé**\nActifs: {}/{}\nLibre: {} Mo\nFile d'attente: #{}\nDémarrage auto!",
        "simulated": "🛠 Simulé! Appuyez maintenant sur Vérifier et Obtenir +1",
        "server_unreachable": "❌ Serveur injoignable",
        "monetag_failed_twice": "Terminez d'abord deux tentatives Monetag échouées.",
        "monetag_fallback_prompt": "🌐 Monetag a échoué deux fois. Continuez avec Adsterra:",
        "adsterra_ready": "Solution de repli Adsterra prête",
        "finish_monetag": "📺 Terminez la pub Monetag dans la Mini App, puis vérifiez à nouveau.",
        "monetag_failed_use_adsterra": "Monetag a échoué deux fois. Utilisez la solution de repli Adsterra ci-dessous.",
        "ad_link_expired": "Lien publicitaire expiré. Envoyez votre lien à nouveau.",
        "ad_verified_added": "✅ Pub vérifiée! +{} ajouté",
        "test_ad_completed": "✅ PUB DE TEST VÉRIFIÉE\nRécompense créditée: +{} téléchargement.",
        "sponsor_viewed": "✅ Sponsor vu! +{} ajouté",
        "refilled_send_again": "✅ Rechargé +{}! Envoyez votre lien à nouveau.",
        "queued": "⏳ En file d'attente #{}",
        "banned": "🚫 Vous êtes banni.",
        "no_links": "❌ Aucun lien trouvé.",
        "batch_count": "📦 Lot {} liens",
        "restore_invalid_json": "❌ Échec de la restauration: **{}** n'est pas un JSON valide.",
        "restore_failed": "❌ Échec de la restauration: {}",
        "restore_success": "✅ **Restauration Réussie!**\nFichier: **{}**\nRestaurées **{}** entrées.",
        "admin_edit_welcome_prompt": "✏️ Envoyez le nouveau Message de Bienvenue. Utilisez `{bot_name}` pour le nom d'utilisateur.",
        "admin_welcome_updated": "✅ Message de bienvenue mis à jour!",
        "menu_edit_welcome": "✏️ Modifier le Message de Bienvenue",
        "cached_instant_video": "⚡ Cache Instantané [{}] {} {}",
        "cached_instant_audio": "⚡ **Cache Instantané** `{}`",
        "cached_instant_image": "⚡ **Cache Instantané** `{}`",
        "auto_delete_9m": "⏳ Auto-suppression dans 9 mins",
        "download_success": "✅ Téléchargement réussi !"
    },
    "tr": {
        "welcome": "🚀 **MICHAELBBC VAULT'A HOŞGELDİNİZ - TAM MEDYA İNDİRİCİ!**\n\n🔥 NE YAPABİLİRİM:\n🎬 VİDEOLAR HD Filigransız!\n🎵 SES MP3 192kbps!\n🖼️ GÖRSELLER Tam Çekim!\n📝 ALTYAZILAR Oto!\n📦 TOPLU 100+ Bağlantı!\n⚡ ÖNBELLEK 1 Sn!\n💎 KASA Sonsuza Kadar!\n📤 DOSYA YÜKLE!\n🔗 DOSYADAN-LİNKE: Paylaşılabilir bağlantılar oluşturun!\n\n👉 BAŞLAMAK İÇİN BAĞLANTI YAPIŞTIRIN! 👇",
        "btn_video": "🎬 Video (MP4)", "btn_audio": "🎵 Ses (MP3)", "btn_image": "🖼️ Görseller", "btn_sub": "📝 Altyazılar (SRT)",
        "ask_format": "👇 **HARİKA! Hangi formatı istiyorsunuz? Aşağıdan seçin!**",
        "fetching": "📥 **{} getiriliyor... Bekleyin! ⏳✨**",
        "error_generic": "❌ Oops! Başarısız! 😢 Bağlantı özel/engelli. Halka açık bir bağlantı deneyin!",
        "error_50mb": "❌ Çok büyük! 😅 Bu video 300MB'ı aşıyor. Daha kısa bir tane deneyin!", 
        "error_no_img": "❌ Görsel bulunamadı! 😢 Başka bir bağlantı deneyin!",
        "images_received": "⏳ **{} Görsel alındı.**",
        "select_lang": "🌍 Dilinizi seçin! Aşağıdan seçin! 👇", 
        "lang_set": "✅ Dil ayarlandı! Keyfini çıkarın! 🎉✨",
        "batch_detected": "📦 **Toplu İşlem Algılandı ({} bağlantı)**\nHangi format?",
        "batch_dest": "📦 **Nereye gönderilsin?**",
        "btn_chat": "📥 Sohbette", "btn_chan": "📢 Kanala",
        "limit_reached": "⚠️ **Limit Aşıldı!** 4 ÜCRETSİZ kullandınız! 20 sn reklam izleyin → +1 indirme kazanın!",
        "refill_btn": "🔓 Bağlantıyı Aç ve +1 Doldur",
        "join_btn": "📢 Kanala Katıl", "check_btn": "💜 Bakiyeyi Kontrol Et",
        "limit_batch": "⚠️ **Toplu İşlem Limiti {}/{}'de Aşıldı**\n20 sn reklam izleyin → devam etmek için +1 indirme.",
        "batch_start": "📦 **Toplu İşlem Başladı:** {} **{} dosya**\n⏳ İşleniyor...",
        "batch_done": "🏁 **Bitti!** ✅ {} ❌ {}\n📥 Burada {} dosya var.",
        "batch_done_chan": "🏁 **Bitti!** ✅ {} ❌ {}\n📢 {} dosya iletildi!",
        "dl_video": "📥 Video indiriliyor...", "dl_audio": "📥 Ses çıkarılıyor...", "dl_image": "📥 Görseller çekiliyor...", "dl_sub": "📥 Altyazılar getiriliyor...",
        "failed_50": "❌ >300MB", "failed_blocked": "❌ Engelli/özel", "failed_generic": "❌ Başarısız",
        "menu_lang": "🌍 Dil", "menu_stats": "📊 İstatistiklerim", "menu_help": "💬 Destek / SSS", "menu_join": "📢 Kanala Katıl",
        "menu_uploads": "🍿 Hayran Yüklemeleri", "menu_upload": "📤 Dosya Yükle",
        "admin_upload_prompt": "📂 **Hayran Yüklemeleri Gelen Kutusu**",
        "user_upload_prompt": "📤 **Dosya Yükle**\nYöneticiye video/görsel/dosya gönderin. Limit 5/24s.",
        "upload_success_user": "✅ Yöneticiye gönderildi!",
        "upload_limit_reached": "⚠️ 5/24s yükleme limitine ulaşıldı.",
        "no_uploads": "📭 Henüz yükleme yok.",
        "stats_msg": "📊 **İstatistikleriniz:**\n• Kalan İndirme: {}\n• Kalan Toplu İşlem: {}",
        "change_channel_prompt": "🔄 **Toplu İşlem Kanalını Değiştir**\n1. Yeni kanalda yönetici olduğumdan emin olun.\n2. O kanaldan herhangi bir mesajı buraya iletin.",
        "disk_config_prompt": "💾 **Disk Yapılandırması**\nMevcut min boş disk: **{}MB**\nDeğiştirmek için: `/setdisk <değer>`",
        "mtproto_config_prompt": "⚡ **MTProto Yapılandırması**\nMevcut max yükleme: **{}MB**\nDeğiştirmek için: `/setmtproto <değer>`",
        "free_panel_prompt": "📦 ÜCRETSİZ İNDİRMELER\nGünlük mevcut ücretsiz: {}",
        "reward_panel_prompt": "🎁 ÖDÜL PANELİ\nMevcut: 20 sn reklam başına +{} indirme",
        "ad_panel_prompt": "⚙️ Reklam Paneli\nMevcut: {}",
        "password_saved": "🔐 Şifre kaydedildi.",
        "password_too_long": "Şifre 64 karakter veya daha az olmalıdır.",
        "file_to_link_prompt": "🔗 **Dosyadan-Link**\nPaylaşmak istediğiniz dosya(ları) gönderin.",
        "link_invalid_expired": "❌ Bu bağlantı geçersiz veya süresi dolmuş.",
        "link_limit_reached": "⛔ Bu bağlantı kullanım limitine ulaştı.",
        "link_password_protected": "🔐 Bu bağlantı şifre korumalıdır. Şifreyi gönderin.",
        "files_sent": "✅ Dosyalarınız gönderildi.",
        "file_added": "📥 Dosya #{} eklendi. Daha fazla gönderin veya Bağlantı Oluştur'a dokunun.",
        "fl_cancelled": "Dosyadan-Link iptal edildi",
        "fl_start_again": "/filetolink ile Dosyadan-Link'i yeniden başlatın",
        "fl_choose_expiry": "Bağlantı sona erme süresini seçin:",
        "fl_expiry_updated": "Sona erme güncellendi",
        "fl_choose_max_uses": "Maksimum başarılı teslimat sayısını seçin:",
        "fl_uses_updated": "Kullanım limiti güncellendi",
        "fl_set_password": "Bir şifre gönderin veya kaldırmak için /clearpassword gönderin.",
        "fl_link_created": "Bağlantı oluşturuldu",
        "fl_link_ready": "🔗 Bağlantınız hazır:\n{}\nDosyalar: {}\nMaliyet: 1 ücretsiz günlük indirme",
        "fl_daily_limit": "Günlük ücretsiz limite ulaşıldı. Daha fazlasını kazanmak için reklam izleyin.",
        "fl_ad_busy": "⚠️ Reklam sunucusu meşgul.",
        "admin_skipped": "✅ Atlandı!",
        "admin_bypassed": "✅ Atlatıldı",
        "free_set": "✅ Ücretsiz {} olarak ayarlandı!",
        "free_updated": "✅ Ücretsiz İndirmeler {} olarak güncellendi!",
        "reward_set": "✅ Ödül +{} olarak ayarlandı!",
        "reward_updated": "✅ Ödül +{} olarak güncellendi!",
        "mode_updated": "✅ Mod: {}",
        "support_opened": "✍️ Aşağıya mesaj/fotoğraf/video/dosya gönderin.",
        "admin_reply_mode": "✍️ {} kişisine yanıt ver:",
        "user_reply_mode": "✍️ Aşağıya takip mesajı yazın",
        "support_closed": "🔒 Kapatıldı",
        "drop_cancelled": "❌ İptal edildi",
        "drop_no_items": "⚠️ Öğe yok!",
        "drop_timer_set": "{} ayarlandı!",
        "drop_broadcasting": "🚀 {} öğe {} kişisine yayınlanıyor...",
        "drop_flash_text": "🚨 FLASH DROP!\n{} içinde otomatik silinir\nTalep etmek için dokunun:",
        "drop_done": "✅ {} kişisine yayın tamamlandı",
        "age_expired": "⏳ Süresi doldu!",
        "age_claimed": "❌ Zaten talep edildi!",
        "age_verified": "Doğrulandı!",
        "age_denied": "❌ Reddedildi. 18+ olmalı",
        "lang_updated": "Güncellendi!",
        "batch_expired": "Süresi doldu",
        "batch_loading": "Yükleniyor...",
        "batch_no_channel": "Bağlı kanal yok!",
        "batch_setup_prompt": "📦 Kurulum: Botu kanalda yönetici yapın ve buraya bir mesaj iletin",
        "batch_mode_activated": "Mod etkinleştirildi!",
        "batch_change_dest": "🔄 **Hedef Kanalı Değiştir**\nBotu yeni kanalda yönetici yapın, ardından buraya bir mesaj iletin.",
        "join_channel_first_alert": "Önce kanala katılın! 📢 Katılmalısınız!",
        "join_channel_first": "Önce kanala katılın! 📢",
        "watch_timer_first": "⏰ Önce bağlantıyı açın ve 20 sn'lik zamanlayıcıyı izleyin!",
        "test_ad_verified": "✅ Test Reklamı Doğrulandı! +1",
        "test_ad_verified_msg": "✅ **TEST REKLAMI DOĞRULANDI!**\nÖdül: +1 indirme dolduruldu!",
        "finish_timer_first": "⏰ Önce 20 sn'lik zamanlayıcıyı tamamlayın!",
        "verified_added": "Doğrulandı! +1 eklendi",
        "resume_prompt": "✅ Doğrulandı! +1 dolduruldu. Devam edilsin mi?",
        "refilled_download": "✅ +1 dolduruldu! Tekrar indirin.",
        "fetching_bundle": "✅ Doğrulandı! Paket getiriliyor...",
        "outdated_button": "Bu düğme güncel değil. Bağlantınızı tekrar gönderin.",
        "stopping": "Durduruluyor...",
        "stopped": "🛑 Durduruldu",
        "resuming": "Devam ediliyor...",
        "checking_vault": "Kasa ve sunucu yükü kontrol ediliyor...",
        "server_busy": "⏳ **Sunucu Meşgul**\nAktif: {}/{}\nBoş: {}MB\nKuyruk: #{}\nOtomatik başlayacak!",
        "simulated": "🛠 Simüle edildi! Şimdi Kontrol Et ve +1 Al'a dokunun",
        "server_unreachable": "❌ Sunucuya ulaşılamıyor",
        "monetag_failed_twice": "Önce iki başarısız Monetag denemesini tamamlayın.",
        "monetag_fallback_prompt": "🌐 Monetag iki kez başarısız oldu. Adsterra ile devam edin:",
        "adsterra_ready": "Adsterra yedeklemesi hazır",
        "finish_monetag": "📺 Mini Uygulama'da Monetag reklamını tamamlayın, sonra tekrar kontrol edin.",
        "monetag_failed_use_adsterra": "Monetag iki kez başarısız oldu. Aşağıdaki Adsterra yedeklemesini kullanın.",
        "ad_link_expired": "Reklam bağlantısının süresi doldu. Bağlantınızı tekrar gönderin.",
        "ad_verified_added": "✅ Reklam doğrulandı! +{} eklendi",
        "test_ad_completed": "✅ TEST REKLAMI DOĞRULANDI\nÖdül yatırıldı: +{} indirme.",
        "sponsor_viewed": "✅ Sponsor görüntülendi! +{} eklendi",
        "refilled_send_again": "✅ +{} dolduruldu! Bağlantınızı tekrar gönderin.",
        "queued": "⏳ Kuyrukta #{}",
        "banned": "🚫 Yasaklandınız.",
        "no_links": "❌ Bağlantı bulunamadı.",
        "batch_count": "📦 Toplu {} bağlantı",
        "restore_invalid_json": "❌ Geri yükleme başarısız: **{}** geçerli bir JSON değil.",
        "restore_failed": "❌ Geri yükleme başarısız: {}",
        "restore_success": "✅ **Geri Yükleme Başarılı!**\nDosya: **{}**\n**{}** girdi geri yüklendi.",
        "admin_edit_welcome_prompt": "✏️ Yeni Karşılama Mesajını gönderin. Bot kullanıcı adı için `{bot_name}` kullanın.",
        "admin_welcome_updated": "✅ Karşılama mesajı güncellendi!",
        "menu_edit_welcome": "✏️ Karşılama Mesajını Düzenle",
        "cached_instant_video": "⚡ Anında Önbellek [{}] {} {}",
        "cached_instant_audio": "⚡ **Anında Önbellek** `{}`",
        "cached_instant_image": "⚡ **Anında Önbellek** `{}`",
        "auto_delete_9m": "⏳ 9 dakikada otomatik silinir",
        "download_success": "✅ İndirme başarılı!"
    },
    "de": {
        "welcome": "🚀 **WILLKOMMEN IM MICHAELBBC VAULT - ALL-IN-ONE MEDIA DOWNLOADER!**\n\n🔥 WAS ICH KANN:\n🎬 VIDEOS HD Ohne Wasserzeichen!\n🎵 AUDIO MP3 192kbps!\n🖼️ BILDER Komplett Extrahiert!\n📝 UNTERTITEL Auto!\n📦 STAPEL 100+ Links!\n⚡ CACHE 1 Sek!\n💎 TRESOR Für Immer!\n📤 DATEIEN HOCHLADEN!\n🔗 DATEI-ZU-LINK: Erstelle teilbare Links!\n\n👉 FÜGE EINEN LINK EIN, UM ZU STARTEN! 👇",
        "btn_video": "🎬 Video (MP4)", "btn_audio": "🎵 Audio (MP3)", "btn_image": "🖼️ Bilder", "btn_sub": "📝 Untertitel (SRT)",
        "ask_format": "👇 **TOLL! Welches Format möchtest du? Wähle unten!**",
        "fetching": "📥 **Dein {} wird abgerufen... Warte kurz! ⏳✨**",
        "error_generic": "❌ Oops! Fehlgeschlagen! 😢 Link privat/gesperrt. Versuche einen öffentlichen Link!",
        "error_50mb": "❌ Zu groß! 😅 Dieses Video ist über 300MB. Versuche ein kürzeres!", 
        "error_no_img": "❌ Keine Bilder gefunden! 😢 Versuche einen anderen Link!",
        "images_received": "⏳ **{} Bilder erhalten.**",
        "select_lang": "🌍 Wähle deine Sprache! Wähle unten! 👇", 
        "lang_set": "✅ Sprache eingestellt! Viel Spaß! 🎉✨",
        "batch_detected": "📦 **Stapel erkannt ({} Links)**\nWelches Format?",
        "batch_dest": "📦 **Wohin senden?**",
        "btn_chat": "📥 Im Chat", "btn_chan": "📢 An Kanal",
        "limit_reached": "⚠️ **Limit erreicht!** Du hast 4 KOSTENLOSE genutzt! Schau 20s Werbung → Erhalte +1 Download!",
        "refill_btn": "🔓 Link öffnen & +1 auffüllen",
        "join_btn": "📢 Kanal beitreten", "check_btn": "💜 Guthaben prüfen",
        "limit_batch": "⚠️ **Stapel-Limit bei {} von {} erreicht**\nSchau 20s Werbung → +1 Download um fortzufahren.",
        "batch_start": "📦 **Stapel gestartet:** {} **{} Dateien**\n⏳ Wird verarbeitet...",
        "batch_done": "🏁 **Fertig!** ✅ {} ❌ {}\n📥 {} Dateien hier.",
        "batch_done_chan": "🏁 **Fertig!** ✅ {} ❌ {}\n📢 {} Dateien weitergeleitet!",
        "dl_video": "📥 Video wird heruntergeladen...", "dl_audio": "📥 Audio wird extrahiert...", "dl_image": "📥 Bilder werden extrahiert...", "dl_sub": "📥 Untertitel werden abgerufen...",
        "failed_50": "❌ >300MB", "failed_blocked": "❌ Gesperrt/privat", "failed_generic": "❌ Fehlgeschlagen",
        "menu_lang": "🌍 Sprache", "menu_stats": "📊 Meine Statistiken", "menu_help": "💬 Support / FAQ", "menu_join": "📢 Kanal beitreten",
        "menu_uploads": "🍿 Fan-Uploads", "menu_upload": "📤 Datei hochladen",
        "admin_upload_prompt": "📂 **Fan-Uploads Posteingang**",
        "user_upload_prompt": "📤 **Datei hochladen**\nSende Video/Bild/Datei an Admin. Limit 5/24h.",
        "upload_success_user": "✅ An Admin gesendet!",
        "upload_limit_reached": "⚠️ Upload-Limit 5/24h erreicht.",
        "no_uploads": "📭 Noch keine Uploads.",
        "stats_msg": "📊 **Deine Statistiken:**\n• Verbleibende Downloads: {}\n• Verbleibende Stapel: {}",
        "change_channel_prompt": "🔄 **Stapel-Kanal ändern**\n1. Stelle sicher, dass ich im neuen Kanal Admin bin.\n2. Leite eine beliebige Nachricht aus diesem Kanal hierher weiter.",
        "disk_config_prompt": "💾 **Speicher-Konfiguration**\nAktueller min. freier Speicher: **{}MB**\nZum Ändern: `/setdisk <wert>`",
        "mtproto_config_prompt": "⚡ **MTProto-Konfiguration**\nAktueller max. Upload: **{}MB**\nZum Ändern: `/setmtproto <wert>`",
        "free_panel_prompt": "📦 KOSTENLOSE DOWNLOADS\nAktuell kostenlos pro Tag: {}",
        "reward_panel_prompt": "🎁 BELOHNUNGS-PANEL\nAktuell: +{} Download pro 20s Werbung",
        "ad_panel_prompt": "⚙️ Werbe-Panel\nAktuell: {}",
        "password_saved": "🔐 Passwort gespeichert.",
        "password_too_long": "Passwort muss 64 Zeichen oder weniger sein.",
        "file_to_link_prompt": "🔗 **Datei-zu-Link**\nSende die Datei(en), die du teilen möchtest.",
        "link_invalid_expired": "❌ Dieser Link ist ungültig oder abgelaufen.",
        "link_limit_reached": "⛔ Dieser Link hat sein Nutzungslimit erreicht.",
        "link_password_protected": "🔐 Dieser Link ist passwortgeschützt. Sende das Passwort.",
        "files_sent": "✅ Deine Dateien wurden gesendet.",
        "file_added": "📥 Datei #{} hinzugefügt. Sende mehr oder tippe auf Link erstellen.",
        "fl_cancelled": "Datei-zu-Link abgebrochen",
        "fl_start_again": "Starte Datei-zu-Link neu mit /filetolink",
        "fl_choose_expiry": "Wähle den Link-Ablauf:",
        "fl_expiry_updated": "Ablauf aktualisiert",
        "fl_choose_max_uses": "Wähle max. erfolgreiche Zustellungen:",
        "fl_uses_updated": "Nutzungslimit aktualisiert",
        "fl_set_password": "Sende ein Passwort oder /clearpassword zum Entfernen.",
        "fl_link_created": "Link erstellt",
        "fl_link_ready": "🔗 Dein Link ist bereit:\n{}\nDateien: {}\nKosten: 1 kostenloser täglicher Download",
        "fl_daily_limit": "Tägliches kostenloses Limit erreicht. Schau Werbung, um mehr zu verdienen.",
        "fl_ad_busy": "⚠️ Werbeserver beschäftigt.",
        "admin_skipped": "✅ Übersprungen!",
        "admin_bypassed": "✅ Umgangen",
        "free_set": "✅ Kostenlos auf {} gesetzt!",
        "free_updated": "✅ Kostenlose Downloads auf {} aktualisiert!",
        "reward_set": "✅ Belohnung auf +{} gesetzt!",
        "reward_updated": "✅ Belohnung auf +{} aktualisiert!",
        "mode_updated": "✅ Modus: {}",
        "support_opened": "✍️ Sende Nachricht/Foto/Video/Datei unten.",
        "admin_reply_mode": "✍️ Antworte an {}:",
        "user_reply_mode": "✍️ Tippe die Fortsetzung unten",
        "support_closed": "🔒 Geschlossen",
        "drop_cancelled": "❌ Abgebrochen",
        "drop_no_items": "⚠️ Keine Elemente!",
        "drop_timer_set": "{} eingestellt!",
        "drop_broadcasting": "🚡 Sende {} Elemente an {}...",
        "drop_flash_text": "🚨 FLASH DROP!\nAutomatische Löschung in {}\nTippe zum Einlösen:",
        "drop_done": "✅ Sendung abgeschlossen an {}",
        "age_expired": "⏳ Abgelaufen!",
        "age_claimed": "❌ Bereits eingelöst!",
        "age_verified": "Verifiziert!",
        "age_denied": "❌ Abgelehnt. Muss 18+ sein",
        "lang_updated": "Aktualisiert!",
        "batch_expired": "Abgelaufen",
        "batch_loading": "Wird geladen...",
        "batch_no_channel": "Kein Kanal verknüpft!",
        "batch_setup_prompt": "📦 Einrichtung: Mache den Bot im Kanal zum Admin und leite eine Nachricht hierher weiter",
        "batch_mode_activated": "Modus aktiviert!",
        "batch_change_dest": "🔄 **Zielkanal ändern**\nMache den Bot im neuen Kanal zum Admin, dann leite eine Nachricht hierher weiter.",
        "join_channel_first_alert": "Tritt zuerst dem Kanal bei! 📢 Muss beitreten!",
        "join_channel_first": "Tritt zuerst dem Kanal bei! 📢",
        "watch_timer_first": "⏰ Öffne zuerst den Link und schaue den 20s Timer!",
        "test_ad_verified": "✅ Test-Werbung verifiziert! +1",
        "test_ad_verified_msg": "✅ **TEST-WERBUNG VERIFIZIERT!**\nBelohnung: +1 Download aufgefüllt!",
        "finish_timer_first": "⏰ Schließe zuerst den 20s Timer ab!",
        "verified_added": "Verifiziert! +1 hinzugefügt",
        "resume_prompt": "✅ Verifiziert! +1 aufgefüllt. Fortsetzen?",
        "refilled_download": "✅ +1 aufgefüllt! Lade erneut herunter.",
        "fetching_bundle": "✅ Verifiziert! Paket wird abgerufen...",
        "outdated_button": "Diese Schaltfläche ist veraltet. Sende deinen Link erneut.",
        "stopping": "Wird gestoppt...",
        "stopped": "🛑 Gestoppt",
        "resuming": "Wird fortgesetzt...",
        "checking_vault": "Tresor und Serverlast werden überprüft...",
        "server_busy": "⏳ **Server beschäftigt**\nAktiv: {}/{}\nFrei: {}MB\nWarteschlange: #{}\nStartet automatisch!",
        "simulated": "🛠 Simuliert! Tippe jetzt auf Prüfen & +1 erhalten",
        "server_unreachable": "❌ Server nicht erreichbar",
        "monetag_failed_twice": "Schließe zuerst zwei fehlgeschlagene Monetag-Versuche ab.",
        "monetag_fallback_prompt": "🌐 Monetag ist zweimal fehlgeschlagen. Mit Adsterra fortfahren:",
        "adsterra_ready": "Adsterra-Fallback bereit",
        "finish_monetag": "📺 Schließe die Monetag-Werbung in der Mini-App ab, prüfe dann erneut.",
        "monetag_failed_use_adsterra": "Monetag ist zweimal fehlgeschlagen. Nutze den Adsterra-Fallback unten.",
        "ad_link_expired": "Werbelink abgelaufen. Sende deinen Link erneut.",
        "ad_verified_added": "✅ Werbung verifiziert! +{} hinzugefügt",
        "test_ad_completed": "✅ TEST-WERBUNG VERIFIZIERT\nBelohnung gutgeschrieben: +{} Download.",
        "sponsor_viewed": "✅ Sponsor angesehen! +{} hinzugefügt",
        "refilled_send_again": "✅ +{} aufgefüllt! Sende deinen Link erneut.",
        "queued": "⏳ In Warteschlange #{}",
        "banned": "🚫 Du bist gesperrt.",
        "no_links": "❌ Keine Links gefunden.",
        "batch_count": "📦 Stapel {} Links",
        "restore_invalid_json": "❌ Wiederherstellung fehlgeschlagen: **{}** ist kein gültiges JSON.",
        "restore_failed": "❌ Wiederherstellung fehlgeschlagen: {}",
        "restore_success": "✅ **Wiederherstellung erfolgreich!**\nDatei: **{}**\n**{}** Einträge wiederhergestellt.",
        "admin_edit_welcome_prompt": "✏️ Sende die neue Willkommensnachricht. Verwende `{bot_name}` für den Bot-Benutzernamen.",
        "admin_welcome_updated": "✅ Willkommensnachricht aktualisiert!",
        "menu_edit_welcome": "✏️ Willkommensnachricht bearbeiten",
        "cached_instant_video": "⚡ Sofortiger Cache [{}] {} {}",
        "cached_instant_audio": "⚡ **Sofortiger Cache** `{}`",
        "cached_instant_image": "⚡ **Sofortiger Cache** `{}`",
        "auto_delete_9m": "⏳ Automatische Löschung in 9 Min.",
        "download_success": "✅ Download erfolgreich!"
    }
}

web_app = Flask(__name__)

@web_app.route('/')
def health_check():
    return "Bot alive! V25 Cloud Sync", 200

@web_app.route('/api/receive-arcade-backup', methods=['POST'])
def receive_arcade_backup():
    data = request.get_json()
    if data.get('secret') != API_SECRET:
        return jsonify({"ok": False, "error": "Unauthorized"}), 403
    
    progress = data.get('progress')
    if progress:
        try:
            with open("arcade_backup.json", "w") as f:
                json.dump(progress, f)
            return jsonify({"ok": True}), 200
        except Exception as e:
            return jsonify({"ok": False, "error": str(e)}), 500
    return jsonify({"ok": False, "error": "No data"}), 400

def load_json_file(filename):
    # V94: a local file that parses is authoritative EVEN IF EMPTY ({} / []).
    # The old `if _local:` treated a legit empty state (no banned users, no
    # linking in progress, no support tickets, no file-link in progress) as
    # "missing" and hit Flask on EVERY load. A button press loads 6-8 such
    # files in the preamble, so every press paid several Flask round-trips
    # (200ms-8s each). That is why every menu button felt sluggish.
    # The sync loop still heals a stale-empty local file from Flask (it
    # pulls when local is empty and remote has data), so nothing is lost.
    if os.path.exists(filename):
        try:
            with open(filename, "r") as f:
                return json.load(f)
        except Exception:
            pass
    # V90: local file missing / corrupt (e.g. Render disk wiped on restart).
    # Fall back to the Flask state store on PythonAnywhere, whose disk
    # persists. This is what makes a restore survive a restart.
    if filename not in RESTORE_BLOCKLIST and filename != "flask_tokens_backup.json":
        # V96: V35 returned {} instantly for a missing file. V90-V95 hit Flask
        # on EVERY load of a missing file. If Flask already said "no data",
        # stop asking - return {} at V35 speed until the file is saved again.
        if filename not in _flask_empty_files:
            _remote = _flask_state_get(filename)
            if _remote:
                try:
                    with open(filename, "w") as f:
                        json.dump(_remote, f)
                except Exception as e:
                    logger.error(f"Flask state restore write {filename}: {e}")
                return _remote
            if time.time() >= _flask_state_down_until:
                # Flask answered cleanly "no data" (not an error - the breaker
                # would be set if it errored). Remember it, stop asking.
                _flask_empty_files.add(filename)
    if os.path.exists(filename):
        try:
            with open(filename, "r") as f:
                return json.load(f)
        except Exception:
            pass
    return {}

def save_json_file(filename, data):
    try:
        with open(filename, "w") as f:
            json.dump(data, f)
    except Exception as e:
        logger.error(f"Save {filename}: {e}")
        return
    # V96: file now exists locally (and the sync loop will push it to Flask),
    # so a cached "Flask has no data" answer is stale.
    _flask_empty_files.discard(filename)
    # V90: mark for sync to Flask (durable). Blocklisted settings are never
    # synced; tokens already have their own Flask endpoint.
    if filename.endswith(".json") and filename not in RESTORE_BLOCKLIST and filename != "flask_tokens_backup.json":
        _mark_state_dirty(filename)

# --- V90: Flask state store (PythonAnywhere) - the durable copy of bot state ---
_state_dirty = set()
_state_dirty_lock = threading.Lock()
_flask_state_down_until = 0.0
# V96: files Flask cleanly answered "no data" for (200-empty / 403 / 404).
# load_json_file skips Flask for these until they are saved again. A Flask
# ERROR (timeout / 500) does NOT populate this - the breaker covers that.
_flask_empty_files = set()

def _mark_state_dirty(filename):
    try:
        with _state_dirty_lock:
            _state_dirty.add(filename)
    except Exception:
        pass

def _flask_state_get(filename):
    """GET one state file from Flask. Returns dict/list, or None."""
    global _flask_state_down_until
    try:
        if time.time() < _flask_state_down_until:
            return None
        r = requests.get(f"{WEB_BASE_URL}/get_state", params={"file": filename}, headers=API_HEADERS, timeout=8)
        if r.status_code == 200:
            data = r.json()
            if isinstance(data, (dict, list)) and data:
                return data
            return None
        if r.status_code in (403, 404):
            return None
        # V96: any other status (e.g. 500) is a Flask error, not "no data".
        # Trip the breaker so load_json_file never caches it as empty.
        _flask_state_down_until = time.time() + 60
    except Exception as e:
        logger.error(f"Flask state GET {filename}: {e}")
        _flask_state_down_until = time.time() + 60
    return None

def _flask_state_post(filename, data):
    """POST one state file to Flask. Returns True on success."""
    global _flask_state_down_until
    try:
        if time.time() < _flask_state_down_until:
            return False
        r = requests.post(f"{WEB_BASE_URL}/save_state", json={"file": filename, "data": data}, headers=API_HEADERS, timeout=10)
        if r.status_code == 200:
            return True
        logger.error(f"Flask state POST {filename}: HTTP {r.status_code}")
    except Exception as e:
        logger.error(f"Flask state POST {filename}: {e}")
        _flask_state_down_until = time.time() + 60
    return False

async def state_sync_loop():
    """V90: every 30s, push dirty state files to Flask; pull Flask's copy when
    local is empty. Non-empty wins on both sides, so a stray empty write can
    never wipe the durable copy, and a wiped disk heals from Flask.
    Also warms every state file from Flask once at startup (cold start).
    V93: the Flask GET/POST run in a thread - the old sync requests blocked the
    event loop for up to 8-10s per file, so EVERY menu button felt sluggish."""
    try:
        _warm = [f for f in BACKUP_FILES if f not in RESTORE_BLOCKLIST and f != "flask_tokens_backup.json"] + [PENDING_FILE]
        for _fname in _warm:
            # V96: the old sync load_json_file blocked the loop for up to 8s
            # per missing file at startup, before polling even started.
            try: await asyncio.to_thread(load_json_file, _fname)
            except Exception: pass
    except Exception as e:
        logger.error(f"V90 state warm-up: {e}")
    while True:
        await asyncio.sleep(30)
        try:
            with _state_dirty_lock:
                todo = sorted(_state_dirty)
                _state_dirty.clear()
            if not todo:
                # V94: keep PythonAnywhere warm. With no dirty files the loop
                # made NO request, so Flask could sleep - then the first
                # user-triggered Flask call (Stats / download) paid the
                # whole wake-up (up to the 5s timeout). One cheap GET
                # every 30s keeps the worker alive. Result ignored.
                try: await asyncio.to_thread(_flask_state_get, CONFIG_FILE)
                except Exception: pass
            for fname in todo:
                try:
                    try:
                        with open(fname, "r") as f: local = json.load(f)
                    except Exception:
                        local = None
                    remote = await asyncio.to_thread(_flask_state_get, fname)
                    if not local and remote:
                        try:
                            with open(fname, "w") as f: json.dump(remote, f)
                        except Exception as e:
                            logger.error(f"V90 state pull {fname}: {e}")
                        continue
                    if local and local != remote:
                        if not await asyncio.to_thread(_flask_state_post, fname, local):
                            _mark_state_dirty(fname)
                except Exception as e:
                    logger.error(f"V90 state sync {fname}: {e}")
                    _mark_state_dirty(fname)
        except Exception as e:
            logger.error(f"V90 state sync loop: {e}")

# =====================================================================
# 10-PART UPDATE — shared helpers (Parts 1,2,3,4,5,10)
# =====================================================================
# --- PART 10: bot_settings.json ---
# ===== SINGLE-FILE VERSION: SETTINGS LIVE HERE — NO SECOND FILE NEEDED =====
# To change required channels or limits, edit ONLY this block, then restart.
# Example: "required_channels": ["@yourchannel", -1001234567890]
# PERMANENT channels go HERE - this survives Render restarts.
# Button-added channels are saved to bot_settings.json, which Render WIPES on restart.
# So for a channel that must stay forever, edit this line, e.g.:
# "required_channels": ["@yourchannel", -1001234567890],
INLINE_BOT_SETTINGS = {
    "required_channels": [],
    "platform_limits": {
        "youtube": {"min": 10, "mb": 200},
        "tiktok": {"min": 10, "mb": 200},
        "instagram": {"min": 10, "mb": 200},
    },
    "batch_channel_id": None,
}
BOT_SETTINGS_DEFAULT = INLINE_BOT_SETTINGS

def load_bot_settings():
    """Single-file settings: uses INLINE_BOT_SETTINGS above. If a bot_settings.json file
    happens to exist next to main.py, it overrides the inline values — otherwise the
    inline values are used, so no second file is required. Never crashes."""
    # Start from inline settings (deep copy so we never mutate INLINE_BOT_SETTINGS)
    try:
        _inline = json.loads(json.dumps(INLINE_BOT_SETTINGS))
    except Exception:
        _inline = {}
    data = {}
    try:
        if os.path.exists(BOT_SETTINGS_FILE):
            data = load_json_file(BOT_SETTINGS_FILE)
    except Exception:
        data = {}
    if not isinstance(data, dict):
        data = {}
    # File (if present) wins, otherwise inline wins
    merged = dict(_inline)
    merged.update(data)
    data = merged
    out = {
        "required_channels": data.get("required_channels") or [],
        "platform_limits": {},
        "batch_channel_id": data.get("batch_channel_id"),
    }
    defaults = BOT_SETTINGS_DEFAULT["platform_limits"]
    raw_limits = data.get("platform_limits") or {}
    if not isinstance(raw_limits, dict):
        raw_limits = {}
    for plat, dflt in defaults.items():
        plat_raw = raw_limits.get(plat) or {}
        if not isinstance(plat_raw, dict):
            plat_raw = {}
        try:
            out["platform_limits"][plat] = {
                "min": int(plat_raw.get("min", dflt["min"])),
                "mb": int(plat_raw.get("mb", dflt["mb"])),
            }
        except Exception:
            out["platform_limits"][plat] = dict(dflt)
    return out

def save_bot_settings(new_channels=None, new_limits=None):
    try:
        cur = load_bot_settings()
        if new_channels is not None: cur["required_channels"] = list(new_channels)
        if new_limits is not None: cur["platform_limits"] = dict(new_limits)
        save_json_file(BOT_SETTINGS_FILE, cur)
        return cur
    except Exception as e:
        logger.error(f"save_bot_settings: {e}")
        return load_bot_settings()

def _quality_height(q):
    try:
        s = str(q or "").lower().strip()
        if s in ("worst", "original", "cached", "lux", "audio", "unknown", ""): return 0
        s = s.replace("p", "")
        return int(s) if s.isdigit() else 0
    except Exception:
        return 0

def get_platform_limits(platform_key):
    """Per-platform {min, mb} from settings above, falling back to defaults."""
    try:
        limits = load_bot_settings().get("platform_limits") or {}
        plat = limits.get(str(platform_key or "").lower()) or limits.get("youtube") or {}
        return {
            "min": int(plat.get("min", DEFAULT_MIN_LIMIT)),
            "mb": int(plat.get("mb", DEFAULT_MB_LIMIT)),
        }
    except Exception:
        return {"min": DEFAULT_MIN_LIMIT, "mb": DEFAULT_MB_LIMIT}

def detect_platform_key(link, extractor_key=""):
    low = (link or "").lower()
    ex = (extractor_key or "").lower()
    if "tiktok" in low or "tiktok" in ex:
        return "tiktok"
    if "instagram" in low or "instagr.am" in low or "instagram" in ex:
        return "instagram"
    return "youtube"

def get_required_channels():
    """Required channels from settings above. Empty -> keep the existing single public channel."""
    try:
        chans = load_bot_settings().get("required_channels") or []
        if chans:
            return list(chans)
    except Exception:
        pass
    return [PUBLIC_CHANNEL_USERNAME]

# --- PART 1: clean progress for users, full debug for admin ---
# yt-dlp ignores a hook's return value, so the hook only *records* text.
# cached_download_and_send() polls _PROGRESS_STATE and edits the status message.
def _progress_texts(d, user_id):
    pct = str(d.get("_percent_str", "0%") or "0%").strip()
    speed = str(d.get("_speed_str", "0") or "0").strip()
    total = d.get("_total_bytes_str") or d.get("_total_bytes_estimate_str") or "Unknown"
    normal_text = f"📥 Download Progress: {pct}\n📦 File Size: {total}\n⚡ Speed: {speed}"
    admin_text = (
        normal_text
        + "\n\n===== ADMIN DEBUG LOG =====\n"
        + f"YTDL Status: {d.get('status')}\n"
        + "Cache Check: Running\n"
        + f"Downloaded: {d.get('downloaded_bytes', '?')} / {d.get('total_bytes') or d.get('total_bytes_estimate') or '?'}"
    )
    return normal_text, admin_text

def make_progress_hook(user_id, download_key):
    """Return a yt-dlp progress_hooks callable bound to this user + download."""
    def _hook(d):
        try:
            normal_text, admin_text = _progress_texts(d, user_id)
            if d.get("status") == "downloading":
                try:
                    if download_key not in _DIAG_PROGRESS_SEEN:
                        _DIAG_PROGRESS_SEEN.add(download_key)
                        _diag_stage("download: progress hook downloading", f"pct={d.get('_percent_str')} speed={d.get('_speed_str')} total={d.get('_total_bytes_str') or d.get('_total_bytes_estimate_str')} file={os.path.basename(str(d.get('filename') or ''))}")
                except Exception:
                    pass
                _PROGRESS_STATE[download_key] = {
                    "user_id": int(user_id), "normal": normal_text, "admin": admin_text,
                    "status": "downloading", "updated": time.time(),
                }
            elif d.get("status") == "finished":
                try:
                    _diag_stage("download: progress hook finished", f"file={os.path.basename(str(d.get('filename') or ''))} downloaded={d.get('downloaded_bytes')}")
                except Exception:
                    pass
                done = "✅ Download Complete, preparing your file..."
                _PROGRESS_STATE[download_key] = {
                    "user_id": int(user_id), "normal": done,
                    "admin": done + "\n\n===== ADMIN DEBUG LOG =====\nYTDL Status: finished",
                    "status": "finished", "updated": time.time(),
                }
        except Exception:
            pass
    return _hook

def progress_hook(d, user_id):
    """Legacy name from the update spec — records progress under a per-user key."""
    try:
        make_progress_hook(user_id, f"legacy_{user_id}")(d)
    except Exception:
        pass

async def _poll_progress(bot, chat_id, status_msg, download_key, user_id):
    """Edit status_msg every ~2.5s with clean text (users) or debug text (admin). Cancel when done."""
    last_text = None
    while True:
        await asyncio.sleep(2.5)
        st = _PROGRESS_STATE.get(download_key)
        if not st:
            continue
        text = st["admin"] if int(user_id) == ADMIN_ID else st["normal"]
        if text != last_text:
            last_text = text
            try:
                await bot.edit_message_text(chat_id=chat_id, message_id=status_msg.message_id, text=text)
            except Exception:
                pass
        if st.get("status") == "finished":
            break

def deduct_credits(user_id, credit_cost=1, is_batch=False):
    """Deduct N credits (Part 4: >100MB costs 3). One web-API call per credit."""
    try:
        n = max(1, int(credit_cost or 1))
    except Exception:
        n = 1
    for _ in range(n):
        deduct_download_counter(user_id, is_batch=is_batch)

# --- PART 2: file cache keyed ONLY by link (quality ignored) ---
# NOTE: the spec's hash(link) is NOT used — Python's hash() is randomised per
# process, so the same link would get a different key after every restart.
# md5 of a normalised URL is stable across restarts.
def _normalize_cache_link(link_url):
    try:
        from urllib.parse import urlparse, parse_qsl, urlencode, urlunparse
        s = (link_url or "").strip()
        pr = urlparse(s)
        tracking = {"utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content",
                    "si", "fbclid", "igshid", "gclid", "mc_cid", "mc_eid"}
        kept = [(k, v) for k, v in parse_qsl(pr.query, keep_blank_values=True)
                if k.lower() not in tracking]
        return urlunparse((pr.scheme.lower(), pr.netloc.lower(), pr.path, "", urlencode(kept), ""))
    except Exception:
        return (link_url or "").strip()

def _file_cache_key(link_url, download_type="video"):
    norm = _normalize_cache_link(link_url)
    return hashlib.md5(norm.encode("utf-8")).hexdigest()

def get_cached_file(link_url, download_type="video", preferred_quality=None):
    """Return on-disk cached path. If a specific quality was picked, only return that quality."""
    try:
        cache_key = _file_cache_key(link_url, download_type)
        if not os.path.exists(CACHE_FOLDER):
            os.makedirs(CACHE_FOLDER, exist_ok=True)
            return None
        prefix = f"{cache_key}_{download_type}_"
        pref = str(preferred_quality or "").lower().replace("p", "") if preferred_quality else ""
        if pref == "auto": pref = ""
        candidates = []
        for f in os.listdir(CACHE_FOLDER):
            if f.startswith(prefix):
                full = os.path.join(CACHE_FOLDER, f)
                if os.path.isfile(full) and os.path.getsize(full) > 1000:
                    candidates.append(full)
        if not candidates: return None
        if pref and download_type == "video":
            _want = _quality_height(pref)
            for full in candidates:
                if f"_{pref}p" in os.path.basename(full):
                    return full
            # DIRECTIONAL: cached HIGHER than wanted is fine (1080 cached, want 720 -> use 1080)
            # Cached LOWER than wanted is NOT fine (360 cached, want 1080 -> None so we download 1080)
            _better = []
            for full in candidates:
                _bn = os.path.basename(full)
                for _q in ("1080p", "720p", "480p", "360p", "240p"):
                    if f"_{_q}" in _bn and _quality_height(_q) >= _want:
                        _better.append((_quality_height(_q), full))
            if _better:
                _better.sort(reverse=True)
                return _better[0][1]
            return None
        return candidates[0]
    except Exception:
        return None

def save_to_file_cache(link_url, download_type, src_path):
    """Copy a freshly downloaded file into ./download_cache/ for the next user."""
    try:
        if not src_path or not os.path.exists(src_path):
            return None
        os.makedirs(CACHE_FOLDER, exist_ok=True)
        cache_key = _file_cache_key(link_url, download_type)
        base = os.path.basename(src_path)
        dest = os.path.join(CACHE_FOLDER, f"{cache_key}_{download_type}_{base}")
        if not os.path.exists(dest):
            shutil.copyfile(src_path, dest)
        return dest
    except Exception as e:
        logger.warning(f"save_to_file_cache: {e}")
        return None

# --- PART 3: social-media metadata ---
def get_social_metadata(link):
    """Fetch title / poster / views / likes / comments / description / duration / est. size.
    Returns dict, or None on failure (caller falls back to fetch_url_metadata)."""
    try:
        # V76: YouTube ONLY uses V51 opts. Everything else uses V35 plain opts exactly as before.
        _is_yt76 = ("youtube.com" in (link or "").lower() or "youtu.be" in (link or "").lower())
        if _is_yt76:
            _diag_stage("metadata: building lightweight YouTube opts")
            ydl_meta_opts = _yt_ydl_opts_for_youtube({"skip_download": True, "noplaylist": True, "socket_timeout": 15, "retries": 1, "extractor_retries": 1}, _diag_label="metadata override clients=web_embedded,tv,android_vr fetch_pot=never js_runtimes=none")
            try:
                if os.path.exists("cookies.txt"): ydl_meta_opts["cookiefile"] = "cookies.txt"
            except Exception: pass
            # DIAG3-FIX2: metadata card does not need GVS format URLs, so do not spend
            # 512MB-instance memory on web/mweb/ios/android PO-token/JS-challenge work.
            # Download opts remain the full client list; this override is metadata only.
            ydl_meta_opts["extractor_args"] = {"youtube": {"player_client": ["web_embedded", "tv", "android_vr"], "fetch_pot": ["never"]}}
            ydl_meta_opts["js_runtimes"] = {}
            ydl_meta_opts["ignore_no_formats_error"] = True
            _diag_stage("metadata: opts ready", f"proxy={'yes' if ydl_meta_opts.get('proxy') else 'no'} cookies={'yes' if ydl_meta_opts.get('cookiefile') else 'no'} clients=web_embedded,tv,android_vr fetch_pot=never js_runtimes=none ignore_no_formats=True socket_timeout={ydl_meta_opts.get('socket_timeout')} retries={ydl_meta_opts.get('retries')} extractor_retries={ydl_meta_opts.get('extractor_retries')}")
        else:
            ydl_meta_opts = {"quiet": True, "no_warnings": True, "skip_download": True, "noplaylist": True}
        if _is_yt76:
            _diag_stage("metadata: extract_info starting", _diag_memory_info())
        with yt_dlp.YoutubeDL(ydl_meta_opts) as ydl:
            info = ydl.extract_info(link, download=False)
        if _is_yt76:
            _diag_stage("metadata: extract_info returned", f"info={'yes' if info else 'none'} formats={len(info.get('formats') or []) if isinstance(info, dict) else 'n/a'} title={str(info.get('title') or '')[:100] if isinstance(info, dict) else ''}")
        if not info:
            return None
        if isinstance(info, dict) and info.get("entries"):
            entries = [e for e in info["entries"] if e]
            info = entries[0] if entries else info
        if not isinstance(info, dict):
            return None
        size = info.get("filesize_approx") or info.get("filesize") or 0
        if not size:
            # Best-effort: largest filesize_approx among formats (usually the combined format)
            try:
                fmts = info.get("formats") or []
                cand = [f.get("filesize_approx") or f.get("filesize") or 0 for f in fmts]
                size = max(cand) if cand else 0
            except Exception:
                size = 0
        _meta_out = {
            "title": info.get("title", "N/A") or "N/A",
            "poster": info.get("uploader") or info.get("uploader_id") or info.get("channel") or "N/A",
            "views": info.get("view_count", "N/A"),
            "likes": info.get("like_count", "N/A"),
            "comments": info.get("comment_count", "N/A"),
            "desc": (info.get("description") or "Preview only")[:600],
            "duration_sec": int(info.get("duration") or 0),
            "platform": info.get("extractor_key") or info.get("extractor") or "unknown",
            "est_size_mb": float(size) / (1024 * 1024) if size else 0.0,
            "filesize_approx": int(size or 0),
        }
        if _is_yt76:
            _yt_meta_cache_put(link, _meta_out)
        return _meta_out
    except Exception as e:
        logger.warning(f"get_social_metadata: {e}")
        try:
            if "youtube.com" in (link or "").lower() or "youtu.be" in (link or "").lower():
                _diag_stage("metadata: extract_info failed", f"{type(e).__name__}: {str(e)[:350]}")
        except Exception:
            pass
        return None

def format_social_metadata(meta):
    if not meta:
        return ""
    def _num(v):
        try:
            return f"{int(v):,}" if v is not None and v != "N/A" else "N/A"
        except Exception:
            return str(v)
    dur = int(meta.get("duration_sec") or 0)
    dur_txt = f"{dur // 60}m {dur % 60:02d}s" if dur else "N/A"
    est = float(meta.get("est_size_mb") or 0)
    est_txt = f"{est:.1f} MB" if est > 0 else "Unknown"
    desc = (meta.get("desc") or "").strip()
    if len(desc) > 280:
        desc = desc[:280] + "…"
    lines = [
        f"🎬 {meta.get('title', 'N/A')}",
        f"👤 @{meta.get('poster', 'N/A')}",
        f"👁️ Views: {_num(meta.get('views'))}  👍 Likes: {_num(meta.get('likes'))}  💬 Comments: {_num(meta.get('comments'))}",
        f"⏱️ Duration: {dur_txt}  📦 Est. size: {est_txt}  🌐 {meta.get('platform', 'unknown')}",
    ]
    if desc and desc != "Preview only":
        lines.append(f"📝 {desc}")
    return "\n".join(lines)

# --- PART 4: limit + credit calculator ---
def calculate_cost_and_limits(meta_data, platform_settings):
    """Returns (credit_cost, time_ok, size_ok). Unknown size (0) never false-blocks."""
    try:
        duration_min = float(meta_data.get("duration_sec") or 0) / 60.0
        est_mb = float(meta_data.get("est_size_mb") or 0)
    except Exception:
        duration_min, est_mb = 0.0, 0.0
    credit_cost = 3 if est_mb > THRESHOLD_3CREDIT_MB else 1
    try:
        time_ok = duration_min <= float((platform_settings or {}).get("min", DEFAULT_MIN_LIMIT))
    except Exception:
        time_ok = True
    try:
        size_ok = True if est_mb <= 0 else est_mb <= float((platform_settings or {}).get("mb", DEFAULT_MB_LIMIT))
    except Exception:
        size_ok = True
    return credit_cost, time_ok, size_ok

# --- PART 5: mandatory recurring channel check (every handler, every time) ---
async def check_all_required_channels(bot, user_id, channel_list):
    """Returns (passed, missing_list_or_None). Admin bypasses. left/kicked/exception = missing."""
    if int(user_id) == ADMIN_ID:
        return (True, None)
    missing_channels = []
    for channel_id in (channel_list or []):
        try:
            member = await bot.get_chat_member(chat_id=channel_id, user_id=user_id)
            if getattr(member, "status", None) in ("left", "kicked"):
                missing_channels.append(str(channel_id))
        except Exception:
            missing_channels.append(str(channel_id))
    return (False, missing_channels) if missing_channels else (True, None)

def format_missing_channels(missing):
    lines = []
    for ch in (missing or []):
        if ch == PUBLIC_CHANNEL_USERNAME or ch == str(PUBLIC_CHANNEL_URL):
            lines.append(f"• {PUBLIC_CHANNEL_URL}")
        else:
            lines.append(f"• {ch}")
    return "📢 Join these channels first to use the bot:\n" + "\n".join(lines) + "\n\nThen send your link again."

async def get_channel_join_url(bot, ch):
    s = str(ch).strip()
    if s.startswith("@"):
        return f"https://t.me/{s[1:]}", s
    if s.startswith("https://t.me/"):
        return s, s
    try:
        chat = await bot.get_chat(chat_id=int(s) if s.lstrip("-").isdigit() else s)
        title = getattr(chat, "title", None) or getattr(chat, "username", None) or s
        if getattr(chat, "username", None):
            return f"https://t.me/{chat.username}", title
        if getattr(chat, "invite_link", None):
            return chat.invite_link, title
        try:
            inv = await bot.create_chat_invite_link(chat_id=chat.id)
            if inv and getattr(inv, "invite_link", None):
                return inv.invite_link, title
        except Exception:
            pass
        return None, title
    except Exception:
        return None, s

async def send_join_prompt(bot, chat_id, user_id, missing):
    chans = list(missing) if missing else get_required_channels()
    if not chans:
        chans = [PUBLIC_CHANNEL_USERNAME]
    lines = ["🔒 <b>Join to use the bot</b>", "", "To continue, join every channel below:", ""]
    kb_rows = []
    for idx, ch in enumerate(chans, 1):
        url, title = await get_channel_join_url(bot, ch)
        label = title if title and title != str(ch) else f"Channel {idx}"
        if str(label).lstrip("-").isdigit() and len(str(label)) > 6:
            label = f"Channel {idx}"
        lines.append(f"{idx}. {label}")
        if url:
            kb_rows.append([InlineKeyboardButton(f"📢 Join {label}", url=url)])
        else:
            lines.append(f"   (open {label} in Telegram and tap Join)")
    lines.append("")
    lines.append("1️⃣ Tap <b>Join</b> on each channel above")
    lines.append("2️⃣ Come back here and tap <b>✅ I've Joined</b>")
    kb_rows.append([InlineKeyboardButton("✅ I've Joined — Check Again", callback_data="check_joined")])
    try:
        await bot.send_message(chat_id=chat_id, text="\n".join(lines), reply_markup=InlineKeyboardMarkup(kb_rows), parse_mode="HTML")
    except Exception:
        try:
            await bot.send_message(chat_id=chat_id, text="\n".join(lines), reply_markup=InlineKeyboardMarkup(kb_rows))
        except Exception as e:
            logger.error(f"send_join_prompt: {e}")

async def send_meta_after(bot, chat_id, url, meta, user_id=None):
    try:
        m = meta
        _meta_source = "passed" if m else "none"
        if m is None:
            m = _yt_meta_cache_get(url)
            if m:
                _meta_source = "cache"
        if m is None:
            try:
                _diag_stage("metadata card: refetching", "no passed/cached meta")
                m = await asyncio.to_thread(get_social_metadata, url)
                _meta_source = "refetch" if m else "refetch-none"
            except Exception:
                m = None
        try:
            _diag_stage("metadata card: ready" if m else "metadata card: missing", f"source={_meta_source} title={str((m or {}).get('title') or '')[:120]}")
        except Exception:
            pass
        if not m:
            return False
        card = format_social_metadata(m)
        if not card:
            return False
        # V16: attach main keyboard so grid stays after metadata card (it is the last message).
        _mkb = None
        if user_id is not None:
            try: _mkb = get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID)
            except Exception: _mkb = None
        try:
            await bot.send_message(chat_id=chat_id, text=card, parse_mode="Markdown", reply_markup=_mkb)
            return True
        except Exception:
            try:
                await bot.send_message(chat_id=chat_id, text=card, reply_markup=_mkb)
                return True
            except Exception:
                return False
    except Exception as e:
        logger.warning(f"send_meta_after: {e}")
        return False

# DIAG9: pending metadata outbox. The card is held here while the video downloads
# so it can be sent immediately AFTER the video, and still appears if the download
# fails or the process restarts mid-download (startup flush, pre-boot entries only).
_PENDING_META_CARDS_FILE = "pending_meta_cards.json"
def _pending_meta_cards_load(allow_remote=False):
    try:
        if not allow_remote and not os.path.exists(_PENDING_META_CARDS_FILE):
            return {}
        _d = load_json_file(_PENDING_META_CARDS_FILE)
        _cards = _d.get("cards") if isinstance(_d, dict) else None
        return dict(_cards) if isinstance(_cards, dict) else {}
    except Exception:
        return {}
def _pending_meta_cards_save(cards):
    try:
        # Keep the file non-empty (updated stamp) so the state sync loop pushes
        # clears to Flask instead of pulling the old remote copy back.
        save_json_file(_PENDING_META_CARDS_FILE, {"cards": dict(cards or {}), "updated": time.time()})
    except Exception:
        pass
def _pending_meta_card_put(key, chat_id, user_id, url, meta):
    try:
        if not key or not meta:
            return False
        _meta_json = json.loads(json.dumps(meta, default=str))
        _cards = _pending_meta_cards_load()
        _cards[key] = {"chat_id": chat_id, "user_id": user_id, "url": url, "meta": _meta_json, "created": time.time()}
        _pending_meta_cards_save(_cards)
        return True
    except Exception:
        return False
def _pending_meta_card_clear(key):
    try:
        if not key:
            return
        _cards = _pending_meta_cards_load()
        if key in _cards:
            _cards.pop(key, None)
            _pending_meta_cards_save(_cards)
    except Exception:
        pass
async def _flush_pending_meta_cards(bot):
    try:
        await asyncio.sleep(12)
        _cards = await asyncio.to_thread(_pending_meta_cards_load, True)
        if not _cards:
            return
        _changed = False
        for _key, _entry in list(_cards.items()):
            try:
                _created = float((_entry or {}).get("created") or 0)
                if _created >= _DIAG_BOOT_TIME - 2:
                    continue  # held by this process; its download will send it
                _ok = await send_meta_after(bot, _entry.get("chat_id"), _entry.get("url"), _entry.get("meta"), user_id=_entry.get("user_id"))
                if _ok or (time.time() - _created) > 86400:
                    _cards.pop(_key, None)
                    _changed = True
            except Exception:
                pass
        if _changed:
            await asyncio.to_thread(_pending_meta_cards_save, _cards)
    except asyncio.CancelledError:
        return
    except Exception:
        pass

def build_reqch_panel():
    chans = get_required_channels()
    if chans:
        lines = ["📢 <b>Required Channels</b>", ""] + [f"{i+1}. {c}" for i, c in enumerate(chans)] + ["", "Add: tap ➕ then forward a channel message, or send @username / -100...", "⚠️ Button-saved channels last until next Render restart. For permanent, edit INLINE_BOT_SETTINGS in main.py."]
    else:
        lines = ["📢 <b>Required Channels</b>", "", "None yet — everyone can use the bot.", "", "Tap ➕ to add your first required channel.", "⚠️ Button-saved channels last until next Render restart. For permanent, edit INLINE_BOT_SETTINGS in main.py."]
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("➕ Add Channel", callback_data="reqch_add")],
        [InlineKeyboardButton("➖ Remove Channel", callback_data="reqch_remove_list")],
        [InlineKeyboardButton("⬅ Done", callback_data="reqch_done")],
    ])
    return "\n".join(lines), kb

def build_limits_panel():
    limits = load_bot_settings().get("platform_limits") or {}
    lines = ["📊 <b>Download Limits</b>", ""]
    for plat in ("youtube", "tiktok", "instagram"):
        l = limits.get(plat) or {}
        lines.append(f"• {plat}: {l.get('min', 10)} min / {l.get('mb', 200)} MB")
    lines += ["", "Tap a platform, then tap a preset. No typing needed.", "Over 100 MB = 3 credits, otherwise 1 credit."]
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("▶️ YouTube", callback_data="limit_plat_youtube")],
        [InlineKeyboardButton("🎵 TikTok", callback_data="limit_plat_tiktok")],
        [InlineKeyboardButton("📸 Instagram", callback_data="limit_plat_instagram")],
        [InlineKeyboardButton("⬅ Done", callback_data="limit_done")],
    ])
    return "\n".join(lines), kb


YT_ID_RE = re.compile(
    r'(?:youtu\.be/|youtube\.com/(?:watch\?(?:[^#\s]*&)?v=|shorts/|live/|embed/)|music\.youtube\.com/watch\?(?:[^#\s]*&)?v=)'
    r'([A-Za-z0-9_-]{11})')

def youtube_id_from_url(url):
    m = YT_ID_RE.search(url)
    return m.group(1) if m else None

async def get_canonical_key(url: str, chat_id=None, bot=None):
    original_url = url
    async def send_debug(text):
        if chat_id and bot and chat_id == ADMIN_ID:
            try: await bot.send_message(chat_id=chat_id, text=text, parse_mode="HTML")
            except: pass

    await send_debug(f"🔍 <b>Processing Link:</b>\n<code>{url}</code>")
    yt_id = youtube_id_from_url(url)
    if yt_id:
        return f"youtube_{yt_id}"     # same key format yt-dlp produced, so old cache entries still match

    short_link_domains = ["vt.tiktok.com", "vm.tiktok.com", "youtu.be/", "t.co/", "instagr.am/", "fb.watch/"]
    is_short_link = any(domain in url.lower() for domain in short_link_domains)

    if is_short_link:
        await send_debug("🔄 Resolving short link...")
        try:
            headers = {'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15'}
            response = await asyncio.to_thread(requests.get, url, headers=headers, allow_redirects=True, timeout=15)
            resolved_url = response.url
            if resolved_url != original_url and "google.com/sorry" not in resolved_url:
                url = resolved_url
                await send_debug(f"✅ Resolved to:\n<code>{url}</code>")
        except Exception as e:
            await send_debug(f"❌ Redirect failed: {str(e)[:100]}")

    tiktok_match = re.search(r'/video/(\d{15,20})', url)
    if tiktok_match:
        vid_id = tiktok_match.group(1)
        await send_debug(f"🎯 <b>TikTok Regex Match!</b>\nVideo ID: <code>{vid_id}</code>")
        return f"tiktok_{vid_id}"

    await send_debug("🤖 Trying yt-dlp extraction...")
    try:
        ydl_opts = {'quiet': True, 'no_warnings': True, 'skip_download': True, 'noplaylist': True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            if info:
                if 'entries' in info and info['entries']: info = info['entries'][0]
                extractor = info.get('extractor', 'generic').replace(':', '').replace(' ', '')
                vid_id = info.get('id', '')
                if vid_id:
                    await send_debug(f"✅ yt-dlp found ID: <code>{vid_id}</code>")
                    return f"{extractor}_{vid_id}"
    except Exception as e:
        await send_debug(f"⚠️ yt-dlp failed: {str(e)[:50]}")

    await send_debug("🎲 Using URL hash fallback.")
    clean = url.split('?')[0].split('&')[0].lower().strip('/').replace('https://','').replace('http://','')
    h = hashlib.md5(clean.encode()).hexdigest()[:12]
    return f"url_{h}"

async def restore_all_backups(bot):
    """V89: restore EVERY backup file from the private channel at startup - but
    ONLY files that are missing/empty locally. Render's disk is ephemeral: every
    restart / redeploy / spin-down wipes it. Before V89, startup restored ONLY
    arcade_backup.json, so a restart silently reverted download_cache,
    user_activity, flood_control, languages, channels, etc. back to empty -
    exactly the "restore keeps reverting" symptom. The channel holds the last
    auto-backup (<=6h old), so a cold start recovers from there. A local file
    that already has data is NEVER overwritten (no regression to an older
    channel copy). Config/settings files are never restored (safe restore).
    Flask tokens: restored only if Flask currently holds zero tokens."""
    try:
        logger.info("V89 startup restore: checking local state vs channel backups...")
        # --- fetch the channel's newest copy of each backup file, once ---
        newest = {}
        try:
            r = requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates", timeout=10)
            if r.status_code == 200 and r.json().get("ok"):
                for update in reversed(r.json().get("result", [])):
                    cp = update.get("channel_post") or {}
                    doc = cp.get("document") or {}
                    fname = doc.get("file_name")
                    if fname in BACKUP_FILES and fname not in newest:
                        newest[fname] = doc.get("file_id")
        except Exception as e:
            logger.error(f"V89 startup restore: getUpdates failed: {e}")
            return
        if not newest:
            logger.info("V89 startup restore: no backup files found in channel.")
            return
        def _download(file_id):
            try:
                rf = requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/getFile?file_id={file_id}", timeout=10)
                if rf.status_code != 200: return None
                fpath = rf.json()["result"]["file_path"]
                rd = requests.get(f"https://api.telegram.org/file/bot{BOT_TOKEN}/{fpath}", timeout=20)
                return rd.content if rd.status_code == 200 else None
            except Exception:
                return None
        def _local_is_empty(fname):
            # missing, zero-byte, unparseable, or parses to an empty dict/list
            try:
                if not os.path.exists(fname) or os.path.getsize(fname) == 0: return True
                with open(fname, "r") as f: data = json.load(f)
                return not data
            except Exception:
                return True
        restored = []
        for fname in BACKUP_FILES:
            if fname in RESTORE_BLOCKLIST: continue
            if fname == "flask_tokens_backup.json": continue  # tokens live in Flask, handled below
            if fname not in newest: continue
            if not _local_is_empty(fname): continue
            content = _download(newest[fname])
            if not content: continue
            try: data = json.loads(content.decode("utf-8", errors="ignore"))
            except Exception: continue
            if not data: continue
            try:
                with open(fname, "w") as f: json.dump(data, f)
                restored.append(f"{fname} ({len(data)} entries)")
            except Exception as e:
                logger.error(f"V89 startup restore: write {fname} failed: {e}")
        # --- Flask tokens: only if Flask currently holds nothing ---
        if "flask_tokens_backup.json" in newest:
            try:
                cur = load_tokens()
                if not cur:
                    content = _download(newest["flask_tokens_backup.json"])
                    if content:
                        data = json.loads(content.decode("utf-8", errors="ignore"))
                        if isinstance(data, dict) and data and save_tokens(data):
                            restored.append(f"flask_tokens_backup.json ({len(data)} tokens -> Flask)")
            except Exception as e:
                logger.error(f"V89 startup restore: Flask tokens failed: {e}")
        if restored:
            logger.info("V89 startup restore: restored " + "; ".join(restored))
        else:
            logger.info("V89 startup restore: local state already present, nothing to restore.")
    except Exception as e:
        logger.error(f"V89 startup restore error: {e}")

async def restore_arcade_backup(bot):
    """Downloads the latest arcade_backup.json from the private channel to the server disk."""
    try:
        logger.info("Attempting to restore arcade_backup.json from Telegram channel...")
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            data = r.json()
            if data.get("ok"):
                for update in reversed(data.get("result", [])):
                    if "channel_post" in update and update["channel_post"].get("document"):
                        doc = update["channel_post"]["document"]
                        if doc.get("file_name") == "arcade_backup.json":
                            file_id = doc["file_id"]
                            file_url = f"https://api.telegram.org/bot{BOT_TOKEN}/getFile?file_id={file_id}"
                            r_file = requests.get(file_url, timeout=10)
                            if r_file.status_code == 200:
                                file_path = r_file.json()["result"]["file_path"]
                                download_url = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_path}"
                                r_download = requests.get(download_url, timeout=10)
                                if r_download.status_code == 200:
                                    with open("arcade_backup.json", "wb") as f:
                                        f.write(r_download.content)
                                    logger.info("Successfully restored arcade_backup.json from Telegram.")
                                    return
        logger.info("No arcade_backup.json found in recent updates.")
    except Exception as e:
        logger.error(f"Error restoring arcade backup: {e}")

async def backup_to_channel(bot):
    try:
        ts = time.strftime("%Y-%m-%d %H:%M")
        free_mb = shutil.disk_usage(".").free // (1024*1024)
        
        # FETCH THE ARCADE BACKUP FROM PYTHONANYWHERE
        try:
            logger.info("Fetching arcade backup from PythonAnywhere...")
            r = await asyncio.to_thread(requests.get, f"{WEB_BASE_URL}/api/arcade/get-backup", headers=API_HEADERS, timeout=10)
            if r.status_code == 200:
                data = r.json()
                if data.get("ok"):
                    with open("arcade_backup.json", "w") as f:
                        json.dump(data["progress"], f)
                    logger.info("Successfully fetched arcade_backup.json from PythonAnywhere")
            else:
                logger.error(f"Failed to fetch arcade backup: HTTP {r.status_code}")
        except Exception as e:
            logger.error(f"Error fetching arcade backup: {e}")

        # V86: FETCH THE FLASK TOKENS (stats/credits) - they live in Flask, not in bot
        # files. Without this snapshot, restoring backups can never bring My Stats back.
        try:
            logger.info("Fetching tokens backup from PythonAnywhere...")
            _rt = await asyncio.to_thread(requests.get, f"{WEB_BASE_URL}/get_tokens", headers=API_HEADERS, timeout=10)
            if _rt.status_code == 200 and isinstance(_rt.json(), dict):
                with open("flask_tokens_backup.json", "w") as f:
                    json.dump(_rt.json(), f)
                logger.info("Successfully fetched flask_tokens_backup.json from PythonAnywhere")
            else:
                logger.error(f"Failed to fetch tokens backup: HTTP {_rt.status_code}")
        except Exception as e:
            logger.error(f"Error fetching tokens backup: {e}")

        cap = f"📦 AUTO-BACKUP {ts}\nFree: {free_mb}MB | Active: {active_downloads} | Queue: {download_queue.qsize()} | Vault: {VIDEO_VAULT_ID}"
        first = True
        for fname in BACKUP_FILES:
            if os.path.exists(fname):
                try:
                    with open(fname, 'rb') as f:
                        await bot.send_document(chat_id=PRIVATE_CHANNEL_ID, document=f, filename=fname, caption=cap if first else None)
                        first = False
                except Exception as e:
                    logger.error(f"Backup {fname}: {e}")
        logger.info("Backup done")
    except Exception as e:
        logger.error(f"Backup error: {e}")

async def auto_backup_loop(bot):
    while True:
        await asyncio.sleep(6 * 3600)
        await backup_to_channel(bot)

async def disk_cleaner_loop():
    while True:
        await asyncio.sleep(5 * 60)
        try:
            if not os.path.exists("downloads"): continue
            now = time.time()
            deleted = 0
            for fname in os.listdir("downloads"):
                fpath = os.path.join("downloads", fname)
                try:
                    if os.path.isfile(fpath):
                        age = now - os.path.getmtime(fpath)
                        if age > 3 * 60:
                            os.remove(fpath)
                            deleted += 1
                except: pass
            if deleted: logger.info(f"Cleaner deleted {deleted}")
        except Exception as e: logger.error(f"Cleaner: {e}")

def clean_downloads_startup():
    try:
        if os.path.exists("downloads"):
            for fname in os.listdir("downloads"):
                try: os.remove(os.path.join("downloads", fname))
                except: pass
    except: pass

def is_flood(user_id):
    if user_id == ADMIN_ID: return False, 0
    flood_data = load_json_file(FLOOD_FILE)
    now = time.time()
    uid = str(user_id)
    if uid not in flood_data: flood_data[uid] = []
    flood_data[uid] = [t for t in flood_data[uid] if now - t < FLOOD_WINDOW]
    if len(flood_data[uid]) >= FLOOD_LIMIT:
        oldest = min(flood_data[uid]) if flood_data[uid] else now
        wait = int(FLOOD_COOLDOWN - (now - oldest))
        wait = max(wait, 5)
        return True, wait
    flood_data[uid].append(now)
    save_json_file(FLOOD_FILE, flood_data)
    return False, 0

def is_banned(user_id):
    banned = load_json_file(BANNED_FILE)
    return str(user_id) in banned

def track_user_activity(user_id, username=None):
    # PART 7: remember username so /stats Top 10 can show it (old entries keep "No Username")
    activity = load_json_file(ACTIVITY_FILE)
    user_str = str(user_id)
    now = time.time()
    if user_str not in activity: activity[user_str] = {"total_interactions": 0, "last_active": now}
    activity[user_str]["total_interactions"] += 1
    activity[user_str]["last_active"] = now
    if username:
        activity[user_str]["username"] = str(username).lstrip("@")
    save_json_file(ACTIVITY_FILE, activity)

def get_lang(user_id):
    langs = load_json_file(LANG_FILE)
    return langs.get(str(user_id), "en")

def get_global_ab_network(user_id):
    config = load_json_file(CONFIG_FILE)
    mode = config.get("ad_mode", "auto")
    if mode in ("monetag", "adsgram"): return "monetag"
    elif mode == "adsterra": return "adsterra"
    day_epoch = int(time.time() // 86400)
    return "monetag" if (int(user_id) + day_epoch) % 2 == 0 else "adsterra"

def load_tokens():
    try:
        response = requests.get(f"{WEB_BASE_URL}/get_tokens", headers=API_HEADERS, timeout=5)
        if response.status_code == 200: return response.json()
    except Exception as e: logger.error(f"Tokens: {e}")
    return {}

def get_user_profile_from_flask(user_id):
    # FIX: My Stats used /get_tokens which NEVER calls get_user_profile (no 24h refill),
    # while /check-download DOES call it (refill). So My Stats showed stale 0, then File-to-Link
    # silently refilled to free then deducted 1 -> 0->1 jump. This calls the new /get-profile
    # endpoint which uses the SAME get_user_profile logic as /check-download, so both agree.
    try:
        r = requests.post(f"{WEB_BASE_URL}/get-profile", json={"user_id": int(user_id)}, headers=API_HEADERS, timeout=5)
        if r.status_code == 200:
            d = r.json()
            if isinstance(d, dict) and "downloads_left" in d:
                return d
    except Exception as e: logger.error(f"get-profile: {e}")
    return None

def save_tokens(tokens):
    # V89: was fire-and-forget - Flask could reject the POST and the restore
    # still reported success. Return the real result so callers can tell.
    try:
        _r = requests.post(f"{WEB_BASE_URL}/save_tokens", json=tokens, headers=API_HEADERS, timeout=5)
        if _r.status_code == 200: return True
        logger.error(f"Save tokens: Flask HTTP {_r.status_code}: {str(_r.text)[:200]}")
        return False
    except Exception as e:
        logger.error(f"Save tokens: {e}")
        return False

def adsgram_start(user_id, kind="wall", msg_start=0, msg_end=0):
    try:
        r = requests.post(f"{WEB_BASE_URL}/monetag-start", json={"user_id": int(user_id), "kind": kind, "msg_start": int(msg_start), "msg_end": int(msg_end), "secret": API_SECRET}, timeout=8)
        if r.status_code == 200: return r.json().get("nonce")
        logger.error(f"adsgram_start HTTP {r.status_code}: {r.text[:200]}")
    except Exception as e: logger.error(f"adsgram_start: {e}")
    return None

def adsgram_status(user_id):
    try:
        r = requests.post(f"{WEB_BASE_URL}/monetag-status", json={"user_id": int(user_id), "secret": API_SECRET, "reward": get_reward_amount()}, timeout=8)
        if r.status_code == 200: return r.json()
    except Exception as e: logger.error(f"adsgram_status: {e}")
    return {"status": "error"}

def adsgram_keyboard(user_id, kind="wall", msg_start=0, msg_end=0, extra_rows=None):
    nonce = adsgram_start(user_id, kind, msg_start, msg_end)
    if not nonce: return None
    url = f"{WEB_BASE_URL}/monetag?n={nonce}&k={kind}"
    rows = [
        [InlineKeyboardButton(f"📺 Watch Monetag Ad +{get_reward_amount()}", web_app=WebAppInfo(url=url))],
        [InlineKeyboardButton("📢 Join Public Channel 💜", url=PUBLIC_CHANNEL_URL)],
        [InlineKeyboardButton("✅ Check & Get +1", callback_data="monetag_check")],
        [InlineKeyboardButton("↪️ Use Adsterra fallback (after 2 failures)", callback_data="monetag_fallback")],
    ]
    if extra_rows: rows.extend(extra_rows)
    return InlineKeyboardMarkup(rows)

async def report_vault_delivery(user_id, msg_start, msg_end, delivered_message_ids):
    if not delivered_message_ids: return
    try:
        response = await asyncio.to_thread(requests.post, f"{WEB_BASE_URL}/api/item-delivered", json={"user_id": int(user_id), "msg_start": int(msg_start), "msg_end": int(msg_end), "delivered_message_ids": [int(x) for x in delivered_message_ids], "event_id": uuid.uuid4().hex}, headers=API_HEADERS, timeout=8)
        if response.status_code != 200: logger.warning("Vault analytics rejected delivery: %s %s", response.status_code, response.text[:200])
    except Exception as e: logger.warning("Vault analytics report failed: %s", e)

async def deliver_bundle(bot, user_id, msg_start, msg_end):
    fwd_ids = []
    for tid in range(msg_start, msg_end + 1):
        try:
            fwd = await bot.forward_message(chat_id=user_id, from_chat_id=DETECTED_CHANNEL_ID, message_id=tid)
            fwd_ids.append(fwd.message_id)
            await asyncio.sleep(0.2)
        except Exception as e: logger.error(f"Forward {tid} fail: {e}")
    await report_vault_delivery(user_id, msg_start, msg_end, fwd_ids)
    if TUTORIAL_MESSAGE_ID not in range(msg_start, msg_end + 1):
        try:
            tut = await bot.forward_message(chat_id=user_id, from_chat_id=PRIVATE_CHANNEL_ID, message_id=TUTORIAL_MESSAGE_ID)
            fwd_ids.append(tut.message_id)
        except Exception: pass
    kb = get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID)
    warn = await bot.send_message(chat_id=user_id, text="⏳ Auto-deletes in 9 mins", reply_markup=kb)
    fwd_ids.append(warn.message_id)
    asyncio.create_task(schedule_deletion(bot, user_id, fwd_ids, 540))

def load_user_channels(): return load_json_file(CHANNELS_FILE)
def save_user_channels(c): save_json_file(CHANNELS_FILE, c)
def load_linking_states(): return load_json_file(LINKING_STATE_FILE)
def save_linking_states(s): save_json_file(LINKING_STATE_FILE, s)

async def schedule_deletion(bot, chat_id, message_ids, delay):
    await asyncio.sleep(delay)
    for msg_id in message_ids:
        try: await bot.delete_message(chat_id=chat_id, message_id=msg_id)
        except: pass

def fetch_url_metadata(url):
    ydl_opts = {'quiet': True, 'no_warnings': True, 'skip_download': True}
    _diag_yt_fb = _diag_is_youtube(url)
    if _diag_yt_fb:
        # DIAG3-FIX2: fallback is still YouTube checking, so keep it lightweight too.
        # Direct/no-cookies fallback purpose is preserved; only heavy clients/Deno/PO are removed.
        ydl_opts.update({
            'noplaylist': True,
            'socket_timeout': 15,
            'retries': 1,
            'extractor_retries': 1,
            'ignore_no_formats_error': True,
            'js_runtimes': {},
            'extractor_args': {'youtube': {'player_client': ['web_embedded', 'tv', 'android_vr'], 'fetch_pot': ['never']}},
        })
    try:
        if _diag_yt_fb:
            _diag_stage("fallback metadata: extract_info starting", "lightweight direct opts, no WARP, no cookies, no Deno/PO, synchronous")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            if 'entries' in info and info['entries']: info = info['entries'][0]
            title = info.get('title', 'Unknown')[:60]
            duration = info.get('duration', 0)
            mins, secs = divmod(duration, 60)
            dur = f"{mins}m {secs}s" if mins else f"{secs}s"
            if _diag_yt_fb:
                _diag_stage("fallback metadata: extract_info returned", f"title={title!r} dur={dur!r}")
            return title, dur
    except Exception as e:
        if _diag_yt_fb:
            _diag_stage("fallback metadata: extract_info failed", f"{type(e).__name__}: {str(e)[:350]}")
        return "Media Link", "N/A"

def scrape_html_images(url, cookiefile=None):
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        res = requests.get(url, headers=headers, timeout=15)
        soup = BeautifulSoup(res.text, 'html.parser')
        og = soup.find('meta', property='og:image')
        if og and og.get('content'): return og['content']
    except Exception as e: logger.error(f"Scrape: {e}")
    return None

def get_min_free_disk_mb():
    config = load_json_file(CONFIG_FILE)
    return config.get("min_free_disk_mb", MIN_FREE_DISK_MB)

def get_mtproto_max_mb():
    config = load_json_file(CONFIG_FILE)
    return config.get("mtproto_max_mb", MTPROTO_MAX_MB)

# ======================= BEGIN PASTE =================================
PHOTO_EXT = {".jpg", ".jpeg", ".png", ".webp"}
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".webm", ".mkv"}
MAX_CAROUSEL_ITEMS = 20

# Only these sites are treated as carousel sources, so a YouTube playlist
# can never turn into 100 downloads.
CAROUSEL_DOMAINS = (
    "instagram.com", "instagr.am", "tiktok.com", "twitter.com", "x.com",
    "facebook.com", "fb.watch", "threads.net", "threads.com", "pinterest.",
    "pin.it", "reddit.com", "tumblr.com", "bsky.app", "weibo.",
    "xiaohongshu.com", "xhslink.com",
)


def _collect_media(folder):
    files = []
    for name in os.listdir(folder):
        p = os.path.join(folder, name)
        if os.path.splitext(name)[1].lower() in (PHOTO_EXT | VIDEO_EXT) and os.path.getsize(p) > 1000:
            files.append(p)
    return files



LAST_CAROUSEL_TRACE = []   # filled by download_carousel, read by the admin message


def _trace(msg):
    LAST_CAROUSEL_TRACE.append(msg)
    logger.warning(f"[carousel] {msg}")

# ============================================================
# V82 FACEBOOK ONLY - ported verbatim from V74/V75 (safe fix).
# TikTok / YouTube / Music / Instagram untouched.
# Method: warm curl_cffi chrome session (LSD) -> GET post page once ->
# parse Comet Relay store (<script data-sjs>) for playable_url / image.uri /
# scontent, fallback og:video/og:image + plugins/post.php. No cookies, no mbasic,
# no 12x retry loop. /share/ resolved once via same session.
# ============================================================
def _proxy_for_url(url):
    """V59: Same WARP trick as YouTube, now for FB + IG too.
    V51: WARP for YT only, because TikTok got Region locked 10231 on WARP. That was correct for TikTok, but wrong for FB/IG.
    V35 failing proves FB/IG are ALSO IP-blocked from Render datacenter IP (IG 429, FB login redirect). WARP makes Render look like home IP.
    TikTok stays DIRECT. Everything else (YT, FB, IG) gets WARP if available, else direct."""
    try:
        _low = (url or "").lower()
        if "tiktok.com" in _low or "vt.tiktok" in _low or "vm.tiktok" in _low:
            return None  # TikTok: direct only, WARP = 10231 Region locked
        if any(_d in _low for _d in ["youtube.com", "youtu.be", "facebook.com", "fb.watch", "fb.gg", "instagram.com", "instagr.am"]):
            return _yt_proxy()
        return None
    except Exception: return None

def _requests_proxies_for_url(url):
    """V59: requests.get proxies dict for WARP (http + https), or None for direct."""
    try:
        _p = _proxy_for_url(url)
        if _p: return {"http": _p, "https": _p}
    except Exception: pass
    return None

def _extract_lsd_from_html(html):
    """V73: LSD from __eqmc, required for Polaris GraphQL (FxEmbed 2299, yt-dlp). Patterns from real homepage HTML."""
    try:
        if not html: return ""
        for _pat in [r'"LSD",\[\],\{"token":"([^"]+)"\}', r'"LSD",\s*\[\],\s*\{[^}]*"token"\s*:\s*"([^"]+)"', r'"lsd"\s*:\s*"([^"]+)"', r'LSD[^"]*"token"\s*:\s*"([^"]+)"', r'"__eqmc"[^}]*"token":"([^"]+)"']:
            _m = re.search(_pat, html)
            if _m and _m.group(1): return _m.group(1)
    except Exception: pass
    return ""

def _fb_collect_media_from_json(obj):
    """V74: Recursive walk of Comet Relay store. Collects in document order:
    playable_url / playable_url_quality_hd / browser_native_hd_url / browser_native_sd_url (video),
    photo image uri / scontent / fbcdn image URLs. Dedup, filter chrome (profile_pic/static/emoji/sprite)."""
    _out = []
    try:
        def _add(_u):
            if not _u or not isinstance(_u, str): return
            _u = _u.strip()
            if not _u.startswith("http"): return
            if any(_b in _u for _b in ["profile_pic", "static", "rsrc", "emoji", "sprite", "favicon", "logo", "150x150", "s32x32", "s50x50", "s64x64"]): return
            if (".mp4" in _u.split("?")[0] or ".jpg" in _u or ".jpeg" in _u or ".png" in _u or ".webp" in _u or "scontent" in _u or "fbcdn" in _u) and _u not in _out:
                _out.append(_u)
        def _walk(_o):
            if isinstance(_o, dict):
                for _k in ("playable_url_quality_hd", "playable_url", "browser_native_hd_url", "browser_native_sd_url"):
                    if _o.get(_k): _add(_o.get(_k))
                _img = _o.get("image")
                if isinstance(_img, dict) and _img.get("uri"): _add(_img.get("uri"))
                if isinstance(_img, str): _add(_img)
                if _o.get("uri") and isinstance(_o.get("uri"), str) and ("scontent" in _o["uri"] or "fbcdn" in _o["uri"]): _add(_o["uri"])
                for _k, _v in _o.items():
                    if _k in ("playable_url_quality_hd", "playable_url", "browser_native_hd_url", "browser_native_sd_url", "image"): continue
                    _walk(_v)
            elif isinstance(_o, list):
                for _it in _o: _walk(_it)
            elif isinstance(_o, str):
                if "scontent" in _o or "fbcdn" in _o:
                    for _m in re.finditer(r"https://(?:scontent[^\s'\"]+|[^\s'\"]*\.fbcdn\.net[^\s'\"]+)", _o):
                        _add(_m.group(0).replace('\\/', '/'))
        _walk(obj)
    except Exception: pass
    return _out

_FB_COMET_CACHE = {'sess': None, 'lsd': '', 't': 0}

def _fb_comet_session():
    """V74: IG Polaris parallel - warm a curl_cffi chrome session on facebook.com, return (sess, lsd).
    www -> 302 to web.facebook.com is normal signed-out; if www bounces www<->web, ask web directly."""
    try:
        from curl_cffi import requests as _creq
    except Exception as _e:
        try: _trace(f"FB Comet V74: curl_cffi MISSING ({_e})")
        except Exception: pass
        return None, ""
    # V75: reuse warmed session for 10 min - V74 warmed 2x homepages on EVERY call (resolve + Comet + oEmbed = 3x per download, timeouts).
    try:
        import time as _t75
        if _FB_COMET_CACHE.get('sess') is not None and (_t75.time() - _FB_COMET_CACHE.get('t', 0)) < 600:
            return _FB_COMET_CACHE['sess'], _FB_COMET_CACHE.get('lsd', '')
    except Exception: pass
    _warp = None
    try: _warp = _proxy_for_url("https://www.facebook.com/")
    except Exception: pass
    try:
        _prox = {"http": _warp, "https": _warp} if _warp else None
        _sess = _creq.Session(impersonate="chrome", proxies=_prox) if _prox else _creq.Session(impersonate="chrome")
        _lsd = ""
        for _home in ["https://www.facebook.com/", "https://web.facebook.com/"]:
            try:
                _r0 = _sess.get(_home, timeout=20, headers={"Sec-Fetch-Mode": "navigate", "Sec-Fetch-Site": "none", "Sec-Fetch-User": "?1", "Upgrade-Insecure-Requests": "1"})
                _html0 = _r0.text or ""
                _lsd = _extract_lsd_from_html(_html0)
                try: _trace(f"FB Comet V74: warm {_home} HTTP {_r0.status_code} len={len(_html0)} lsd={'YES' if _lsd else 'NO'} final={str(getattr(_r0,'url',''))[:80]}")
                except Exception: pass
                if _lsd or len(_html0) > 50000: break
            except Exception as _e0:
                try: _trace(f"FB Comet V74: warm {_home} failed {str(_e0)[:80]}")
                except Exception: pass
                continue
        try:
            import time as _t75b
            _FB_COMET_CACHE['sess'] = _sess; _FB_COMET_CACHE['lsd'] = _lsd; _FB_COMET_CACHE['t'] = _t75b.time()
        except Exception: pass
        return _sess, _lsd
    except Exception as _e:
        try: _trace(f"FB Comet V74: session failed {str(_e)[:120]}")
        except Exception: pass
        return None, ""


# ---------------- V84: share login-wall follow ----------------
# V83 trace for /share/p/1JJRrj3g13: GET -> login/?next=story.php?story_fbid=..., og=NO, plugins=0, raw=2 (login page junk) -> NO_IMAGES.
# V83 gave up at the login wall. The real post is behind next= (story.php) / oEmbed canonical (/posts/<id>).
# V84: Comet tries a candidate chain - resolved canonical, next= story URL, m/web variants, original -
# and on a login wall it follows next=, tries oEmbed canonical, and tries plugins/post.php on the
# RESOLVED url (plugins for the raw share token returned 0). First candidate that yields media wins.
_FB_SHARE_CACHE = {}

def _fb_next_from_login_url(final_url):
    """Decode the next= param of a /login/?next=... URL. Returns '' when none."""
    try:
        import urllib.parse as _up84
        _qs = _up84.parse_qs(_up84.urlparse(final_url or "").query)
        _nxt = (_qs.get("next") or [""])[0]
        if _nxt:
            _nxt = _up84.unquote(_nxt)
            if _nxt.startswith("/"):
                _nxt = "https://www.facebook.com" + _nxt
            if _nxt.startswith("http") and "/login" not in _nxt:
                return _nxt
    except Exception:
        pass
    return ""

def _fb_oembed_canonical(sess, url):
    """Tokenless oEmbed -> embed HTML -> data-href canonical post URL. Returns '' when none."""
    try:
        import urllib.parse as _up84o
        _enc = _up84o.quote(url or "", safe="")
        _ro = sess.get("https://graph.facebook.com/v25.0/oembed_post?url=" + _enc, timeout=15)
        _txt = _ro.text or ""
        if not _txt.strip().startswith("{"):
            return ""
        import json as _j84o
        _jo = _j84o.loads(_txt)
        _html = _jo.get("html", "") or ""
        if not _html:
            return ""
        _soup = BeautifulSoup(_html, "html.parser")
        _el = _soup.find(attrs={"data-href": True})
        if _el:
            _href = _el.get("data-href", "") or ""
            if _href.startswith("http") and "/login" not in _href and "/share/" not in _href:
                return _href
    except Exception:
        pass
    return ""

def _fb_story_variants(url):
    """m/web variants of a facebook.com post URL. m.facebook.com sometimes serves public posts w/o login."""
    try:
        _low = (url or "").lower()
        if "facebook.com/" not in _low or "fb.watch" in _low or "fb.gg" in _low:
            return []
        import urllib.parse as _up84v
        _p = _up84v.urlparse(url)
        _path = _p.path or ""
        if not _path or _path == "/":
            return []
        _q = ("?" + _p.query) if _p.query else ""
        _out = []
        for _host in ("m.facebook.com", "web.facebook.com"):
            _v = "https://" + _host + _path + _q
            if _v not in _out:
                _out.append(_v)
        return _out
    except Exception:
        return []


def _fb_comet_via_curl_cffi(url):
    """V84 - candidate-chain Comet. V83 fetched ONE url and gave up on the login wall.
    V84: share -> resolved canonical; then for each candidate: GET; on login wall, follow next=,
    try oEmbed canonical, try plugins/post.php on the RESOLVED url, try m/web variants.
    First candidate that yields target media wins. V83 anchor filtering unchanged."""
    try:
        _trace("FB Comet V84: " + str(url)[:80])
    except Exception:
        pass
    try:
        from curl_cffi import requests as _creq
    except Exception:
        return []
    _sess, _lsd = _fb_comet_session()
    if _sess is None:
        return []
    try:
        _headers = {"Sec-Fetch-Mode": "navigate", "Sec-Fetch-Site": "none", "Sec-Fetch-User": "?1", "Upgrade-Insecure-Requests": "1", "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8"}
        if _lsd:
            _headers["X-FB-LSD"] = _lsd
        _queue = []
        _seen_q = set()
        def _push84(_u):
            if _u and isinstance(_u, str) and _u.startswith("http") and "/login" not in _u and _u not in _seen_q:
                _seen_q.add(_u)
                _queue.append(_u)
        try:
            _resolved84 = _fb_resolve_share_v74(url)
        except Exception:
            _resolved84 = url
        _push84(_resolved84)
        _push84(url)
        _tried84 = set()
        while _queue and len(_tried84) < 5:
            _cand = _queue.pop(0)
            if _cand in _tried84:
                continue
            _tried84.add(_cand)
            try:
                _trace("FB Comet V84: try " + _cand[:100])
            except Exception:
                pass
            try:
                _r = _sess.get(_cand, headers=_headers, timeout=25, allow_redirects=True)
            except Exception as _e84g:
                try:
                    _trace("FB Comet V84: GET failed " + str(_e84g)[:80])
                except Exception:
                    pass
                continue
            _txt = _r.text or ""
            _final = str(getattr(_r, "url", "") or "")
            try:
                _trace("FB Comet V84: GET HTTP " + str(_r.status_code) + " len=" + str(len(_txt)) + " final=" + _final[:100])
            except Exception:
                pass
            _is_login84 = ("/login" in _final or "/checkpoint" in _final or "Log in to Facebook" in _txt[:3000])
            if _is_login84:
                _plug84 = []
                try:
                    _plug84 = _fb_plugins_urls(_sess, _cand, _headers)
                except Exception:
                    _plug84 = []
                if _plug84:
                    _kept84 = _fb_filter_images(_plug84)
                    if _kept84:
                        try:
                            _trace("FB Comet V84: OK via plugins on login-walled candidate, " + str(len(_kept84)))
                        except Exception:
                            pass
                        return _kept84[:20]
                _nxt84 = _fb_next_from_login_url(_final)
                if _nxt84:
                    _push84(_nxt84)
                _canon84 = ""
                try:
                    _canon84 = _fb_oembed_canonical(_sess, _cand)
                except Exception:
                    _canon84 = ""
                if _canon84:
                    _push84(_canon84)
                for _v84 in _fb_story_variants(_cand):
                    _push84(_v84)
                if _nxt84:
                    for _v84b in _fb_story_variants(_nxt84):
                        _push84(_v84b)
                try:
                    _trace("FB Comet V84: login wall, queued next/oembed/variants")
                except Exception:
                    pass
                continue
            _og_video = ""
            _og_image = ""
            try:
                _soup84 = BeautifulSoup(_txt, "html.parser")
                _mv = _soup84.find("meta", property="og:video")
                if _mv and _mv.get("content"):
                    _og_video = _mv.get("content")
                _mi = _soup84.find("meta", property="og:image")
                if _mi and _mi.get("content"):
                    _og_image = _mi.get("content")
            except Exception:
                pass
            _plugins = []
            try:
                _plugins = _fb_plugins_urls(_sess, _cand, _headers)
            except Exception:
                _plugins = []
            _raw = []
            try:
                for _m in re.finditer(r'<script[^>]+type="application/json"[^>]*data-sjs[^>]*>(.*?)</script>', _txt, flags=re.S):
                    _chunk = _m.group(1).strip()
                    if not _chunk:
                        continue
                    try:
                        import json as _j84
                        _obj = _j84.loads(_chunk)
                    except Exception:
                        continue
                    for _u in _fb_collect_media_from_json(_obj):
                        if _u not in _raw:
                            _raw.append(_u)
            except Exception as _e:
                try:
                    _trace("FB Comet V84: data-sjs parse failed " + str(_e)[:100])
                except Exception:
                    pass
            if _raw:
                _kept = _fb_filter_to_anchor(_raw, _plugins, _og_video, _og_image)
                if _kept:
                    try:
                        _trace("FB Comet V84: OK via data-sjs, raw=" + str(len(_raw)) + " kept=" + str(len(_kept)))
                    except Exception:
                        pass
                    return _kept[:20]
            _fb_all = _fb_extract_scontent_urls(_txt)
            if _fb_all:
                _kept2 = _fb_filter_to_anchor(_fb_all, _plugins, _og_video, _og_image)
                if _kept2:
                    try:
                        _trace("FB Comet V84: OK via scontent fallback, raw=" + str(len(_fb_all)) + " kept=" + str(len(_kept2)))
                    except Exception:
                        pass
                    return _kept2[:20]
            try:
                _trace("FB Comet V84: no media on candidate, trying next")
            except Exception:
                pass
        try:
            _trace("FB Comet V84: all candidates exhausted, no media")
        except Exception:
            pass
        return []
    except Exception as _e:
        try:
            _trace("FB Comet V84: FAILED " + str(_e)[:150])
        except Exception:
            pass
        return []


def _fb_resolve_share_v74(url):
    """V84: Resolve FB /share/p|v|r/ + fb.watch. V74 returned next= (story.php) immediately and never
    tried oEmbed; story.php also login-walls, so Comet got the share token again. V84: collect
    oEmbed canonical FIRST (true /posts/<id> permalink), then next=, then final/og:url. Cached 10 min.
    Returns resolved URL or original. Never returns a /login URL."""
    try:
        _low = (url or "").lower()
        if not any(_d in _low for _d in ["facebook.com/share/", "fb.watch", "fb.gg/", "facebook.com/share"]):
            return url
        try:
            import time as _t84
            _hit = _FB_SHARE_CACHE.get(url)
            if _hit and (_t84.time() - _hit[1]) < 600:
                return _hit[0]
        except Exception:
            pass
        try:
            _trace("FB share resolve V84: " + str(url)[:80])
        except Exception:
            pass
        _sess, _lsd = _fb_comet_session()
        if _sess is None:
            return url
        try:
            import urllib.parse as _up84r
            _headers = {"Sec-Fetch-Mode": "navigate", "Sec-Fetch-Site": "none", "Sec-Fetch-User": "?1", "Upgrade-Insecure-Requests": "1"}
            _r = _sess.get(url, headers=_headers, timeout=20, allow_redirects=True)
            _final = str(getattr(_r, "url", "") or "")
            _txt = _r.text or ""
            try:
                _trace("FB share resolve V84: HTTP " + str(_r.status_code) + " len=" + str(len(_txt)) + " final=" + _final[:120])
            except Exception:
                pass
            _cands84 = []
            def _add84(_u):
                if _u and isinstance(_u, str) and _u.startswith("http") and "/login" not in _u and "/share/" not in _u and _u not in _cands84:
                    _cands84.append(_u)
            try:
                _canon84 = _fb_oembed_canonical(_sess, url)
                if _canon84:
                    _add84(_canon84)
            except Exception:
                pass
            if _final and ("/login" in _final or "/checkpoint" in _final):
                _nxt84 = _fb_next_from_login_url(_final)
                if _nxt84:
                    _add84(_nxt84)
                    try:
                        _canon84b = _fb_oembed_canonical(_sess, _nxt84)
                        if _canon84b:
                            _add84(_canon84b)
                    except Exception:
                        pass
            elif _final and _final != url:
                _add84(_final)
            try:
                _soup84r = BeautifulSoup(_txt, "html.parser")
                _og84 = _soup84r.find("meta", property="og:url")
                if _og84 and _og84.get("content"):
                    _add84(_og84.get("content"))
                _lk84 = _soup84r.find("link", rel="canonical")
                if _lk84 and _lk84.get("href"):
                    _add84(_lk84.get("href"))
            except Exception:
                pass
            if _cands84:
                _best84 = _cands84[0]
                try:
                    import time as _t84b
                    _FB_SHARE_CACHE[url] = (_best84, _t84b.time())
                except Exception:
                    pass
                try:
                    _trace("FB share resolve V84: -> " + _best84[:100])
                except Exception:
                    pass
                return _best84
            try:
                _trace("FB share resolve V84: FAILED - no canonical/next. Returning share URL; Comet will try candidates.")
            except Exception:
                pass
            return url
        except Exception as _e:
            try:
                _trace("FB share resolve V84: failed " + str(_e)[:100])
            except Exception:
                pass
            return url
    except Exception:
        return url

def _resolve_share_link(url):
    """V74: Delegate to single-attempt curl_cffi+LSD resolver. Old V55-V73 loop did 3 hosts x 4 UAs x WARP->DIRECT = 12 login-wall hits.
    mbasic is dead (Sep 2026 redirects to login), login is not a proxy block, so retrying never helped."""
    try:
        return _fb_resolve_share_v74(url)
    except Exception:
        return url

def _fb_via_oembed(url):
    """V84: resolve share -> canonical first, then plugins/post.php on the RESOLVED url (plugins for the raw share token returned 0)."""
    try:
        try:
            _url84 = _fb_resolve_share_v74(url)
        except Exception:
            _url84 = url
        _sess84, _lsd84 = _fb_comet_session()
        if _sess84 is None:
            return []
        _headers84 = {"Sec-Fetch-Mode": "navigate", "Sec-Fetch-Site": "none", "Sec-Fetch-User": "?1", "Upgrade-Insecure-Requests": "1"}
        _found84 = _fb_plugins_urls(_sess84, _url84, _headers84)
        if not _found84 and _url84 != url:
            try:
                _found84 = _fb_plugins_urls(_sess84, url, _headers84)
            except Exception:
                _found84 = []
        _found84 = _fb_filter_images(_found84)
        if _found84:
            try:
                _trace("FB plugins/post V84: " + str(len(_found84)) + " image(s)")
            except Exception:
                pass
            return _found84[:20]
        return []
    except Exception:
        return []


def _fb_via_mbasic(url):
    """V74: RETIRED. mbasic.facebook.com is gone (Sep 2026: every mbasic path redirects to the login form; deeper links tagged refsrc=deprecated).
    V62 premise 'mbasic serves public posts without login' is no longer true - it just burns requests on the login wall.
    Kept as stub so old callers do not crash; always returns []. Use _fb_comet_via_curl_cffi instead."""
    try: _trace("FB mbasic V74: skipped - mbasic retired Sep 2026, redirects to login")
    except Exception: pass
    return []


# ---------------- V83: post-only filtering ----------------
# V82 bug: _fb_collect_media_from_json walked the WHOLE Relay store, so one post page
# returned 47 URLs: target photo + sidebar/feed posts + page logo + blank profile
# placeholders + blurred preview copies of the same photos. The bot then sent 20 junk items.
# V83 fix: anchor to the TARGET post only. og:video/og:image + plugins/post.php (an embed
# that contains ONLY the target post) give us the target photo/video IDs. Comet candidates
# whose photo ID is not in the anchor set are sidebar/feed junk -> dropped. Then best-per-photo
# keeps the clearest (largest) copy of each photo, and _fb_dedupe_files drops tiny/blank/
# duplicate files after download. Fallbacks degrade gracefully, never crash.
def _fb_photo_ids(url):
    """Photo/video IDs in a CDN URL: long digit runs in the path + fbid-style query params."""
    try:
        _u = url or ""
        _ids = set(re.findall(r"\d{8,}", _u.split("?")[0]))
        for _m in re.finditer(r"(?:fbid|story_fbid|photo_id|video_id|id)=(\d{8,})", _u):
            _ids.add(_m.group(1))
        return _ids
    except Exception:
        return set()

def _fb_url_size_score(url):
    """Higher = clearer/larger copy of the same photo. _o (original) wins, then size tokens."""
    try:
        _low = (url or "").lower()
        _score = 100000 if ("_o." in _low or "_o_" in _low or "original" in _low) else 0
        for _m in re.finditer(r"s(\d+)x(\d+)", _low):
            _score = max(_score, int(_m.group(1)), int(_m.group(2)))
        _m = re.search(r"stp=[^&]*s(\d+)", _low)
        if _m:
            _score = max(_score, int(_m.group(1)))
        for _tok in ("s32", "s50", "s64", "s100", "s150", "s200", "s320", "thumb", "blur", "placeholder"):
            if _tok in _low:
                _score -= 5000
        return _score
    except Exception:
        return 0

def _fb_is_junk_url(url):
    """Chrome / placeholders / thumbnails. Used ONLY on non-anchor fallback, never on anchor matches."""
    try:
        _low = (url or "").lower()
        for _b in ("profile_pic", "profile.php", "images/profile", "static", "rsrc", "emoji",
                   "sprite", "favicon", "logo", "placeholder", "silhouette", "blank",
                   "default", "avatar", "cover", "sidebar", "suggested", "reaction",
                   "sticker", "s32x", "s50x", "s64x", "s100x", "s150x", "s200x", "s320x",
                   "p32x", "p50x", "p64x", "p100x", "p150x", "p200x"):
            if _b in _low:
                return True
        return False
    except Exception:
        return False

def _fb_is_video_url(url):
    """V91: is this FB CDN URL a video? .mp4 in the path, or a video.* fbcdn host
    (FB video URLs sometimes carry no .mp4 extension). Images come from scontent
    hosts, never video.* hosts, so the host check is safe."""
    try:
        _low = (url or "").lower()
        if ".mp4" in _low.split("?")[0]:
            return True
        _host = _low.split("://", 1)[-1].split("/", 1)[0]
        return _host.split(".")[0].startswith("video")
    except Exception:
        return False

def _fb_is_video_link(url):
    """V92: is this FB link a video (reel/watch/videos), not a photo post?
    Share links (/share/p|v|r/) are ambiguous, so resolve them first (cached 10 min)
    to the canonical URL, whose shape tells us: /reel/, /watch, /videos/, /video.php.
    Non-FB links are never FB videos."""
    try:
        _low = (url or "").lower()
        if "facebook.com" not in _low and "fb.watch" not in _low and "fb.gg" not in _low:
            return False
        _canon = url
        if "/share/" in _low or "fb.watch" in _low or "fb.gg" in _low:
            try:
                _canon = _resolve_share_link(url)
            except Exception:
                _canon = url
        _c = (_canon or "").lower()
        return ("/reel/" in _c or "/share/r/" in _c or "/share/v/" in _c
                or "/watch" in _c or "fb.watch" in _c or "/videos/" in _c
                or "/video.php" in _c)
    except Exception:
        return False

def _fb_stale_poster_cache(entry, url, dl_type):
    """V92: cached carousel that is photo-only for a FB video link = stale poster
    from the old bug (video failed, poster got cached as the result). Never serve it
    as a video - fall through to a fresh download, which overwrites the entry."""
    try:
        if dl_type != "video":
            return False
        if not _fb_is_video_link(url):
            return False
        _items = (entry or {}).get("items") or []
        if not _items:
            return False
        return not any((it or {}).get("kind") == "video" for it in _items)
    except Exception:
        return False

def _fb_best_per_photo(urls):
    """Group candidates by photo ID (or normalized base path), keep the clearest URL per photo.
    V91: a video beats its own poster frame. The video and its poster share the same
    numeric ID, and the poster used to win on size score (_o. original bonus), so FB
    reels delivered a still frame instead of the video. Within one ID group, video
    always wins; images still compete on size score among themselves, so photo
    posts are unchanged."""
    try:
        _groups = {}
        _order = []
        for _u in urls or []:
            if not _u or not isinstance(_u, str):
                continue
            _ids = _fb_photo_ids(_u)
            _key = ("id", sorted(_ids)[0]) if _ids else ("base", _u.split("?")[0].lower())
            if _key not in _groups:
                _groups[_key] = _u
                _order.append(_key)
            else:
                _cur = _groups[_key]
                _new_video = _fb_is_video_url(_u)
                _cur_video = _fb_is_video_url(_cur)
                if _new_video and not _cur_video:
                    _groups[_key] = _u
                elif _new_video == _cur_video and _fb_url_size_score(_u) > _fb_url_size_score(_cur):
                    _groups[_key] = _u
        return [_groups[_k] for _k in _order]
    except Exception:
        return list(urls or [])

def _fb_extract_scontent_urls(html_text):
    """Quote-safe scontent/fbcdn extraction. Pattern has no quote chars, so it cannot break like V75."""
    _out = []
    try:
        import html as _h83
        for _raw in re.findall(r"https://[^\s<>]+", html_text or ""):
            _u = _raw
            while _u and _u[-1] in (chr(34), chr(39), chr(41), chr(93), chr(44), chr(59), chr(92)):
                _u = _u[:-1]
            while _u and _u[0] in (chr(34), chr(39), chr(40), chr(91)):
                _u = _u[1:]
            _u = _h83.unescape(_u).replace(chr(92) + "/", "/")
            _low = _u.lower()
            if ("scontent" in _low or "fbcdn" in _low) and (".jpg" in _low or ".jpeg" in _low or ".png" in _low or ".webp" in _low or ".mp4" in _low):
                if _u not in _out:
                    _out.append(_u)
    except Exception:
        pass
    return _out

def _fb_plugins_urls(sess, url, headers):
    """plugins/post.php embed contains ONLY the target post -> its scontent URLs are the anchor."""
    try:
        import urllib.parse as _up83
        _enc = _up83.quote(url or "", safe="")
        _rp = sess.get("https://www.facebook.com/plugins/post.php?href=" + _enc + "&show_text=true&width=500", headers=headers, timeout=20)
        _txt = _rp.text or ""
        _found = _fb_extract_scontent_urls(_txt)
        _found = [u for u in _found if not _fb_is_junk_url(u)]
        try:
            _trace("FB V83: plugins embed HTTP " + str(_rp.status_code) + " len=" + str(len(_txt)) + " urls=" + str(len(_found)))
        except Exception:
            pass
        return _found
    except Exception:
        return []

def _fb_filter_to_anchor(candidates, anchor_urls, og_video, og_image):
    """Keep only Comet candidates that belong to the target post (photo-ID overlap with anchor set)."""
    try:
        _anchor_ids = set()
        for _a in (anchor_urls or []):
            _anchor_ids |= _fb_photo_ids(_a)
        for _a in (og_video, og_image):
            if _a:
                _anchor_ids |= _fb_photo_ids(_a)
        try:
            _trace("FB V83: raw=" + str(len(candidates or [])) + " anchor_urls=" + str(len(anchor_urls or [])) + " anchor_ids=" + str(len(_anchor_ids)) + " og_video=" + ("YES" if og_video else "NO") + " og_image=" + ("YES" if og_image else "NO"))
        except Exception:
            pass
        if og_video:
            _vids = [u for u in (candidates or []) if _fb_is_video_url(u)]
            _matched = [u for u in _vids if (_fb_photo_ids(u) & _anchor_ids)]
            if _matched:
                return _fb_best_per_photo(_matched)
            _clean_og = og_video
            if _clean_og and _clean_og.startswith("http"):
                return [_clean_og]
        if _anchor_ids:
            _matched = [u for u in (candidates or []) if (_fb_photo_ids(u) & _anchor_ids)]
            if _matched:
                return _fb_best_per_photo(_matched)
        if og_image and not _fb_is_junk_url(og_image):
            return [og_image]
        _cleaned = [u for u in (candidates or []) if not _fb_is_junk_url(u)]
        return _fb_best_per_photo(_cleaned)
    except Exception:
        return list(candidates or [])

def _fb_image_size(path):
    """(w,h) without PIL: JPEG SOF + PNG header. Returns (0,0) when unknown."""
    try:
        import struct as _st83
        with open(path, "rb") as _f:
            _head = _f.read(32)
        if _head[:3] == b"\xff\xd8\xff":
            with open(path, "rb") as _f:
                _data = _f.read()
            _i = 2
            while _i < len(_data) - 9:
                if _data[_i] != 0xFF:
                    _i += 1
                    continue
                _marker = _data[_i + 1]
                if _marker in (0xC0, 0xC1, 0xC2):
                    _h = _st83.unpack(">H", _data[_i + 5:_i + 7])[0]
                    _w = _st83.unpack(">H", _data[_i + 7:_i + 9])[0]
                    return (_w, _h)
                if _marker in (0xD8, 0x01) or 0xD0 <= _marker <= 0xD7:
                    _i += 2
                    continue
                _ln = _st83.unpack(">H", _data[_i + 2:_i + 4])[0]
                _i += 2 + _ln
        elif _head[:8] == b"\x89PNG\r\n\x1a\n":
            _w, _h = _st83.unpack(">II", _head[16:24])
            return (_w, _h)
    except Exception:
        pass
    return (0, 0)

def _fb_dedupe_files(paths):
    """FB-only post-download cleanup: drop tiny / blank / exact-duplicate / blurred-duplicate files."""
    try:
        _kept = []
        _hashes = set()
        _pil = None
        try:
            from PIL import Image as _PILImage, ImageStat as _PILStat
            _pil = (_PILImage, _PILStat)
        except Exception:
            _pil = None
        _ahashes = []
        for _p in paths or []:
            try:
                if not _p or not os.path.exists(_p):
                    continue
                _ext = os.path.splitext(_p)[1].lower()
                _size = os.path.getsize(_p)
                if _size < 1000:
                    try:
                        os.remove(_p)
                    except Exception:
                        pass
                    continue
                if _ext in VIDEO_EXT:
                    import hashlib as _hl83
                    _h = _hl83.md5(open(_p, "rb").read()).hexdigest()
                    if _h in _hashes:
                        try:
                            os.remove(_p)
                        except Exception:
                            pass
                        continue
                    _hashes.add(_h)
                    _kept.append(_p)
                    continue
                if _ext not in PHOTO_EXT:
                    _kept.append(_p)
                    continue
                _w, _h = (0, 0)
                _ahash = None
                _is_blank = False
                if _pil is not None:
                    try:
                        _im = _pil[0].open(_p)
                        _w, _h = _im.size
                        _cx, _cy = _w // 2, _h // 2
                        _crop = _im.crop((max(0, _cx - 64), max(0, _cy - 64), min(_w, _cx + 64), min(_h, _cy + 64)))
                        _thumb = _crop.convert("L")
                        _st = _pil[1].Stat(_thumb).stddev
                        _std83 = _st[0] if _st else 999
                        _small = _crop.convert("RGB")
                        _gray = 0
                        _total = 0
                        _sat_sum = 0
                        _bri_sum = 0
                        for _px in _small.getdata():
                            _total += 1
                            _sat_sum += max(_px) - min(_px)
                            _bri_sum += sum(_px) / 3.0
                            if max(_px) - min(_px) < 10 and max(_px) > 180:
                                _gray += 1
                        _gray_frac83 = (_gray / float(_total)) if _total else 0
                        _mean_sat83 = (_sat_sum / float(_total)) if _total else 999
                        _mean_bri83 = (_bri_sum / float(_total)) if _total else 0
                        if _gray_frac83 > 0.92 and _mean_sat83 < 15 and _mean_bri83 > 190 and _std83 < 25:
                            _is_blank = True
                        _athumb = _im.convert("L").resize((16, 16))
                        _bits = []
                        _avg = sum(_athumb.getdata()) / 256.0
                        for _px in _athumb.getdata():
                            _bits.append("1" if _px >= _avg else "0")
                        _ahash = int("".join(_bits), 2)
                    except Exception:
                        _w, _h = _fb_image_size(_p)
                else:
                    _w, _h = _fb_image_size(_p)
                if _w and _h and max(_w, _h) < 300:
                    try:
                        _trace("FB V83 dedupe: drop tiny " + str(_w) + "x" + str(_h) + " " + os.path.basename(_p))
                    except Exception:
                        pass
                    try:
                        os.remove(_p)
                    except Exception:
                        pass
                    continue
                if _is_blank:
                    try:
                        _trace("FB V83 dedupe: drop blank/placeholder " + os.path.basename(_p))
                    except Exception:
                        pass
                    try:
                        os.remove(_p)
                    except Exception:
                        pass
                    continue
                import hashlib as _hl83b
                with open(_p, "rb") as _fh:
                    _h2 = _hl83b.md5(_fh.read()).hexdigest()
                if _h2 in _hashes:
                    try:
                        os.remove(_p)
                    except Exception:
                        pass
                    continue
                _hashes.add(_h2)
                if _ahash is not None:
                    _dup_idx = None
                    for _ki, _kh in enumerate(_ahashes):
                        _dist = bin(_kh[0] ^ _ahash).count("1")
                        if _dist <= 3:
                            _dup_idx = _ki
                            break
                    if _dup_idx is not None:
                        _old = _kept[_dup_idx]
                        if _size > os.path.getsize(_old):
                            try:
                                os.remove(_old)
                            except Exception:
                                pass
                            _kept[_dup_idx] = _p
                            _ahashes[_dup_idx] = (_ahash, _size)
                        else:
                            try:
                                os.remove(_p)
                            except Exception:
                                pass
                        continue
                    _ahashes.append((_ahash, _size))
                _kept.append(_p)
            except Exception:
                if _p and os.path.exists(_p):
                    _kept.append(_p)
                continue
        return _kept
    except Exception:
        return list(paths or [])


def _fb_filter_images(urls):
    """V83: junk filter + best-per-photo (keeps clearest copy of each photo). Used on fallback lists."""
    try:
        _clean = [u for u in (urls or []) if u and isinstance(u, str) and u.startswith("http") and not _fb_is_junk_url(u)]
        _clean = [u for u in _clean if (".jpg" in u.lower() or ".jpeg" in u.lower() or ".png" in u.lower() or ".webp" in u.lower() or ".mp4" in u.lower())]
        return _fb_best_per_photo(_clean)[:20]
    except Exception:
        return list(urls or [])[:20]


def _fb_images_from_share_page(url):
    """V74: Comet first (Relay store), then plugins/post.php. No mbasic, no plain-requests loop (both just hit login wall)."""
    try:
        _comet = _fb_comet_via_curl_cffi(url)
        if _comet: return _comet
    except Exception: pass
    try:
        _oem = _fb_via_oembed(url)
        if _oem: return _oem
    except Exception: pass
    try:
        if "/login" in (url or ""):
            import urllib.parse as _up58f
            _qs = _up58f.parse_qs(_up58f.urlparse(url).query)
            _next = (_qs.get("next") or [""])[0]
            if _next:
                _next = _up58f.unquote(_next)
                if _next.startswith("/"): _next = "https://www.facebook.com" + _next
                if _next.startswith("http"):
                    _c2 = _fb_comet_via_curl_cffi(_next)
                    if _c2: return _c2
    except Exception: pass
    return []



def _fetch_media_url(url, dest_base, cap_bytes, default_ext):
    """V74: Download one slide to dest_base + extension. Returns file path.
    scontent/fbcdn URLs need a real browser fingerprint - plain requests with Mozilla/5.0 gets 403/login wall.
    Try curl_cffi chrome first (same session style as Comet/Polaris), fall back to requests."""
    ext = os.path.splitext(url.split("?")[0])[1].lower()
    if ext not in (PHOTO_EXT | VIDEO_EXT):
        ext = default_ext
    path = dest_base + ext
    # curl_cffi first
    try:
        from curl_cffi import requests as _creq74f
        _warp = None
        try: _warp = _proxy_for_url(url)
        except Exception: pass
        _prox = {"http": _warp, "https": _warp} if _warp else None
        _sess = _creq74f.Session(impersonate="chrome", proxies=_prox) if _prox else _creq74f.Session(impersonate="chrome")
        _r = _sess.get(url, timeout=30)
        _ct75 = str(getattr(_r, 'headers', {}) or {}).lower()
        _head75 = (_r.content or b'')[:16]
        _is_html75 = (_head75[:5].lower() in (b'<html', b'<!doc') or b'<html' in (_r.content or b'')[:200].lower() or 'text/html' in _ct75)
        if _is_html75:
            raise ValueError('V75: HTML/login-wall, not media - fall through to requests')
        if _r.status_code == 200 and len(_r.content) > 1000:
            if len(_r.content) > cap_bytes: raise ValueError("file over size cap")
            with open(path, "wb") as f: f.write(_r.content)
            return path
    except Exception:
        pass
    with requests.get(url, headers={"User-Agent": "Mozilla/5.0"},
                      stream=True, timeout=25) as r:
        r.raise_for_status()
        size = 0
        with open(path, "wb") as f:
            for chunk in r.iter_content(65536):
                size += len(chunk)
                if size > cap_bytes:
                    f.close()
                    os.remove(path)
                    raise ValueError("file over size cap")
                f.write(chunk)
    # V75: never return an HTML login-wall saved as .jpg/.mp4 - that was breaking FB images (bot sent a 'photo' that was HTML).
    try:
        with open(path, 'rb') as _fh75: _h75 = _fh75.read(200)
        if _h75[:5].lower() in (b'<html', b'<!doc') or b'<html' in _h75.lower():
            try: os.remove(path)
            except Exception: pass
            raise ValueError('V75: HTML/login-wall, not media')
    except ValueError: raise
    except Exception: pass
    return path


def _shortcode_to_media_id(shortcode):
    """V73: shortcode IS base64url(media_id). Vette lesson 2026-08-13: instagramMediaId replaces a lookup with arithmetic. Alphabet A-Za-z0-9-_ . Df3AvgvDV-T -> 19-digit media_id."""
    try:
        _alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
        _v = 0
        for _c in (shortcode or "").strip():
            if _c not in _alpha: continue
            _v = _v * 64 + _alpha.index(_c)
        return str(_v) if _v else ""
    except Exception: return ""

def _collect_ig_media_from_json(obj):
    """V73: Recursive walk - Polaris shapes differ by doc_id: xdt_api__v1__media__shortcode__web_info.items[0], polaris root, /api/v1/media/info items[0]. Collect carousel_media/video_versions/image_versions2 in order, dedup."""
    _out = []
    try:
        def _add(_u):
            if _u and isinstance(_u, str) and _u.startswith("http") and _u not in _out: _out.append(_u)
        def _walk(_o):
            if isinstance(_o, dict):
                # carousel first (preserves order)
                if isinstance(_o.get("carousel_media"), list):
                    for _cm in _o["carousel_media"]:
                        if isinstance(_cm, dict):
                            if isinstance(_cm.get("video_versions"), list) and _cm["video_versions"]: _add(_cm["video_versions"][0].get("url"))
                            elif isinstance(_cm.get("image_versions2"), dict):
                                _c = _cm["image_versions2"].get("candidates") or []
                                if _c: _add(_c[0].get("url"))
                    # do NOT walk into carousel again below - but still walk other keys
                if isinstance(_o.get("video_versions"), list) and _o["video_versions"] and "carousel_media" not in _o:
                    _add(_o["video_versions"][0].get("url"))
                if isinstance(_o.get("image_versions2"), dict) and "carousel_media" not in _o:
                    _c2 = _o["image_versions2"].get("candidates") or []
                    if _c2: _add(_c2[0].get("url"))
                # video_url / display_url (xdt_shortcode_media legacy)
                if _o.get("video_url"): _add(_o["video_url"])
                if _o.get("display_url"): _add(_o["display_url"])
                for _k, _v in _o.items():
                    if _k in ("carousel_media", "video_versions", "image_versions2", "video_url", "display_url"): continue
                    _walk(_v)
            elif isinstance(_o, list):
                for _it in _o: _walk(_it)
        _walk(obj)
    except Exception: pass
    return _out

def _ig_polaris_via_curl_cffi(shortcode):
    """V85 - port of V73 Polaris (V84 had NO Polaris: IG was yt-dlp -> gallery-dl -> Instaloader, carousels failed).
    V73 - FIXES V72 401 len=119 / 200 len=90.
    V72 BUG: POSTed to /graphql/query with {shortcode} + only csrftoken. FxEmbed 2299 / yt-dlp #17075 actually do:
      POST https://www.instagram.com/api/graphql with {media_id} (shortcode decoded base64, NOT shortcode string)
      + LSD from __eqmc in homepage HTML + X-ASBD-ID 359341 + X-FB-LSD + X-FB-Friendly-Name + get_ruling_for_content warm-up
      + body lsd, fb_api_caller_class=RelayModern, fb_api_req_friendly_name=PolarisLoggedOutDesktopWWWPostRootContentQuery, server_timestamps=true, doc_id 27130156389949648
    V72 also went DIRECT from Render IP, not via WARP that Instaloader used. V73 routes via _proxy_for_url (WARP) like Instaloader.
    FALLBACK: /api/v1/media/<media_id>/info/ - the endpoint the logged-in web client itself calls (Vette lesson 2026-08-13). It returns video_versions even when GraphQL answers {"errors":[{"message":"execution error"}],"data":null} for doc_id 8845758582119845.
    LOGS BODY SNIPPET for 401/200-empty so next trace shows WHAT Instagram said, not just len.
    """
    try: _trace(f"IG Polaris V85: shortcode={shortcode} media_id={_shortcode_to_media_id(shortcode)} (WARP={bool(_proxy_for_url('https://www.instagram.com/'))})")
    except Exception: pass
    try:
        from curl_cffi import requests as _creq
    except Exception as _e:
        try: _trace(f"IG Polaris V85: curl_cffi MISSING ({_e}) - add curl_cffi<0.16")
        except Exception: pass
        return [], False
    _media_id = _shortcode_to_media_id(shortcode)
    _warp = None
    try: _warp = _proxy_for_url("https://www.instagram.com/")
    except Exception: pass
    try:
        _prox = {"http": _warp, "https": _warp} if _warp else None
        _sess = _creq.Session(impersonate="chrome", proxies=_prox) if _prox else _creq.Session(impersonate="chrome")
        # 1) Warm homepage - cookies + LSD
        _r0 = _sess.get("https://www.instagram.com/", timeout=20)
        _csrf = ""
        try:
            for _k, _v in _sess.cookies.items():
                if _k == "csrftoken": _csrf = _v
        except Exception: pass
        _html0 = ""
        try: _html0 = _r0.text or ""
        except Exception: pass
        _lsd = _extract_lsd_from_html(_html0)
        try: _trace(f"IG Polaris V85: homepage HTTP {_r0.status_code} csrftoken={'YES' if _csrf else 'NO'} lsd={'YES len='+str(len(_lsd)) if _lsd else 'NO (Polaris will fail without it)'}")
        except Exception: pass
        _base_h = {"X-IG-App-ID": "936619743392459", "X-ASBD-ID": "359341", "X-IG-WWW-Claim": "0", "X-CSRFToken": _csrf, "Referer": f"https://www.instagram.com/p/{shortcode}/", "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"}
        # 2) get_ruling_for_content warm-up (FxEmbed) - status ok = logged-out API will grant content
        try:
            _rr = _sess.get(f"https://www.instagram.com/api/v1/web/get_ruling_for_content/?content_type=MEDIA&target_id={_media_id}", headers=dict(_base_h, **{"Accept": "*/*", "Origin": "https://www.instagram.com"}), timeout=15)
            try: _trace(f"IG Polaris V85: ruling HTTP {_rr.status_code} body={(_rr.text or '')[:120]}")
            except Exception: pass
        except Exception as _e: 
            try: _trace(f"IG Polaris V85: ruling failed {str(_e)[:80]}")
            except Exception: pass
        # 3a) CORRECT Polaris: /api/graphql with media_id + LSD
        try:
            import json as _j73
            _body = {"lsd": _lsd, "fb_api_caller_class": "RelayModern", "fb_api_req_friendly_name": "PolarisLoggedOutDesktopWWWPostRootContentQuery", "server_timestamps": "true", "variables": _j73.dumps({"media_id": _media_id}), "doc_id": "27130156389949648"}
            _h73 = dict(_base_h, **{"Content-Type": "application/x-www-form-urlencoded", "X-FB-Friendly-Name": "PolarisLoggedOutDesktopWWWPostRootContentQuery", "X-FB-LSD": _lsd, "X-Requested-With": "XMLHttpRequest"})
            _r = _sess.post("https://www.instagram.com/api/graphql", headers=_h73, data=_body, timeout=25)
            _txt = _r.text or ""
            try: _trace(f"IG Polaris V85: /api/graphql doc 27130156389949648 -> HTTP {_r.status_code} len={len(_txt)} body={_txt[:200]}")
            except Exception: pass
            if _r.status_code == 200 and _txt.strip().startswith("{"):
                try:
                    _out = _collect_ig_media_from_json(_r.json())
                    if _out:
                        try: _trace(f"IG Polaris V85: OK via /api/graphql PolarisLoggedOut, {len(_out)} item(s)")
                        except Exception: pass
                        return _out, ("carousel_media" in _txt)
                except Exception: pass
        except Exception as _e73:
            try: _trace(f"IG Polaris V85: /api/graphql error {str(_e73)[:120]}")
            except Exception: pass
        # 3b) /api/v1/media/<id>/info/ - works when GraphQL errors (Vette 2026-08-13)
        try:
            _r2 = _sess.get(f"https://www.instagram.com/api/v1/media/{_media_id}/info/", headers=dict(_base_h, **{"Accept": "application/json"}), timeout=25)
            _t2 = _r2.text or ""
            try: _trace(f"IG Polaris V85: /api/v1/media/info -> HTTP {_r2.status_code} len={len(_t2)} body={_t2[:200]}")
            except Exception: pass
            if _r2.status_code == 200 and _t2.strip().startswith("{"):
                try:
                    _out2 = _collect_ig_media_from_json(_r2.json())
                    if _out2:
                        try: _trace(f"IG Polaris V85: OK via /api/v1/media/info, {len(_out2)} item(s)")
                        except Exception: pass
                        return _out2, ("carousel_media" in _t2)
                except Exception: pass
        except Exception as _e73b:
            try: _trace(f"IG Polaris V85: /api/v1/media/info error {str(_e73b)[:120]}")
            except Exception: pass
        # 3c) Legacy /graphql/query with shortcode + full headers (gallery-dl 9564 shape, but WITH LSD/ASBD)
        try:
            import json as _j73c
            _payload = {"doc_id": "27128499623469141", "variables": _j73c.dumps({"shortcode": shortcode, "[STRIPPED 66 bytes]": False})}
            _h73c = dict(_base_h, **{"X-FB-LSD": _lsd, "X-Requested-With": "XMLHttpRequest"})
            _r3 = _sess.post("https://www.instagram.com/graphql/query", headers=_h73c, data=_payload, timeout=25)
            _t3 = _r3.text or ""
            try: _trace(f"IG Polaris V85: /graphql/query doc 27128499623469141 -> HTTP {_r3.status_code} len={len(_t3)} body={_t3[:200]}")
            except Exception: pass
            if _r3.status_code == 200 and _t3.strip().startswith("{"):
                try:
                    _out3 = _collect_ig_media_from_json(_r3.json())
                    if _out3:
                        try: _trace(f"IG Polaris V85: OK via /graphql/query PolarisPostRoot, {len(_out3)} item(s)")
                        except Exception: pass
                        return _out3, ("carousel_media" in _t3)
                except Exception: pass
        except Exception as _e73c:
            try: _trace(f"IG Polaris V85: /graphql/query error {str(_e73c)[:120]}")
            except Exception: pass
        try: _trace("IG Polaris V85: all 3 paths empty - check body snippets above: 401=login_required (needs LSD+ruling), 200 len~90={data:{}} (wrong variables), 200 login-wall HTML (IP blocked)")
        except Exception: pass
        return [], False
    except Exception as _e:
        try: _trace(f"IG Polaris V85: FAILED {str(_e)[:150]}")
        except Exception: pass
        return [], False

def _ig_polaris_files(url, output_dir, cap_bytes):
    """V85: Polaris URLs -> downloaded files. Returns (files, is_carousel)."""
    try:
        _m85 = re.search(r"/(p|reel|tv)/([A-Za-z0-9_-]+)", url or "")
        if not _m85:
            return [], False
        _urls85, _is_car85 = _ig_polaris_via_curl_cffi(_m85.group(2))
        if not _urls85:
            return [], _is_car85
        _folder85 = os.path.join(output_dir, f"igp_{uuid.uuid4().hex[:10]}")
        os.makedirs(_folder85, exist_ok=True)
        _files85 = []
        for _i85, _u85 in enumerate(_urls85[:MAX_CAROUSEL_ITEMS], start=1):
            try:
                _ext85 = ".mp4" if ".mp4" in _u85.split("?")[0] else ".jpg"
                _files85.append(_fetch_media_url(_u85, os.path.join(_folder85, f"{_i85:03d}"), cap_bytes, _ext85))
            except Exception as _e85:
                try:
                    _trace(f"IG Polaris: slide {_i85} failed: {type(_e85).__name__}: {str(_e85)[:100]}")
                except Exception:
                    pass
        try:
            _trace(f"IG Polaris: downloaded {len(_files85)} file(s), carousel={_is_car85}")
        except Exception:
            pass
        return _files85, _is_car85
    except Exception as _e:
        try:
            _trace(f"IG Polaris files FAILED {type(_e).__name__}: {str(_e)[:120]}")
        except Exception:
            pass
        return [], False

def _instaloader_worker(shortcode, folder, cap_bytes):
    kwargs = dict(quiet=True, sleep=False, max_connection_attempts=1,
                  request_timeout=20, download_comments=False,
                  download_geotags=False, save_metadata=False)
    try:
        loader = instaloader.Instaloader(fatal_status_codes=[429], **kwargs)
    except TypeError:                       # older Instaloader version
        loader = instaloader.Instaloader(**kwargs)
    post = instaloader.Post.from_shortcode(loader.context, shortcode)
    _trace(f"instaloader: post found, typename={post.typename}, items={post.mediacount}")

    items = []   # (url, default_extension) in post order
    if post.typename == "GraphSidecar":
        for node in post.get_sidecar_nodes():
            if node.is_video and node.video_url:
                items.append((node.video_url, ".mp4"))
            else:
                items.append((node.display_url, ".jpg"))
    else:
        if post.is_video and post.video_url:
            items.append((post.video_url, ".mp4"))
        else:
            items.append((post.url, ".jpg"))
    _trace(f"instaloader: {len(items)} slide URL(s) read")

    files = []
    for i, (u, ext) in enumerate(items[:MAX_CAROUSEL_ITEMS], start=1):
        try:
            files.append(_fetch_media_url(u, os.path.join(folder, f"{i:03d}"), cap_bytes, ext))
        except Exception as e:
            _trace(f"instaloader: slide {i} failed: {type(e).__name__}: {str(e)[:120]}")
    return files


def download_instagram_post(url, output_dir, cap_bytes, min_items=2):
    """V85: Polaris FIRST (V73, carousel_media in order), Instaloader fallback with a hard 40s limit. Returns [] on any failure."""
    low = url.lower()
    if "instagram.com" not in low and "instagr.am" not in low:
        return []
    match = re.search(r"/(?:p|reel|tv)/([A-Za-z0-9_-]+)", url)
    if not match:
        _trace("instaloader: no shortcode in link")
        return []
    # V85: Polaris first - it returns the full carousel, Instaloader only sees singles reliably.
    try:
        _pf85, _is_car85 = _ig_polaris_files(url, output_dir, cap_bytes)
        if _pf85:
            if (not _is_car85 or len(_pf85) >= 2) and len(_pf85) >= min_items:
                try:
                    _trace(f"RESULT: OK via IG Polaris, {len(_pf85)} item(s)")
                except Exception:
                    pass
                return _pf85
            # Partial carousel from Polaris (1 slide of a carousel) - discard, give Instaloader a chance at all slides.
            try:
                _trace(f"IG Polaris: carousel but only {len(_pf85)} file(s), falling through to Instaloader")
            except Exception:
                pass
            try:
                shutil.rmtree(os.path.dirname(_pf85[0]), ignore_errors=True)
            except Exception:
                pass
    except Exception as _e85p:
        try:
            _trace(f"IG Polaris: FAILED {type(_e85p).__name__}: {str(_e85p)[:120]}")
        except Exception:
            pass
    if instaloader is None:
        _trace("instaloader: not installed")
        return []
    folder = os.path.join(output_dir, f"insta_{uuid.uuid4().hex[:10]}")
    os.makedirs(folder, exist_ok=True)
    ex = concurrent.futures.ThreadPoolExecutor(max_workers=1)
    try:
        fut = ex.submit(_instaloader_worker, match.group(1), folder, cap_bytes)
        files = fut.result(timeout=40)
        _trace(f"instaloader: downloaded {len(files)} file(s)")
        if len(files) >= min_items:
            return files
    except concurrent.futures.TimeoutError:
        _trace("instaloader: TIMEOUT after 40s (Instagram throttling/blocking)")
    except Exception as exc:
        _trace(f"instaloader: FAILED {type(exc).__name__}: {str(exc)[:200]}")
    finally:
        ex.shutdown(wait=False)
    shutil.rmtree(folder, ignore_errors=True)
    return []


YT_POST_RE = re.compile(r'youtube\.com/post/([A-Za-z0-9_-]+)')


def _find_first(node, key):
    if isinstance(node, dict):
        if key in node:
            return node[key]
        for v in node.values():
            r = _find_first(v, key)
            if r is not None:
                return r
    elif isinstance(node, list):
        for v in node:
            r = _find_first(v, key)
            if r is not None:
                return r
    return None


def _collect_post_images(node, out):
    """Collect the largest URL of every image in a YouTube community post, in order."""
    if isinstance(node, dict):
        if "backstageImageRenderer" in node:
            thumbs = ((node["backstageImageRenderer"].get("image") or {}).get("thumbnails")) or []
            if thumbs and thumbs[-1].get("url"):
                out.append(thumbs[-1]["url"])
            return
        for v in node.values():
            _collect_post_images(v, out)
    elif isinstance(node, list):
        for v in node:
            _collect_post_images(v, out)


def download_youtube_post(url, output_dir, cap_bytes):
    """Download the images of a YouTube community post. No cookies. Returns [] on failure."""
    m = YT_POST_RE.search(url)
    if not m:
        return []
    post_url = f"https://www.youtube.com/post/{m.group(1)}"
    folder = os.path.join(output_dir, f"ytpost_{uuid.uuid4().hex[:10]}")
    os.makedirs(folder, exist_ok=True)
    try:
        r = requests.get(post_url, timeout=20, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9"}, cookies={"CONSENT": "YES+1"})
        _trace(f"yt-post: HTTP {r.status_code}, final={r.url[:60]}")
        if "google.com/sorry" in r.url or "consent.youtube.com" in r.url:
            _trace("yt-post: blocked by Google (sorry/consent page)")
            return []
        mm = re.search(r"ytInitialData\s*=\s*(\{.*?\});\s*</script>", r.text, re.DOTALL)
        if not mm:
            _trace("yt-post: ytInitialData not found in page")
            return []
        data = json.loads(mm.group(1))
        post = _find_first(data, "backstagePostRenderer") or data   # stay inside the main post
        urls = []
        _collect_post_images(post, urls)
        urls = list(dict.fromkeys(urls))[:MAX_CAROUSEL_ITEMS]        # drop duplicates, keep order
        _trace(f"yt-post: {len(urls)} image URL(s) found")
        files = []
        for i, u in enumerate(urls, start=1):
            big = re.sub(r"=s\d+", "=s2048", u, count=1)              # ask for a large version
            try:
                files.append(_fetch_media_url(big, os.path.join(folder, f"{i:03d}"), cap_bytes, ".jpg"))
            except Exception:
                try:
                    files.append(_fetch_media_url(u, os.path.join(folder, f"{i:03d}"), cap_bytes, ".jpg"))
                except Exception as e:
                    _trace(f"yt-post: image {i} failed: {type(e).__name__}")
        if files:
            _trace(f"RESULT: youtube post OK, {len(files)} image(s)")
            return files
    except Exception as e:
        _trace(f"yt-post: FAILED {type(e).__name__}: {str(e)[:150]}")
    shutil.rmtree(folder, ignore_errors=True)
    return []



# ============================================================
# V97 X / TWITTER MIXED CAROUSEL - fxtwitter FIRST.
# A tweet can hold 1 video + up to 3 photos (like the screenshots
# in the user's report). yt-dlp reports such a tweet as a SINGLE
# video (photos hidden), so download_carousel used to return []
# and the caller fell back to ONE file (the poster / one image).
# fxtwitter's free API returns ALL media of a public tweet in
# post order, no auth, so it is tried FIRST for X only.
# If it fails (API down, deleted/private tweet), fall through
# to the existing yt-dlp -> gallery-dl chain. Nothing else changes.
# ============================================================
def _x_dedupe_files(paths):
    """V97: drop exact-duplicate files (same size + same md5). Unlike the FB
    dedupe, do NOT drop near-duplicates - X carousel screenshots of comment
    threads look alike but are all different content the user wants."""
    _kept, _seen = [], set()
    for _p in paths or []:
        try:
            if not _p or not os.path.exists(_p):
                continue
            _key = (os.path.getsize(_p), hashlib.md5(open(_p, "rb").read()).hexdigest())
            if _key in _seen:
                try: os.remove(_p)
                except Exception: pass
                continue
            _seen.add(_key)
            _kept.append(_p)
        except Exception:
            continue
    return _kept


def _x_via_fxtwitter(url, folder, cap_bytes):
    """V97: return [paths] in post order for an X/Twitter status, else []."""
    try:
        _m = re.search(r"/(?:status|statuses)/(\d+)", url or "")
        if not _m:
            return []
        _sid = _m.group(1)
        _r = requests.get(f"https://api.fxtwitter.com/status/{_sid}",
                          headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
        if _r.status_code != 200:
            return []
        _j = _r.json() or {}
        _tweet = _j.get("tweet") or {}
        _media = _tweet.get("media") or {}
        # media.all is post order (video + photos mixed). Fall back to
        # photos + videos if `all` is missing (order lost, but all items kept).
        _items = _media.get("all") or ((_media.get("photos") or []) + (_media.get("videos") or []))
        if not _items:
            return []
        _files = []
        for _i, _it in enumerate(_items, start=1):
            try:
                _type = str((_it or {}).get("type") or "").lower()
                _u = (_it or {}).get("url") or ""
                if not _u:
                    # video items sometimes carry variants instead of a direct url
                    _vars = (_it or {}).get("variants") or []
                    _mp4s = [v for v in _vars if isinstance(v, dict) and ".mp4" in str(v.get("url") or "")]
                    if _mp4s:
                        _mp4s.sort(key=lambda v: int(v.get("bitrate") or 0), reverse=True)
                        _u = _mp4s[0].get("url") or ""
                        _type = "video"
                if not _u or ".m3u8" in _u.lower():
                    continue
                _is_vid = (_type == "video" or _type == "animated_gif" or ".mp4" in _u.split("?")[0].lower())
                _ext = ".mp4" if _is_vid else ".jpg"
                _files.append(_fetch_media_url(_u, os.path.join(folder, f"{_i:03d}"), cap_bytes, _ext))
            except Exception:
                continue
        return _x_dedupe_files(_files)
    except Exception:
        return []


def download_carousel(url, output_dir, cap_bytes, http_headers=None):
    """Return [paths] (post order) for a multi-item OR single-photo post, else [].
    No cookies. Every step writes one line to LAST_CAROUSEL_TRACE."""
    # V82: FB /share/ -> real post URL first (single curl_cffi attempt, V74). No-op for non-FB.
    try:
        url = _resolve_share_link(url)
    except Exception:
        pass
    LAST_CAROUSEL_TRACE.clear()
    low = url.lower()
    if "youtube.com/post/" in low:
        _trace("start (youtube post)")
        return download_youtube_post(url, output_dir, cap_bytes)
    if not any(d in low for d in CAROUSEL_DOMAINS):
        return []
    _trace("start")

    folder = os.path.join(output_dir, f"car_{uuid.uuid4().hex[:10]}")
    os.makedirs(folder, exist_ok=True)
    files, ytdlp_failed, gallery_ran = [], False, False
    try:
        # ---- 0) V97 X/Twitter FIRST - fxtwitter returns the FULL mixed set ----
        # (video + photos, post order). yt-dlp sees it as a single video.
        if "twitter.com" in low or "x.com" in low:
            try:
                _x97 = _x_via_fxtwitter(url, folder, cap_bytes)
                if _x97:
                    _trace(f"RESULT: OK via fxtwitter, {len(_x97)} item(s)")
                    return _x97
                _trace("fxtwitter: no media, falling through to yt-dlp")
            except Exception as _e97:
                _trace(f"fxtwitter error: {str(_e97)[:100]}")
        # ---- 0) V82 FB Comet FIRST (ported V74) - bypasses yt-dlp/gallery-dl for FB ----
        # yt-dlp says 'Unsupported URL' for /share/, gallery-dl exit=64. Comet reads the page's own
        # Relay store, so it works for /share/, /posts/, /photo.php, /reel/, fb.watch - no cookies for public posts.
        if "facebook.com" in low or "fb.watch" in low or "fb.gg" in low:
            try:
                _comet_urls = _fb_comet_via_curl_cffi(url)
                if _comet_urls:
                    _trace(f"FB Comet: {len(_comet_urls)} media URL(s) found")
                    _comet_files = []
                    for _i, _u in enumerate(_comet_urls[:MAX_CAROUSEL_ITEMS], start=1):
                        try:
                            _ext = ".mp4" if _fb_is_video_url(_u) else ".jpg"
                            _comet_files.append(_fetch_media_url(_u, os.path.join(folder, f"{_i:03d}"), cap_bytes, _ext))
                        except Exception as _e74: _trace(f"FB Comet file {_i} failed: {type(_e74).__name__}")
                    _comet_files = _fb_dedupe_files(_comet_files)
                    if _comet_files:
                        if _fb_is_video_link(url):
                            _vids92 = [p for p in _comet_files if os.path.splitext(p)[1].lower() in VIDEO_EXT]
                            if _vids92:
                                _trace(f"RESULT: OK via FB Comet, {len(_vids92)} video(s) (dropped poster frame(s))")
                                return _vids92
                            _trace("FB Comet: images-only for a video link, falling through to yt-dlp")
                        else:
                            _trace(f"RESULT: OK via FB Comet, {len(_comet_files)} item(s)")
                            return _comet_files
            except Exception as _e74: _trace(f"FB Comet failed: {type(_e74).__name__}: {str(_e74)[:120]}")
        # ---- 1) yt-dlp ----
        try:
            base = {"quiet": True, "no_warnings": True, "noplaylist": False,
                    "playlistend": MAX_CAROUSEL_ITEMS, "ignoreerrors": True,
                    "socket_timeout": 15}
            if http_headers: base["http_headers"] = http_headers
            with yt_dlp.YoutubeDL(dict(base, skip_download=True)) as ydl:
                info = ydl.extract_info(url, download=False)
            entries = [e for e in (info or {}).get("entries") or [] if e]
            _trace(f"yt-dlp: info={'none' if info is None else 'ok'}, entries={len(entries)}")
            vf = [f for f in (info or {}).get("formats") or [] if f.get("vcodec") not in (None, "none")]
            if info and not entries and vf:
                if "twitter.com" in low or "x.com" in low:
                    # V97: yt-dlp reports a mixed X tweet as a single video
                    # (photos hidden). Do NOT bail - fall through so
                    # gallery-dl below can fetch the full set.
                    _trace("yt-dlp: single video, but X may hide photos - trying gallery-dl")
                else:
                    _trace("yt-dlp: single video, not a carousel")
                    shutil.rmtree(folder, ignore_errors=True)
                    return []
            if len(entries) >= 2:
                opts = dict(base)
                opts.update({
                    "outtmpl": os.path.join(folder, "%(autonumber)03d_%(id)s.%(ext)s"),
                    "format": "bv*[height<=1080]+ba/b[height<=1080]/bv*+ba/b",
                    "merge_output_format": "mp4",
                    "max_filesize": cap_bytes,
                })
                try:
                    import imageio_ffmpeg
                    opts["ffmpeg_location"] = imageio_ffmpeg.get_ffmpeg_exe()
                except Exception:
                    pass
                with yt_dlp.YoutubeDL(opts) as ydl:
                    ydl.extract_info(url, download=True)
            elif info is None:
                ytdlp_failed = True
        except Exception as e:
            _trace(f"yt-dlp: FAILED {type(e).__name__}: {str(e)[:150]}")
            ytdlp_failed = True

        files = sorted(_collect_media(folder))
        _trace(f"after yt-dlp: {len(files)} file(s)")

        # ---- 2) gallery-dl (45s limit, 1 retry): photo posts and slideshows ----
        _x97_mixed = ("twitter.com" in low or "x.com" in low)
        if len(files) < 2 and (ytdlp_failed or not files or _x97_mixed):
            try:
                gallery_ran = True
                r = subprocess.run(
                    [sys.executable, "-m", "gallery_dl", "-D", folder, "--no-mtime",
                     "-R", "1", "--http-timeout", "15",
                     "--range", f"1-{MAX_CAROUSEL_ITEMS}", url],
                    capture_output=True, text=True, timeout=45)
                files = _collect_media(folder)
                files.sort(key=os.path.getmtime)
                err = (r.stderr or r.stdout or "").strip().replace("\n", " ")[-160:]
                _trace(f"gallery-dl: exit={r.returncode}, files={len(files)}, msg={err}")
            except subprocess.TimeoutExpired:
                _trace("gallery-dl: TIMEOUT after 45s")
                files = _collect_media(folder)
            except Exception as e:
                _trace(f"gallery-dl: FAILED {type(e).__name__}: {str(e)[:150]}")

        # ---- 3) Instaloader (Instagram only); a single photo is fine too ----
        if not files and ("instagram.com" in low or "instagr.am" in low):
            insta_files = download_instagram_post(url, output_dir, cap_bytes, min_items=1)
            if len(insta_files) >= 1:
                _trace(f"RESULT: OK via instaloader, {len(insta_files)} item(s)")
                return insta_files

        # ---- 3c) V82 FB scrape fallback: Comet (cached session) + plugins/post.php, after gallery-dl ----
        if not files and ("facebook.com" in low or "fb.watch" in low):
            try:
                _fb_urls = _fb_images_from_share_page(url)
                if _fb_urls:
                    _trace(f"FB scrape: {len(_fb_urls)} image URL(s) found")
                    _fb_files = []
                    for _i, _u in enumerate(_fb_urls[:MAX_CAROUSEL_ITEMS], start=1):
                        try: _fb_files.append(_fetch_media_url(_u, os.path.join(folder, f"{_i:03d}"), cap_bytes, ".mp4" if _fb_is_video_url(_u) else ".jpg"))
                        except Exception: continue
                    _fb_files = _fb_dedupe_files(_fb_files)
                    if _fb_files:
                        if _fb_is_video_link(url):
                            _vids92 = [p for p in _fb_files if os.path.splitext(p)[1].lower() in VIDEO_EXT]
                            if _vids92:
                                _trace(f"RESULT: OK via FB scrape, {len(_vids92)} video(s) (dropped poster frame(s))")
                                return _vids92
                            _trace("FB scrape: images-only for a video link, falling through")
                        else:
                            _trace(f"RESULT: OK via FB scrape, {len(_fb_files)} item(s)")
                            return _fb_files
            except Exception as _e55: _trace(f"FB scrape failed: {type(_e55).__name__}")
        files = [p for p in files if os.path.getsize(p) <= cap_bytes][:MAX_CAROUSEL_ITEMS]
        # 2+ files is a carousel. Exactly 1 file is accepted only when it came from the
        # photo-post fallback (gallery-dl), so normal single videos are not touched.
        if len(files) >= 2 or (len(files) == 1 and gallery_ran):
            if _fb_is_video_link(url):
                _vids92 = [p for p in files if os.path.splitext(p)[1].lower() in VIDEO_EXT]
                if _vids92:
                    _trace(f"RESULT: OK, {len(_vids92)} video(s) (dropped poster frame(s))")
                    return _vids92
                _trace("carousel: images-only for a video link, not returning poster")
            else:
                _trace(f"RESULT: OK, {len(files)} item(s)")
                return files
        _trace("RESULT: no carousel obtained -> old single-image code will run")
    except Exception as e:
        _trace(f"download_carousel crashed: {type(e).__name__}: {e}")
    shutil.rmtree(folder, ignore_errors=True)
    return []


# ---------------------------- sending ---------------------------------
def _media(kind, src, **kw):
    if kind == "video":
        return InputMediaVideo(media=src, supports_streaming=True, **kw)
    return InputMediaPhoto(media=src, **kw)


def _item_from_msg(m):
    mid = m.message_id
    if getattr(m, "photo", None): return {"kind": "photo", "file_id": m.photo[-1].file_id, "message_id": mid}
    if getattr(m, "video", None): return {"kind": "video", "file_id": m.video.file_id, "message_id": mid}
    if getattr(m, "document", None): return {"kind": "document", "file_id": m.document.file_id, "message_id": mid}
    return None


async def _send_items(bot, chat_id, items, caption=None):
    """items: [{'kind': photo|video|document, 'src': file handle OR file_id}].
    Albums of 10. Returns [{'kind','file_id','message_id'}]."""
    out = []
    # WEB4+X1: one retry if Telegram send times out (X memes).
    async def _send_retry(_make_coro, _srcs):
        try:
            return await _make_coro()
        except Exception as _e_send:
            if type(_e_send).__name__ not in ("TimedOut", "NetworkError"):
                raise
            logger.warning(f"send timed out, retry once: {_e_send}")
            for _src in _srcs:
                try: _src.seek(0)
                except Exception: pass
            await asyncio.sleep(2)
            return await _make_coro()
    albumable = [i for i in items if i["kind"] in ("photo", "video")]
    docs = [i for i in items if i["kind"] == "document"]
    first = True
    for s in range(0, len(albumable), 10):
        chunk = albumable[s:s + 10]
        cap = {"caption": caption, "parse_mode": "Markdown"} if (first and caption) else {}
        if len(chunk) == 1:
            it = chunk[0]
            if it["kind"] == "video":
                msgs = [await _send_retry(lambda: bot.send_video(chat_id=chat_id, video=it["src"], supports_streaming=True, **cap), [it["src"]])]
            else:
                msgs = [await _send_retry(lambda: bot.send_photo(chat_id=chat_id, photo=it["src"], **cap), [it["src"]])]
        else:
            msgs = list(await _send_retry(lambda: bot.send_media_group(chat_id=chat_id, media=[_media(it["kind"], it["src"], **(cap if j == 0 else {})) for j, it in enumerate(chunk)]), [it["src"] for it in chunk]))
        out += [x for x in (_item_from_msg(m) for m in msgs) if x]
        first = False
        await asyncio.sleep(1)
    for it in docs:
        m = await _send_retry(lambda it=it: bot.send_document(chat_id=chat_id, document=it["src"]), [it["src"]])
        x = _item_from_msg(m)
        if x: out.append(x)
    return out


async def send_carousel(bot, chat_id, file_paths, ckey, status_msg=None, send_video_file_fn=None):
    """Send downloaded files. Returns list of {'kind','file_id','message_id'}."""
    caption = f"📸 {len(file_paths)} items `{ckey}`"
    results, big_videos = [], []
    with ExitStack() as stack:
        items = []
        for p in file_paths:
            ext, size = os.path.splitext(p)[1].lower(), os.path.getsize(p)
            if ext in VIDEO_EXT and size <= BOT_API_LIMIT_BYTES:
                items.append({"kind": "video", "src": stack.enter_context(open(p, "rb"))})
            elif ext in VIDEO_EXT:
                big_videos.append(p)
            elif ext in PHOTO_EXT and size <= 10 * 1024 * 1024:
                items.append({"kind": "photo", "src": stack.enter_context(open(p, "rb"))})
            else:  # odd format or >10MB image -> as a file
                items.append({"kind": "document", "src": stack.enter_context(open(p, "rb"))})
        results += await _send_items(bot, chat_id, items, caption)
    for p in big_videos:
        if not send_video_file_fn:
            continue
        try:
            m = await send_video_file_fn(bot, chat_id, chat_id, p, f"🎬 `{ckey}`", "Markdown", status_msg)
            results.append({"kind": "video", "file_id": m.video.file_id, "message_id": m.message_id})
        except Exception as e:
            logger.error(f"carousel big video fail: {e}")
    return results


# ---------------------------- caching ---------------------------------
async def save_carousel_cache(bot, ckey, results, size):
    """Back up to the vault channel and store file_ids in the download cache."""
    vault_ids = []
    try:
        vault_items = [{"kind": r["kind"], "src": r["file_id"]} for r in results]
        sent = await _send_items(bot, VIDEO_VAULT_ID, vault_items, caption=None)
        vault_ids = [s["message_id"] for s in sent]
    except Exception as e:
        logger.error(f"carousel vault save: {e}")
    cache = load_json_file(CACHE_FILE)
    cache[ckey] = {
        "type": "carousel", "timestamp": time.time(), "hits": 0, "size": size,
        "items": [{"kind": r["kind"], "file_id": r["file_id"]} for r in results],
        "vault_msg_ids": vault_ids,
    }
    save_json_file(CACHE_FILE, cache)


async def send_cached_carousel(bot, chat_id, entry, ckey):
    """Instant resend from cache. Returns list of sent message ids.
    Falls back to copying from the vault channel if file_ids stop working."""
    caption = f"⚡ 📸 {len(entry['items'])} items `{ckey}`"
    try:
        items = [{"kind": i["kind"], "src": i["file_id"]} for i in entry["items"]]
        sent = await _send_items(bot, chat_id, items, caption)
        return [s["message_id"] for s in sent]
    except Exception as e:
        logger.error(f"cached carousel file_id send failed {ckey}: {e}")
    ids = []
    for vid in entry.get("vault_msg_ids", []):
        m = await bot.copy_message(chat_id=chat_id, from_chat_id=VIDEO_VAULT_ID, message_id=vid)
        ids.append(m.message_id)
    if not ids:
        raise RuntimeError("CAROUSEL_CACHE_EMPTY")
    return ids
# ======================== END PASTE ==================================


def download_with_lux(url, output_dir, cap_bytes, cookiefile=None, timeout_sec=240):
    """Run the optional Lux binary as a last-resort video downloader."""
    lux_bin = os.getenv(
        "LUX_BIN",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), ".bin", "lux")
    )
    if not os.path.isfile(lux_bin) or not os.access(lux_bin, os.X_OK):
        lux_bin = shutil.which("lux")
    if not lux_bin:
        logger.info("Lux fallback skipped: binary is not installed.")
        return None

    folder = os.path.join(output_dir, f"lux_{uuid.uuid4().hex[:10]}")
    os.makedirs(folder, exist_ok=True)
    output_name = f"media_{uuid.uuid4().hex[:8]}"
    command = [lux_bin, "-retry", "2", "-n", "4", "-o", folder, "-O", output_name]
    if cookiefile and os.path.isfile(cookiefile):
        command.extend(["-c", cookiefile])
    command.append(url)

    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout_sec)
        candidates = []
        for root, _, names in os.walk(folder):
            for name in names:
                path = os.path.join(root, name)
                if os.path.isfile(path) and os.path.getsize(path) > 1000:
                    candidates.append(path)
        candidates.sort(key=os.path.getmtime)
        candidates = [
            path for path in candidates
            if os.path.splitext(path)[1].lower() in VIDEO_EXT
            and os.path.getsize(path) <= cap_bytes
        ]
        if result.returncode == 0 and candidates:
            chosen = candidates[-1]
            # Keep only the chosen result; remove Lux side files.
            for path in candidates:
                if path != chosen:
                    try:
                        os.remove(path)
                    except OSError:
                        pass
            return chosen
        detail = (result.stderr or result.stdout or "").strip().splitlines()
        logger.warning("Lux fallback did not produce a usable video: %s",
                       detail[-1][:200] if detail else f"exit={result.returncode}")
    except subprocess.TimeoutExpired:
        logger.warning("Lux fallback timed out.")
    except Exception as exc:
        logger.warning(f"Lux fallback failed: {type(exc).__name__}: {str(exc)[:180]}")
    shutil.rmtree(folder, ignore_errors=True)
    return None


def download_media_engine(url: str, download_type: str, max_mb=None, user_id=None, progress_key=None, preferred_quality=None):
    cap_mb = int(max_mb or get_mtproto_max_mb())
    cap_bytes = cap_mb * 1024 * 1024
    output_dir = "downloads"
    os.makedirs(output_dir, exist_ok=True)
    # PART 2: file-cache hit BEFORE any fresh download (key = link only, quality ignored).
    # Safe because save_to_file_cache() is only called for single-file video/audio/images
    # downloads — carousel URLs never write a single-file entry, so a hit here means the
    # same link previously produced exactly this kind of file.
    # V15: if user picked an explicit video quality, skip on-disk file-cache.
    # V13/V14 poisoned it (360p content saved as _720p). Fresh download guarantees the picked quality.
    # Telegram cache (stores real quality) still handles instant hits. No probing - probing hung V14.
    _skip_file_cache = (download_type == "video" and preferred_quality and str(preferred_quality).lower() not in ("", "auto"))
    if download_type in ("video", "audio", "images") and not _skip_file_cache:
        _cached = get_cached_file(url, download_type, preferred_quality=preferred_quality)
        if _cached:
            _copy = os.path.join(output_dir, os.path.basename(_cached))
            try:
                shutil.copyfile(_cached, _copy)
                _label = "audio" if download_type == "audio" else ("original" if download_type == "images" else "cached")
                return [_copy], _label, f"{os.path.getsize(_copy)/(1024*1024):.1f}MB"
            except Exception:
                pass
    http_headers = {'User-Agent': 'Mozilla/5.0'}
    cookiefile = None
    if "tiktok.com" in url.lower() and os.path.exists("tiktok_cookies.txt"): cookiefile = "tiktok_cookies.txt"
    elif os.path.exists("cookies.txt"): cookiefile = "cookies.txt"
    # V76: YouTube ONLY gets V51 opts (web_embedded + WARP). TikTok/FB/IG get V35 exact opts (PROXY_URL=None = DIRECT, no impersonate, no extractor_args).
    _is_yt76 = ('youtube.com' in url.lower() or 'youtu.be' in url.lower())
    _diag_dl = bool(_is_yt76 and download_type == 'video')
    if _diag_dl:
        _diag_stage("download: engine started", f"type={download_type} quality={preferred_quality or 'auto'} cap_mb={cap_mb} skip_file_cache={_skip_file_cache} {_diag_memory_info()}")
    if _is_yt76:
        ydl_opts = _yt_ydl_opts_for_youtube({'http_headers': http_headers}, _diag_label="download clients=web_embedded,tv,android_vr,web,mweb,ios,android fetch_pot=auto" if _diag_dl else None)
    else:
        ydl_opts = {'quiet': True, 'no_warnings': True, 'http_headers': http_headers, 'proxy': PROXY_URL}
    # PART 1: clean progress (users) / debug log (admin) — hook records, poller edits Telegram message
    if user_id is not None and progress_key:
        ydl_opts['progress_hooks'] = [make_progress_hook(user_id, progress_key)]
    if cookiefile: ydl_opts['cookiefile'] = cookiefile

    # ===== EDIT A: carousel branch (no cookies passed here) =====
    if download_type in ('video', 'images'):
        if _diag_dl:
            _diag_stage("download: carousel check starting", "YouTube single video should return no carousel")
        car = download_carousel(url, output_dir, cap_bytes, http_headers)
        if _diag_dl:
            _diag_stage("download: carousel check returned", f"files={len(car or [])}")
        if car:
            total = sum(os.path.getsize(p) for p in car)
            return car, "carousel", f"{total/(1024*1024):.1f}MB"
    # ============================================================
    
    if download_type == 'audio':
        # V80 FIX (Music download hang): audio had NO fallback, video had 3.
        # V79 audio tried only bestaudio/best on WARP, no timeout, no DIRECT fallback.
        # If WARP is slow or web_embedded has no bestaudio for this video, it hung to the 420s timeout.
        # Now: YouTube audio gets same idea as V78 video - WARP format-chain, then DIRECT format-chain, each with 30s socket timeout, fail fast.
        # Non-YouTube audio keeps V15 exact behaviour.
        if _is_yt76:
            # M1 MUSIC FIX: no Deno, light clients first, one try per client.
            _audio_last_err = None
            _audio_blocked = False
            _audio_proxy = None
            try: _audio_proxy = _yt_proxy()
            except Exception: _audio_proxy = None
            # M2: cheap no-JS cookie/direct ways before QuickJS.
            _audio_attempts = [
                ("visionos", ["visionos"], False, "none", "warp"),
                ("android_vr", ["android_vr"], False, "none", "warp"),
            ]
            if cookiefile:
                _audio_attempts += [
                    ("visionos_cookies", ["visionos"], True, "none", "warp"),
                    ("android_vr_cookies", ["android_vr"], True, "none", "warp"),
                ]
            _audio_attempts.append(("meta_clients", ["web_embedded", "tv", "android_vr"], True, "none", "warp"))
            _audio_attempts.append(("visionos_direct", ["visionos"], False, "none", "direct"))
            if cookiefile:
                _audio_attempts.append(("visionos_direct_cookies", ["visionos"], True, "none", "direct"))
            _audio_attempts.append(("web_embedded_qjs", ["web_embedded"], False, "quickjs", "warp"))
            if cookiefile:
                _audio_attempts += [
                    ("web_embedded_qjs_cookies", ["web_embedded"], True, "quickjs", "warp"),
                    ("web_qjs_cookies", ["web"], True, "quickjs", "warp"),
                ]
            _qjs_audio = None
            _qjs_audio_checked = False
            for _alabel, _aclients, _acookies, _aruntime, _aroute in _audio_attempts:
                try:
                    _opts_a = {'quiet': True, 'no_warnings': True, 'http_headers': http_headers, 'socket_timeout': 20, 'retries': 1, 'extractor_retries': 1, 'fragment_retries': 3}
                    if _audio_proxy and _aroute != "direct": _opts_a['proxy'] = _audio_proxy
                    if _acookies and cookiefile: _opts_a['cookiefile'] = cookiefile
                    _opts_a['extractor_args'] = {'youtube': {'player_client': list(_aclients), 'fetch_pot': ['never']}}
                    if _aruntime == "quickjs":
                        if not _qjs_audio_checked:
                            _qjs_audio_checked = True
                            try: _qjs_audio = _ensure_qjs()
                            except Exception: _qjs_audio = None
                        if not _qjs_audio:
                            continue
                        _opts_a['js_runtimes'] = {'quickjs': {'path': _qjs_audio}}
                        try:
                            if not _yt_ejs_available(): _opts_a['remote_components'] = {'ejs:github'}
                        except Exception: pass
                    else:
                        _opts_a['js_runtimes'] = {}
                    if user_id is not None and progress_key: _opts_a['progress_hooks'] = [make_progress_hook(user_id, progress_key)]
                    _opts_a.update({'format': 'bestaudio/best', 'outtmpl': os.path.join(output_dir, '%(id)s.%(ext)s'), 'postprocessors': [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3', 'preferredquality': '192'}], 'ffmpeg_location': ffmpeg_path, 'max_filesize': cap_bytes})
                    logger.info(f"Music audio attempt {_alabel} route={_aroute} runtime={_aruntime}")
                    with yt_dlp.YoutubeDL(_opts_a) as ydl:
                        info = ydl.extract_info(url, download=True)
                        base = os.path.splitext(ydl.prepare_filename(info))[0]
                        path = f"{base}.mp3"
                        if os.path.exists(path):
                            if os.path.getsize(path) > cap_bytes:
                                os.remove(path)
                                raise ValueError("FILE_TOO_LARGE")
                            save_to_file_cache(url, "audio", path)
                            return [path], "audio", f"{os.path.getsize(path)/(1024*1024):.1f}MB"
                    raise ValueError("FILE_NOT_FOUND")
                except ValueError as _ve:
                    if str(_ve) == "FILE_TOO_LARGE":
                        raise
                    _audio_last_err = _ve
                    logger.warning(f"Music audio {_alabel} no file, next client")
                except Exception as _ae:
                    _audio_last_err = _ae
                    _m = str(_ae).lower()
                    if ("not a bot" in _m or "sign in to confirm" in _m or "429" in _m or "403" in _m or "forbidden" in _m or "failed to extract" in _m or "player response" in _m or "no video formats" in _m or "unable to download" in _m or "requested format" in _m):
                        _audio_blocked = True
                    logger.warning(f"Music audio {_alabel} failed: {type(_ae).__name__}: {str(_ae)[:250]}")
                try:
                    import gc as _gc_audio
                    _gc_audio.collect()
                except Exception:
                    pass
            if _audio_blocked:
                raise ValueError(f"SITE_BLOCKED: {str(_audio_last_err)[:250] if _audio_last_err else 'no detail'}")
            if _audio_last_err is not None:
                raise _audio_last_err
            raise ValueError("FILE_NOT_FOUND")
        # Non-YouTube: V15 exact behaviour
        for _attempt in range(2):
            try:
                ydl_opts.update({'format': 'bestaudio/best', 'outtmpl': os.path.join(output_dir, '%(id)s.%(ext)s'), 'postprocessors': [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3', 'preferredquality': '192'}], 'ffmpeg_location': ffmpeg_path, 'max_filesize': cap_bytes})
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    base = os.path.splitext(ydl.prepare_filename(info))[0]
                    path = f"{base}.mp3"
                    if os.path.exists(path):
                        if os.path.getsize(path) > cap_bytes:
                            os.remove(path)
                            raise ValueError("FILE_TOO_LARGE")
                        save_to_file_cache(url, "audio", path)  # PART 2: cache fresh file for next time
                        return [path], "audio", f"{os.path.getsize(path)/(1024*1024):.1f}MB"
                raise ValueError("FILE_NOT_FOUND")
            except ValueError:
                raise
            except Exception as _ae:
                _m = str(_ae).lower()
                _blocked = ("not a bot" in _m or "sign in to confirm" in _m or "429" in _m or "403" in _m or "forbidden" in _m or "failed to extract" in _m or "player response" in _m or "no video formats" in _m or "unable to download" in _m)
                if _blocked and _attempt == 0:
                    try:
                        import time as _t_retry
                        _t_retry.sleep(5)
                    except Exception:
                        pass
                    continue
                if _blocked:
                    raise ValueError("SITE_BLOCKED")
                raise
        raise ValueError("FILE_NOT_FOUND")
    elif download_type == 'images':
        # V82: FB single-photo via Comet first (carousel already tried it, but carousel returns []
        # when yt-dlp succeeds with 0 files and gallery never runs - this is the second chance).
        if "facebook.com" in url.lower() or "fb.watch" in url.lower() or "fb.gg" in url.lower():
            try:
                _fb82_urls = _fb_images_from_share_page(url)
                if _fb82_urls:
                    _fb82_paths = []
                    for _i82, _u82 in enumerate(_fb82_urls[:MAX_CAROUSEL_ITEMS], start=1):
                        try:
                            _ext82 = ".mp4" if _fb_is_video_url(_u82) else ".jpg"
                            _fb82_paths.append(_fetch_media_url(_u82, os.path.join(output_dir, f"img_{int(time.time())}_{_i82:02d}"), cap_bytes, _ext82))
                        except Exception:
                            continue
                    _fb82_paths = _fb_dedupe_files(_fb82_paths)
                    if _fb82_paths:
                        _total82 = sum(os.path.getsize(p) for p in _fb82_paths)
                        save_to_file_cache(url, "images", _fb82_paths[0])
                        return _fb82_paths, "carousel" if len(_fb82_paths) > 1 else "original", f"{_total82/(1024*1024):.1f}MB"
            except Exception:
                pass
        img_url = scrape_html_images(url, cookiefile)
        if img_url:
            data = requests.get(img_url, headers=http_headers, timeout=15).content
            path = os.path.join(output_dir, f"img_{int(time.time())}.jpg")
            with open(path, 'wb') as f: f.write(data)
            if os.path.getsize(path) > 1000:
                save_to_file_cache(url, "images", path)  # PART 2
                return [path], "original", f"{os.path.getsize(path)/(1024*1024):.1f}MB"
        raise ValueError("NO_IMAGES")
    else:
        # V92: yt-dlp cannot read FB /share/ links ("Unsupported URL") - resolve to the
        # canonical reel/watch URL for the download attempt. Cache saves below still use
        # the original `url`, so cached share links keep working.
        _dl_url = url
        if "facebook.com/share/" in url.lower() or "fb.watch" in url.lower() or "fb.gg" in url.lower():
            try: _dl_url = _resolve_share_link(url)
            except Exception: _dl_url = url
        # V88: YouTube's bot-check is non-deterministic - gate EVERY fallback on the
        # whole set, never on one string, or fallbacks desync and the raw error escapes.
        _NO_FMT = ("requested format", "player response", "failed to extract", "no video formats", "unable to download")
        if _is_yt76:
            # DIAG4-FIX3: bound each YouTube video attempt. Without this, one extraction
            # can sit through yt-dlp default retries with no progress hook and no stage report.
            ydl_opts.update({'socket_timeout': 20, 'retries': 1, 'extractor_retries': 1, 'fragment_retries': 3})
            if _diag_dl:
                _diag_stage("download: video opts ready", f"proxy={'yes' if ydl_opts.get('proxy') else 'no'} cookies={'yes' if ydl_opts.get('cookiefile') else 'no'} socket_timeout=20 retries=1 extractor_retries=1 fragment_retries=3")
        if _is_yt76:
            # DIAG7-FIX6: no-Deno YouTube chain. DIAG6: visionos formats=0 for a
            # made-for-kids style Short, then Deno 227MB + Python 208MB hit the
            # 512MB cgroup and restarted. So: visionos first; then web_embedded /
            # tv_samsung with tiny QuickJS (signed-out, then cookies); then
            # android_vr and the metadata combo with no JS runtime. A probe that
            # meets the selected quality downloads immediately. Lower probes are
            # kept as candidates and the best one downloads after the chain, so
            # the user gets a real file at its actual quality instead of a restart.
            # YouTube video never falls through to the Deno tiers below.
            _pref_num = 0
            try:
                _pref_num = int(str(preferred_quality or "").lower().replace("p", ""))
            except Exception:
                _pref_num = 0
            _need_res = _pref_num if _pref_num else 720
            _sort_res = _pref_num if _pref_num else 1080
            _candidates = []
            _download_tried = set()
            _yt_chain_err = None
            _yt_chain_blocked = False
            _yt_chain_too_big = False
            _qjs_path = None
            _ejs_ok = _yt_ejs_available()
            # DIAG8: exclude Premium enhanced-bitrate ids and HLS protocols.
            # DIAG7 chose f616 Premium HLS at 1080p; video finished, attempt then
            # failed and escalated to QuickJS. Normal https DASH only here.
            _SAFE_FMT = ("bv*[format_id!=?616][format_id!=?356][format_id!=?721]"
                         "[protocol!=?m3u8][protocol!=?m3u8_native]"
                         "+ba[protocol!=?m3u8][protocol!=?m3u8_native]"
                         "/b[format_id!=?616][format_id!=?356][format_id!=?721]"
                         "[protocol!=?m3u8][protocol!=?m3u8_native]")
            # DIAG9+WEB2: last-round only. ios/web_safari return HLS formats;
            # the safe format above throws them all away.
            _HLS_FMT = ("bv*[format_id!=?616][format_id!=?356][format_id!=?721]"
                        "+ba/b[format_id!=?616][format_id!=?356][format_id!=?721]")

            def _pp_hook(_d):
                try:
                    if _diag_dl:
                        _diag_stage(f"download: postprocessor {_d.get('status')}", f"name={_d.get('postprocessor')} file={os.path.basename(str((_d.get('info_dict') or {}).get('filepath') or ''))}")
                except Exception:
                    pass

            def _cgroup_headroom_mb():
                try:
                    _cur = int(open("/sys/fs/cgroup/memory.current").read().strip())
                    _max = int(open("/sys/fs/cgroup/memory.max").read().strip())
                    _inactive = 0
                    for _line in open("/sys/fs/cgroup/memory.stat"):
                        if _line.startswith("inactive_file "):
                            _inactive = int(_line.split()[1])
                            break
                    return (_max - (_cur - _inactive)) // (1024 * 1024)
                except Exception:
                    return 999

            def _qual_label(_actual, _fallback=0):
                try:
                    _actual = int(_actual or 0)
                except Exception:
                    _actual = 0
                if not _actual:
                    try:
                        _actual = int(_fallback or 0)
                    except Exception:
                        _actual = 0
                if _actual >= 1080: return "1080p"
                if _actual >= 720: return "720p"
                if _actual >= 480: return "480p"
                if _actual >= 360: return "360p"
                if _actual >= 240: return "240p"
                return f"{_actual}p" if _actual else "unknown"

            def _note_chain_error(_exc):
                nonlocal _yt_chain_err, _yt_chain_blocked, _yt_chain_too_big
                _yt_chain_err = _exc
                _msg = str(_exc).lower()
                if "file_too_large" in _msg:
                    _yt_chain_too_big = True
                if any(_x in _msg for _x in ("not a bot", "sign in to confirm", "429", "403", "forbidden")):
                    _yt_chain_blocked = True

            def _add_candidate(_cand):
                if not _cand:
                    return
                if any(_c[0] == _cand[0] for _c in _candidates):
                    return
                _candidates.append(_cand)
                _candidates.sort(key=lambda _c: _c[1], reverse=True)
                del _candidates[4:]

            def _download_candidate(_cand):
                _label, _max_res, _opts, _info = _cand
                if _diag_dl:
                    _diag_stage(f"download: {_label} download starting", f"max_res={_max_res} need_res={_need_res} {_diag_memory_info()}")
                with yt_dlp.YoutubeDL(_opts) as _ydl:
                    try:
                        _info_dl = _ydl.process_ie_result(_info, download=True)
                    except AttributeError:
                        _info_dl = _ydl.extract_info(_dl_url, download=True)
                    _info_use = _info_dl if isinstance(_info_dl, dict) else _info
                    _path = _ydl.prepare_filename(_info_use)
                    if not os.path.exists(_path) and os.path.exists(os.path.splitext(_path)[0] + ".mp4"):
                        _path = os.path.splitext(_path)[0] + ".mp4"
                    if os.path.exists(_path) and os.path.getsize(_path) > 1000:
                        if os.path.getsize(_path) > cap_bytes:
                            os.remove(_path)
                            raise ValueError("FILE_TOO_LARGE")
                        _w2 = int(_info_use.get('width') or 0)
                        _h2 = int(_info_use.get('height') or 0)
                        _actual = min(_w2, _h2) if (_w2 and _h2) else max(_w2, _h2)
                        _qual = _qual_label(_actual, _max_res)
                        if _diag_dl:
                            _diag_stage(f"download: {_label} download returned", f"path={os.path.basename(_path)} quality={_qual} size_mb={os.path.getsize(_path)/(1024*1024):.1f} {_diag_memory_info()}")
                        # Only cache at/above the requested quality; a lower
                        # fallback must not poison later auto downloads.
                        if (_actual or _max_res) >= _need_res:
                            save_to_file_cache(url, "video", _path)
                        return [_path], _qual, f"{os.path.getsize(_path)/(1024*1024):.1f}MB"
                    if _diag_dl:
                        _diag_stage(f"download: {_label} produced no file", f"path={_path}")
                    return None

            def _try_download(_cand):
                _download_tried.add(_cand[0])
                try:
                    return _download_candidate(_cand)
                except Exception as _e_dl:
                    _note_chain_error(_e_dl)
                    if _diag_dl:
                        _diag_stage(f"download: {_cand[0]} download failed", f"{type(_e_dl).__name__}: {str(_e_dl)[:350]}")
                    return None

            class _YtWarnLogger:
                # DIAG9+WEB2: yt-dlp warnings were hidden by no_warnings, so
                # formats=4 gave no reason. Capture them for the report.
                def __init__(self):
                    self.msgs = []
                    self.pot_msgs = []
                def _keep_pot(self, _m):
                    _t = str(_m or "").strip()
                    _low = _t.lower()
                    if "[pot" in _low or "po token" in _low or "pot provider" in _low:
                        self.pot_msgs.append(_t[:220])
                def debug(self, _m):
                    self._keep_pot(_m)
                def info(self, _m):
                    self._keep_pot(_m)
                def warning(self, _m):
                    _t = str(_m or "").replace("WARNING: ", "").strip()
                    if _t:
                        self.msgs.append(_t[:220])
                def error(self, _m):
                    _t = str(_m or "").replace("ERROR: ", "").strip()
                    if _t:
                        self.msgs.append(_t[:220])
                def text(self):
                    _parts = self.pot_msgs[-2:] + self.msgs[-2:]
                    return " || ".join(_parts)[:420] or "none"

            def _probe_attempt(_label, _clients, _use_cookies, _runtime, _route="warp", _sort_override=None, _fetch_pot="never", _allow_hls=False, _pot_cli=None):
                _warn_logger = _YtWarnLogger()
                _opts = dict(ydl_opts)
                if _route == "direct":
                    _opts.pop('proxy', None)
                if _use_cookies and cookiefile:
                    _opts['cookiefile'] = cookiefile
                else:
                    _opts.pop('cookiefile', None)
                _eff_sort = _sort_override or _sort_res
                _opts.update({
                    'extractor_args': {'youtube': {'player_client': list(_clients), 'fetch_pot': [_fetch_pot]}, **({'youtubepot-bgutilcli': {'cli_path': [_pot_cli]}} if _pot_cli else {})},
                    'logger': _warn_logger, 'no_warnings': False, 'verbose': bool(_pot_cli),
                    'ignore_no_formats_error': True,
                    'socket_timeout': 20, 'retries': 1, 'extractor_retries': 1, 'fragment_retries': 3,
                    'format': _HLS_FMT if _allow_hls else _SAFE_FMT, 'format_sort': [f'res:{_eff_sort}'],
                    'postprocessor_hooks': [_pp_hook],
                    'outtmpl': os.path.join(output_dir, f'%(id)s_{_label}.%(ext)s'),
                    'merge_output_format': 'mp4', 'ffmpeg_location': ffmpeg_path, 'max_filesize': cap_bytes,
                })
                if _runtime == "quickjs" and _qjs_path:
                    _opts['js_runtimes'] = {'quickjs': {'path': _qjs_path}}
                    if not _ejs_ok:
                        _opts['remote_components'] = {'ejs:github'}
                    _runtime_txt = "quickjs"
                else:
                    _opts['js_runtimes'] = {}
                    _runtime_txt = "none"
                if _diag_dl:
                    _diag_stage(f"download: {_label} probe starting", f"clients={','.join(_clients)} js_runtimes={_runtime_txt} ejs={'yes' if _ejs_ok else 'missing'} fetch_pot={_fetch_pot} hls={'yes' if _allow_hls else 'no'} cookies={'yes' if _opts.get('cookiefile') else 'no'} route={_route} proxy={'yes' if _opts.get('proxy') else 'no'} need_res={_need_res} sort_res={_eff_sort} safe_format=yes {_diag_memory_info()}")
                try:
                    with yt_dlp.YoutubeDL(_opts) as _ydl:
                        _info = _ydl.extract_info(_dl_url, download=False)
                    _fmts = []
                    _max_res = 0
                    _max_res_all = 0
                    if isinstance(_info, dict):
                        for _f in (_info.get('formats') or []):
                            try:
                                if _f.get('vcodec') in (None, 'none'):
                                    continue
                                _proto = str(_f.get('protocol') or '').lower()
                                if _proto == 'mhtml':
                                    continue
                                _w = int(_f.get('width') or 0)
                                _h = int(_f.get('height') or 0)
                                _res = min(_w, _h) if (_w and _h) else max(_w, _h)
                                if not _res:
                                    continue
                                _max_res_all = max(_max_res_all, _res)
                                _note = str(_f.get('format_note') or '').lower()
                                if str(_f.get('format_id')) in ('616', '356', '721') or (_proto in ('m3u8', 'm3u8_native') and not _allow_hls) or 'premium' in _note or 'drm' in _note:
                                    continue
                                _fmts.append(f"{_f.get('format_id')}:{_w}x{_h}")
                                _max_res = max(_max_res, _res)
                            except Exception:
                                pass
                    if _diag_dl:
                        _chosen = ""
                        if isinstance(_info, dict):
                            _req = _info.get('requested_formats') or []
                            _chosen = "+".join(str(_r.get('format_id')) for _r in _req if isinstance(_r, dict)) or str(_info.get('format_id') or "")
                        _diag_stage(f"download: {_label} probe returned", f"formats={len((_info or {}).get('formats') or []) if isinstance(_info, dict) else 'n/a'} video_formats={','.join(_fmts[:20]) or 'none'} max_res={_max_res} max_all={_max_res_all} need_res={_need_res} chosen={_chosen or 'none'} warn={_warn_logger.text()} title={str((_info or {}).get('title') or '')[:100] if isinstance(_info, dict) else ''}")
                    if isinstance(_info, dict) and _max_res > 0:
                        return (_label, _max_res, _opts, _info)
                    return None
                except Exception as _e_probe:
                    _note_chain_error(_e_probe)
                    if _diag_dl:
                        _diag_stage(f"download: {_label} probe failed", f"{type(_e_probe).__name__}: {str(_e_probe)[:250]} warn={_warn_logger.text()}")
                    return None

            def _run_attempts(_attempts):
                for _attempt in _attempts:
                    _cand = _probe_attempt(*_attempt)
                    if not _cand:
                        continue
                    if _cand[1] >= _need_res:
                        _result = _try_download(_cand)
                        if _result:
                            return _result
                        _add_candidate(_cand)
                    else:
                        if _diag_dl:
                            _diag_stage(f"download: {_cand[0]} candidate stored", f"max_res={_cand[1]} need_res={_need_res} candidates={','.join(f'{_c[0]}:{_c[1]}' for _c in _candidates) or 'none'}")
                        _add_candidate(_cand)
                return None

            def _try_candidates():
                for _cand in list(_candidates):
                    if _cand[0] in _download_tried:
                        continue
                    if _diag_dl:
                        _diag_stage("download: best candidate fallback starting", f"label={_cand[0]} max_res={_cand[1]} need_res={_need_res}")
                    _result = _try_download(_cand)
                    if _result:
                        return _result
                return None

            def _memory_trim(_where):
                try:
                    import gc as _gc_chain
                    _gc_chain.collect()
                    try:
                        import ctypes as _ct_chain
                        _ct_chain.CDLL("libc.so.6").malloc_trim(0)
                    except Exception:
                        pass
                    if _diag_dl:
                        _diag_stage(f"download: memory trim {_where}", _diag_memory_info())
                except Exception:
                    pass

            _result = _run_attempts([("visionos", ["visionos"], False, "none", "warp")])
            if _result:
                return _result
            # DIAG8: if visionos met need but its download failed, retry visionos
            # at 720 with safe formats before any JS runtime enters memory.
            if "visionos" in _download_tried and _need_res > 720:
                if _diag_dl:
                    _diag_stage("download: visionos_720 retry starting", f"need_res={_need_res} {_diag_memory_info()}")
                _result = _run_attempts([("visionos_720", ["visionos"], False, "none", "warp", 720)])
                if _result:
                    return _result
            _memory_trim("after visionos")
            # DIAG8: no-JS clients before QuickJS, collect candidates first.
            _result = _run_attempts([
                ("android_vr", ["android_vr"], False, "none", "warp"),
                ("meta_clients", ["web_embedded", "tv", "android_vr"], True, "none", "warp"),
            ])
            if _result:
                return _result
            # M2: cheap no-JS ways never tried: visionos/android_vr with
            # cookies (login fix), then direct no-WARP (IP fix), before
            # slow QuickJS. Only reached when first ways gave no file.
            _cheap_attempts = []
            if cookiefile:
                _cheap_attempts += [
                    ("visionos_cookies", ["visionos"], True, "none", "warp"),
                    ("android_vr_cookies", ["android_vr"], True, "none", "warp"),
                ]
            _cheap_attempts += [
                ("visionos_direct", ["visionos"], False, "none", "direct"),
                ("android_vr_direct", ["android_vr"], False, "none", "direct"),
            ]
            if cookiefile:
                _cheap_attempts.append(("visionos_direct_cookies", ["visionos"], True, "none", "direct"))
            _result = _run_attempts(_cheap_attempts)
            if _result:
                return _result
            _best_untried = next((_c for _c in _candidates if _c[0] not in _download_tried), None)
            _headroom = _cgroup_headroom_mb()
            if _best_untried and _headroom < 220:
                if _diag_dl:
                    _diag_stage("download: quickjs skipped by memory guard", f"best_candidate={_best_untried[0]}:{_best_untried[1]} headroom_mb={_headroom} need_res={_need_res} {_diag_memory_info()}")
                _result = _try_candidates()
                if _result:
                    return _result
            _qjs_path = _ensure_qjs()
            if _diag_dl:
                _diag_stage("download: quickjs chain ready" if _qjs_path else "download: quickjs unavailable, no-JS chain only", f"qjs={'yes' if _qjs_path else 'no'} ejs={'yes' if _ejs_ok else 'missing'} headroom_mb={_headroom} {_diag_memory_info()}")
            _attempts = []
            if _qjs_path:
                _attempts += [
                    ("web_embedded_qjs", ["web_embedded"], False, "quickjs", "warp"),
                    ("tv_samsung_qjs", ["tv_samsung"], False, "quickjs", "warp"),
                ]
                if cookiefile:
                    _attempts += [
                        ("web_embedded_qjs_cookies", ["web_embedded"], True, "quickjs", "warp"),
                        ("tv_samsung_qjs_cookies", ["tv_samsung"], True, "quickjs", "warp"),
                    ]
            _result = _run_attempts(_attempts)
            if _result:
                return _result
            _result = _try_candidates()
            if _result:
                return _result
            if not _candidates and _qjs_path:
                # DIAG9+WEB: DIAG9 chain found no video at all (e.g. Katana
                # 9BBwSCiBX98: every probe formats=0 or storyboard-only 4).
                # Plain web client was never tried. One last WARP round.
                _memory_trim("before web round")
                if _diag_dl:
                    _diag_stage("download: no candidate, web round starting", f"need_res={_need_res} {_diag_memory_info()}")
                _web_attempts = []
                if cookiefile:
                    _web_attempts.append(("web_qjs_cookies", ["web"], True, "quickjs", "warp"))
                _web_attempts.append(("web_qjs", ["web"], False, "quickjs", "warp"))
                # DIAG9+WEB4: tv/mweb repeats dropped here (slow SABR fails);
                # POT round below tries them with a real PO token.
                _result = _run_attempts(_web_attempts)
                if _result:
                    return _result
                _result = _try_candidates()
                if _result:
                    return _result
            if not _candidates:
                # DIAG9+WEB2: still no video at all. Try HLS ways bot threw
                # away, then PO-token-auto ways, before direct/lux.
                _memory_trim("before hls round")
                if _diag_dl:
                    _diag_stage("download: no candidate, hls round starting", f"need_res={_need_res} {_diag_memory_info()}")
                _hls_attempts = [
                    ("ios_hls", ["ios"], False, "none", "warp", None, "never", True),
                ]
                if cookiefile:
                    _hls_attempts.append(("web_safari_hls_cookies", ["web_safari"], True, "none", "warp", None, "never", True))
                if _qjs_path and cookiefile:
                    _hls_attempts.append(("web_safari_qjs_hls_cookies", ["web_safari"], True, "quickjs", "warp", None, "never", True))
                _hls_attempts.append(("android_hls", ["android"], False, "none", "warp", None, "never", True))
                _result = _run_attempts(_hls_attempts)
                if _result:
                    return _result
                _result = _try_candidates()
                if _result:
                    return _result
            if not _candidates and _qjs_path and cookiefile:
                if _diag_dl:
                    _diag_stage("download: no candidate, pot round starting", f"need_res={_need_res} {_diag_memory_info()}")
                _pot_cli = _ensure_bgutil_pot()
                if _diag_dl:
                    _diag_stage("download: pot maker ready" if _pot_cli else "download: pot maker missing, auto only", f"cli={'yes' if _pot_cli else 'no'}")
                _result = _run_attempts([
                    ("mweb_pot_cookies", ["mweb"], True, "quickjs", "warp", None, "auto", False, _pot_cli),
                    ("web_creator_pot_cookies", ["web_creator"], True, "quickjs", "warp", None, "auto", False, _pot_cli),
                    ("tv_simply_pot", ["tv_simply"], False, "quickjs", "warp", None, "auto", False, _pot_cli),
                    ("web_pot_cookies", ["web"], True, "quickjs", "warp", None, "auto", False, _pot_cli),
                ])
                if _result:
                    return _result
                _result = _try_candidates()
                if _result:
                    return _result
            # WARP chain produced nothing downloadable: one direct pass with the
            # same no-Deno clients (covers a dead wireproxy), never Deno.
            _memory_trim("before direct chain")
            _direct_attempts = []
            _headroom2 = _cgroup_headroom_mb()
            if _qjs_path and _candidates and _headroom2 < 160:
                if _diag_dl:
                    _diag_stage("download: direct quickjs skipped by memory guard", f"candidates={','.join(f'{_c[0]}:{_c[1]}' for _c in _candidates)} headroom_mb={_headroom2}")
                _qjs_path = None
            if _qjs_path:
                _direct_attempts += [
                    ("direct_web_embedded_qjs_cookies", ["web_embedded"], True, "quickjs", "direct"),
                    ("direct_tv_samsung_qjs", ["tv_samsung"], False, "quickjs", "direct"),
                ]
            else:
                _direct_attempts += [
                    ("direct_meta_clients", ["web_embedded", "tv", "android_vr"], True, "none", "direct"),
                ]
            _result = _run_attempts(_direct_attempts)
            if _result:
                return _result
            _result = _try_candidates()
            if _result:
                return _result
            if _diag_dl:
                _diag_stage("download: no-Deno chain exhausted", f"candidates={','.join(f'{_c[0]}:{_c[1]}' for _c in _candidates) or 'none'} blocked={_yt_chain_blocked} too_big={_yt_chain_too_big} last_err={type(_yt_chain_err).__name__ if _yt_chain_err else 'none'}: {str(_yt_chain_err)[:250] if _yt_chain_err else ''} {_diag_memory_info()}")
            if _diag_dl:
                _diag_stage("download: lux fallback starting", "timeout=60s")
            _lux_path = download_with_lux(url, output_dir, cap_bytes, cookiefile, timeout_sec=60)
            if _diag_dl:
                _diag_stage("download: lux fallback returned", f"path={'yes' if _lux_path else 'none'}")
            if _lux_path:
                return [_lux_path], "lux", f"{os.path.getsize(_lux_path)/(1024*1024):.1f}MB"
            if _yt_chain_too_big and not _candidates:
                raise ValueError("FILE_TOO_LARGE")
            if _yt_chain_blocked:
                raise ValueError("SITE_BLOCKED")
            if not _candidates:
                raise ValueError("YOUTUBE_NO_FORMATS")
            if _yt_chain_too_big:
                raise ValueError("FILE_TOO_LARGE")
            if _yt_chain_err is not None:
                raise _yt_chain_err
            raise ValueError("YOUTUBE_NO_FORMATS")
        tiers = [
            ("1080p", "bv*[height<=1080]+ba/b[height<=1080]"),
            ("720p", "bv*[height<=720]+ba/b[height<=720]"),
            ("480p", "bv*[height<=480]+ba/b[height<=480]"),
            ("360p", "bv*[height<=360]+ba/b[height<=360]"),
            ("240p", "bv*[height<=240]+ba/b[height<=240]"),
            ("worst", "worst")
        ]
        if preferred_quality and str(preferred_quality).lower() != "auto":
            _pq = str(preferred_quality).lower()
            if not _pq.endswith("p"): _pq = f"{_pq}p"
            tiers.sort(key=lambda x: 0 if x[0] == _pq else 1)
        too_big = False
        yt_blocked = False
        last_err = None
        best_quality = "unknown"
        
        for qual_name, fmt in tiers:
            try:
                if _diag_dl:
                    _diag_stage("download: tier attempt starting", f"tier={qual_name} format={fmt} {_diag_memory_info()}")
                opts = dict(ydl_opts)
                opts.update({'format': fmt, 'outtmpl': os.path.join(output_dir, f'%(id)s_{qual_name}.%(ext)s'), 'merge_output_format': 'mp4', 'ffmpeg_location': ffmpeg_path, 'max_filesize': cap_bytes})
                if qual_name != "worst":
                    # sort by the SHORT side so vertical videos (e.g. 720x1280) are not rejected
                    opts.update({'format': 'bv*+ba/b', 'format_sort': [f"res:{qual_name[:-1]}"]})
                with yt_dlp.YoutubeDL(opts) as ydl:
                    info = ydl.extract_info(_dl_url, download=True)
                    if _diag_dl:
                        _diag_stage("download: tier extract_info returned", f"tier={qual_name} formats={len(info.get('formats') or []) if isinstance(info, dict) else 'n/a'} chosen={info.get('format_id') if isinstance(info, dict) else ''} {info.get('width') if isinstance(info, dict) else ''}x{info.get('height') if isinstance(info, dict) else ''}")
                    try:
                        vf = [f for f in (info.get('formats') or []) if f.get('vcodec') not in (None, 'none') and f.get('height')]
                        sizes = sorted({f.get('height') for f in vf})
                        LAST_CAROUSEL_TRACE.append(f"{info.get('extractor')}: offered heights {sizes}, chosen {info.get('width')}x{info.get('height')} fmt={info.get('format_id')} tier={qual_name}")
                    except Exception:
                        pass
                    path = ydl.prepare_filename(info)
                    if not os.path.exists(path) and os.path.exists(os.path.splitext(path)[0]+".mp4"): path = os.path.splitext(path)[0]+".mp4"
                    if os.path.exists(path):
                        if os.path.getsize(path) > cap_bytes:
                            os.remove(path)
                            too_big = True
                            continue
                        w, h = info.get('width') or 0, info.get('height') or 0
                        actual_height = min(w, h) if (w and h) else max(w, h)
                        if actual_height >= 1080: best_quality = "1080p"
                        elif actual_height >= 720: best_quality = "720p"
                        elif actual_height >= 480: best_quality = "480p"
                        elif actual_height >= 360: best_quality = "360p"
                        elif actual_height >= 240: best_quality = "240p"
                        else: best_quality = "worst"
                        save_to_file_cache(url, "video", path)  # PART 2: cache fresh file for next time
                        return [path], best_quality, f"{os.path.getsize(path)/(1024*1024):.1f}MB"
                    last_err = RuntimeError("yt-dlp produced no output file")
            except Exception as e:
                last_err = e
                if _diag_dl:
                    _diag_stage("download: tier attempt failed", f"tier={qual_name} {type(e).__name__}: {str(e)[:350]}")
                # V15: block has many wordings - check lowercased. V11 only caught exact "not a bot / 429".
                msg = str(e).lower()
                if ("not a bot" in msg or "sign in to confirm" in msg or "429" in msg or "403" in msg or "forbidden" in msg or "failed to extract" in msg or "player response" in msg or "no video formats" in msg or "unable to download" in msg):
                    yt_blocked = True
                    break
                if "requested format" in msg:
                    # V87: format miss, NOT a block. Continue to next tier.
                    continue
                if "unsupported url" in msg:
                    break
                if _is_yt76:
                    # DIAG4-FIX3: lower tiers repeat the same extraction. Only a requested-format
                    # miss can be fixed by another tier; network/Deno/player errors go to fallbacks.
                    if _diag_dl:
                        _diag_stage("download: tiers stopped after non-format error", f"tier={qual_name}")
                    break
                continue

        # V78 YouTube BEST fallback: if tiers failed with "Requested format is not available", try plain 'best' (no height, no bv*+ba) with WARP opts.
        # 'best' is the most permissive format - it succeeds when bv*+ba finds nothing (e.g. only combined mp4 exists).
        if _is_yt76 and not too_big and last_err is not None and any(s in str(last_err).lower() for s in _NO_FMT):
            try:
                if _diag_dl:
                    _diag_stage("download: best fallback starting", f"last_err={str(last_err)[:220]}")
                _o_best = dict(ydl_opts); _o_best.update({'format': 'best', 'outtmpl': os.path.join(output_dir, '%(id)s_best.%(ext)s'), 'merge_output_format': 'mp4', 'ffmpeg_location': ffmpeg_path, 'max_filesize': cap_bytes})
                with yt_dlp.YoutubeDL(_o_best) as _ydlb:
                    _infob = _ydlb.extract_info(url, download=True)
                    _pb = _ydlb.prepare_filename(_infob)
                    if not os.path.exists(_pb) and os.path.exists(os.path.splitext(_pb)[0]+'.mp4'): _pb = os.path.splitext(_pb)[0]+'.mp4'
                    if os.path.exists(_pb) and os.path.getsize(_pb) > 1000 and os.path.getsize(_pb) <= cap_bytes:
                        save_to_file_cache(url, 'video', _pb)
                        return [_pb], 'best', f"{os.path.getsize(_pb)/(1024*1024):.1f}MB"
            except Exception as _eb:
                last_err = _eb
                if _diag_dl:
                    _diag_stage("download: best fallback failed", f"{type(_eb).__name__}: {str(_eb)[:350]}")
        # V76 YouTube DIRECT fallback: if WARP/web_embedded tiers failed (e.g. wireproxy dead, or empty AssertionError from yt-dlp options),
        # retry once with V35 plain opts (DIRECT, no WARP, no web_embedded, no impersonate). This is what stops WARP from killing YouTube.
        if _is_yt76 and not too_big and last_err is not None:
            try:
                if _diag_dl:
                    _diag_stage("download: direct fallback starting", f"last_err={str(last_err)[:220]}")
                _plain76 = {'quiet': True, 'no_warnings': True, 'http_headers': http_headers, 'socket_timeout': 20, 'retries': 1, 'extractor_retries': 1, 'fragment_retries': 3}
                if cookiefile: _plain76['cookiefile'] = cookiefile
                if user_id is not None and progress_key: _plain76['progress_hooks'] = [make_progress_hook(user_id, progress_key)]
                for _q2, _f2 in [('best', 'best'), ('720p', 'bv*[height<=720]+ba/b[height<=720]'), ('360p', 'bv*[height<=360]+ba/b[height<=360]'), ('worst', 'worst')]:
                    try:
                        if _diag_dl:
                            _diag_stage("download: direct attempt starting", f"quality={_q2} format={_f2}")
                        _o2 = dict(_plain76); _o2.update({'format': _f2, 'outtmpl': os.path.join(output_dir, f'%(id)s_direct_{_q2}.%(ext)s'), 'merge_output_format': 'mp4', 'ffmpeg_location': ffmpeg_path, 'max_filesize': cap_bytes})
                        with yt_dlp.YoutubeDL(_o2) as _ydl2:
                            _info2 = _ydl2.extract_info(url, download=True)
                            _p2 = _ydl2.prepare_filename(_info2)
                            if not os.path.exists(_p2) and os.path.exists(os.path.splitext(_p2)[0]+'.mp4'): _p2 = os.path.splitext(_p2)[0]+'.mp4'
                            if os.path.exists(_p2) and os.path.getsize(_p2) > 1000 and os.path.getsize(_p2) <= cap_bytes:
                                save_to_file_cache(url, 'video', _p2)
                                return [_p2], 'direct', f"{os.path.getsize(_p2)/(1024*1024):.1f}MB"
                    except Exception as _e2:
                        last_err = _e2
                        if _diag_dl:
                            _diag_stage("download: direct attempt failed", f"quality={_q2} {type(_e2).__name__}: {str(_e2)[:350]}")
                        continue
            except Exception: pass
        # V87: per-client fallback - one client per YoutubeDL call forces each
        # client to be tried fully. V88: gated on the whole _NO_FMT set.
        if _is_yt76 and not too_big and last_err is not None and any(s in str(last_err).lower() for s in _NO_FMT):
            for _client in ["web_embedded", "tv", "android_vr", "web", "mweb", "ios", "android"]:
                for _route_c, _base_c in [("warp", _yt_ydl_opts_for_youtube({'http_headers': http_headers, 'socket_timeout': 20, 'retries': 1, 'extractor_retries': 1, 'fragment_retries': 3}, _diag_label=f"download per-client {_client} warp fetch_pot=auto")), ("direct", {'quiet': True, 'no_warnings': True, 'http_headers': http_headers, 'socket_timeout': 20, 'retries': 1, 'extractor_retries': 1, 'fragment_retries': 3})]:
                    try:
                        if _diag_dl:
                            _diag_stage("download: per-client attempt starting", f"client={_client} route={_route_c}")
                        _o_c = dict(_base_c)
                        _o_c.update({"extractor_args": {"youtube": {"player_client": [_client], "fetch_pot": ["auto"]}}})
                        if cookiefile: _o_c['cookiefile'] = cookiefile
                        if user_id is not None and progress_key: _o_c['progress_hooks'] = [make_progress_hook(user_id, progress_key)]
                        _o_c.update({'format': 'best', 'outtmpl': os.path.join(output_dir, f'%(id)s_client_{_client}.%(ext)s'), 'merge_output_format': 'mp4', 'ffmpeg_location': ffmpeg_path, 'max_filesize': cap_bytes})
                        with yt_dlp.YoutubeDL(_o_c) as _ydl_c:
                            _info_c = _ydl_c.extract_info(url, download=True)
                            _p_c = _ydl_c.prepare_filename(_info_c)
                            if not os.path.exists(_p_c) and os.path.exists(os.path.splitext(_p_c)[0]+'.mp4'): _p_c = os.path.splitext(_p_c)[0]+'.mp4'
                            if os.path.exists(_p_c) and os.path.getsize(_p_c) > 1000 and os.path.getsize(_p_c) <= cap_bytes:
                                save_to_file_cache(url, 'video', _p_c)
                                return [_p_c], 'client_' + _client, f"{os.path.getsize(_p_c)/(1024*1024):.1f}MB"
                    except Exception as _e_c:
                        last_err = _e_c
                        if _diag_dl:
                            _diag_stage("download: per-client attempt failed", f"client={_client} route={_route_c} {type(_e_c).__name__}: {str(_e_c)[:350]}")
                        continue
                # all clients tried, none returned formats - fall through to IG/lux
        # Instagram-specific fallback for a single Reel/video after yt-dlp fails.
        if not too_big and ("instagram.com" in url.lower() or "instagr.am" in url.lower()):
            insta_files = download_instagram_post(url, output_dir, cap_bytes, min_items=1)
            insta_videos = [p for p in insta_files if os.path.splitext(p)[1].lower() in VIDEO_EXT]
            if insta_videos:
                chosen = insta_videos[0]
                save_to_file_cache(url, "video", chosen)  # PART 2
                return [chosen], "original", f"{os.path.getsize(chosen)/(1024*1024):.1f}MB"
            if insta_files:
                shutil.rmtree(os.path.dirname(insta_files[0]), ignore_errors=True)

        # Last-resort independent engine. V15: try it even when blocked - V11 skipped it when blocked.
        if not too_big:
            if _diag_dl:
                _diag_stage("download: lux fallback starting", "timeout=60s")
            lux_path = download_with_lux(url, output_dir, cap_bytes, cookiefile, timeout_sec=60 if _is_yt76 else 240)
            if _diag_dl:
                _diag_stage("download: lux fallback returned", f"path={'yes' if lux_path else 'none'}")
            if lux_path:
                save_to_file_cache(url, "video", lux_path)  # PART 2
                return [lux_path], "lux", f"{os.path.getsize(lux_path)/(1024*1024):.1f}MB"

        if yt_blocked:
            if _diag_dl:
                _diag_stage("download: blocked retry tiers starting", "sleep=5s then repeat tiers once")
            # RETRY: YouTube often blocks the 1st hit (429 / not-a-bot) but lets the 2nd through.
            # Wait 5s and retry the tiers once before giving up, so user doesn't have to resend.
            try:
                import time as _time_retry
                _time_retry.sleep(5)
            except Exception: pass
            yt_blocked = False
            for qual_name, fmt in tiers:
                try:
                    opts = dict(ydl_opts)
                    opts.update({'format': fmt, 'outtmpl': os.path.join(output_dir, f'%(id)s_{qual_name}.%(ext)s'), 'merge_output_format': 'mp4', 'ffmpeg_location': ffmpeg_path, 'max_filesize': cap_bytes})
                    if qual_name != "worst":
                        opts.update({'format': 'bv*+ba/b', 'format_sort': [f"res:{qual_name[:-1]}"]})
                    with yt_dlp.YoutubeDL(opts) as ydl:
                        info = ydl.extract_info(_dl_url, download=True)
                        path = ydl.prepare_filename(info)
                        if not os.path.exists(path) and os.path.exists(os.path.splitext(path)[0]+".mp4"): path = os.path.splitext(path)[0]+".mp4"
                        if os.path.exists(path):
                            if os.path.getsize(path) > cap_bytes:
                                os.remove(path); continue
                            w, h = info.get('width') or 0, info.get('height') or 0
                            actual_height = min(w, h) if (w and h) else max(w, h)
                            if actual_height >= 1080: best_quality = "1080p"
                            elif actual_height >= 720: best_quality = "720p"
                            elif actual_height >= 480: best_quality = "480p"
                            elif actual_height >= 360: best_quality = "360p"
                            elif actual_height >= 240: best_quality = "240p"
                            else: best_quality = "worst"
                            save_to_file_cache(url, "video", path)
                            return [path], best_quality, f"{os.path.getsize(path)/(1024*1024):.1f}MB"
                except Exception as e2:
                    _msg2 = str(e2).lower()
                    if ("not a bot" in _msg2 or "sign in to confirm" in _msg2 or "429" in _msg2 or "403" in _msg2 or "forbidden" in _msg2 or "failed to extract" in _msg2 or "player response" in _msg2 or "no video formats" in _msg2 or "unable to download" in _msg2):
                        yt_blocked = True; break
                    continue
            if yt_blocked:
                raise ValueError("SITE_BLOCKED")
        if too_big or last_err is None:
            raise ValueError("FILE_TOO_LARGE")
        # V88 safety net: never surface a raw yt-dlp DownloadError for these.
        if any(s in str(last_err).lower() for s in _NO_FMT):
            raise ValueError("YOUTUBE_NO_FORMATS")
        raise last_err

def get_main_keyboard(lang_code, is_admin):
    t = LANGUAGES.get(lang_code, LANGUAGES["en"])
    keyboard = [
        [KeyboardButton(t["menu_stats"]), KeyboardButton(t["menu_lang"])],
        [KeyboardButton(t["menu_join"]), KeyboardButton(t["menu_help"])],
        [KeyboardButton(t["menu_upload"]), KeyboardButton("🔗 File-to-Link")],
        [KeyboardButton("🎵 Music Search")],
        [KeyboardButton("🟢 Bot Status")],
        [KeyboardButton("🔄 Change Batch Channel")]
    ]
    if is_admin:
        keyboard.append([KeyboardButton("📢 Required Channels"), KeyboardButton("📊 Download Limits")])
        keyboard.append([KeyboardButton("/stats"), KeyboardButton("/toggleads")])
        keyboard.append([KeyboardButton("/testad"), KeyboardButton("/adinfo")])
        keyboard.append([KeyboardButton("/tokencheck"), KeyboardButton("/broadcast")])
        keyboard.append([KeyboardButton("/ban"), KeyboardButton("/unban")])
        keyboard.append([KeyboardButton("/backup"), KeyboardButton("/restore")])
        keyboard.append([KeyboardButton("💾 Disk Config"), KeyboardButton("⚡ MTProto Config")])
        keyboard.append([KeyboardButton(t["menu_uploads"]), KeyboardButton("⚡ Create Flash Drop")])
        keyboard.append([KeyboardButton("🎁 Set Reward (1/2/3/5)"), KeyboardButton("📦 Set Free DL (2/3/4/5)")])
        keyboard.append([KeyboardButton(t["menu_edit_welcome"])])
    # V16 FIX: grid disappears because keyboard was not persistent and input had no placeholder.
    # is_persistent=True keeps the grid button always visible, placeholder shows "Send link" when tapped.
    try:
        return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False, is_persistent=True, input_field_placeholder="Send link \U0001F517")
    except TypeError:
        return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def get_downloads_usage_mb():
    try:
        if not os.path.exists("downloads"): return 0
        total = 0
        for fname in os.listdir("downloads"):
            fpath = os.path.join("downloads", fname)
            if os.path.isfile(fpath): total += os.path.getsize(fpath)
        return total // (1024*1024)
    except: return 0

def get_reward_amount():
    # The configured ad reward is shared by normal and batch credits, each capped at 5.
    try: return max(0, min(MAX_USER_CREDITS, int(load_json_file(CONFIG_FILE).get("reward_amount", 3))))
    except: return 3
def _sync_reward_to_flask():
    # FIX: Bot Set Free/Reward only updated bot_config.json, Flask kept old reward_config.json.
    # Now bot pushes both to Flask /set-reward so Flask (source of truth for credits) agrees.
    try:
        cfg = load_json_file(CONFIG_FILE)
        requests.post(f"{WEB_BASE_URL}/set-reward", json={"free": int(cfg.get("free_amount", 4)), "reward": int(cfg.get("reward_amount", 3))}, headers=API_HEADERS, timeout=5)
    except Exception as e: logger.error(f"sync reward to flask: {e}")
def set_reward_amount(val):
    cfg = load_json_file(CONFIG_FILE); cfg["reward_amount"] = max(0, min(MAX_USER_CREDITS, int(val))); save_json_file(CONFIG_FILE, cfg); _sync_reward_to_flask()
def get_free_amount():
    try: return max(0, min(MAX_USER_CREDITS, int(load_json_file(CONFIG_FILE).get("free_amount", 4))))
    except: return 4
def set_free_amount(val):
    cfg = load_json_file(CONFIG_FILE); cfg["free_amount"] = max(0, min(MAX_USER_CREDITS, int(val))); save_json_file(CONFIG_FILE, cfg); _sync_reward_to_flask()
def get_free_disk_mb():
    # FIX: was 512 - usage (fake). Now real free from disk.
    try: return shutil.disk_usage(".").free // (1024*1024)
    except: return 512

def deduct_download_counter(user_id, is_batch=False):
    try:
        return requests.post(f"{WEB_BASE_URL}/check-download", json={"user_id": user_id, "is_batch": is_batch}, headers=API_HEADERS, timeout=5)
    except Exception as e:
        logger.warning("Credit deduction request failed for %s: %s", user_id, e)
        return None

def refund_download_counter(user_id, is_batch=False):
    """Refund a credit when a batch URL fails before a file is delivered."""
    try:
        response = requests.post(
            f"{WEB_BASE_URL}/refund-download",
            json={"user_id": user_id, "is_batch": bool(is_batch)},
            headers=API_HEADERS,
            timeout=5,
        )
        if response.status_code != 200:
            logger.warning("Credit refund failed for %s: HTTP %s %s", user_id, response.status_code, response.text[:160])
            return False
        return response.json().get("status") == "refunded"
    except Exception as e:
        logger.warning("Credit refund request failed for %s: %s", user_id, e)
        return False

def record_batch_success_for_ad(user_id):
    """Atomically count successful batch links across sessions and bot restarts."""
    try:
        response = requests.post(
            f"{WEB_BASE_URL}/record-batch-progress",
            json={"user_id": user_id, "action": "increment"},
            headers=API_HEADERS,
            timeout=5,
        )
        if response.status_code != 200:
            logger.warning("Batch ad counter API failed: HTTP %s", response.status_code)
            return False
        return bool(response.json().get("show_ad"))
    except Exception as e:
        logger.warning("Could not update batch ad counter for %s: %s", user_id, e)
        return False

def reset_batch_ad_progress(user_id):
    try:
        requests.post(
            f"{WEB_BASE_URL}/record-batch-progress",
            json={"user_id": user_id, "action": "reset"},
            headers=API_HEADERS,
            timeout=5,
        )
    except Exception as e:
        logger.warning("Could not reset batch ad counter for %s: %s", user_id, e)

def prepare_ad_session(user_id, msg_start=0, msg_end=0):
    try:
        response = requests.post(
            f"{WEB_BASE_URL}/prepare-ad",
            json={"user_id": user_id, "msg_start": int(msg_start or 0), "msg_end": int(msg_end or 0)},
            headers=API_HEADERS,
            timeout=5,
        )
        return response.status_code == 200 and response.json().get("status") == "prepared"
    except Exception as e:
        logger.warning("Could not prepare ad session for %s: %s", user_id, e)
        return False

async def acquire_slot():
    global active_downloads
    async with download_lock:
        free_mb = shutil.disk_usage(".").free // (1024*1024)
        min_free = get_min_free_disk_mb()
        if active_downloads < MAX_CONCURRENT_SHORT and free_mb > min_free:
            active_downloads += 1
            return True
        return False
async def release_slot():
    global active_downloads
    async with download_lock: active_downloads = max(0, active_downloads - 1)

async def queue_processor(bot):
    global active_downloads
    while True:
        try:
            job = await download_queue.get()
            while True:
                free_mb = shutil.disk_usage(".").free // (1024*1024)
                min_free = get_min_free_disk_mb()
                async with download_lock: can_run = active_downloads < MAX_CONCURRENT_SHORT and free_mb > min_free
                if can_run: break
                await asyncio.sleep(2)
            async with download_lock: active_downloads += 1
            try: await job['func'](*job['args'], **job['kwargs'])
            except Exception as e: logger.error(f"Queue job: {e}")
            finally:
                await release_slot()
                download_queue.task_done()
        except Exception as e:
            logger.error(f"Queue proc: {e}")
            await asyncio.sleep(1)

async def language_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    track_user_activity(update.message.from_user.id)
    lang = get_lang(update.message.from_user.id)
    t = LANGUAGES.get(lang, LANGUAGES["en"])
    keyboard = [
        [InlineKeyboardButton("🇬🇧 English", callback_data="lang_en"), InlineKeyboardButton("🇮🇳 हिंदी", callback_data="lang_hi")],
        [InlineKeyboardButton("🇪🇸 Español", callback_data="lang_es"), InlineKeyboardButton("🇸🇦 العربية", callback_data="lang_ar")],
        [InlineKeyboardButton("🇷🇺 Русский", callback_data="lang_ru"), InlineKeyboardButton("🇧🇷 Português", callback_data="lang_pt")],
        [InlineKeyboardButton("🇮🇩 Indonesia", callback_data="lang_id"), InlineKeyboardButton("🇫🇷 Français", callback_data="lang_fr")],
        [InlineKeyboardButton("🇹🇷 Türkçe", callback_data="lang_tr"), InlineKeyboardButton("🇩🇪 Deutsch", callback_data="lang_de")]
    ]
    await update.message.reply_text(t["select_lang"], reply_markup=InlineKeyboardMarkup(keyboard))

def file_link_keyboard(state):
    settings = state.get("settings", {})
    expiry = settings.get("expiry", "never")
    expiry_label = {"3600":"1 hour", "86400":"1 day", "604800":"7 days", "2592000":"30 days", "never":"Never"}.get(str(expiry), "Never")
    max_clicks = int(settings.get("max_clicks", 0) or 0)
    kb = [[InlineKeyboardButton(f"⏳ Expiry: {expiry_label}", callback_data="fl_expiry")],
          [InlineKeyboardButton(f"👥 Max uses: {max_clicks if max_clicks else 'Unlimited'}", callback_data="fl_maxuses")],
          [InlineKeyboardButton("🔐 Set password" if not settings.get("password") else "🔐 Change/remove password", callback_data="fl_password")],
          [InlineKeyboardButton(f"📎 Files: {len(state.get('items', []))}", callback_data="fl_refresh")],
          [InlineKeyboardButton("✅ Create Link", callback_data="fl_create"), InlineKeyboardButton("❌ Cancel", callback_data="fl_cancel")]]
    return InlineKeyboardMarkup(kb)

async def file_link_add_media(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    if not update.effective_message or not update.effective_user: return False
    uid = str(update.effective_user.id)
    states = load_json_file(FILE_LINK_STATE_FILE)
    state = states.get(uid)
    if not state or state.get("mode") != "collecting": return False
    try:
        copied = await context.bot.copy_message(chat_id=FILE_LINK_STORAGE_ID, from_chat_id=update.effective_message.chat_id, message_id=update.effective_message.message_id)
        state.setdefault("items", []).append({"message_id": copied.message_id})
        states[uid] = state
        save_json_file(FILE_LINK_STATE_FILE, states)
        t = LANGUAGES.get(get_lang(uid), LANGUAGES["en"])
        await update.effective_message.reply_text(t["file_added"].format(len(state['items'])), reply_markup=file_link_keyboard(state))
    except Exception as exc: logger.exception("File-to-Link storage copy failed")
    return True

async def file_to_link_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    t = LANGUAGES.get(get_lang(user_id), LANGUAGES["en"])
    if is_banned(user_id): await update.effective_message.reply_text(t["banned"]); return
    # PART 5: mandatory recurring channel check (direct /filetolink bypasses handle_media_link)
    _passed, _missing = await check_all_required_channels(context.bot, user_id, get_required_channels())
    if not _passed:
        await send_join_prompt(context.bot, update.effective_message.chat_id, user_id, _missing)
        return
    states = load_json_file(FILE_LINK_STATE_FILE)
    state = {"mode": "collecting", "items": [], "created_at": time.time(), "settings": {"expiry": "never", "max_clicks": 0, "password": ""}}
    states[str(user_id)] = state
    save_json_file(FILE_LINK_STATE_FILE, states)
    await update.effective_message.reply_text(t["file_to_link_prompt"], reply_markup=file_link_keyboard(state), parse_mode="Markdown")

async def clearpassword_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    # FIX: /clearpassword was inside handle_media_link which filters out ALL commands (filters.TEXT & ~filters.COMMAND),
    # so it could never run. This is a real CommandHandler, so Telegram delivers it.
    user_id = update.effective_user.id
    t = LANGUAGES.get(get_lang(user_id), LANGUAGES["en"])
    states = load_json_file(FILE_LINK_STATE_FILE)
    state = states.get(str(user_id))
    if not state:
        await update.effective_message.reply_text("No File-to-Link in progress. Tap File-to-Link first.", reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID))
        return
    # Works in BOTH modes: collecting (after a password was already saved) and file_link_set_password
    state.setdefault("settings", {})["password"] = ""
    state["mode"] = "collecting"
    states[str(user_id)] = state
    save_json_file(FILE_LINK_STATE_FILE, states)
    await update.effective_message.reply_text(t.get("password_removed", "🔓 Password removed."), reply_markup=file_link_keyboard(state))

async def file_link_deep_link(update: Update, context: ContextTypes.DEFAULT_TYPE, token: str) -> None:
    t = LANGUAGES.get(get_lang(update.effective_user.id), LANGUAGES["en"])
    links = load_json_file(FILE_LINKS_FILE)
    record = links.get(token)
    if not record or (record.get("expires_at") and time.time() > record["expires_at"]): await update.effective_message.reply_text(t["link_invalid_expired"]); return
    if record.get("max_clicks", 0) and record.get("clicks", 0) >= record["max_clicks"]: await update.effective_message.reply_text(t["link_limit_reached"]); return
    if record.get("password"):
        states = load_json_file(FILE_LINK_STATE_FILE)
        states[str(update.effective_user.id)] = {"mode": "file_link_password", "token": token}
        save_json_file(FILE_LINK_STATE_FILE, states)
        await update.effective_message.reply_text(t["link_password_protected"])
        return
    await send_file_link_payload(update, context, token, record)

async def send_file_link_payload(update: Update, context: ContextTypes.DEFAULT_TYPE, token: str, record: dict) -> None:
    user_id = update.effective_user.id
    t = LANGUAGES.get(get_lang(user_id), LANGUAGES["en"])
    try:
        member = await context.bot.get_chat_member(chat_id=PUBLIC_CHANNEL_USERNAME, user_id=user_id)
        if member.status not in ("member", "administrator", "creator"): raise ValueError("not joined")
    except Exception: await update.effective_message.reply_text("📢 Join our required channel first: " + PUBLIC_CHANNEL_URL); return
    for item in record.get("items", []): await context.bot.copy_message(chat_id=user_id, from_chat_id=FILE_LINK_STORAGE_ID, message_id=item["message_id"])
    record["clicks"] = record.get("clicks", 0) + 1
    links = load_json_file(FILE_LINKS_FILE); links[token] = record; save_json_file(FILE_LINKS_FILE, links)
    await update.effective_message.reply_text(t["files_sent"])

async def admin_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_user.id != ADMIN_ID: return
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("📢 Required Channels", callback_data="admin_reqch")],
        [InlineKeyboardButton("📊 Download Limits", callback_data="admin_limits")],
    ])
    await update.effective_message.reply_text("⚙️ <b>Admin Controls</b>\n\nTap a button below:", reply_markup=kb, parse_mode="HTML")

async def reqch_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_user.id != ADMIN_ID: return
    _txt, _kb = build_reqch_panel()
    await update.effective_message.reply_text(_txt, reply_markup=_kb, parse_mode="HTML")

async def limit_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_user.id != ADMIN_ID: return
    _txt, _kb = build_limits_panel()
    await update.effective_message.reply_text(_txt, reply_markup=_kb, parse_mode="HTML")

async def setbatchchannel_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """PART 6: /setbatchchannel — set pending state, show Forward + Cancel. Cancel clears pending."""
    user_id = update.effective_user.id
    if is_banned(user_id):
        await update.effective_message.reply_text(LANGUAGES.get(get_lang(user_id), LANGUAGES["en"])["banned"])
        return
    USER_PENDING_BATCH_CHANNEL[user_id] = True
    linking_states = load_linking_states()
    linking_states[str(user_id)] = "waiting_for_channel"
    save_linking_states(linking_states)
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("📩 Forward Channel Message", callback_data="batch_forward_hint")],
        [InlineKeyboardButton("❌ CANCEL", callback_data="cancel_batch_channel")],
    ])
    await update.effective_message.reply_text(
        "📦 **Set Batch Channel**\n\n1. Make sure I am an **admin** in your channel.\n"
        "2. **Forward any message** from that channel to me here.\n\n"
        "Tap ❌ CANCEL to stop waiting.",
        reply_markup=kb, parse_mode="Markdown")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.message.from_user.id
    t = LANGUAGES.get(get_lang(user_id), LANGUAGES["en"])
    if is_banned(user_id): await update.message.reply_text(t["banned"]); return
    # PART 5: mandatory recurring channel check — EVERY handler, EVERY time
    _passed, _missing = await check_all_required_channels(context.bot, user_id, get_required_channels())
    if not _passed:
        await send_join_prompt(context.bot, update.message.chat_id, user_id, _missing)
        return
    track_user_activity(user_id, update.message.from_user.username if update.message.from_user else None)
    args = context.args
    lang = get_lang(user_id)
    
    if not args:
        config = load_json_file(CONFIG_FILE)
        welcome_msg = config.get("welcome_message", t["welcome"])
        try:
            bot_user = context.bot.username
            welcome_msg = welcome_msg.replace("{bot_name}", f"@{bot_user}")
        except: pass
        await update.message.reply_text(welcome_msg, reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID), parse_mode="Markdown")
        if user_id == ADMIN_ID:
            try:
                _akb = InlineKeyboardMarkup([
                    [InlineKeyboardButton("📢 Required Channels", callback_data="admin_reqch")],
                    [InlineKeyboardButton("📊 Download Limits", callback_data="admin_limits")],
                ])
                await update.message.reply_text("⚙️ <b>Admin Controls</b> — tap a button:", reply_markup=_akb, parse_mode="HTML")
            except Exception:
                pass
        return
        
    arg_code = args[0]
    if arg_code.startswith("fl_"): await file_link_deep_link(update, context, arg_code[3:]); return
    if arg_code.startswith("drip_"):
        drop_id = arg_code.replace("drip_", "")
        drip_data = load_json_file(DRIP_FILE)
        drop = drip_data.get(drop_id)
        if not drop: await update.message.reply_text("❌ Invalid flash drop."); return
        if time.time() > drop["expires_at"]: await update.message.reply_text(t["age_expired"], parse_mode="Markdown"); return
        if "claimed_users" in drop and user_id in drop["claimed_users"]: await update.message.reply_text(t["age_claimed"], parse_mode="Markdown"); return
        keyboard = [[InlineKeyboardButton("✅ Yes, 18+", callback_data=f"age_yes_{drop_id}"), InlineKeyboardButton("❌ No", callback_data="age_no")]]
        await update.message.reply_text("🔞 Age verification?", reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
        return
    video_code = arg_code
    if video_code.startswith("vid"):
        clean_code = video_code.replace("vid", "")
        if "to" in clean_code:
            try: parts = clean_code.split("to"); msg_start, msg_end = int(parts[0]), int(parts[1])
            except: return
        else:
            try: msg_start = msg_end = int(clean_code)
            except: return
    else: return
    assigned_network = get_global_ab_network(user_id)
    if assigned_network == "monetag":
        extra = [[InlineKeyboardButton("❌ Skip (Admin)", callback_data="admin_skip_ad")]] if user_id == ADMIN_ID else None
        kb = await asyncio.to_thread(adsgram_keyboard, user_id, "wall", msg_start, msg_end, extra)
        if kb: await update.message.reply_text("📺 **Sponsor**\nTap **Watch Ad**, finish the ad in the Mini App, then tap **Check & Get +1**.", reply_markup=kb, parse_mode="Markdown")
        else: await update.message.reply_text("⚠️ Ad server busy, try again in a moment.")
        return
    bridge_link = f"{BRIDGE_URL}?user={user_id}&start_msg={msg_start}&end_msg={msg_end}"
    if not prepare_ad_session(user_id, msg_start, msg_end):
        await update.message.reply_text("⚠️ Ad server busy. Please try again in a moment.")
        return
    keyboard = [[InlineKeyboardButton("🔓 Open Link & Watch", url=bridge_link)], [InlineKeyboardButton(t["join_btn"], url=PUBLIC_CHANNEL_URL)], [InlineKeyboardButton(t["check_btn"], callback_data="verify_user")]]
    if user_id == ADMIN_ID: keyboard.append([InlineKeyboardButton("❌ Skip (Admin)", callback_data="admin_skip_ad")])
    try:
        tut = await context.bot.forward_message(chat_id=user_id, from_chat_id=PRIVATE_CHANNEL_ID, message_id=TUTORIAL_MESSAGE_ID)
        await asyncio.sleep(0.2)
    except Exception as e1:
        logger.error(f"Forward failed: {e1}")
        try: await context.bot.copy_message(chat_id=user_id, from_chat_id=PRIVATE_CHANNEL_ID, message_id=TUTORIAL_MESSAGE_ID)
        except Exception as e2: logger.error(f"Copy failed: {e2}")
    await update.message.reply_text("👇 **CONTENT LOCKED 🔒**" + ADSTERRA_USER_GUIDE, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

async def _pause_batch_for_ad(bot, user_id, chat_id, urls, index, target_destination_id, download_type, t, can_resume=True):
    reset_batch_ad_progress(user_id)
    # Pause only when more links remain. At the end of a batch, show the ad prompt
    # but let the normal batch-complete message appear instead of creating an empty resume.
    if can_resume:
        paused_batches[user_id] = {"urls": urls, "next_index": index, "target_destination_id": target_destination_id, "chat_id": chat_id, "dl_type": download_type}
    else:
        paused_batches.pop(user_id, None)
    assigned_network = get_global_ab_network(user_id)
    if assigned_network == "monetag":
        kb = await asyncio.to_thread(adsgram_keyboard, user_id, "wall", 0, 0)
        await bot.send_message(chat_id=chat_id, text=t["limit_batch"].format(index, len(urls)), reply_markup=kb, parse_mode="Markdown")
    else:
        # FIX - Batch pause after 3, Adsterra: EXACTLY like 2nd image + tutorial video + Adsterra text + 3 buttons
        AD_KIND_BY_USER[user_id] = "batch"
        bridge_link = f"{BRIDGE_URL}?user={user_id}&start_msg=0&end_msg=0"
        if not prepare_ad_session(user_id, 0, 0):
            await bot.send_message(chat_id=chat_id, text="⚠️ Ad server busy. Please try again in a moment.", reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID))
            return
        try:
            await bot.forward_message(chat_id=chat_id, from_chat_id=PRIVATE_CHANNEL_ID, message_id=TUTORIAL_MESSAGE_ID)
            await asyncio.sleep(0.2)
        except Exception:
            try: await bot.copy_message(chat_id=chat_id, from_chat_id=PRIVATE_CHANNEL_ID, message_id=TUTORIAL_MESSAGE_ID)
            except Exception: pass
        _pause_header = f"⏸️ Batch paused at {index}/{len(urls)} — Watch ad to continue.\n\n"
        _pause_full = _pause_header + "🧪 AD PLACEMENT TEST (Adsterra)\n\n1️⃣ User sends link\n2️⃣ LIMIT REACHED screen appears\n3️⃣ Stay 20s on ad page\n4️⃣ Tap Check & Get +1\n\n👇 TRY THE AD NOW:" + ADSTERRA_USER_GUIDE
        keyboard = [
            [InlineKeyboardButton("🔓 Open Link & Watch Timer ⏰ 20s +1", url=bridge_link)],
            [InlineKeyboardButton("📢 Join Public Channel 💜", url=PUBLIC_CHANNEL_URL)],
            [InlineKeyboardButton("💜 Check & Get Files ✅ +1", callback_data="verify_user")],
        ]
        await bot.send_message(chat_id=chat_id, text=_pause_full, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

async def process_url_batch(bot, user_id, chat_id, target_destination_id, urls, download_type, start_index=0):
    if not urls: return
    lang = get_lang(user_id)
    t = LANGUAGES.get(lang, LANGUAGES["en"])
    success_count = fail_count = 0
    active_batch_sessions[user_id] = True
    try:
        stop_markup = InlineKeyboardMarkup([[InlineKeyboardButton("🛑 Stop Batch", callback_data="stop_batch")]])
        batch_notice = await bot.send_message(chat_id=chat_id, text=t["batch_start"].format(download_type.upper(), len(urls)), reply_markup=stop_markup, parse_mode="Markdown")
        for index, url in enumerate(urls[start_index:], start=start_index+1):
            if not active_batch_sessions.get(user_id, False): break
            # FIX: Download Limits were only checked for single downloads, batch bypassed them.
            # Now batch also checks duration/size limits per link before charging credit.
            if user_id != ADMIN_ID:
                try:
                    _b_meta = await asyncio.to_thread(get_social_metadata, url) if get_social_metadata else None
                    if _b_meta:
                        _b_key = detect_platform_key(url, _b_meta.get("platform", ""))
                        _b_limits = get_platform_limits(_b_key)
                        _b_cost, _b_time_ok, _b_size_ok = calculate_cost_and_limits(_b_meta, _b_limits)
                        if not _b_time_ok or not _b_size_ok:
                            _why = []
                            if not _b_time_ok: _why.append(f"⏱️ Duration exceeds {_b_limits['min']} min for {_b_key}")
                            if not _b_size_ok: _why.append(f"📦 Est. size exceeds {_b_limits['mb']} MB for {_b_key}")
                            await bot.send_message(chat_id=chat_id, text=f"❌ Skipping link {index}/{len(urls)} — limit:\n" + "\n".join(_why), reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
                            continue
                except Exception as _be: logger.warning(f"Batch limit check failed for {url}: {_be}")
            credit_charged = False
            if user_id == ADMIN_ID:
                res_data = {"status": "allowed", "left": 999}
            else:
                try:
                    response = await asyncio.to_thread(requests.post, f"{WEB_BASE_URL}/check-download", json={"user_id": user_id, "is_batch": True}, headers=API_HEADERS, timeout=8)
                    if response.status_code != 200:
                        raise RuntimeError(f"credit API HTTP {response.status_code}")
                    res_data = response.json()
                except Exception as e:
                    logger.error("Batch credit check failed for %s: %s", user_id, e)
                    await bot.send_message(chat_id=chat_id, text="⚠️ I couldn't verify your batch credits right now. Please try again in a moment; I stopped safely instead of allowing a free download.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
                    break

            if res_data.get("status") != "allowed" and user_id != ADMIN_ID:
                if res_data.get("status") != "blocked":
                    await bot.send_message(chat_id=chat_id, text="⚠️ The credit server returned an unexpected response. Please try again.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
                    break
                reset_batch_ad_progress(user_id)
                if get_global_ab_network(user_id) == "monetag":
                    paused_batches[user_id] = {"urls": urls, "next_index": index-1, "target_destination_id": target_destination_id, "chat_id": chat_id, "dl_type": download_type}
                    kb = await asyncio.to_thread(adsgram_keyboard, user_id, "wall", 0, 0)
                    await bot.send_message(chat_id=chat_id, text=t["limit_batch"].format(index, len(urls)), reply_markup=kb, parse_mode="Markdown")
                    break
                bridge_link = f"{BRIDGE_URL}?user={user_id}&start_msg=0&end_msg=0"
                if not prepare_ad_session(user_id, 0, 0):
                    await bot.send_message(chat_id=chat_id, text="⚠️ Ad server busy. Please try again in a moment.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
                    break
                # FIX - Batch OUT OF CREDITS, Adsterra: same 2nd-image layout. This is the branch in your 4:54 screenshot: Item 2/7 done, link 3 blocked.
                AD_KIND_BY_USER[user_id] = "batch"
                paused_batches[user_id] = {"urls": urls, "next_index": index-1, "target_destination_id": target_destination_id, "chat_id": chat_id, "dl_type": download_type}
                try:
                    await bot.forward_message(chat_id=chat_id, from_chat_id=PRIVATE_CHANNEL_ID, message_id=TUTORIAL_MESSAGE_ID)
                    await asyncio.sleep(0.2)
                except Exception:
                    try: await bot.copy_message(chat_id=chat_id, from_chat_id=PRIVATE_CHANNEL_ID, message_id=TUTORIAL_MESSAGE_ID)
                    except Exception: pass
                _out_header = f"⏸️ Batch out of credits at {index}/{len(urls)} — Watch ad to continue.\n\n"
                _out_full = _out_header + "🧪 AD PLACEMENT TEST (Adsterra)\n\n1️⃣ User sends link\n2️⃣ LIMIT REACHED screen appears\n3️⃣ Stay 20s on ad page\n4️⃣ Tap Check & Get +1\n\n👇 TRY THE AD NOW:" + ADSTERRA_USER_GUIDE
                keyboard = [
                    [InlineKeyboardButton("🔓 Open Link & Watch Timer ⏰ 20s +1", url=bridge_link)],
                    [InlineKeyboardButton("📢 Join Public Channel 💜", url=PUBLIC_CHANNEL_URL)],
                    [InlineKeyboardButton("💜 Check & Get Files ✅ +1", callback_data="verify_user")],
                ]
                await bot.send_message(chat_id=chat_id, text=_out_full, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
                break
            credit_charged = user_id != ADMIN_ID
            try:
                status_msg = await bot.send_message(chat_id=chat_id, text=f"📥 [{index}/{len(urls)}] {t['dl_video']}")
            except Exception as e:
                logger.warning("Could not create batch status message for %s: %s", user_id, e)
                if credit_charged:
                    refund_download_counter(user_id, is_batch=True)
                fail_count += 1
                continue
            try:
                ckey = await get_canonical_key(url, chat_id, bot)
                cache = load_json_file(CACHE_FILE)
            
                if ckey in cache and "file_id" in cache[ckey] and "qualities" not in cache[ckey]:
                    cache[ckey]["qualities"] = {"720p": {"file_id": cache[ckey]["file_id"], "vault_msg_id": cache[ckey].get("vault_msg_id"), "size": cache[ckey].get("size", "unknown")}}
                    del cache[ckey]["file_id"]
                    save_json_file(CACHE_FILE, cache)

                # ===== EDIT D1: batch carousel cache hit =====
                if ckey in cache and cache[ckey].get("type") == "carousel" and not _fb_stale_poster_cache(cache[ckey], url, download_type):
                    try:
                        ids = await send_cached_carousel(bot, target_destination_id, cache[ckey], ckey)
                        if not ids:
                            raise RuntimeError("Cached carousel contained no deliverable items")
                        credit_charged = False
                        if target_destination_id == chat_id:
                            asyncio.create_task(schedule_deletion(bot, chat_id, ids, 540))
                        cache[ckey]["hits"] = cache[ckey].get("hits", 0) + 1
                        save_json_file(CACHE_FILE, cache)
                        await bot.delete_message(chat_id=chat_id, message_id=status_msg.message_id)
                        success_count += 1
                        credit_charged = False
                        if user_id != ADMIN_ID and record_batch_success_for_ad(user_id):
                            await _pause_batch_for_ad(bot, user_id, chat_id, urls, index, target_destination_id, download_type, t, can_resume=index < len(urls))
                            break
                        continue
                    except Exception as e: logger.error(f"Batch carousel cache fail {ckey}: {e}")
                # =============================================
            
                # V16: images cache hit - for images batch, and for video batch where link is actually an image (mixed batch).
                if ckey in cache and cache[ckey].get("type") == "images" and not (download_type == "video" and _fb_is_video_link(url)):
                    _cq = cache[ckey].get("qualities", {})
                    if "original" in _cq:
                        try:
                            _cached_img = _cq["original"]
                            sent = await bot.send_photo(chat_id=target_destination_id, photo=_cached_img["file_id"], caption=f"Item {index}/{len(urls)} ⚡ Cached [original]")
                            credit_charged = False
                            if target_destination_id == chat_id:
                                warn = await bot.send_message(chat_id=target_destination_id, text="⏳ Auto-deletes in 9 mins")
                                asyncio.create_task(schedule_deletion(bot, target_destination_id, [sent.message_id, warn.message_id], 540))
                            cache[ckey]["hits"] = cache[ckey].get("hits",0)+1
                            save_json_file(CACHE_FILE, cache)
                            await bot.delete_message(chat_id=chat_id, message_id=status_msg.message_id)
                            success_count += 1
                            credit_charged = False
                            if user_id != ADMIN_ID and record_batch_success_for_ad(user_id):
                                await _pause_batch_for_ad(bot, user_id, chat_id, urls, index, target_destination_id, download_type, t, can_resume=index < len(urls))
                                break
                            continue
                        except Exception as e: logger.error(f"Batch image cache fail {ckey}: {e}")
                if ckey in cache and cache[ckey].get("type") == "video":
                    qualities_order = ["1080p", "720p", "480p", "360p", "240p", "worst"]
                    cached_qualities = cache[ckey].get("qualities", {})
                    best_cached_quality = None
                    for q in qualities_order:
                        if q in cached_qualities:
                            best_cached_quality = q
                            break
                    if best_cached_quality:
                        try:
                            cached = cached_qualities[best_cached_quality]
                            qual_tag = f"[{best_cached_quality}]"
                            sent = await bot.send_video(chat_id=target_destination_id, video=cached["file_id"], caption=f"Item {index}/{len(urls)} ⚡ Cached {qual_tag}")
                            credit_charged = False
                            if target_destination_id == chat_id:
                                warn = await bot.send_message(chat_id=target_destination_id, text="⏳ Auto-deletes in 9 mins")
                                asyncio.create_task(schedule_deletion(bot, target_destination_id, [sent.message_id, warn.message_id], 540))
                            cache[ckey]["hits"] = cache[ckey].get("hits",0)+1
                            save_json_file(CACHE_FILE, cache)
                            await bot.delete_message(chat_id=chat_id, message_id=status_msg.message_id)
                            success_count += 1
                            credit_charged = False
                            if user_id != ADMIN_ID and record_batch_success_for_ad(user_id):
                                await _pause_batch_for_ad(bot, user_id, chat_id, urls, index, target_destination_id, download_type, t, can_resume=index < len(urls))
                                break
                            continue
                        except Exception as e: logger.error(f"Batch cache fail {ckey}: {e}")
            
                free_mb = shutil.disk_usage(".").free // (1024*1024)
                min_free = get_min_free_disk_mb()
                effective_max_mb = mtproto_limit_mb()
                if free_mb < min_free + 150: effective_max_mb = min(effective_max_mb, 50)
                
                # V16: fresh download - if video fails and link is actually an image (mixed batch), fall back to images engine.
                _eff_dl_type = download_type
                file_paths, res, size = None, None, None
                try:
                    file_paths, res, size = await asyncio.to_thread(download_media_engine, url, download_type, effective_max_mb)
                except Exception:
                    file_paths = None
                if (not file_paths) and download_type in ("video", "audio") and not _fb_is_video_link(url):
                    try:
                        _fp2, _res2, _sz2 = await asyncio.to_thread(download_media_engine, url, "images", effective_max_mb)
                        if _fp2:
                            file_paths, res, size = _fp2, _res2, _sz2
                            _eff_dl_type = "images"
                    except Exception:
                        file_paths = None

                # ===== EDIT D2: batch fresh carousel =====
                if file_paths and res == "carousel":
                    try:
                        results = await send_carousel(bot, target_destination_id, file_paths, ckey, status_msg, send_video_file)
                        if results:
                            credit_charged = False
                            await save_carousel_cache(bot, ckey, results, size)
                            if target_destination_id == chat_id:
                                asyncio.create_task(schedule_deletion(bot, chat_id, [r["message_id"] for r in results], 540))
                    finally:
                        shutil.rmtree(os.path.dirname(file_paths[0]), ignore_errors=True)
                    if results:
                        await bot.delete_message(chat_id=chat_id, message_id=status_msg.message_id)
                        success_count += 1
                        if user_id != ADMIN_ID and record_batch_success_for_ad(user_id):
                            await _pause_batch_for_ad(bot, user_id, chat_id, urls, index, target_destination_id, download_type, t, can_resume=index < len(urls))
                            break
                    else:
                        fail_count += 1
                        await bot.edit_message_text(chat_id=chat_id, message_id=status_msg.message_id, text=f"❌ [{index}] {t['failed_generic']}")
                        if credit_charged:
                            refund_download_counter(user_id, is_batch=True)
                            credit_charged = False
                    await asyncio.sleep(3)
                    continue
                # =========================================

                if file_paths and os.path.exists(file_paths[0]):
                    # V16: images batch / image fallback sends as photo, not video. Same image engine as single download.
                    if _eff_dl_type == "images" and res == "original":
                        sent = await bot.send_photo(chat_id=target_destination_id, photo=open(file_paths[0], 'rb'), caption=f"Item {index}/{len(urls)} [original] Size {size}")
                        credit_charged = False
                        if target_destination_id == chat_id:
                            warn = await bot.send_message(chat_id=target_destination_id, text="⏳ Auto-deletes in 9 mins")
                            asyncio.create_task(schedule_deletion(bot, target_destination_id, [sent.message_id, warn.message_id], 540))
                        try:
                            vmsg = await bot.send_photo(chat_id=VIDEO_VAULT_ID, photo=sent.photo[-1].file_id, caption=ckey)
                            cache = load_json_file(CACHE_FILE)
                            if ckey not in cache: cache[ckey] = {"type": "images", "timestamp": time.time(), "qualities": {}, "hits": 0}
                            cache[ckey]["type"] = "images"
                            cache[ckey]["qualities"]["original"] = {"file_id": sent.photo[-1].file_id, "vault_msg_id": vmsg.message_id, "size": size}
                            save_json_file(CACHE_FILE, cache)
                        except Exception as e: logger.error(f"Vault save img: {e}")
                        os.remove(file_paths[0])
                        await bot.delete_message(chat_id=chat_id, message_id=status_msg.message_id)
                        success_count += 1
                        credit_charged = False
                        if user_id != ADMIN_ID and record_batch_success_for_ad(user_id):
                            await _pause_batch_for_ad(bot, user_id, chat_id, urls, index, target_destination_id, download_type, t, can_resume=index < len(urls))
                            break
                    else:
                        qual_tag = f"[{res}]"
                        sent = await send_video_file(bot, chat_id, target_destination_id, file_paths[0], f"Item {index}/{len(urls)} {qual_tag} Size {size}", None, status_msg)
                        credit_charged = False
                        if target_destination_id == chat_id:
                            warn = await bot.send_message(chat_id=target_destination_id, text="⏳ Auto-deletes in 9 mins")
                            asyncio.create_task(schedule_deletion(bot, target_destination_id, [sent.message_id, warn.message_id], 540))
                        try:
                            vmsg = await bot.send_video(chat_id=VIDEO_VAULT_ID, video=sent.video.file_id, caption=f"{ckey} [{res}]")
                            cache = load_json_file(CACHE_FILE)
                            if ckey not in cache: cache[ckey] = {"type": "video", "timestamp": time.time(), "qualities": {}, "hits": 0}
                            cache[ckey]["qualities"][res] = {"file_id": sent.video.file_id, "vault_msg_id": vmsg.message_id, "size": size}
                            save_json_file(CACHE_FILE, cache)
                        except Exception as e: logger.error(f"Vault save: {e}")
                        os.remove(file_paths[0])
                        await bot.delete_message(chat_id=chat_id, message_id=status_msg.message_id)
                        success_count += 1
                        credit_charged = False
                        if user_id != ADMIN_ID and record_batch_success_for_ad(user_id):
                            await _pause_batch_for_ad(bot, user_id, chat_id, urls, index, target_destination_id, download_type, t, can_resume=index < len(urls))
                            break
                else:
                    await bot.edit_message_text(chat_id=chat_id, message_id=status_msg.message_id, text=f"❌ [{index}] {t['failed_generic']}")
                    fail_count += 1
                    if credit_charged:
                        refund_download_counter(user_id, is_batch=True)
                        credit_charged = False
            except Exception as e:
                try: await bot.edit_message_text(chat_id=chat_id, message_id=status_msg.message_id, text=f"❌ [{index}] {str(e)[:50]}")
                except: pass
                fail_count += 1
                if credit_charged:
                    refund_download_counter(user_id, is_batch=True)
                    credit_charged = False
            await asyncio.sleep(3)
        if user_id in active_batch_sessions: del active_batch_sessions[user_id]
        try: await bot.delete_message(chat_id=chat_id, message_id=batch_notice.message_id)
        except: pass
        if user_id not in paused_batches:
            dest = t["batch_done_chan"].format(success_count, fail_count, success_count) if target_destination_id != chat_id else t["batch_done"].format(success_count, fail_count, success_count)
            await bot.send_message(chat_id=chat_id, text=dest, reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID), parse_mode="Markdown")
    finally:
        # V86: flag MUST clear even if the batch crashes mid-loop, or every
        # later link is silently swallowed by the batch-running check.
        active_batch_sessions.pop(user_id, None)

async def handle_user_upload(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.message.from_user.id
    t = LANGUAGES.get(get_lang(user_id), LANGUAGES["en"])
    if is_banned(user_id): await update.message.reply_text(t["banned"]); return
    if await file_link_add_media(update, context): return
    chat_id = update.message.chat_id
    track_user_activity(user_id)
    support_states = load_json_file(SUPPORT_STATES_FILE)
    if str(user_id) in support_states and support_states[str(user_id)].get("mode") == "user_writing":
        ticket_id = support_states[str(user_id)]["ticket_id"]
        del support_states[str(user_id)]
        save_json_file(SUPPORT_STATES_FILE, support_states)
        keyboard = [[InlineKeyboardButton("💬 Reply", callback_data=f"support_reply_{user_id}"), InlineKeyboardButton("🔒 Close", callback_data=f"support_close_{ticket_id}")]]
        await context.bot.send_message(chat_id=ADMIN_ID, text=f"💬 Ticket [{ticket_id}] From {user_id}\n📎 Media below:", parse_mode="Markdown")
        try: await update.message.forward(chat_id=ADMIN_ID)
        except: await context.bot.copy_message(chat_id=ADMIN_ID, from_chat_id=chat_id, message_id=update.message.message_id)
        await context.bot.send_message(chat_id=ADMIN_ID, text="Manage:", reply_markup=InlineKeyboardMarkup(keyboard))
        await update.message.reply_text(t["upload_success_user"], reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID))
        return
    if user_id == ADMIN_ID:
        drip_states = load_json_file(DRIP_STATE_FILE)
        drip_state = drip_states.get(str(user_id))
        if isinstance(drip_state, dict) and drip_state.get("mode") == "collecting":
            drip_state.setdefault("items", []).append({"chat_id": chat_id, "message_id": update.message.message_id})
            drip_states[str(user_id)] = drip_state
            save_json_file(DRIP_STATE_FILE, drip_states)
            await update.message.reply_text(
                f"⚡ Flash Drop item #{len(drip_state['items'])} added. Send more files or tap Finish & Broadcast Drop.",
                reply_markup=ReplyKeyboardMarkup(
                    [[KeyboardButton("🚀 Finish & Broadcast Drop")], [KeyboardButton("❌ Cancel / Exit")]],
                    resize_keyboard=True
                )
            )
            return
        try:
            await update.message.forward(chat_id=PRIVATE_CHANNEL_ID)
            context.user_data.pop("admin_vault_upload_mode", None)
            await update.message.reply_text("✅ Saved to vault!", reply_markup=get_main_keyboard(get_lang(user_id), True))
        except Exception as e:
            await update.message.reply_text(f"❌ {e}", reply_markup=get_main_keyboard(get_lang(user_id), True))
    else:
        limits = load_json_file(UPLOAD_LIMITS_FILE)
        user_str = str(user_id)
        now = time.time()
        if user_str in limits and now - limits[user_str]["timestamp"] < 86400:
            if limits[user_str]["count"] >= 5:
                await update.message.reply_text(t["upload_limit_reached"], reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID))
                return
            limits[user_str]["count"] += 1
        else: limits[user_str] = {"count": 1, "timestamp": now}
        save_json_file(UPLOAD_LIMITS_FILE, limits)
        try:
            forwarded = await update.message.forward(chat_id=ADMIN_ID)
            uploads = load_json_file(UPLOADS_FILE)
            uploads[str(int(time.time() * 1000))] = {
                "user_id": user_id,
                "msg_id": forwarded.message_id,
                "storage_chat_id": ADMIN_ID
            }
            save_json_file(UPLOADS_FILE, uploads)
            await update.message.reply_text(t["upload_success_user"], reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID))
        except Exception as e:
            logger.exception("Fan upload forwarding/storage failed: %s", e)
            await update.message.reply_text("❌ Failed to send your upload. Please try again.", reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID))

# ===== V36 MUSIC SEARCH =====
def _music_fmt_views(v):
    try:
        v = int(v or 0)
        if v >= 1000000: return f"{v/1000000:.1f}M"
        if v >= 1000: return f"{v/1000:.1f}K"
        return str(v)
    except Exception:
        return "N/A"

def _music_fmt_dur(sec):
    try:
        s = int(sec or 0)
        if not s: return "N/A"
        return f"{s//60}:{s%60:02d}"
    except Exception:
        return "N/A"

def _music_fmt_year(upload_date):
    try:
        s = str(upload_date or "").strip()
        if not s: return "N/A"
        if "ago" in s.lower(): return s
        if len(s) >= 4 and s[:4].isdigit(): return s[:4]
        return s[:10] if s else "N/A"
    except Exception:
        return "N/A"

def _music_is_cached(video_id):
    try:
        cache = load_json_file(CACHE_FILE)
        e = cache.get(f"youtube_{video_id}") or {}
        quals = e.get("qualities") or {}
        return "audio" in quals
    except Exception:
        return False

def _music_filter_and_score(raw_list, query):
    """Shared filtering + scoring for all search methods. raw_list = dicts with title/channel/duration/view_count."""
    qlow = (query or "").lower()
    allow_live = any(w in qlow for w in ["live", "concert", "unplugged"])
    allow_sped = any(w in qlow for w in ["sped up", "speed up", "slowed", "reverb", "slowed + reverb"])
    allow_lyric = any(w in qlow for w in ["lyric", "lyrics"])
    allow_cover = "cover" in qlow
    out = []
    for e in raw_list:
        if not e or not isinstance(e, dict): continue
        vid = e.get("video_id") or e.get("id") or ""
        if not vid: continue
        title = (e.get("title") or "Unknown")[:120]
        tlow = title.lower()
        dur = int(e.get("duration_sec") or e.get("duration") or 0)
        if dur and dur > 600: continue
        if dur and dur < 30: continue
        if not allow_live and any(w in tlow for w in [" live", "(live", "live performance", "live version", "live session", "live at", "live -", "concert", "live show"]): continue
        if not allow_sped and any(w in tlow for w in ["sped up", "slowed", "reverb", "nightcore"]): continue
        if not allow_lyric and any(w in tlow for w in ["lyric video", "lyrics video", "(lyrics)"]): continue
        if not allow_cover and "cover" in tlow and "official" not in tlow: continue
        if "karaoke" in tlow: continue
        if "instrumental" in tlow and "instrumental" not in qlow: continue
        channel = e.get("channel") or e.get("uploader") or e.get("uploader_id") or "Unknown"
        score = 0
        if "official" in tlow: score += 1000
        if channel and channel.lower() in tlow: score += 200
        try: score += int(e.get("view_count") or 0) / 1000000.0
        except Exception: pass
        out.append({"video_id": vid, "title": title, "channel": channel, "duration_sec": dur, "view_count": e.get("view_count") or 0, "upload_date": e.get("upload_date") or "", "thumbnail": e.get("thumbnail") or "", "url": f"https://www.youtube.com/watch?v={vid}", "_score": score})
    out.sort(key=lambda x: x["_score"], reverse=True)
    for r in out: r.pop("_score", None)
    return out

def _music_search_ytdlp(query, fetch_n):
    """Method 1: yt-dlp ytsearch - same cookies/headers as downloads + android client. Works locally, often blocked on Render datacenter IP."""
    # V79: use V78 YouTube opts (WARP + web_embedded/tv/android_vr/web/mweb/ios/android + po_token auto, NO impersonate) so search works on Render like downloads do
    try:
        ydl_opts = _yt_ydl_opts_for_youtube({"skip_download": True, "noplaylist": True, "socket_timeout": 10, "http_headers": {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}})
    except Exception:
        ydl_opts = {"quiet": True, "no_warnings": True, "skip_download": True, "noplaylist": True, "socket_timeout": 10, "http_headers": {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}}
    try:
        if os.path.exists("cookies.txt"): ydl_opts["cookiefile"] = "cookies.txt"
    except Exception: pass
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch{fetch_n}:{query}", download=False)
    entries = (info.get("entries") or []) if isinstance(info, dict) else []
    raw = []
    for e in entries:
        if not e or not isinstance(e, dict): continue
        thumb = e.get("thumbnail") or ""
        if not thumb:
            try:
                thumbs = e.get("thumbnails") or []
                if thumbs: thumb = thumbs[-1].get("url") or ""
            except Exception: pass
        raw.append({"video_id": e.get("id") or "", "title": e.get("title") or "Unknown", "channel": e.get("uploader") or e.get("channel") or e.get("uploader_id") or "Unknown", "duration_sec": int(e.get("duration") or 0), "view_count": e.get("view_count") or 0, "upload_date": e.get("upload_date") or "", "thumbnail": thumb})
    return raw

def _music_parse_views_text(vs):
    try:
        s = str(vs or "").replace(" views", "").replace(",", "").strip()
        if not s: return 0
        if s.endswith("M"): return int(float(s[:-1]) * 1000000)
        if s.endswith("K"): return int(float(s[:-1]) * 1000)
        if s.endswith("B"): return int(float(s[:-1]) * 1000000000)
        return int(float(s)) if s.replace(".", "").isdigit() else 0
    except Exception: return 0

def _music_search_innertube(query, fetch_n):
    """Method 2: YouTube Innertube search API (youtubei/v1/search) - POST, works on Render where yt-dlp ytsearch gets 403."""
    url = "https://www.youtube.com/youtubei/v1/search?key=AIzaSyAO_FJ2SlqU8Q4STEHLGCilw_Y9_11qcW8&prettyPrint=false"
    payload = {"context": {"client": {"clientName": "WEB", "clientVersion": "2.20240111.09.00", "hl": "en", "gl": "US"}}, "query": query}
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36", "Content-Type": "application/json", "Origin": "https://www.youtube.com", "Referer": "https://www.youtube.com/"}
    r = requests.post(url, json=payload, headers=headers, timeout=20)
    if r.status_code != 200:
        raise RuntimeError(f"Innertube HTTP {r.status_code}")
    data = r.json()
    contents = data.get("contents", {}).get("twoColumnSearchResultsRenderer", {}).get("primaryContents", {}).get("sectionListRenderer", {}).get("contents", [])
    raw = []
    for section in contents:
        sec_contents = section.get("itemSectionRenderer", {}).get("contents", [])
        for it in sec_contents:
            vr = it.get("videoRenderer")
            if not vr: continue
            vid = vr.get("videoId") or ""
            if not vid: continue
            title = "".join([x.get("text", "") for x in vr.get("title", {}).get("runs", [])]) or "Unknown"
            channel = "".join([x.get("text", "") for x in vr.get("longBylineText", {}).get("runs", [])]) or "".join([x.get("text", "") for x in vr.get("ownerText", {}).get("runs", [])]) or "Unknown"
            dur_txt = vr.get("lengthText", {}).get("simpleText", "")
            dur = 0
            if dur_txt:
                try:
                    parts = dur_txt.split(":")
                    if len(parts) == 2: dur = int(parts[0]) * 60 + int(parts[1])
                    elif len(parts) == 3: dur = int(parts[0]) * 3600 + int(parts[1]) * 60 + int(parts[2])
                except Exception: pass
            views = _music_parse_views_text(vr.get("viewCountText", {}).get("simpleText", ""))
            thumb = ""
            try:
                thumbs = vr.get("thumbnail", {}).get("thumbnails", [])
                if thumbs: thumb = thumbs[-1].get("url", "")
            except Exception: pass
            pub = vr.get("publishedTimeText", {}).get("simpleText", "")
            raw.append({"video_id": vid, "title": title, "channel": channel, "duration_sec": dur, "view_count": views, "upload_date": pub, "thumbnail": thumb})
            if len(raw) >= fetch_n: break
        if len(raw) >= fetch_n: break
    return raw

def _music_search_itunes_then_innertube(query, fetch_n):
    """Method 3: iTunes Search API (never blocked, free, no key) for exact title/artist, then Innertube for each exact title to get YouTube ID."""
    r = requests.get("https://itunes.apple.com/search", params={"term": query, "media": "music", "entity": "song", "limit": 10}, timeout=15)
    if r.status_code != 200:
        raise RuntimeError(f"iTunes HTTP {r.status_code}")
    data = r.json()
    results = data.get("results") or []
    raw = []
    for it in results[:5]:
        track = (it.get("trackName") or "").strip()
        artist = (it.get("artistName") or "").strip()
        if not track: continue
        exact_q = f"{artist} - {track} official audio" if artist else track
        try:
            sub = _music_search_innertube(exact_q, 2)
            for s in sub:
                # Keep iTunes artwork as fallback if Innertube thumb missing, prefer Innertube thumb
                raw.append(s)
                if len(raw) >= fetch_n: break
        except Exception as e:
            logger.warning(f"iTunes->Innertube failed for {exact_q}: {e}")
            continue
        if len(raw) >= fetch_n: break
    return raw

def search_music_sync(query, want=5, offset=0):
    """V39 order: Innertube FIRST (2-3s, works on Render) -> iTunes+Innertube -> yt-dlp LAST (slow, can hang 60s+).
    V37 tried yt-dlp first, so every search waited 60s+ before trying Innertube - looked stuck."""
    fetch_n = int(offset + want + 10)
    if fetch_n < 15: fetch_n = 15
    if fetch_n > 30: fetch_n = 30
    # Method 1: Innertube - fast
    try:
        raw1 = _music_search_innertube(query, fetch_n)
        filt1 = _music_filter_and_score(raw1, query)
        if filt1:
            logger.info(f"Music search OK via Innertube: {query} -> {len(filt1)}")
            return filt1[offset:offset+want]
        logger.warning(f"Music search Innertube returned 0 filtered for {query}, trying iTunes")
    except Exception as e:
        logger.warning(f"Music search Innertube failed for {query}: {e}, trying iTunes")
    # Method 2: iTunes + Innertube
    try:
        raw2 = _music_search_itunes_then_innertube(query, fetch_n)
        filt2 = _music_filter_and_score(raw2, query)
        if filt2:
            logger.info(f"Music search OK via iTunes+Innertube: {query} -> {len(filt2)}")
            return filt2[offset:offset+want]
    except Exception as e:
        logger.warning(f"Music search iTunes failed for {query}: {e}")
    # Method 3: yt-dlp LAST - slow, only if fast methods failed
    try:
        raw3 = _music_search_ytdlp(query, fetch_n)
        filt3 = _music_filter_and_score(raw3, query)
        if filt3:
            logger.info(f"Music search OK via yt-dlp: {query} -> {len(filt3)}")
            return filt3[offset:offset+want]
        logger.warning(f"Music search yt-dlp returned 0 filtered for {query}")
    except Exception as e:
        logger.warning(f"Music search yt-dlp failed for {query}: {e}")
    # Method 3b: yt-dlp official-audio variant
    try:
        if "official" not in (query or "").lower():
            raw3b = _music_search_ytdlp(f"{query} official audio", fetch_n)
            filt3b = _music_filter_and_score(raw3b, query)
            if filt3b:
                logger.info(f"Music search OK via yt-dlp official-audio variant: {query} -> {len(filt3b)}")
                return filt3b[offset:offset+want]
    except Exception as e:
        logger.warning(f"Music search yt-dlp variant failed for {query}: {e}")
    logger.warning(f"Music search ALL methods failed/empty for {query}")
    return []

async def send_music_results(bot, chat_id, user_id, query, offset, t):
    """Send 5 cards. V39: hard 25s timeout - never hang forever. Guard stops double search."""
    if MUSIC_SEARCHING.get(user_id):
        try: await bot.send_message(chat_id=chat_id, text="⏳ Still searching... wait a few seconds, results are coming.")
        except Exception: pass
        return
    MUSIC_SEARCHING[user_id] = True
    try:
        results = await asyncio.wait_for(asyncio.to_thread(search_music_sync, query, 5, offset), timeout=25)
    except asyncio.TimeoutError:
        logger.warning(f"Music search TIMEOUT 25s for {query}")
        MUSIC_SEARCHING.pop(user_id, None)
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("🔁 Try Again", callback_data="music_new")], [InlineKeyboardButton("❌ Cancel", callback_data="music_cancel")]])
        await bot.send_message(chat_id=chat_id, text=f"⏳ Search took too long for '{query}'.\nTap Try Again - next try is usually fast.\nOr try: Rema - Calm Down", reply_markup=kb)
        return
    except Exception:
        results = []
    if not results:
        MUSIC_SEARCHING.pop(user_id, None)
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("🔁 Try Again", callback_data="music_new")], [InlineKeyboardButton("❌ Cancel", callback_data="music_cancel")]])
        await bot.send_message(chat_id=chat_id, text=f"⚠️ Search is busy right now for '{query}'.\nYouTube blocked the search for a moment.\nTap Try Again - it usually works on 2nd try.\nOr try: Rema - Calm Down", reply_markup=kb)
        return
    MUSIC_RESULTS[user_id] = {"query": query, "offset": offset, "results": results}
    await bot.send_message(chat_id=chat_id, text=f"🎵 Results for '{query}' ({offset+1}-{offset+len(results)})\nTap Download on the one you want. Search is free, download is 1 credit.")
    for idx, r in enumerate(results):
        num = offset + idx + 1
        cached_tag = "⚡ Cached - Instant" if _music_is_cached(r["video_id"]) else "📥 Fresh download"
        caption = f"{num}. {r['title']}\n🎤 {r['channel']}\n⏱ {_music_fmt_dur(r['duration_sec'])} | 👀 {_music_fmt_views(r['view_count'])} views | 📅 {_music_fmt_year(r['upload_date'])}\n💿 MP3 192kbps | {cached_tag}\n💳 Cost: 1 credit"
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("⬇️ Download This - 1 credit", callback_data=f"music_dl_{r['video_id']}")]])
        try:
            if r.get("thumbnail"):
                await bot.send_photo(chat_id=chat_id, photo=r["thumbnail"], caption=caption, reply_markup=kb)
            else:
                await bot.send_message(chat_id=chat_id, text=caption, reply_markup=kb)
        except Exception:
            try: await bot.send_message(chat_id=chat_id, text=caption, reply_markup=kb)
            except Exception: pass
        await asyncio.sleep(0.15)
    footer_rows = []
    if len(results) == 5:
        footer_rows.append([InlineKeyboardButton("🔄 More Results", callback_data=f"music_more_{offset+5}")])
    footer_rows.append([InlineKeyboardButton("🔍 New Search", callback_data="music_new")])
    footer_rows.append([InlineKeyboardButton("❌ Cancel", callback_data="music_cancel")])
    await bot.send_message(chat_id=chat_id, text="👇 Pick one above, or get more / search again.", reply_markup=InlineKeyboardMarkup(footer_rows))
    MUSIC_SEARCHING.pop(user_id, None)

async def _music_download_song(bot, chat_id, user_id, video_id, t):
    """Download one music song as audio, 1 credit, cached if available. Assumes credit check already done.
    V97: in-flight guard (a 2nd tap while downloading waits, no duplicate) +
    1 silent retry (1st tap used to show nothing and the user had to tap
    again - the retry hits the file cache and delivers the file)."""
    _mkey = (user_id, video_id)
    MUSIC_DOWNLOADING.add(_mkey)
    try:
        url = f"https://www.youtube.com/watch?v={video_id}"
        meta = None
        try:
            # Use stored search result for title if we have it
            for _uid, _d in list(MUSIC_RESULTS.items()):
                if _uid == user_id:
                    for _r in _d.get("results", []):
                        if _r.get("video_id") == video_id:
                            meta = {"title": _r.get("title"), "poster": _r.get("channel"), "duration_sec": _r.get("duration_sec"), "views": _r.get("view_count"), "platform": "youtube", "est_size_mb": 0.0}
                            break
        except Exception: pass
        if not meta:
            try: meta = await asyncio.to_thread(get_social_metadata, url)
            except Exception: meta = None
        can_dl = await acquire_slot()
        if can_dl:
            try:
                _ok = await cached_download_and_send(bot, chat_id, user_id, url, "audio", t, 1, meta=meta, quiet_first_fail=True)
                if not _ok:
                    # V97: one retry. The 1st attempt often downloaded to the
                    # file cache but failed to send - the retry picks it up
                    # instantly instead of making the user tap Download again.
                    try: await asyncio.sleep(3)
                    except Exception: pass
                    _ok = await cached_download_and_send(bot, chat_id, user_id, url, "audio", t, 1, meta=meta)
                return bool(_ok)
            finally: await release_slot()
        else:
            pos = download_queue.qsize()+1
            await download_queue.put({'func': cached_download_and_send, 'args': (bot, chat_id, user_id, url, "audio", t), 'kwargs': {'credit_cost': 1, 'meta': meta}})
            free_mb = shutil.disk_usage(".").free // (1024*1024)
            await bot.send_message(chat_id=chat_id, text=t["server_busy"].format(active_downloads, MAX_CONCURRENT_SHORT, free_mb, pos), parse_mode="Markdown", reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID))
            return True
    finally:
        MUSIC_DOWNLOADING.discard(_mkey)

def _music_get_downloads_left(user_id):
    """Flask profile first (refilled balance), fallback to local tokens."""
    try:
        prof = get_user_profile_from_flask(user_id)
        if prof is not None:
            return int(prof.get("downloads_left", get_free_amount()))
    except Exception: pass
    try:
        tokens = load_tokens()
        profile = tokens.get(str(user_id), {})
        return int(profile.get("downloads_left", get_free_amount()))
    except Exception:
        return get_free_amount()

async def handle_media_link(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text if update.message.text else ""
    user_id = update.message.from_user.id
    chat_id = update.message.chat_id
    t = LANGUAGES.get(get_lang(user_id), LANGUAGES["en"])
    if is_banned(user_id): await update.message.reply_text(t["banned"]); return
    # PART 5: mandatory recurring channel check — EVERY handler, EVERY time (catches users who left)
    # Exception: a forwarded channel message that completes /setbatchchannel setup must
    # not be blocked by this check, or the user could never finish linking their batch channel.
    _is_batch_link_forward = (
        load_linking_states().get(str(user_id)) == "waiting_for_channel"
        and bool(getattr(update.message, "forward_origin", None))
        and getattr(update.message.forward_origin, "type", None) == "channel"
    )
    if not _is_batch_link_forward:
        _passed, _missing = await check_all_required_channels(context.bot, user_id, get_required_channels())
        if not _passed:
            await send_join_prompt(context.bot, chat_id, user_id, _missing)
            return
    # PART 6: typed cancel for batch-channel setup
    if text.strip() in ("❌ Cancel", "❌ CANCEL", "/cancelbatch", "/cancel"):
        if USER_PENDING_BATCH_CHANNEL.get(user_id) or load_linking_states().get(str(user_id)) == "waiting_for_channel":
            USER_PENDING_BATCH_CHANNEL[user_id] = False
            _ls = load_linking_states(); _ls.pop(str(user_id), None); save_linking_states(_ls)
            await update.message.reply_text("✅ Batch channel setup cancelled", reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID))
            return
    if "http" in text.lower():
        flood, wait = is_flood(user_id)
        if flood: await update.message.reply_text(f"🐢 **Slow down!** You sent {FLOOD_LIMIT} links in last minute.\nWait {wait}s before next link.", parse_mode="Markdown"); return
    track_user_activity(user_id, update.message.from_user.username if update.message.from_user else None)
    lang = get_lang(user_id)
    
    if text == t.get("menu_edit_welcome", "✏️ Edit Welcome Msg") and user_id == ADMIN_ID:
        support_states = load_json_file(SUPPORT_STATES_FILE)
        support_states[str(user_id)] = {"mode": "admin_edit_welcome"}
        save_json_file(SUPPORT_STATES_FILE, support_states)
        try:
            bot_user = context.bot.username
            await update.message.reply_text(t["admin_edit_welcome_prompt"].format(bot_name=f"@{bot_user}"), parse_mode="Markdown", reply_markup=get_main_keyboard(lang, True))
        except:
            await update.message.reply_text(t["admin_edit_welcome_prompt"].format(bot_name="Bot"), parse_mode="Markdown", reply_markup=get_main_keyboard(lang, True))
        return

    support_states = load_json_file(SUPPORT_STATES_FILE)
    if str(user_id) in support_states and isinstance(support_states[str(user_id)], dict) and support_states[str(user_id)].get("mode") == "admin_edit_welcome":
        config = load_json_file(CONFIG_FILE)
        config["welcome_message"] = text
        save_json_file(CONFIG_FILE, config)
        del support_states[str(user_id)]
        save_json_file(SUPPORT_STATES_FILE, support_states)
        await update.message.reply_text(t["admin_welcome_updated"], parse_mode="Markdown", reply_markup=get_main_keyboard(lang, True))
        return

    _req_ls = load_linking_states()
    if user_id == ADMIN_ID and _req_ls.get(str(user_id)) == "waiting_for_required_channel":
        _fo = getattr(update.message, "forward_origin", None)
        _fchat = getattr(_fo, "chat", None) if _fo and getattr(_fo, "type", None) == "channel" else getattr(update.message, "forward_from_chat", None)
        _new_ch = None
        if _fchat is not None: _new_ch = str(_fchat.id)
        elif text.strip().startswith("@") or (text.strip().lstrip("-").isdigit() and len(text.strip()) >= 5): _new_ch = text.strip()
        if _new_ch:
            _chs = get_required_channels()
            if _new_ch not in _chs:
                _chs.append(_new_ch); save_bot_settings(new_channels=_chs)
            _req_ls.pop(str(user_id), None); save_linking_states(_req_ls)
            _txt, _kb = build_reqch_panel()
            await update.message.reply_text(f"✅ Added required channel: {_new_ch}\n\n" + _txt, reply_markup=_kb, parse_mode="HTML")
            return
        if text.strip() in ("❌ Cancel", "❌ CANCEL", "/cancel"):
            _req_ls.pop(str(user_id), None); save_linking_states(_req_ls)
            await update.message.reply_text("✅ Cancelled adding required channel.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            return
        await update.message.reply_text("📩 Forward a message from the channel, or send its @username / -100... ID.\nOr send ❌ Cancel.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="reqch_cancel")]]))
        return
    linking_states = load_linking_states()
    if linking_states.get(str(user_id)) == "waiting_for_channel":
        forward_origin = getattr(update.message, "forward_origin", None)
        f_chat = None
        if forward_origin and getattr(forward_origin, "type", None) == "channel": f_chat = getattr(forward_origin, "chat", None)
        if f_chat is None: f_chat = getattr(update.message, "forward_from_chat", None)
        if f_chat is None: await update.message.reply_text("❌ Please forward a message directly from your channel, not a copied message.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID)); return
        try:
            bot_member = await context.bot.get_chat_member(chat_id=f_chat.id, user_id=context.bot.id)
            if getattr(bot_member, "status", None) not in ("administrator", "creator"): await update.message.reply_text("⚠️ I detected the channel, but I'm not an admin there yet. Add me as an administrator, then forward a channel message again.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID)); return
        except Exception as exc:
            logger.warning(f"Could not verify bot admin status in channel {getattr(f_chat, 'id', 'unknown')}: {exc}")
            await update.message.reply_text("⚠️ I couldn't verify my admin access. Please check my admin status and forward another channel message.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID)); return
        user_channels = load_user_channels()
        user_channels[str(user_id)] = f_chat.id
        save_user_channels(user_channels)
        linking_states.pop(str(user_id), None)
        save_linking_states(linking_states)
        USER_PENDING_BATCH_CHANNEL[user_id] = False  # PART 6: setup complete
        await update.message.reply_text(f"✅ Linked {getattr(f_chat, 'title', 'your channel')} successfully. You can now use batch downloads to that channel.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    fl_states = load_json_file(FILE_LINK_STATE_FILE)
    fl_state = fl_states.get(str(user_id))
    if fl_state and fl_state.get("mode") == "file_link_password":
        token = fl_state.get("token")
        links = load_json_file(FILE_LINKS_FILE)
        record = links.get(token)
        fl_states.pop(str(user_id), None); save_json_file(FILE_LINK_STATE_FILE, fl_states)
        if not record or (record.get("expires_at") and time.time() > record["expires_at"]): await update.message.reply_text(t["link_invalid_expired"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID)); return
        if text.strip() != str(record.get("password", "")): await update.message.reply_text("❌ Incorrect password.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID)); return
        if record.get("max_clicks", 0) and record.get("clicks", 0) >= record["max_clicks"]: await update.message.reply_text(t["link_limit_reached"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID)); return
        await send_file_link_payload(update, context, token, record)
        return
    menu_texts = [t["menu_stats"], t["menu_lang"], t["menu_help"], t["menu_join"], t["menu_upload"], t["menu_uploads"], "🔗 File-to-Link", "🎵 Music Search", "❌ Cancel Music Search", "🟢 Bot Status", "🔄 Change Batch Channel", "📢 Broadcast", "⚡ Create Flash Drop", "⚙️ Ad Toggle Panel", t.get("menu_edit_welcome", "✏️ Edit Welcome Msg"), "📢 Required Channels", "📊 Download Limits"]
    if text in menu_texts:
        if text != t["menu_upload"]:
            context.user_data.pop("admin_vault_upload_mode", None)
        support_states = load_json_file(SUPPORT_STATES_FILE)
        if str(user_id) in support_states: del support_states[str(user_id)]; save_json_file(SUPPORT_STATES_FILE, support_states)
    if text.strip() == "🔗 File-to-Link": await file_to_link_command(update, context); return
    if text.strip() == "📢 Required Channels" and user_id == ADMIN_ID:
        _txt, _kb = build_reqch_panel()
        await update.message.reply_text(_txt, reply_markup=_kb, parse_mode="HTML")
        return
    if text.strip() == "📊 Download Limits" and user_id == ADMIN_ID:
        _txt, _kb = build_limits_panel()
        await update.message.reply_text(_txt, reply_markup=_kb, parse_mode="HTML")
        return
    if text.strip() == "🔄 Change Batch Channel":
        # PART 6: same flow as /setbatchchannel — pending state + Cancel button
        USER_PENDING_BATCH_CHANNEL[user_id] = True
        linking_states = load_linking_states()
        linking_states[str(user_id)] = "waiting_for_channel"
        save_linking_states(linking_states)
        _cancel_kb = InlineKeyboardMarkup([[InlineKeyboardButton("❌ CANCEL", callback_data="cancel_batch_channel")]])
        await update.message.reply_text(t["change_channel_prompt"], parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        await update.message.reply_text("📩 Forward a message from your channel to link it — or tap Cancel to stop waiting.", reply_markup=_cancel_kb)
        return
    fl_states = load_json_file(FILE_LINK_STATE_FILE)
    fl_state = fl_states.get(str(user_id))
    if fl_state and fl_state.get("mode") == "file_link_set_password":
        _is_clear = (text.strip() == "/clearpassword")
        if _is_clear: fl_state.setdefault("settings", {})["password"] = ""
        else:
            if len(text) > 64: await update.message.reply_text(t["password_too_long"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID)); return
            fl_state.setdefault("settings", {})["password"] = text.strip()
        fl_state["mode"] = "collecting"
        fl_states[str(user_id)] = fl_state; save_json_file(FILE_LINK_STATE_FILE, fl_states)
        _msg = t.get("password_removed", "🔓 Password removed.") if _is_clear else t["password_saved"]
        await update.message.reply_text(_msg, reply_markup=file_link_keyboard(fl_state))
        return
    if text == "💾 Disk Config" and user_id == ADMIN_ID:
        current = get_min_free_disk_mb()
        await update.message.reply_text(t["disk_config_prompt"].format(current), parse_mode="Markdown", reply_markup=get_main_keyboard(lang, True))
        return
    if text == "⚡ MTProto Config" and user_id == ADMIN_ID:
        current = get_mtproto_max_mb()
        await update.message.reply_text(t["mtproto_config_prompt"].format(current), parse_mode="Markdown", reply_markup=get_main_keyboard(lang, True))
        return
    if text.startswith("📦 Set Free") and user_id == ADMIN_ID:
        current = get_free_amount()
        keyboard = [[InlineKeyboardButton(f"✅ {i} (Current)" if i==current else f"{i} free", callback_data=f"set_free_{i}") for i in [2,3,4,5]]]
        await update.message.reply_text(t["free_panel_prompt"].format(current), reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
        return
    if text.startswith("🎁 Set Reward") and user_id == ADMIN_ID:
        current = get_reward_amount()
        keyboard = [[InlineKeyboardButton(f"✅ {i} (Current)" if i==current else f"{i}", callback_data=f"set_reward_{i}") for i in [1,2,3,5]]]
        await update.message.reply_text(t["reward_panel_prompt"].format(current), reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
        return
    if text == "⚙️ Ad Toggle Panel" and user_id == ADMIN_ID:
        config = load_json_file(CONFIG_FILE)
        mode = config.get("ad_mode", "auto").upper()
        keyboard = [[InlineKeyboardButton("🔄 Auto", callback_data="set_ad_auto")],[InlineKeyboardButton("📺 Monetag", callback_data="set_ad_monetag")],[InlineKeyboardButton("🌐 Adsterra", callback_data="set_ad_adsterra")]]
        await update.message.reply_text(t["ad_panel_prompt"].format(mode), reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
        return
    
    if user_id == ADMIN_ID and str(user_id) in support_states and isinstance(support_states[str(user_id)], dict) and support_states[str(user_id)].get("mode") == "admin_replying":
        target_user_id = support_states[str(user_id)]["target_user_id"]
        ticket_id = support_states[str(user_id)]["ticket_id"]
        del support_states[str(user_id)]
        save_json_file(SUPPORT_STATES_FILE, support_states)
        keyboard = [[InlineKeyboardButton("💬 Reply", callback_data=f"support_reply_{user_id}"), InlineKeyboardButton("🔒 Close", callback_data=f"support_close_{ticket_id}")]]
        try:
            await context.bot.send_message(chat_id=target_user_id, text=f"💬 **Admin Reply:**\n\n{text}", reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
            await update.message.reply_text(f"✅ Sent to {target_user_id}!", parse_mode="Markdown", reply_markup=get_main_keyboard(lang, True))
        except Exception as e: await update.message.reply_text(f"❌ {e}", reply_markup=get_main_keyboard(lang, True))
        return
    if str(user_id) in support_states and isinstance(support_states[str(user_id)], dict) and support_states[str(user_id)].get("mode") == "user_writing":
        ticket_id = support_states[str(user_id)]["ticket_id"]
        del support_states[str(user_id)]
        save_json_file(SUPPORT_STATES_FILE, support_states)
        keyboard = [[InlineKeyboardButton("💬 Reply", callback_data=f"support_reply_{user_id}"), InlineKeyboardButton("🔒 Close", callback_data=f"support_close_{ticket_id}")]]
        await context.bot.send_message(chat_id=ADMIN_ID, text=f"💬 Ticket [{ticket_id}] From {user_id}\n\n{text}", parse_mode="Markdown")
        await context.bot.send_message(chat_id=ADMIN_ID, text="Manage:", reply_markup=InlineKeyboardMarkup(keyboard))
        await update.message.reply_text("✅ Sent!", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if text == "⚡ Create Flash Drop" and user_id == ADMIN_ID:
        states = load_json_file(DRIP_STATE_FILE)
        states[str(user_id)] = {"mode": "collecting", "items": []}
        save_json_file(DRIP_STATE_FILE, states)
        kb = [[KeyboardButton("🚀 Finish & Broadcast Drop")],[KeyboardButton("❌ Cancel / Exit")]]
        await update.message.reply_text("⚡ Flash Drop Mode: Send files", reply_markup=ReplyKeyboardMarkup(kb, resize_keyboard=True), parse_mode="Markdown")
        return
    if text == "🟢 Bot Status": await status_command(update, context); return
    if text.strip() in ("🧪 Test Ad", "📢 Ad Info"):
        if user_id != ADMIN_ID: await update.message.reply_text("✅ Menu updated.", reply_markup=get_main_keyboard(lang, False)); return
        if text.strip() == "🧪 Test Ad": await send_test_ad(update.message, user_id); return
    if text.strip() == "📢 Ad Info" and user_id == ADMIN_ID: await update.message.reply_text(build_ad_info_text(user_id), reply_markup=get_main_keyboard(lang, True)); return
    if text == "📢 Broadcast" and user_id == ADMIN_ID: await update.message.reply_text("📢 /broadcast [message] or reply with /broadcast", parse_mode="Markdown", reply_markup=get_main_keyboard(lang, True)); return
    if text == "❌ Cancel / Exit" and user_id == ADMIN_ID:
        states = load_json_file(DRIP_STATE_FILE)
        if str(user_id) in states: del states[str(user_id)]; save_json_file(DRIP_STATE_FILE, states)
        await update.message.reply_text(t["drop_cancelled"], reply_markup=get_main_keyboard(lang, True), parse_mode="Markdown")
        return
    if text == "🚀 Finish & Broadcast Drop" and user_id == ADMIN_ID:
        states = load_json_file(DRIP_STATE_FILE)
        user_state = states.get(str(user_id))
        if not user_state or not user_state.get("items"): await update.message.reply_text(t["drop_no_items"], reply_markup=get_main_keyboard(lang, True)); return
        user_state["mode"] = "waiting_for_timer"
        save_json_file(DRIP_STATE_FILE, states)
        keyboard = [[InlineKeyboardButton("30s", callback_data="drop_time_30"), InlineKeyboardButton("2m", callback_data="drop_time_120")],[InlineKeyboardButton("5m", callback_data="drop_time_300"), InlineKeyboardButton("10m", callback_data="drop_time_600")]]
        await update.message.reply_text(f"Select timer: {len(user_state['items'])} items", reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
        return
    # Flash Drop collects actual media in handle_user_upload(), not menu/text messages.
    if text == t["menu_stats"]:
        if user_id == ADMIN_ID: await stats(update, context)
        else:
            # FIX: use /get-profile (same refill logic as /check-download) so My Stats
            # shows the refilled balance BEFORE you try File-to-Link. No more 0->1 surprise.
            prof = await asyncio.to_thread(get_user_profile_from_flask, user_id)
            if prof is not None:
                d_left = prof.get("downloads_left", get_free_amount())
                b_left = prof.get("batch_downloads_left", min(MAX_USER_CREDITS, get_free_amount() * 5))
            else:
                tokens = await asyncio.to_thread(load_tokens)
                profile = tokens.get(str(user_id), {})
                d_left = profile.get("downloads_left", get_free_amount())
                b_left = profile.get("batch_downloads_left", min(MAX_USER_CREDITS, get_free_amount() * 5))
            await update.message.reply_text(t["stats_msg"].format(d_left, b_left), parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if text == t["menu_join"]: await update.message.reply_text(f"[Join]({PUBLIC_CHANNEL_URL})", parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID)); return
    if text == t["menu_help"]:
        keyboard = [[InlineKeyboardButton("💬 Open Support", callback_data="open_support")]]
        await update.message.reply_text(f"Support: [Help]({HELP_CHANNEL_URL})", reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
        return
    if text == t["menu_lang"]: await language_command(update, context); return
    if text == t["menu_upload"]:
        if user_id == ADMIN_ID:
            context.user_data["admin_vault_upload_mode"] = True
            prompt = "📤 **Admin File Upload**\\nSend the file(s) you want to save to the vault."
        else:
            prompt = t["user_upload_prompt"]
        await update.message.reply_text(prompt, parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if text == t["menu_uploads"] and user_id == ADMIN_ID:
        uploads = load_json_file(UPLOADS_FILE)
        if not uploads: await update.message.reply_text(t["no_uploads"], reply_markup=get_main_keyboard(lang, True)); return
        await update.message.reply_text(t["admin_upload_prompt"], reply_markup=get_main_keyboard(lang, True))
        shown = 0
        failed = 0
        for k, data in list(uploads.items())[-20:]:
            try:
                source_chat_id = data.get("storage_chat_id", data.get("user_id"))
                await context.bot.copy_message(
                    chat_id=ADMIN_ID,
                    from_chat_id=source_chat_id,
                    message_id=data["msg_id"]
                )
                shown += 1
            except Exception as e:
                failed += 1
                logger.warning("Could not display fan upload %s: %s", k, e)
        await update.message.reply_text(
            f"📬 Displayed {shown} fan upload(s)." + (f"\\n⚠️ {failed} older upload(s) could not be retrieved." if failed else ""),
            reply_markup=get_main_keyboard(lang, True)
        )
        return
    # ===== V79 MUSIC SEARCH - button first, never auto-detect random text =====
    if text.strip() == "🎵 Music Search":
        if MUSIC_SEARCHING.get(user_id):
            await update.message.reply_text("⏳ Still searching your last song... wait a few seconds, results are coming.")
            return
        MUSIC_WAITING[user_id] = True
        MUSIC_RESULTS.pop(user_id, None)
        _mkb = InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="music_cancel")]])
        await update.message.reply_text("🎵 **Music Search**\n\nSend song name.\nExample: Rema - Calm Down\n\nSearch is free. Download is 1 credit.\nTap Cancel to stop.", parse_mode="Markdown", reply_markup=_mkb)
        return
    if text.strip() in ("❌ Cancel Music Search", "❌ Cancel"):
        if MUSIC_WAITING.get(user_id):
            MUSIC_WAITING.pop(user_id, None)
            MUSIC_RESULTS.pop(user_id, None)
            await update.message.reply_text("✅ Music search cancelled.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            return
    if MUSIC_WAITING.get(user_id):
        if "http" in text.lower():
            MUSIC_WAITING.pop(user_id, None)
        else:
            if text not in menu_texts:
                q = text.strip()
                MUSIC_WAITING.pop(user_id, None)
                if len(q) < 2:
                    await update.message.reply_text("Send a song name - at least 2 characters. Example: Rema - Calm Down")
                    MUSIC_WAITING[user_id] = True
                    return
                if len(q) > 120:
                    q = q[:120]
                _searching = await update.message.reply_text(f"🔍 Searching for '{q}'...")
                try:
                    await send_music_results(context.bot, chat_id, user_id, q, 0, t)
                except Exception as _me:
                    logger.warning(f"music search failed: {_me}")
                    await update.message.reply_text("❌ Search failed. Try again.")
                try: await _searching.delete()
                except Exception: pass
                return
    if text in menu_texts and text != "🎵 Music Search":
        MUSIC_WAITING.pop(user_id, None)
    # ===== END V79 MUSIC SEARCH =====
    extracted_urls = re.findall(r'https?://[^\s]+', text)
    filtered = [u for u in extracted_urls if not ("t.me/" in u and "start=" in u)]
    extracted_urls = filtered
    if not extracted_urls:
        if "t.me/" in text and "start=" in text: await update.message.reply_text("👆 Please use the buttons above.", parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if user_id != ADMIN_ID:
        tokens = await asyncio.to_thread(load_tokens)
        user_profile = tokens.get(str(user_id), {})
        d_left = user_profile.get("downloads_left", 4)
        if str(user_id) in tokens and d_left <= 0:
            is_single_link = len(extracted_urls)==1 and "t.me/" not in extracted_urls[0]
            if is_single_link:
                msg_start = msg_end = 0
                pending_single_links[f"retry_{user_id}"] = extracted_urls[0]
            else:
                msg_start = user_profile.get("msg_start", 0)
                msg_end = user_profile.get("msg_end", 0)
            assigned_network = get_global_ab_network(user_id)
            if assigned_network == "monetag":
                kb = await asyncio.to_thread(adsgram_keyboard, user_id, "wall", msg_start, msg_end)
                if kb: await update.message.reply_text(t["limit_reached"], reply_markup=kb, parse_mode="Markdown")
                else: await update.message.reply_text("⚠️ Ad server busy, try again in a moment.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
                return
            else:
                try:
                    tut = await context.bot.forward_message(chat_id=chat_id, from_chat_id=PRIVATE_CHANNEL_ID, message_id=TUTORIAL_MESSAGE_ID)
                    await asyncio.sleep(0.2)
                except: pass
                bridge_link = f"{BRIDGE_URL}?user={user_id}&start_msg={msg_start}&end_msg={msg_end}"
                _rw = get_reward_amount()
                keyboard = [[InlineKeyboardButton(f"🔓 Open Link & Watch Timer ⏰ 20s +{_rw}", url=bridge_link)], [InlineKeyboardButton("📢 Join Public Channel 💜", url=PUBLIC_CHANNEL_URL)], [InlineKeyboardButton(f"💜 Check & Get Files ✅ +{_rw}", callback_data="verify_user")]]
                await update.message.reply_text(t["limit_reached"] + ADSTERRA_USER_GUIDE, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
                return
    if active_batch_sessions.get(user_id, False):
        # V86: was a silent return - the link looked "ignored" with no reply.
        await update.message.reply_text("⏳ A batch download is still running for you. Wait for it to finish, or tap 🛑 Stop Batch on the batch message to stop it.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if update.message.forward_origin and getattr(update.message.forward_origin, 'type', None) == 'channel':
        f_chat = update.message.forward_origin.chat
        user_channels = load_user_channels()
        user_channels[str(user_id)] = f_chat.id
        save_user_channels(user_channels)
        USER_PENDING_BATCH_CHANNEL[user_id] = False  # PART 6
        await update.message.reply_text(f"✅ Linked {f_chat.title}", parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if len(extracted_urls) > 1:
        payload_key = f"batch_{user_id}_{int(time.time())}"
        pending_batch_payloads[payload_key] = extracted_urls
        # V16: batch had no Images option, so image links failed. Add it - same image engine as single.
        keyboard = [[InlineKeyboardButton(t["btn_video"], callback_data=f"batchtype_video_{payload_key}")],[InlineKeyboardButton(t["btn_audio"], callback_data=f"batchtype_audio_{payload_key}")],[InlineKeyboardButton(t["btn_image"], callback_data=f"batchtype_images_{payload_key}")]]
        await update.message.reply_text(t["batch_detected"].format(len(extracted_urls)), reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
        return
    url = extracted_urls[0]
    _diag_yt = _diag_is_youtube(url)
    _diag_started = time.time()
    _diag_done = None
    _diag_watch_task = None
    status_preview = await update.message.reply_text("🔍 Checking link... (V97-DIAG9+WEB4+X1+M2)" if _diag_yt else "🔍 Checking link...")
    if _diag_yt:
        _diag_begin(url, user_id, chat_id)
        _diag_done = asyncio.Event()
        _diag_watch_task = asyncio.create_task(_diag_watchdog(context.bot, chat_id, status_preview, _diag_started, _diag_done, user_id=user_id))
        await _diag_send(context.bot, f"🧪 {_DIAG_VERSION} YouTube checking started\nVideo: {_diag_video_id(url) or 'unknown'}\nURL: {url}\nStage: metadata\nAutomatic stall reports will come here. Send /ytdiag when the bot is responsive for current stage + recent logs.")
    # PART 3: fetch metadata BEFORE the quality/format menu
    meta = None
    try:
        if _diag_yt:
            _diag_stage("checking: awaiting get_social_metadata thread")
        meta = await asyncio.to_thread(get_social_metadata, url)
        if _diag_yt:
            _diag_stage("checking: get_social_metadata returned", f"meta={'yes' if meta else 'none'} elapsed={time.time() - _diag_started:.1f}s")
    except Exception as _diag_e:
        if _diag_yt:
            _diag_stage("checking: get_social_metadata raised", f"{type(_diag_e).__name__}: {str(_diag_e)[:350]}")
        meta = None
    if meta:
        title = meta.get("title", "N/A")
        _d = int(meta.get("duration_sec") or 0)
        dur = f"{_d // 60}m {_d % 60:02d}s" if _d else "N/A"
    else:
        if _diag_yt:
            _diag_stage("checking: entering synchronous fetch_url_metadata fallback", "watchdog cannot run until this returns")
            await _diag_report(context.bot, "metadata returned None; entering synchronous fallback", chat_id=ADMIN_ID)
        title, dur = fetch_url_metadata(url)
        if _diag_yt:
            _diag_stage("checking: fetch_url_metadata returned", f"title={title!r} dur={dur!r} elapsed={time.time() - _diag_started:.1f}s")
    try: await status_preview.delete()
    except: pass
    if _diag_yt:
        _diag_elapsed = time.time() - _diag_started
        if _diag_done is not None:
            _diag_done.set()
        if _diag_watch_task is not None:
            _diag_watch_task.cancel()
        _diag_end("meta ok" if meta else "fallback used")
        if _diag_elapsed >= 15 or not meta:
            await _diag_report(context.bot, "YouTube checking finished", chat_id=ADMIN_ID)
        else:
            await _diag_send(context.bot, f"✅ {_DIAG_VERSION} YouTube checking done in {_diag_elapsed:.1f}s\nTitle: {str((meta or {}).get('title') or title)[:160]}\nPlatform: {(meta or {}).get('platform', 'unknown')}\nDuration: {dur}")
    # PART 4: limits + credit cost (10 min / 200 MB defaults, >100 MB = 3 credits)
    _credit_cost = 1
    if meta:
        _plat_key = detect_platform_key(url, meta.get("platform", ""))
        _plat_limits = get_platform_limits(_plat_key)
        _credit_cost, _time_ok, _size_ok = calculate_cost_and_limits(meta, _plat_limits)
        if user_id != ADMIN_ID and (not _time_ok or not _size_ok):
            _why = []
            if not _time_ok:
                _why.append(f"⏱️ Duration {float(meta.get('duration_sec') or 0)/60:.1f} min exceeds {_plat_limits['min']} min limit for {_plat_key}")
            if not _size_ok:
                _why.append(f"📦 Est. size {float(meta.get('est_size_mb') or 0):.1f} MB exceeds {_plat_limits['mb']} MB limit for {_plat_key}")
            await update.message.reply_text("❌ Cannot download this link:\n" + "\n".join(_why), reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            return
    payload_key = f"single_{user_id}_{int(time.time()*1000)}"
    pending_single_links[payload_key] = url
    PENDING_META[payload_key] = meta
    PENDING_CREDIT_COST[payload_key] = _credit_cost
    try:
        _yid_alias = youtube_id_from_url(url) or ""
        if _yid_alias:
            # DIAG6-FIX5: format button is fmt_vid_yt_<id>, so alias meta/cost under that key.
            PENDING_META[f"yt_{_yid_alias}"] = meta
            PENDING_CREDIT_COST[f"yt_{_yid_alias}"] = _credit_cost
            _yt_meta_cache_put(url, meta)
    except Exception:
        pass
    _save_pending_file()  # PART 4: carried to fmt_ callback -> cached_download_and_send
    # SELF-CONTAINED fmt: for YouTube, button carries video ID itself (survives restart). For others, URL is in message text as fallback.
    _fmt_suffix = payload_key
    try:
        _yid_fmt = youtube_id_from_url(url) or ""
        if _yid_fmt: _fmt_suffix = f"yt_{_yid_fmt}"
    except Exception: pass
    keyboard = [[InlineKeyboardButton(t["btn_video"], callback_data=f"fmt_vid_{_fmt_suffix}")],[InlineKeyboardButton(t["btn_audio"], callback_data=f"fmt_aud_{_fmt_suffix}")],[InlineKeyboardButton(t["btn_image"], callback_data=f"fmt_img_{_fmt_suffix}")]]
    _cost_line = f"\n💳 Cost: {_credit_cost} credit{'s' if _credit_cost != 1 else ''}" if _credit_cost > 1 else ""
    # V10 FIX: URL/title can contain _ * [ ] which breaks Markdown and crashes with
    # "Can't parse entities" -> bot gives NO response. Send plain text, fall back if Markdown fails.
    _fmt_text = f"🎬 {title}\n⏱️ {dur}{_cost_line}\n\n{t['ask_format']}\n\n🔗 {url}"
    try:
        await update.message.reply_text(_fmt_text, reply_markup=InlineKeyboardMarkup(keyboard))
    except Exception:
        try:
            await update.message.reply_text(f"🎬 Video found\n⏱️ {dur}\n\n{t['ask_format']}\n\n🔗 {url}", reply_markup=InlineKeyboardMarkup(keyboard))
        except Exception as e2:
            logger.error(f"format menu send fail: {e2}")

async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.message.from_user.id
    t = LANGUAGES.get(get_lang(user_id), LANGUAGES["en"])
    if is_banned(user_id): await update.message.reply_text(t["banned"]); return
    # PART 5: mandatory recurring channel check — EVERY handler, EVERY time
    _passed, _missing = await check_all_required_channels(context.bot, user_id, get_required_channels())
    if not _passed:
        await send_join_prompt(context.bot, update.message.chat_id, user_id, _missing)
        return
    # PART 9 SAFE RESTORE: never restore settings files — they would wipe channels/limits
    try:
        _doc_name = (update.message.document.file_name or "") if update.message.document else ""
    except Exception:
        _doc_name = ""
    if user_id == ADMIN_ID and _doc_name in RESTORE_BLOCKLIST:
        await update.message.reply_text(
            f"⏭️ Skipped <b>{_doc_name}</b> — restore never overwrites channel / limit settings (safe restore).",
            parse_mode="HTML", reply_markup=get_main_keyboard(get_lang(user_id), True))
        return
    
    support_states = load_json_file(SUPPORT_STATES_FILE)
    if str(user_id) in support_states and support_states[str(user_id)].get("mode") == "user_writing": await handle_user_upload(update, context); return
    if user_id == ADMIN_ID and str(ADMIN_ID) in support_states and support_states[str(ADMIN_ID)].get("mode") == "admin_replying": await handle_user_upload(update, context); return
    if await file_link_add_media(update, context): return
        
    document = update.message.document
    # V86: tokens live in Flask, so a local write does nothing - push them back to Flask.
    # V89: save_tokens now returns True/False - report a real failure instead of a fake success.
    if user_id == ADMIN_ID and document.file_name == "flask_tokens_backup.json":
        await update.message.reply_text(f"🔄 Restoring <b>flask_tokens_backup.json</b> to Flask (stats/credits)...", parse_mode="HTML")
        try:
            file = await context.bot.get_file(document.file_id)
            temp_path = "temp_flask_tokens_backup.json"
            await file.download_to_drive(temp_path)
            with open(temp_path, 'r') as f: data = json.load(f)
            if not isinstance(data, dict): raise ValueError("tokens backup is not a JSON object")
            if not save_tokens(data):
                raise RuntimeError("Flask rejected the tokens (non-200 from /save_tokens)")
            await update.message.reply_text(t["restore_success"].format(document.file_name, len(data)), parse_mode="HTML", reply_markup=get_main_keyboard(get_lang(user_id), True))
            if os.path.exists(temp_path): os.remove(temp_path)
            return
        except json.JSONDecodeError:
            await update.message.reply_text(t["restore_invalid_json"].format(document.file_name), parse_mode="HTML", reply_markup=get_main_keyboard(get_lang(user_id), True))
            if os.path.exists("temp_flask_tokens_backup.json"): os.remove("temp_flask_tokens_backup.json")
            return
        except Exception as e:
            await update.message.reply_text(t["restore_failed"].format(str(e)), parse_mode="HTML", reply_markup=get_main_keyboard(get_lang(user_id), True))
            if os.path.exists("temp_flask_tokens_backup.json"): os.remove("temp_flask_tokens_backup.json")
            return
    if user_id == ADMIN_ID and document.file_name in BACKUP_FILES:
        await update.message.reply_text(f"🔄 Restoring <b>{document.file_name}</b>...", parse_mode="HTML")
        try:
            file = await context.bot.get_file(document.file_id)
            temp_path = f"temp_{document.file_name}"
            await file.download_to_drive(temp_path)
            with open(temp_path, 'r') as f: data = json.load(f)
            os.replace(temp_path, document.file_name)
            # V89: verify the file actually landed - a "success" message for a
            # file that never persisted is how a restore looks like it "reverted".
            with open(document.file_name, 'r') as _vf: _check = json.load(_vf)
            if len(_check) != len(data):
                raise RuntimeError(f"verify failed: wrote {len(data)} entries but file now has {len(_check)}")
            # V90: push the restored file to Flask so the restore survives restarts.
            _mark_state_dirty(document.file_name)
            await update.message.reply_text(t["restore_success"].format(document.file_name, len(data) if isinstance(data, dict) else len(data)), parse_mode="HTML", reply_markup=get_main_keyboard(get_lang(user_id), True))
            return
        except json.JSONDecodeError:
            await update.message.reply_text(t["restore_invalid_json"].format(document.file_name), parse_mode="HTML", reply_markup=get_main_keyboard(get_lang(user_id), True))
            if os.path.exists(f"temp_{document.file_name}"): os.remove(f"temp_{document.file_name}")
            return
        except Exception as e:
            await update.message.reply_text(t["restore_failed"].format(str(e)), reply_markup=get_main_keyboard(get_lang(user_id), True))
            if os.path.exists(f"temp_{document.file_name}"): os.remove(f"temp_{document.file_name}")
            return

    # Flash Drop takes priority over normal .txt batch-link parsing for admin uploads.
    drip_states = load_json_file(DRIP_STATE_FILE)
    drip_state = drip_states.get(str(user_id))
    if user_id == ADMIN_ID and isinstance(drip_state, dict) and drip_state.get("mode") == "collecting":
        await handle_user_upload(update, context)
        return

    # Files explicitly sent through the admin Upload File menu go to the vault,
    # including .txt documents; normal .txt batch lists remain supported otherwise.
    if user_id == ADMIN_ID and context.user_data.get("admin_vault_upload_mode"):
        await handle_user_upload(update, context)
        return

    if not document.file_name or not document.file_name.endswith('.txt'): await handle_user_upload(update, context); return
    if active_batch_sessions.get(user_id, False):
        # V86: was a silent return - the .txt batch looked "ignored" with no reply.
        await update.message.reply_text("⏳ A batch download is still running for you. Wait for it to finish, or tap 🛑 Stop Batch on the batch message to stop it.", reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID))
        return
    try:
        file = await context.bot.get_file(document.file_id)
        file_bytes = await file.download_as_bytearray()
        urls = re.findall(r'https?://[^\s]+', file_bytes.decode('utf-8', errors='ignore'))
        if not urls: await update.message.reply_text(t["no_links"], reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID)); return
        payload_key = f"batch_{user_id}_{int(time.time())}"
        pending_batch_payloads[payload_key] = urls
        # V16: .txt batch had only Video, so image links failed. Add Audio + Images.
        keyboard = [[InlineKeyboardButton("🎬 Video", callback_data=f"batchtype_video_{payload_key}")],[InlineKeyboardButton("🎵 Audio", callback_data=f"batchtype_audio_{payload_key}")],[InlineKeyboardButton("🖼️ Images", callback_data=f"batchtype_images_{payload_key}")]]
        await update.message.reply_text(t["batch_count"].format(len(urls)), reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
    except Exception as e: logger.error(f"File: {e}")

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message.from_user.id != ADMIN_ID: return
    tokens = await asyncio.to_thread(load_tokens)
    activity = load_json_file(ACTIVITY_FILE)
    config = load_json_file(CONFIG_FILE)
    now = time.time()
    total_users = len(tokens)
    active_24hr = sum(1 for d in activity.values() if now - d.get("last_active",0) < 86400)
    mode = config.get("ad_mode","auto").upper().replace("ADSGRAM","MONETAG")
    adsgram_count = adsterra_count = 0
    for uid in tokens.keys():
        try:
            uid_int = int(str(uid).strip())
            net = get_global_ab_network(uid_int)
            if net == "monetag": adsgram_count+=1
            else: adsterra_count+=1
        except: adsterra_count+=1
    sorted_users = sorted(activity.items(), key=lambda x: x[1].get("total_interactions",0), reverse=True)[:10]
    top_text = ""
    # PART 7: show User ID + Username + Downloads (fallback "No Username" for old entries)
    for idx,(uid,info) in enumerate(sorted_users,1):
        _uname = info.get('username') or 'No Username'
        _dl = info.get('total_downloads', info.get('total_interactions', 0))
        top_text += f"{idx}. {uid} | @{_uname} | {_dl} Downloads\n"
    if not top_text: top_text="No activity yet"
    free_mb = shutil.disk_usage(".").free // (1024*1024)
    used_mb = get_downloads_usage_mb()
    cache = load_json_file(CACHE_FILE)
    flood_data = load_json_file(FLOOD_FILE)
    banned = load_json_file(BANNED_FILE)
    total_hits = sum(v.get("hits",0) for v in cache.values() if isinstance(v, dict))
    host_free = shutil.disk_usage(".").free // (1024*1024) if os.path.exists(".") else 0
    txt = (f"📊 **ADVANCED ADMIN**\n\n• Total: **{total_users}**\n• 24h Active: **{active_24hr}**\n• Ad Mode: **{mode}**\n\n📢 **Ad Split:**\n• Monetag: **{adsgram_count}**\n• Adsterra: **{adsterra_count}**\n\n🖥️ **Render:**\n• Used: **{used_mb}MB**\n• Free: **{free_mb}MB**\n• Host: **{host_free}MB**\n• Active: **{active_downloads}/{MAX_CONCURRENT_SHORT}**\n• Queue: **{download_queue.qsize()}**\n• Cache: **{len(cache)}** files\n• Hits: **{total_hits}** saved\n• Flood: **{len(flood_data)}**\n• Banned: **{len(banned)}**\n\n🎞️ **Video Vault:** `{VIDEO_VAULT_ID}`\n🏆 **Top 10:**\n{top_text}")
    await update.message.reply_text(txt, parse_mode="Markdown", reply_markup=get_main_keyboard("en", True))

BOT_VERSION = "V97-DIAG9+WEB4+X1+M2"

async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    track_user_activity(update.message.from_user.id)
    config = load_json_file(CONFIG_FILE)
    mode = config.get("ad_mode","auto").upper().replace("ADSGRAM","MONETAG")
    free_mb = shutil.disk_usage(".").free // (1024*1024)
    cache = load_json_file(CACHE_FILE)
    await update.message.reply_text(f"🟢 **Status {BOT_VERSION} Monetag**\nMode: **{mode}**\nFree: **{free_mb}MB**\nDL: **{active_downloads}/{MAX_CONCURRENT_SHORT}**\nQueue: **{download_queue.qsize()}**\nCache: **{len(cache)}**\nVault: **{VIDEO_VAULT_ID}**\nReward: +3\nFlood: **ON**\nBackup: **6hr to {PRIVATE_CHANNEL_ID}**", parse_mode="Markdown", reply_markup=get_main_keyboard(get_lang(update.message.from_user.id), update.message.from_user.id == ADMIN_ID))

async def restore_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_user.id != ADMIN_ID: return
    # PART 9 SAFE RESTORE: settings files are never listed/restored — only vault/posts/arcade data.
    # SAFE_RESTORE_KEYS = ["vault_data", "posts_data", "arcade_save"] (conceptual); in this codebase
    # that means every BACKUP_FILES entry except bot_settings.json / bot_config.json.
    _restorable = [f for f in BACKUP_FILES if f not in RESTORE_BLOCKLIST]
    file_list = "\n".join([f"   • <b>{f}</b>" for f in _restorable]) + "\n\n⚠️ <i>bot_settings.json / bot_config.json are never restored (channels + limits are protected).</i>"
    await update.message.reply_text(f"🔄 <b>Restore Backup Files</b>\n\n1. Go to your private backup channel.\n2. <b>Long-press</b> a backup file, then tap all the others to select them.\n3. Hit <b>Forward</b> and send them all to this bot at once!\n\n<b>Files to restore:</b>\n{file_list}\n\nI will automatically detect and restore each file! ⚡", parse_mode="HTML", reply_markup=get_main_keyboard("en", True))

async def toggle_ads_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message.from_user.id != ADMIN_ID: return
    config = load_json_file(CONFIG_FILE)
    mode = config.get("ad_mode","auto").upper().replace("ADSGRAM","MONETAG")
    keyboard = [[InlineKeyboardButton("🔄 Auto", callback_data="set_ad_auto")],[InlineKeyboardButton("📺 Monetag", callback_data="set_ad_monetag")],[InlineKeyboardButton("🌐 Adsterra", callback_data="set_ad_adsterra")]]
    await update.message.reply_text(f"Ad Panel: {mode}\nReward: +3", reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

async def broadcast_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message.from_user.id != ADMIN_ID: return
    args = context.args
    reply_msg = update.message.reply_to_message
    if not args and not reply_msg: await update.message.reply_text("Usage: /broadcast [msg] or reply with /broadcast", parse_mode="Markdown", reply_markup=get_main_keyboard("en", True)); return
    all_users = set()
    for d in [load_json_file(LANG_FILE), await asyncio.to_thread(load_tokens)]:
        for uid in d.keys():
            try: all_users.add(int(uid))
            except: pass
    status_msg = await update.message.reply_text(f"🚀 Broadcasting to {len(all_users)}...", parse_mode="Markdown")
    success = fail = 0
    for uid in all_users:
        if uid == ADMIN_ID or is_banned(uid): continue
        try:
            if reply_msg: await context.bot.copy_message(chat_id=uid, from_chat_id=update.message.chat_id, message_id=reply_msg.message_id)
            else: await context.bot.send_message(chat_id=uid, text=" ".join(args), parse_mode="Markdown")
            success+=1
            await asyncio.sleep(0.05)
        except: fail+=1
    await status_msg.edit_text(f"✅ Done\nSent: {success}\nFail: {fail}", parse_mode="Markdown")

async def ban_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message.from_user.id != ADMIN_ID: return
    if not context.args: await update.message.reply_text("Usage: /ban <user_id>", reply_markup=get_main_keyboard("en", True)); return
    try:
        target = context.args[0]
        banned = load_json_file(BANNED_FILE)
        banned[target] = {"banned_at": time.time(), "reason": "spam"}
        save_json_file(BANNED_FILE, banned)
        await update.message.reply_text(f"🚫 Banned {target}", parse_mode="Markdown", reply_markup=get_main_keyboard("en", True))
    except Exception as e: await update.message.reply_text(f"❌ {e}", reply_markup=get_main_keyboard("en", True))

async def unban_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message.from_user.id != ADMIN_ID: return
    if not context.args: await update.message.reply_text("Usage: /unban <user_id>", reply_markup=get_main_keyboard("en", True)); return
    try:
        target = context.args[0]
        banned = load_json_file(BANNED_FILE)
        if target in banned:
            del banned[target]
            save_json_file(BANNED_FILE, banned)
            await update.message.reply_text(f"✅ Unbanned {target}", parse_mode="Markdown", reply_markup=get_main_keyboard("en", True))
        else: await update.message.reply_text(f"Not banned", reply_markup=get_main_keyboard("en", True))
    except Exception as e: await update.message.reply_text(f"❌ {e}", reply_markup=get_main_keyboard("en", True))

async def backup_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message.from_user.id != ADMIN_ID: return
    await update.message.reply_text(f"📦 Backing up ALL files to {PRIVATE_CHANNEL_ID}...", reply_markup=get_main_keyboard("en", True))
    await backup_to_channel(context.bot)
    await update.message.reply_text("✅ Full Backup sent!", reply_markup=get_main_keyboard("en", True))

async def set_disk_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    if not context.args: await update.message.reply_text("Usage: `/setdisk <mb>`\nExample: `/setdisk 500`", parse_mode="Markdown", reply_markup=get_main_keyboard("en", True)); return
    try:
        value = int(context.args[0])
        if value < 50: await update.message.reply_text("⚠️ Value must be at least 50MB.", reply_markup=get_main_keyboard("en", True)); return
        config = load_json_file(CONFIG_FILE)
        config["min_free_disk_mb"] = value
        save_json_file(CONFIG_FILE, config)
        await update.message.reply_text(f"✅ Minimum free disk space set to **{value}MB**", parse_mode="Markdown", reply_markup=get_main_keyboard("en", True))
    except ValueError: await update.message.reply_text("❌ Invalid number.", reply_markup=get_main_keyboard("en", True))

async def set_mtproto_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    if not context.args:
        _ready = MTPROTO["ready"].is_set() if "MTPROTO" in globals() else False
        _eff = mtproto_limit_mb() if "mtproto_limit_mb" in globals() else 49
        await update.message.reply_text(f"⚡ **MTProto Config**\nSaved max: **{get_mtproto_max_mb()}MB**\nMTProto ready: **{'✅ Yes' if _ready else '❌ No — capped at 49MB (Bot API)'}**\nEffective limit now: **{_eff}MB**\nAPI_ID set: **{'Yes' if API_ID else 'No'}** | API_HASH set: **{'Yes' if API_HASH else 'No'}**\nTo change: `/setmtproto <value>`", parse_mode="Markdown", reply_markup=get_main_keyboard("en", True)); return
    try:
        value = int(context.args[0])
        if value < 50: await update.message.reply_text("⚠️ Value must be at least 50MB.", reply_markup=get_main_keyboard("en", True)); return
        config = load_json_file(CONFIG_FILE)
        config["mtproto_max_mb"] = value
        save_json_file(CONFIG_FILE, config)
        _ready2 = MTPROTO["ready"].is_set() if "MTPROTO" in globals() else False
        _eff2 = mtproto_limit_mb() if "mtproto_limit_mb" in globals() else 49
        await update.message.reply_text(f"✅ MTProto max upload size set to **{value}MB**\nMTProto ready: **{'✅ Yes' if _ready2 else '❌ No — still capped at 49MB until API_ID/API_HASH are set on Render and bot restarts'}**\nEffective limit now: **{_eff2}MB**", parse_mode="Markdown", reply_markup=get_main_keyboard("en", True))
    except ValueError: await update.message.reply_text("❌ Invalid number.", reply_markup=get_main_keyboard("en", True))


def _audio_clean_filename(meta, ckey):
    """V81 Music naming: build 'Artist - Title.mp3' from meta, or None if no real title.
    Meta from Music Search is {title, poster=channel}. Direct links use get_social_metadata title/poster.
    Returns (filename, display_title, performer) or None."""
    try:
        if not meta or not isinstance(meta, dict):
            return None
        title = str(meta.get("title") or "").strip()
        if not title or title.lower() in ("unknown", "n/a", "none"):
            return None
        performer = str(meta.get("poster") or meta.get("channel") or meta.get("uploader") or "").strip()
        def _clean(s):
            s = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '-', s)
            s = re.sub(r'\s+', ' ', s).strip().strip('.')
            return s[:120]
        clean_title = _clean(title)
        if not clean_title:
            return None
        clean_perf = _clean(performer) if performer else ""
        if clean_perf and clean_title.lower().startswith(clean_perf.lower() + " - "):
            fname = f"{clean_title}.mp3"
            disp = clean_title
        elif clean_perf:
            fname = f"{clean_perf} - {clean_title}.mp3"
            disp = f"{clean_perf} - {clean_title}"
        else:
            fname = f"{clean_title}.mp3"
            disp = clean_title
        fname = fname.replace("/", "-").replace("\\", "-")
        return (fname, disp, clean_perf)
    except Exception:
        return None

async def cached_download_and_send(bot, chat_id, user_id, url, dl_type, t, credit_cost=1, preferred_quality=None, meta=None, quiet_first_fail=False):
    cache = load_json_file(CACHE_FILE)
    ckey = await get_canonical_key(url, chat_id, bot)
    
    if ckey in cache and "file_id" in cache[ckey] and "qualities" not in cache[ckey]:
        cache[ckey]["qualities"] = {"720p": {"file_id": cache[ckey]["file_id"], "vault_msg_id": cache[ckey].get("vault_msg_id"), "size": cache[ckey].get("size", "unknown")}}
        del cache[ckey]["file_id"]
        save_json_file(CACHE_FILE, cache)

    # ===== EDIT B: carousel cache hit (instant) =====
    if ckey in cache and cache[ckey].get("type") == "carousel" and dl_type in ("video", "images") and not _fb_stale_poster_cache(cache[ckey], url, dl_type):
        try:
            kb = get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID)
            ids = await send_cached_carousel(bot, chat_id, cache[ckey], ckey)
            warn = await bot.send_message(chat_id=chat_id, text=t["auto_delete_9m"], reply_markup=kb)
            asyncio.create_task(schedule_deletion(bot, chat_id, ids + [warn.message_id], 540))
            cache[ckey]["hits"] = cache[ckey].get("hits", 0) + 1
            save_json_file(CACHE_FILE, cache)
            deduct_credits(user_id, credit_cost, is_batch=False)
            await send_meta_after(bot, chat_id, url, meta, user_id=user_id)
            return True
        except Exception as e:
            logger.error(f"Carousel cache hit failed {ckey}: {e}")  # falls through to re-download
    # =================================================

    _pref = str(preferred_quality or PREF_QUALITY.pop(user_id, None) or "").lower() if dl_type == 'video' else ""
    if _pref == "auto": _pref = ""
    if ckey in cache and cache[ckey].get("type") in ("video", "images", "audio"):
        cached_qualities = cache[ckey].get("qualities", {})
        if dl_type == 'video' and _pref:
            _pref_q = f"{_pref}p" if not _pref.endswith("p") else _pref
            _want_h = _quality_height(_pref_q)
            # DIRECTIONAL: only cached qualities >= wanted count. Lower cached (360 when want 1080) is ignored -> fresh download of 1080.
            # Higher cached (1080 when want 720) is used -> instant upgrade.
            qualities_order = [q for q in ["1080p", "720p", "480p", "360p", "240p", "worst"] if _quality_height(q) >= _want_h]
            if _pref_q in qualities_order:
                qualities_order.remove(_pref_q)
                qualities_order.insert(0, _pref_q)
        elif dl_type == 'video': qualities_order = ["1080p", "720p", "480p", "360p", "240p", "worst"]
        elif dl_type == 'audio': qualities_order = ["audio"]
        else: qualities_order = ["original"]
            
        best_cached_quality = None
        for q in qualities_order:
            if q in cached_qualities:
                best_cached_quality = q
                break
                
        if best_cached_quality:
            try:
                cached = cached_qualities[best_cached_quality]
                file_id = cached.get("file_id")
                if file_id:
                    sz = cached.get("size", "")
                    qual_tag = f"[{best_cached_quality}]"
                    kb = get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID)
                    if dl_type == 'video': 
                        sent = await bot.send_video(chat_id=chat_id, video=file_id, caption=t["cached_instant_video"].format(qual_tag, sz, ckey), reply_markup=kb)
                    elif dl_type == 'audio':
                        # V81: if this cached file was uploaded with ID name (no title stored), do NOT reuse it - fall through to fresh download so it re-uploads with real title once, then stores title.
                        _want = _audio_clean_filename(meta, ckey)
                        _stored_title = cache[ckey].get("title") if isinstance(cache.get(ckey), dict) else None
                        if _want and _stored_title != _want[1]:
                            raise ValueError("V81_REUPLOAD_WITH_TITLE")
                        _cap = t["cached_instant_audio"].format(ckey)
                        if _stored_title:
                            _cap = f"🎵 {_stored_title}\n" + _cap
                        sent = await bot.send_audio(chat_id=chat_id, audio=file_id, caption=_cap, reply_markup=kb)
                    else: 
                        sent = await bot.send_photo(chat_id=chat_id, photo=file_id, caption=t["cached_instant_image"].format(ckey), reply_markup=kb)
                    _cache_meta_sent = False
                    if dl_type == 'video' and _diag_is_youtube(url):
                        _cache_meta_sent = bool(await send_meta_after(bot, chat_id, url, meta, user_id=user_id))
                    warn = await bot.send_message(chat_id=chat_id, text=t["auto_delete_9m"], reply_markup=kb)
                    asyncio.create_task(schedule_deletion(bot, chat_id, [sent.message_id, warn.message_id], 540))
                    cache[ckey]["hits"] = cache[ckey].get("hits",0)+1
                    save_json_file(CACHE_FILE, cache)
                    deduct_credits(user_id, credit_cost, is_batch=False)
                    if not _cache_meta_sent:
                        await send_meta_after(bot, chat_id, url, meta, user_id=user_id)
                    return True
            except Exception as e:
                logger.error(f"Cache send fail {ckey} {best_cached_quality}: {e}")
                if "V81_REUPLOAD_WITH_TITLE" in str(e):
                    # Skip vault forward - it holds old ID-named file. Fall through to fresh download.
                    cached = {}
                try:
                    vmid = cached.get("vault_msg_id")
                    if vmid:
                        kb = get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID)
                        fwd = await bot.forward_message(chat_id=chat_id, from_chat_id=VIDEO_VAULT_ID, message_id=vmid)
                        _vault_meta_sent = False
                        if dl_type == 'video' and _diag_is_youtube(url):
                            _vault_meta_sent = bool(await send_meta_after(bot, chat_id, url, meta, user_id=user_id))
                        warn = await bot.send_message(chat_id=chat_id, text=t["auto_delete_9m"] + " (from vault)", reply_markup=kb)
                        asyncio.create_task(schedule_deletion(bot, chat_id, [fwd.message_id, warn.message_id], 540))
                        cache[ckey]["hits"] = cache[ckey].get("hits",0)+1
                        save_json_file(CACHE_FILE, cache)
                        deduct_credits(user_id, credit_cost, is_batch=False)
                        if not _vault_meta_sent:
                            await send_meta_after(bot, chat_id, url, meta, user_id=user_id)
                        return True
                except Exception as e2:
                    logger.error(f"Vault fallback fail: {e2}")
                    if ckey in cache and "qualities" in cache[ckey] and best_cached_quality in cache[ckey]["qualities"]:
                        del cache[ckey]["qualities"][best_cached_quality]
                        save_json_file(CACHE_FILE, cache)

    status_msg = await bot.send_message(chat_id=chat_id, text=t["fetching"].format(dl_type) + f"\n`{ckey}`", parse_mode="Markdown")
    # PART 1: start progress poller (edits status_msg with clean text / admin debug)
    _progress_key = f"{user_id}_{int(time.time()*1000)}"
    _progress_task = asyncio.create_task(_poll_progress(bot, chat_id, status_msg, _progress_key, user_id))
    _diag_dl_active = bool(dl_type == 'video' and _diag_is_youtube(url))
    _meta_sent = False
    _meta_pending_key = None
    _diag_dl_started = time.time()
    _diag_dl_done = None
    _diag_dl_watch_task = None
    async def _diag_finish_download(result):
        if not _diag_dl_active:
            return
        try:
            _elapsed_dl = time.time() - _diag_dl_started
            if _diag_dl_done is not None:
                _diag_dl_done.set()
            if _diag_dl_watch_task is not None:
                _diag_dl_watch_task.cancel()
            _diag_end(result)
            if _elapsed_dl >= 15 or str(result).startswith("error"):
                await _diag_report(bot, "YouTube download finished", chat_id=ADMIN_ID)
            else:
                await _diag_send(bot, f"✅ {_DIAG_VERSION} YouTube download done in {_elapsed_dl:.1f}s\nVideo: {_diag_video_id(url) or 'unknown'}\nResult: {result}")
        except Exception:
            pass
    if _diag_dl_active:
        _diag_begin(url, user_id, chat_id, kind="download")
        _diag_dl_done = asyncio.Event()
        _diag_dl_watch_task = asyncio.create_task(_diag_watchdog(bot, chat_id, None, _diag_dl_started, _diag_dl_done, user_id=user_id, kind="download"))
        await _diag_send(bot, f"🧪 {_DIAG_VERSION} YouTube download started\nVideo: {_diag_video_id(url) or 'unknown'}\nURL: {url}\nQuality: {_pref or 'auto'}\nAutomatic stall reports will come here.")
        _diag_stage("download: awaiting engine thread", f"quality={_pref or 'auto'} timeout=420s")
        # DIAG9: hold the metadata card in the pending outbox, do NOT send it yet.
        # It goes out immediately after the video message. The outbox entry is
        # cleared once sent; failure path sends it, startup flush sends it if the
        # process restarts mid-download.
        _meta_held = meta or _yt_meta_cache_get(url)
        if _meta_held:
            _meta_pending_key = f"{chat_id}_{user_id}_{_diag_video_id(url) or ckey}_{int(time.time()*1000)}"
            _held_saved = _pending_meta_card_put(_meta_pending_key, chat_id, user_id, url, _meta_held)
            _diag_stage("download: metadata card held until after video", f"saved={'yes' if _held_saved else 'no'} title={str((_meta_held or {}).get('title') or '')[:120]}")
        else:
            _diag_stage("download: no metadata to hold", "meta and cache empty")
    try:
        free_mb = shutil.disk_usage(".").free // (1024*1024)
        min_free = get_min_free_disk_mb()
        effective_max_mb = mtproto_limit_mb()
        if free_mb < min_free + 150: effective_max_mb = min(effective_max_mb, 50)
            
        LAST_CAROUSEL_TRACE.clear()
        file_paths, res, size = await asyncio.wait_for(
            asyncio.to_thread(download_media_engine, url, dl_type, effective_max_mb, user_id, _progress_key, _pref if dl_type == 'video' else None), timeout=420)
        if _diag_dl_active:
            _diag_stage("download: engine returned", f"files={len(file_paths or [])} res={res} size={size} elapsed={time.time() - _diag_dl_started:.1f}s")
        if user_id == ADMIN_ID and LAST_CAROUSEL_TRACE:
            try:
                await bot.send_message(chat_id=chat_id, text="🧪 Carousel trace:\n" + "\n".join(LAST_CAROUSEL_TRACE)[:3500])
            except Exception:
                pass
        if not file_paths: raise ValueError("FILE_NOT_FOUND")
        
        cache = load_json_file(CACHE_FILE)
        if ckey not in cache: cache[ckey] = {"type": dl_type, "timestamp": time.time(), "qualities": {}, "hits": 0}
            
        qual_tag = f"[{res}]"
        kb = get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID)

        # ===== EDIT C: fresh carousel download =====
        if res == "carousel":
            try:
                results = await send_carousel(bot, chat_id, file_paths, ckey, status_msg, send_video_file)
                if not results: raise ValueError("FILE_NOT_FOUND")
                await save_carousel_cache(bot, ckey, results, size)
                warn = await bot.send_message(chat_id=chat_id, text=t["auto_delete_9m"], reply_markup=kb)
                asyncio.create_task(schedule_deletion(bot, chat_id, [r["message_id"] for r in results] + [warn.message_id], 540))
            finally:
                shutil.rmtree(os.path.dirname(file_paths[0]), ignore_errors=True)
            _progress_task.cancel()
            _PROGRESS_STATE.pop(_progress_key, None)
            await bot.delete_message(chat_id=chat_id, message_id=status_msg.message_id)
            deduct_credits(user_id, credit_cost, is_batch=False)
            await bot.send_message(chat_id=chat_id, text=t["download_success"], reply_markup=kb)
            if not _meta_sent:
                _meta_sent = bool(await send_meta_after(bot, chat_id, url, meta, user_id=user_id))
                if _meta_sent:
                    _pending_meta_card_clear(_meta_pending_key)
            await _diag_finish_download(f"carousel ok res={res} size={size}")
            return True
        # =============================================

        if dl_type == 'images':
            media_group = [InputMediaPhoto(media=open(p, 'rb')) for p in file_paths]
            sent_media = await bot.send_media_group(chat_id=chat_id, media=media_group)
            warn = await bot.send_message(chat_id=chat_id, text=t["images_received"].format(len(file_paths)), reply_markup=kb)
            asyncio.create_task(schedule_deletion(bot, chat_id, [m.message_id for m in sent_media] + [warn.message_id], 540))
            try:
                vmsg = await bot.send_photo(chat_id=VIDEO_VAULT_ID, photo=sent_media[0].photo[-1].file_id, caption=ckey)
                cache[ckey]["qualities"]["original"] = {"file_id": sent_media[0].photo[-1].file_id, "vault_msg_id": vmsg.message_id, "size": size}
            except: cache[ckey]["qualities"]["original"] = {"file_id": sent_media[0].photo[-1].file_id, "size": size}
            for p in file_paths: os.remove(p)
        elif dl_type == 'audio':
            # V81: rename file on disk from <id>.mp3 to "Artist - Title.mp3" BEFORE sending, so saved file has real name. Caption also shows title, not just cache ID.
            _af = _audio_clean_filename(meta, ckey)
            _a_title = None; _a_perf = None
            if _af:
                _a_title, _a_perf = _af[1], _af[2]
                try:
                    _old_p = file_paths[0]
                    _new_p = os.path.join(os.path.dirname(_old_p), _af[0])
                    if os.path.abspath(_old_p) != os.path.abspath(_new_p):
                        if os.path.exists(_new_p): os.remove(_new_p)
                        os.rename(_old_p, _new_p)
                        file_paths[0] = _new_p
                except Exception as _re:
                    logger.warning(f"V81 rename failed: {_re}")
            _a_cap = f"🎵 {_a_title}\nSize {size} | `{ckey}`" if _a_title else f"🎵 Size {size} `{ckey}`"
            sent_media = await send_audio_file(bot, chat_id, file_paths[0], _a_cap, "Markdown", status_msg, title=_a_title, performer=_a_perf)
            warn = await bot.send_message(chat_id=chat_id, text=t["auto_delete_9m"], reply_markup=kb)
            asyncio.create_task(schedule_deletion(bot, chat_id, [sent_media.message_id, warn.message_id], 540))
            try:
                vmsg = await bot.send_audio(chat_id=VIDEO_VAULT_ID, audio=sent_media.audio.file_id, caption=ckey)
                cache[ckey]["qualities"]["audio"] = {"file_id": sent_media.audio.file_id, "vault_msg_id": vmsg.message_id, "size": size}
                if _a_title: cache[ckey]["title"] = _a_title
            except: cache[ckey]["qualities"]["audio"] = {"file_id": sent_media.audio.file_id, "size": size}
            os.remove(file_paths[0])
        else:
            sent_media = await send_video_file(bot, chat_id, chat_id, file_paths[0], f"✨ {qual_tag} Size {size} `{ckey}`", "Markdown", status_msg)
            if _diag_dl_active and not _meta_sent:
                _meta_sent = bool(await send_meta_after(bot, chat_id, url, meta, user_id=user_id))
                if _meta_sent:
                    _pending_meta_card_clear(_meta_pending_key)
                _diag_stage("download: metadata card sent after video" if _meta_sent else "download: metadata card after video failed", f"title={str((meta or {}).get('title') or '')[:120]}")
            warn = await bot.send_message(chat_id=chat_id, text=t["auto_delete_9m"], reply_markup=kb)
            asyncio.create_task(schedule_deletion(bot, chat_id, [sent_media.message_id, warn.message_id], 540))
            try:
                vmsg = await bot.send_video(chat_id=VIDEO_VAULT_ID, video=sent_media.video.file_id, caption=f"{ckey} [{res}]")
                cache[ckey]["qualities"][res] = {"file_id": sent_media.video.file_id, "vault_msg_id": vmsg.message_id, "size": size}
            except Exception as e: 
                logger.error(f"Vault save fail: {e}")
                cache[ckey]["qualities"][res] = {"file_id": sent_media.video.file_id, "size": size}
            os.remove(file_paths[0])
            
        cache[ckey]["hits"] = cache[ckey].get("hits", 0) + 1
        save_json_file(CACHE_FILE, cache)
        _progress_task.cancel()
        _PROGRESS_STATE.pop(_progress_key, None)
        await bot.delete_message(chat_id=chat_id, message_id=status_msg.message_id)
        deduct_credits(user_id, credit_cost, is_batch=False)
        
        await bot.send_message(chat_id=chat_id, text=t["download_success"], reply_markup=kb)
        if not _meta_sent:
            _meta_sent = bool(await send_meta_after(bot, chat_id, url, meta, user_id=user_id))
            if _meta_sent:
                _pending_meta_card_clear(_meta_pending_key)
        await _diag_finish_download(f"ok res={res} size={size}")
        return True
    except Exception as e:
        try:
            await _diag_finish_download(f"error {type(e).__name__}: {str(e)[:300]}")
        except Exception:
            pass
        try:
            _progress_task.cancel()
            _PROGRESS_STATE.pop(_progress_key, None)
        except Exception:
            pass
        logger.error(f"DL {ckey}: {e}")
        if quiet_first_fail:
            # V97 music: first attempt failed, _music_download_song will retry
            # once (which usually hits the file cache). Stay silent and drop
            # the stale "fetching" status so the user does not see an error
            # followed by the file arriving.
            try: await bot.delete_message(chat_id=chat_id, message_id=status_msg.message_id)
            except Exception: pass
            return False
        if user_id == ADMIN_ID:
            trace_txt = ("\nTrace:\n" + "\n".join(LAST_CAROUSEL_TRACE)[:1200]) if LAST_CAROUSEL_TRACE else ""
            try:
                _tb77 = traceback.format_exc()[-800:]
            except Exception:
                _tb77 = "no traceback"
            try:
                await bot.send_message(chat_id=chat_id, text=(
                    f"🧪 DL error: {type(e).__name__}: {str(e)[:500]}\nTraceback (last 800):\n{_tb77}"
                    f"MTProto: ready={MTPROTO['ready'].is_set()} api_id={bool(API_ID)} api_hash={bool(API_HASH)}"
                    f"{trace_txt}"))
            except Exception: pass
        if "FILE_TOO_LARGE" in str(e): err = t["error_50mb"]
        elif "MTPROTO_OFF" in str(e): err = "⚠️ Big files need fast mode, which is offline right now."
        elif "MTPROTO_PEER" in str(e): err = "⚠️ Send /start to this bot once, then send the link again."
        elif "SITE_BLOCKED" in str(e): err = "⚠️ This site is blocking downloads from our server right now. Please try again later."
        elif "YOUTUBE_NO_FORMATS" in str(e): err = "⚠️ YouTube didn't return a playable response for this video. It may be restricted, age-gated, or YouTube is blocking this server right now. Try again later or try a different link."
        elif isinstance(e, (asyncio.TimeoutError, TimeoutError)) or type(e).__name__ in ("TimedOut", "NetworkError"): err = "⚠️ Sending was slow and timed out. Please send the link again."
        else: err = t["error_generic"]
        kb = get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID)
        # V16: edit_message_text cannot carry a ReplyKeyboard (only Inline). Edit text only, then send a new msg with kb so grid re-appears.
        try: await bot.edit_message_text(chat_id=chat_id, message_id=status_msg.message_id, text=err)
        except: pass
        try: await bot.send_message(chat_id=chat_id, text="\U0001F447 Send another link \U0001F517", reply_markup=kb)
        except: pass
        if _diag_dl_active and not _meta_sent:
            _meta_sent = bool(await send_meta_after(bot, chat_id, url, meta, user_id=user_id))
            if _meta_sent:
                _pending_meta_card_clear(_meta_pending_key)
        return False


async def _resume_pending_link_to_format_menu(bot, chat_id, user_id, retry_url, t):
    """V11: After refill, show Video/Audio/Images + quality picker instead of auto-downloading.
    Same menu as a fresh link send. Never calls cached_download_and_send directly."""
    meta = None
    try:
        meta = await asyncio.to_thread(get_social_metadata, retry_url)
    except Exception:
        meta = None
    if meta:
        title = meta.get("title", "N/A")
        _d = int(meta.get("duration_sec") or 0)
        dur = f"{_d // 60}m {_d % 60:02d}s" if _d else "N/A"
    else:
        try:
            title, dur = fetch_url_metadata(retry_url)
        except Exception:
            title, dur = "N/A", "N/A"
    _credit_cost = 1
    if meta:
        try:
            _plat_key = detect_platform_key(retry_url, meta.get("platform", ""))
            _plat_limits = get_platform_limits(_plat_key)
            _credit_cost, _time_ok, _size_ok = calculate_cost_and_limits(meta, _plat_limits)
            if user_id != ADMIN_ID and (not _time_ok or not _size_ok):
                _why = []
                if not _time_ok:
                    _why.append(f"⏱️ Duration {float(meta.get('duration_sec') or 0)/60:.1f} min exceeds {_plat_limits['min']} min limit for {_plat_key}")
                if not _size_ok:
                    _why.append(f"📦 Est. size {float(meta.get('est_size_mb') or 0):.1f} MB exceeds {_plat_limits['mb']} MB limit for {_plat_key}")
                await bot.send_message(chat_id=chat_id, text="❌ Cannot download this link:\n" + "\n".join(_why))
                return True
        except Exception:
            _credit_cost = 1
    payload_key = f"single_{user_id}_{int(time.time()*1000)}"
    pending_single_links[payload_key] = retry_url
    PENDING_META[payload_key] = meta
    PENDING_CREDIT_COST[payload_key] = _credit_cost
    _save_pending_file()
    _fmt_suffix = payload_key
    try:
        _yid_fmt = youtube_id_from_url(retry_url) or ""
        if _yid_fmt:
            _fmt_suffix = f"yt_{_yid_fmt}"
    except Exception:
        pass
    keyboard = [[InlineKeyboardButton(t["btn_video"], callback_data=f"fmt_vid_{_fmt_suffix}")],[InlineKeyboardButton(t["btn_audio"], callback_data=f"fmt_aud_{_fmt_suffix}")],[InlineKeyboardButton(t["btn_image"], callback_data=f"fmt_img_{_fmt_suffix}")]]
    _cost_line = f"\n💳 Cost: {_credit_cost} credit{'s' if _credit_cost != 1 else ''}" if _credit_cost > 1 else ""
    _fmt_text = f"✅ Refilled! Your link is ready:\n\n🎬 {title}\n⏱️ {dur}{_cost_line}\n\n{t['ask_format']}\n\n🔗 {retry_url}"
    try:
        await bot.send_message(chat_id=chat_id, text=_fmt_text, reply_markup=InlineKeyboardMarkup(keyboard))
    except Exception:
        try:
            await bot.send_message(chat_id=chat_id, text=f"✅ Refilled!\n\n🎬 Video found\n⏱️ {dur}\n\n{t['ask_format']}\n\n🔗 {retry_url}", reply_markup=InlineKeyboardMarkup(keyboard))
        except Exception as e2:
            logger.error(f"resume format menu fail: {e2}")
    return True

async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    user_id = query.from_user.id
    t = LANGUAGES.get(get_lang(user_id), LANGUAGES["en"])
    if is_banned(user_id): await query.answer(t["banned"], show_alert=True); return
    track_user_activity(user_id, query.from_user.username if query.from_user else None)
    data = query.data
    chat_id = query.message.chat_id
    lang = get_lang(user_id)
    if data == "batch_forward_hint":
        await query.answer("Forward any message from your channel to this chat", show_alert=True)
        return
    # PART 6: cancel batch-channel setup — always allowed, even without channel membership
    if data == "cancel_batch_channel":
        USER_PENDING_BATCH_CHANNEL[user_id] = False
        _ls = load_linking_states(); _ls.pop(str(user_id), None); save_linking_states(_ls)
        await query.answer("Cancelled", show_alert=False)
        try: await query.message.edit_text("✅ Batch channel setup cancelled", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        except Exception: pass
        return
    if data == "check_joined":
        _p2, _m2 = await check_all_required_channels(context.bot, user_id, get_required_channels())
        if _p2:
            await query.answer("✅ All joined! Send your link again.", show_alert=True)
            try: await query.message.edit_text("✅ All joined! You can use the bot now. Send your link again.")
            except Exception: pass
        else:
            await query.answer("❌ Still missing a channel — tap Join above, then try again.", show_alert=True)
            try: await send_join_prompt(context.bot, chat_id, user_id, _m2)
            except Exception: pass
        return
# ===== V79 MUSIC SEARCH callbacks =====
    if data == "music_cancel":
        MUSIC_SEARCHING.pop(user_id, None)
        MUSIC_WAITING.pop(user_id, None)
        MUSIC_RESULTS.pop(user_id, None)
        MUSIC_RETRY.pop(user_id, None)
        await query.answer("Cancelled")
        try: await query.message.edit_text("✅ Music search cancelled.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        except Exception:
            try: await context.bot.send_message(chat_id=chat_id, text="✅ Music search cancelled.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            except Exception: pass
        return
    if data == "music_new":
        if MUSIC_SEARCHING.get(user_id):
            await query.answer("Still searching... wait a few seconds", show_alert=True)
            return
        MUSIC_WAITING[user_id] = True
        MUSIC_RESULTS.pop(user_id, None)
        await query.answer("Send song name")
        try: await query.message.reply_text("🎵 **Music Search**\n\nSend song name.\nExample: Rema - Calm Down\n\nSearch is free. Download is 1 credit.", parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="music_cancel")]]))
        except Exception: pass
        return
    if data.startswith("music_more_"):
        try: _off = int(data[len("music_more_"):])
        except Exception: _off = 5
        _prev = MUSIC_RESULTS.get(user_id) or {}
        _q = _prev.get("query", "")
        if not _q:
            await query.answer("Search expired - start a new search.", show_alert=True)
            return
        await query.answer("Loading more...")
        try: await send_music_results(context.bot, chat_id, user_id, _q, _off, t)
        except Exception as _e: logger.warning(f"music_more failed: {_e}")
        return
    if data.startswith("music_dl_"):
        _vid = data[len("music_dl_"):].strip()
        if not _vid or len(_vid) > 20:
            await query.answer("Invalid song.", show_alert=True); return
        # Channel check like every other handler
        _passed, _missing = await check_all_required_channels(context.bot, user_id, get_required_channels())
        if not _passed:
            await query.answer("Join channel first.", show_alert=True)
            try: await send_join_prompt(context.bot, chat_id, user_id, _missing)
            except Exception: pass
            return
        await query.answer("Checking credits...")
        # Credit check - 1 credit for music download
        if user_id != ADMIN_ID:
            _left = await asyncio.to_thread(_music_get_downloads_left, user_id)
            if _left <= 0:
                MUSIC_RETRY[user_id] = _vid
                AD_KIND_BY_USER[user_id] = "single"
                _assigned = get_global_ab_network(user_id)
                if _assigned == "monetag":
                    _kb = await asyncio.to_thread(adsgram_keyboard, user_id, "wall", 0, 0)
                    if _kb: await query.message.reply_text(t["limit_reached"], reply_markup=_kb, parse_mode="Markdown")
                    else: await query.message.reply_text("⚠️ Ad server busy, try again in a moment.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
                    return
                else:
                    try:
                        await context.bot.forward_message(chat_id=chat_id, from_chat_id=PRIVATE_CHANNEL_ID, message_id=TUTORIAL_MESSAGE_ID)
                        await asyncio.sleep(0.2)
                    except Exception: pass
                    _bridge = f"{BRIDGE_URL}?user={user_id}&start_msg=0&end_msg=0"
                    _rw = get_reward_amount()
                    _kb2 = InlineKeyboardMarkup([[InlineKeyboardButton(f"🔓 Open Link & Watch Timer ⏰ 20s +{_rw}", url=_bridge)], [InlineKeyboardButton("📢 Join Public Channel 💜", url=PUBLIC_CHANNEL_URL)], [InlineKeyboardButton(f"💜 Check & Get Files ✅ +{_rw}", callback_data="verify_user")]])
                    await query.message.reply_text(t["limit_reached"] + ADSTERRA_USER_GUIDE, reply_markup=_kb2, parse_mode="Markdown")
                    return
        # V97: already downloading this song? Don't stack a 2nd download -
        # the 1st one will deliver it (with its 1 retry). Tap again = wait.
        if (user_id, _vid) in MUSIC_DOWNLOADING:
            await query.answer("Still downloading, please wait ⏳")
            return
        try: await query.message.reply_text("📥 Downloading your song... MP3 192kbps")
        except Exception: pass
        try:
            await _music_download_song(context.bot, chat_id, user_id, _vid, t)
        except Exception as _e:
            logger.warning(f"music_dl failed {_vid}: {_e}")
            try: await context.bot.send_message(chat_id=chat_id, text="❌ Failed. Try another song.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            except Exception: pass
        return
    if data in ("admin_reqch", "admin_limits") and user_id == ADMIN_ID:
        _txt, _kb = build_reqch_panel() if data == "admin_reqch" else build_limits_panel()
        await query.answer()
        try: await query.message.reply_text(_txt, reply_markup=_kb, parse_mode="HTML")
        except Exception: pass
        return
    if data.startswith("reqch_") and user_id == ADMIN_ID:
        if data == "reqch_add":
            _ls = load_linking_states(); _ls[str(user_id)] = "waiting_for_required_channel"; save_linking_states(_ls)
            await query.answer("Send / forward the channel")
            try: await query.message.reply_text("📩 Forward any message from the required channel, or send its @username / -100... ID.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="reqch_cancel")]]))
            except Exception: pass
            return
        if data == "reqch_cancel":
            _ls = load_linking_states(); _ls.pop(str(user_id), None); save_linking_states(_ls)
            await query.answer("Cancelled")
            try: await query.message.edit_text("✅ Cancelled adding required channel.")
            except Exception: pass
            return
        if data == "reqch_done":
            await query.answer("Done")
            try: await query.message.edit_text("✅ Required channels saved.")
            except Exception: pass
            return
        if data == "reqch_remove_list":
            _chs = get_required_channels()
            if not _chs:
                await query.answer("No required channels yet", show_alert=True); return
            _rows = [[InlineKeyboardButton(f"❌ {c}", callback_data=f"reqch_remove_{c}")] for c in _chs]
            _rows.append([InlineKeyboardButton("⬅ Back", callback_data="reqch_back")])
            await query.answer("Pick one to remove")
            try: await query.message.edit_text("➖ Tap a channel to remove it:", reply_markup=InlineKeyboardMarkup(_rows))
            except Exception: pass
            return
        if data == "reqch_back":
            _txt, _kb = build_reqch_panel()
            try: await query.message.edit_text(_txt, reply_markup=_kb, parse_mode="HTML")
            except Exception: pass
            await query.answer()
            return
        if data.startswith("reqch_remove_"):
            _rem = data[len("reqch_remove_"):]
            _chs = get_required_channels()
            if _rem in _chs:
                _chs.remove(_rem); save_bot_settings(new_channels=_chs)
            _txt, _kb = build_reqch_panel()
            await query.answer(f"Removed {_rem}")
            try: await query.message.edit_text(f"✅ Removed {_rem}\n\n" + _txt, reply_markup=_kb, parse_mode="HTML")
            except Exception: pass
            return
        return
    if data.startswith("limit_") and user_id == ADMIN_ID:
        if data == "limit_done":
            await query.answer("Done")
            try: await query.message.edit_text("✅ Download limits saved.")
            except Exception: pass
            return
        if data.startswith("limit_plat_"):
            _plat = data[len("limit_plat_"):]
            _kb = InlineKeyboardMarkup([
                [InlineKeyboardButton("10 min / 200 MB", callback_data=f"limit_set_{_plat}_10_200")],
                [InlineKeyboardButton("15 min / 300 MB", callback_data=f"limit_set_{_plat}_15_300")],
                [InlineKeyboardButton("5 min / 100 MB", callback_data=f"limit_set_{_plat}_5_100")],
                [InlineKeyboardButton("30 min / 500 MB", callback_data=f"limit_set_{_plat}_30_500")],
                [InlineKeyboardButton("⬅ Back", callback_data="limit_back")],
            ])
            await query.answer(f"{_plat} presets")
            try: await query.message.edit_text(f"📊 <b>{_plat}</b> — pick a preset:", reply_markup=_kb, parse_mode="HTML")
            except Exception: pass
            return
        if data == "limit_back":
            _txt, _kb = build_limits_panel()
            try: await query.message.edit_text(_txt, reply_markup=_kb, parse_mode="HTML")
            except Exception: pass
            await query.answer()
            return
        if data.startswith("limit_set_"):
            _parts = data[len("limit_set_"):].split("_")
            _plat, _mn, _mb = _parts[0], int(_parts[1]), int(_parts[2])
            _limits = dict(load_bot_settings().get("platform_limits") or {})
            _limits[_plat] = {"min": _mn, "mb": _mb}
            save_bot_settings(new_limits=_limits)
            _txt, _kb = build_limits_panel()
            await query.answer(f"{_plat}: {_mn} min / {_mb} MB")
            try: await query.message.edit_text(f"✅ {_plat}: {_mn} min / {_mb} MB\n\n" + _txt, reply_markup=_kb, parse_mode="HTML")
            except Exception: pass
            return
        return
    # PART 5: mandatory recurring channel check — EVERY handler, EVERY time
    _passed, _missing = await check_all_required_channels(context.bot, user_id, get_required_channels())
    if not _passed:
        await query.answer("Join required channels first", show_alert=True)
        try: await send_join_prompt(context.bot, chat_id, user_id, _missing)
        except Exception: pass
        return
    
    if data.startswith("fl_"):
        states = load_json_file(FILE_LINK_STATE_FILE)
        state = states.get(str(user_id))
        if data == "fl_cancel":
            states.pop(str(user_id), None); save_json_file(FILE_LINK_STATE_FILE, states)
            await query.answer(t["fl_cancelled"])
            try: await query.message.edit_text(t["fl_cancelled"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            except: pass
            return
        if data == "fl_refresh":
            await query.answer()
            if state: await query.message.edit_reply_markup(reply_markup=file_link_keyboard(state))
            return
        if not state: await query.answer(t["fl_start_again"], show_alert=True); return
        settings = state.setdefault("settings", {})
        if data == "fl_expiry":
            kb = [[InlineKeyboardButton("1 hour", callback_data="fl_exp_3600"), InlineKeyboardButton("1 day", callback_data="fl_exp_86400")],
                  [InlineKeyboardButton("7 days", callback_data="fl_exp_604800"), InlineKeyboardButton("30 days", callback_data="fl_exp_2592000")],
                  [InlineKeyboardButton("Never", callback_data="fl_exp_never"), InlineKeyboardButton("⬅ Back", callback_data="fl_refresh")]]
            await query.answer(); await query.message.reply_text(t["fl_choose_expiry"], reply_markup=InlineKeyboardMarkup(kb)); return
        if data.startswith("fl_exp_"):
            value = data[7:]
            settings["expiry"] = "never" if value == "never" else value
            states[str(user_id)] = state; save_json_file(FILE_LINK_STATE_FILE, states)
            await query.answer(t["fl_expiry_updated"])
            try: await query.message.edit_reply_markup(reply_markup=file_link_keyboard(state))
            except: pass
            return
        if data == "fl_maxuses":
            kb = [[InlineKeyboardButton(str(n), callback_data=f"fl_uses_{n}") for n in (1,5,10)],
                  [InlineKeyboardButton("25", callback_data="fl_uses_25"), InlineKeyboardButton("50", callback_data="fl_uses_50"), InlineKeyboardButton("Unlimited", callback_data="fl_uses_0")],
                  [InlineKeyboardButton("⬅ Back", callback_data="fl_refresh")]]
            await query.answer(); await query.message.reply_text(t["fl_choose_max_uses"], reply_markup=InlineKeyboardMarkup(kb)); return
        if data.startswith("fl_uses_"):
            settings["max_clicks"] = int(data.rsplit("_",1)[1])
            states[str(user_id)] = state; save_json_file(FILE_LINK_STATE_FILE, states)
            await query.answer(t["fl_uses_updated"])
            try: await query.message.edit_reply_markup(reply_markup=file_link_keyboard(state))
            except: pass
            return
        if data == "fl_password":
            state["mode"] = "file_link_set_password"
            states[str(user_id)] = state; save_json_file(FILE_LINK_STATE_FILE, states)
            await query.answer(); await query.message.reply_text(t["fl_set_password"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            return
        if data == "fl_create":
            items = state.get("items", [])
            if not items: await query.answer("Send at least one file first", show_alert=True); return
            if user_id != ADMIN_ID:
                try:
                    credit_response = await asyncio.to_thread(
                        requests.post,
                        f"{WEB_BASE_URL}/check-download",
                        json={"user_id": user_id, "is_batch": False},
                        headers=API_HEADERS,
                        timeout=8,
                    )
                    if credit_response.status_code != 200:
                        raise RuntimeError(f"credit API HTTP {credit_response.status_code}")
                    credit_data = credit_response.json()
                except Exception as e:
                    logger.warning("File-to-Link credit check failed for %s: %s", user_id, e)
                    await query.answer(t["fl_ad_busy"], show_alert=True)
                    return
                if credit_data.get("status") != "allowed":
                    await query.answer(t["fl_daily_limit"], show_alert=True)
                    assigned_network = get_global_ab_network(user_id)
                    if assigned_network == "monetag":
                        kb = await asyncio.to_thread(adsgram_keyboard, user_id, "wall", 0, 0)
                        if kb: await query.message.reply_text(t["limit_reached"], reply_markup=kb, parse_mode="Markdown")
                        else: await query.message.reply_text(t["fl_ad_busy"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
                    else:
                        bridge_link = f"{BRIDGE_URL}?user={user_id}&start_msg=0&end_msg=0"
                        reward_kb = [[InlineKeyboardButton("🔓 Open Link & Watch Timer ⏰ 20s +1", url=bridge_link)], [InlineKeyboardButton("📢 Join Public Channel 💜", url=PUBLIC_CHANNEL_URL)], [InlineKeyboardButton("💜 Check & Get +1", callback_data="verify_user")]]
                        await query.message.reply_text(t["limit_reached"] + ADSTERRA_USER_GUIDE, reply_markup=InlineKeyboardMarkup(reward_kb), parse_mode="Markdown")
                    return
            token = hashlib.sha256(f"{user_id}:{time.time_ns()}".encode()).hexdigest()[:12]
            expiry_setting = settings.get("expiry", "never")
            expires_at = None if expiry_setting == "never" else time.time() + int(expiry_setting)
            links = load_json_file(FILE_LINKS_FILE)
            links[token] = {"creator_id": user_id, "items": items, "created_at": time.time(), "expires_at": expires_at, "max_clicks": int(settings.get("max_clicks", 0) or 0), "clicks": 0, "password": settings.get("password", "")}
            save_json_file(FILE_LINKS_FILE, links)
            states.pop(str(user_id), None); save_json_file(FILE_LINK_STATE_FILE, states)
            me = await context.bot.get_me()
            link = f"https://t.me/{me.username}?start=fl_{token}"
            await query.answer(t["fl_link_created"])
            await query.message.reply_text(t["fl_link_ready"].format(link, len(items)), disable_web_page_preview=True, reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            try: await query.message.edit_reply_markup(reply_markup=None)
            except: pass
            return
        await query.answer(); return
    if data == "admin_skip_ad" and user_id == ADMIN_ID:
        await query.answer(t["admin_skipped"], show_alert=True)
        try: await query.message.edit_text(t["admin_bypassed"], reply_markup=get_main_keyboard(lang, True))
        except: pass
        return
    if data.startswith("set_free_") and user_id == ADMIN_ID:
        val = int(data.replace("set_free_", "")); set_free_amount(val)
        await query.answer(t["free_set"].format(val), show_alert=True)
        try: await query.message.edit_text(t["free_updated"].format(val), parse_mode="Markdown", reply_markup=get_main_keyboard(lang, True))
        except: pass
        return
    if data.startswith("set_reward_") and user_id == ADMIN_ID:
        val = int(data.replace("set_reward_", "")); set_reward_amount(val)
        await query.answer(t["reward_set"].format(val), show_alert=True)
        try: await query.message.edit_text(t["reward_updated"].format(val), parse_mode="Markdown", reply_markup=get_main_keyboard(lang, True))
        except: pass
        return
    if data.startswith("set_ad_") and user_id == ADMIN_ID:
        mode = data.replace("set_ad_", "")
        if mode == "adsgram": mode = "monetag"
        config = load_json_file(CONFIG_FILE); config["ad_mode"] = mode; save_json_file(CONFIG_FILE, config)
        await query.answer(t["mode_updated"].format(mode.upper().replace('ADSGRAM', 'MONETAG')), show_alert=True)
        try: await query.message.edit_text(t["mode_updated"].format(mode.upper().replace('ADSGRAM','MONETAG')), parse_mode="Markdown", reply_markup=get_main_keyboard(lang, True))
        except: pass
        return
    if data == "open_support":
        support_states = load_json_file(SUPPORT_STATES_FILE)
        ticket_id = str(int(time.time()))
        support_states[str(user_id)] = {"mode": "user_writing", "ticket_id": ticket_id}
        save_json_file(SUPPORT_STATES_FILE, support_states)
        await query.answer(t["lang_updated"]); await query.message.reply_text(t["support_opened"], parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if data.startswith("support_reply_"):
        target_user_id = data.replace("support_reply_", "")
        ticket_id = str(int(time.time()))
        support_states = load_json_file(SUPPORT_STATES_FILE)
        support_states[str(ADMIN_ID)] = {"mode": "admin_replying", "target_user_id": int(target_user_id), "ticket_id": ticket_id}
        save_json_file(SUPPORT_STATES_FILE, support_states)
        await query.answer(t["admin_reply_mode"].split(":")[0]); await context.bot.send_message(chat_id=ADMIN_ID, text=t["admin_reply_mode"].format(target_user_id), parse_mode="Markdown", reply_markup=get_main_keyboard("en", True))
        return
    if data.startswith("user_reply_ticket_"):
        ticket_id = data.replace("user_reply_ticket_", "")
        support_states = load_json_file(SUPPORT_STATES_FILE)
        support_states[str(user_id)] = {"mode": "user_writing", "ticket_id": ticket_id}
        save_json_file(SUPPORT_STATES_FILE, support_states)
        await query.answer(t["user_reply_mode"].split(":")[0]); await query.message.reply_text(t["user_reply_mode"], parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if data.startswith("support_close_"):
        await query.answer(t["support_closed"], show_alert=True)
        try: await query.message.edit_text(t["support_closed"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        except: pass
        return
    if data == "drop_cancel" and user_id == ADMIN_ID:
        states = load_json_file(DRIP_STATE_FILE)
        if str(user_id) in states: del states[str(user_id)]; save_json_file(DRIP_STATE_FILE, states)
        await query.answer(t["drop_cancelled"])
        try: await query.message.delete()
        except: pass
        await context.bot.send_message(chat_id=chat_id, text=t["drop_cancelled"], reply_markup=get_main_keyboard(lang, True))
        return
    if data.startswith("drop_time_") and user_id == ADMIN_ID:
        seconds = int(data.replace("drop_time_", ""))
        mins_label = "30 Seconds" if seconds == 30 else f"{seconds//60} Minutes"
        states = load_json_file(DRIP_STATE_FILE)
        user_state = states.get(str(user_id))
        if not user_state or not user_state.get("items"): await query.answer(t["drop_no_items"], show_alert=True); return
        items_to_drop = user_state["items"]
        del states[str(user_id)]; save_json_file(DRIP_STATE_FILE, states)
        drop_id = str(int(time.time()))
        expires_at = time.time() + 480
        drop_data = load_json_file(DRIP_FILE)
        drop_data[drop_id] = {"items": items_to_drop, "expires_at": expires_at, "delete_delay": seconds, "delete_label": mins_label, "claimed_users": []}
        save_json_file(DRIP_FILE, drop_data)
        await query.answer(t["drop_timer_set"].format(mins_label))
        try: await query.message.delete()
        except: pass
        bot_username = context.bot.username
        claim_url = f"https://t.me/{bot_username}?start=drip_{drop_id}"
        all_users = set()
        for d in [load_json_file(LANG_FILE), await asyncio.to_thread(load_tokens)]:
            for uid in d.keys():
                try: all_users.add(int(uid))
                except: pass
        await context.bot.send_message(chat_id=chat_id, text=t["drop_broadcasting"].format(len(items_to_drop), len(all_users)), parse_mode="Markdown")
        keyboard = [[InlineKeyboardButton("🎁 Claim Now", url=claim_url)]]
        broadcast_text = t["drop_flash_text"].format(mins_label)
        success = 0
        for uid in all_users:
            if uid == ADMIN_ID or is_banned(uid): continue
            try:
                await context.bot.send_message(chat_id=uid, text=broadcast_text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
                success+=1; await asyncio.sleep(0.05)
            except: pass
        await context.bot.send_message(chat_id=chat_id, text=t["drop_done"].format(success), reply_markup=get_main_keyboard(lang, True), parse_mode="Markdown")
        return
    if data.startswith("age_yes_"):
        drop_id = data.replace("age_yes_", "")
        drip_data = load_json_file(DRIP_FILE)
        drop = drip_data.get(drop_id)
        if not drop: await query.answer(t["age_expired"], show_alert=True); return
        if time.time() > drop["expires_at"]:
            await query.answer(t["age_expired"], show_alert=True)
            try: await query.message.edit_text(t["age_expired"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            except: pass
            return
        if "claimed_users" not in drop: drop["claimed_users"]=[]
        if user_id in drop["claimed_users"]:
            await query.answer(t["age_claimed"], show_alert=True)
            try: await query.message.edit_text(t["age_claimed"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            except: pass
            return
        drop["claimed_users"].append(user_id)
        drip_data[drop_id]=drop; save_json_file(DRIP_FILE, drip_data)
        await query.answer(t["age_verified"])
        try:
            await query.message.delete()
            sent_ids=[]
            for item in drop["items"]:
                fwd = await context.bot.copy_message(chat_id=user_id, from_chat_id=item["chat_id"], message_id=item["message_id"])
                sent_ids.append(fwd.message_id); await asyncio.sleep(0.2)
            warn = await context.bot.send_message(chat_id=user_id, text=f"⏳ Auto-deletes in {drop.get('delete_label','9 Minutes')}", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            sent_ids.append(warn.message_id)
            asyncio.create_task(schedule_deletion(context.bot, user_id, sent_ids, drop.get("delete_delay",540)))
        except Exception as e: await context.bot.send_message(chat_id=user_id, text=f"❌ {e}", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if data == "age_no":
        await query.answer(t["age_denied"], show_alert=True)
        try: await query.message.edit_text(t["age_denied"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        except: pass
        return
    if data.startswith("lang_"):
        new_lang = data.split("_")[1]
        langs = load_json_file(LANG_FILE); langs[str(user_id)]=new_lang; save_json_file(LANG_FILE, langs)
        new_t = LANGUAGES.get(new_lang, LANGUAGES["en"])
        await query.answer(t["lang_updated"], show_alert=True)
        try:
            config = load_json_file(CONFIG_FILE)
            welcome_msg = config.get("welcome_message", new_t["welcome"])
            try:
                bot_user = context.bot.username
                welcome_msg = welcome_msg.replace("{bot_name}", f"@{bot_user}")
            except: pass
            await query.message.reply_text(welcome_msg, reply_markup=get_main_keyboard(new_lang, user_id==ADMIN_ID), parse_mode="Markdown")
            await query.message.delete()
        except: pass
        return
    if data.startswith("batchtype_"):
        parts = data.split("_",2); dl_type = parts[1]; payload_key = parts[2]
        urls = pending_batch_payloads.get(payload_key)
        if not urls: await query.answer(t["batch_expired"], show_alert=True); return
        await query.message.delete()
        keyboard = [[InlineKeyboardButton(t["btn_chat"], callback_data=f"dest_chat_{dl_type}_{payload_key}")], [InlineKeyboardButton(t["btn_chan"], callback_data=f"dest_chan_{dl_type}_{payload_key}")], [InlineKeyboardButton("🔄 Change Channel", callback_data="change_channel")]]
        await context.bot.send_message(chat_id=chat_id, text=t["batch_dest"].format(len(urls)), reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
        return
    if data.startswith("qsel_"):
        # SELF-CONTAINED: qsel_1080_yt_VIDEOID carries the link itself, survives restart / Render wipe / 2 instances
        if "_yt_" in data:
            try:
                _q2, _ytid = data.split("_yt_", 1)
                _qual = _q2.split("_", 1)[1]
                _url2 = f"https://www.youtube.com/watch?v={_ytid}"
                _sel_q = PENDING_QUALITY_SELECT.pop(f"yt_{_ytid}", None)
                if not _sel_q:
                    _load_pending_file()
                    _sel_q = PENDING_QUALITY_SELECT.pop(f"yt_{_ytid}", None)
                _meta_q = ((_sel_q or {}).get("meta") if isinstance(_sel_q, dict) else None) or _yt_meta_cache_get(_ytid) or PENDING_META.get(f"yt_{_ytid}")
                _cc_q = ((_sel_q or {}).get("credit_cost", 1) if isinstance(_sel_q, dict) else 1)
                try:
                    _diag_stage("download: qsel meta resolved", f"meta={'yes' if _meta_q else 'none'} title={str((_meta_q or {}).get('title') or '')[:120]}")
                except Exception:
                    pass
                await query.answer(f"Selected {_qual}p" if _qual != "auto" else "Selected Auto")
                try: await query.message.delete()
                except Exception: pass
                PREF_QUALITY[user_id] = _qual
                _can = await acquire_slot()
                if _can:
                    try: await cached_download_and_send(context.bot, chat_id, user_id, _url2, 'video', t, _cc_q, preferred_quality=_qual, meta=_meta_q)
                    finally:
                        await release_slot(); PREF_QUALITY.pop(user_id, None)
                else:
                    _pos2 = download_queue.qsize()+1
                    await download_queue.put({'func': cached_download_and_send, 'args': (context.bot, chat_id, user_id, _url2, 'video', t), 'kwargs': {'credit_cost': _cc_q, 'preferred_quality': _qual, 'meta': _meta_q}})
                    _free2 = shutil.disk_usage(".").free // (1024*1024)
                    await context.bot.send_message(chat_id=chat_id, text=t["server_busy"].format(active_downloads, MAX_CONCURRENT_SHORT, _free2, _pos2), parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
                return
            except Exception as e:
                logger.error(f"qsel yt decode: {e}")
                # fall through to pending-dict path
        _parts = data.split("_", 2); _qual, _pkey = _parts[1], _parts[2]
        _sel = PENDING_QUALITY_SELECT.pop(_pkey, None)
        if not _sel:
            _load_pending_file()
            _sel = PENDING_QUALITY_SELECT.pop(_pkey, None)
        if not _sel:
            await query.answer("This button expired - bot restarted. Send the link again.", show_alert=True); return
        _save_pending_file()
        _url2 = _sel["url"]; _cc2 = _sel.get("credit_cost", 1); _meta2 = _sel.get("meta")
        await query.answer(f"Selected {_qual}p" if _qual != "auto" else "Selected Auto")
        try: await query.message.delete()
        except Exception: pass
        PREF_QUALITY[user_id] = _qual
        _can = await acquire_slot()
        if _can:
            try: await cached_download_and_send(context.bot, chat_id, user_id, _url2, 'video', t, _cc2, preferred_quality=_qual, meta=_meta2)
            finally:
                await release_slot(); PREF_QUALITY.pop(user_id, None)
        else:
            _pos2 = download_queue.qsize()+1
            await download_queue.put({'func': cached_download_and_send, 'args': (context.bot, chat_id, user_id, _url2, 'video', t), 'kwargs': {'credit_cost': _cc2, 'preferred_quality': _qual, 'meta': _meta2}})
            _free2 = shutil.disk_usage(".").free // (1024*1024)
            await context.bot.send_message(chat_id=chat_id, text=t["server_busy"].format(active_downloads, MAX_CONCURRENT_SHORT, _free2, _pos2), parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if data.startswith("fmt_"):
        parts = data.split("_",2); fmt_type, payload_key = parts[1], parts[2]
        url = None
        # 1) Self-contained YouTube ID: fmt_vid_yt_VIDEOID - survives restart, no memory needed
        if payload_key.startswith("yt_"):
            url = f"https://www.youtube.com/watch?v={payload_key[3:]}"
        else:
            url = pending_single_links.pop(payload_key, None)
            if not url:
                _load_pending_file()
                url = pending_single_links.pop(payload_key, None)
            if not url:
                # 2) Fallback: URL is in the format-menu message text itself (🔗 https://...)
                try:
                    _mtxt = query.message.text or query.message.caption or ""
                    _m = re.search(r"https?://\S+", _mtxt)
                    if _m: url = _m.group(0).rstrip(").,]")
                except Exception: pass
            if not url:
                await query.answer("This button expired - bot restarted. Send the link again.", show_alert=True)
                return
        _save_pending_file()
        _credit_cost = PENDING_CREDIT_COST.pop(payload_key, 1)
        _meta0 = PENDING_META.pop(payload_key, None) or _yt_meta_cache_get(url)
        if _meta0:
            _yt_meta_cache_put(url, _meta0)
        await query.answer(t["checking_vault"])
        await query.message.delete()
        dl_type = 'video'
        if fmt_type == 'aud': dl_type='audio'
        elif fmt_type == 'img': dl_type='images'
        elif fmt_type == 'sub': dl_type='subtitles'
        if dl_type == 'video' and ('youtube.com' in url.lower() or 'youtu.be' in url.lower()):
            PENDING_QUALITY_SELECT[payload_key] = {"url": url, "credit_cost": _credit_cost, "meta": _meta0}
            _save_pending_file()
            _ytid2 = ""
            try: _ytid2 = youtube_id_from_url(url) or ""
            except Exception: _ytid2 = ""
            if _ytid2:
                _qsuffix = f"yt_{_ytid2}"
            else:
                _qsuffix = payload_key
            _qkb = InlineKeyboardMarkup([
                [InlineKeyboardButton("1080p", callback_data=f"qsel_1080_{_qsuffix}"), InlineKeyboardButton("720p", callback_data=f"qsel_720_{_qsuffix}")],
                [InlineKeyboardButton("480p", callback_data=f"qsel_480_{_qsuffix}"), InlineKeyboardButton("360p", callback_data=f"qsel_360_{_qsuffix}")],
                [InlineKeyboardButton("240p", callback_data=f"qsel_240_{_qsuffix}"), InlineKeyboardButton("Auto (best)", callback_data=f"qsel_auto_{_qsuffix}")],
            ])
            await context.bot.send_message(chat_id=chat_id, text="🎞️ Select video quality:", reply_markup=_qkb)
            return
        ckey = await get_canonical_key(url, chat_id, context.bot)
        cache = load_json_file(CACHE_FILE)
        if ckey in cache:
            await cached_download_and_send(context.bot, chat_id, user_id, url, dl_type, t, _credit_cost, meta=_meta0)
            return
        can_dl = await acquire_slot()
        if can_dl:
            try: await cached_download_and_send(context.bot, chat_id, user_id, url, dl_type, t, _credit_cost, meta=_meta0)
            finally: await release_slot()
        else:
            pos = download_queue.qsize()+1
            await download_queue.put({'func': cached_download_and_send, 'args': (context.bot, chat_id, user_id, url, dl_type, t), 'kwargs': {'credit_cost': _credit_cost, 'meta': _meta0}})
            free_mb = shutil.disk_usage(".").free // (1024*1024)
            await context.bot.send_message(chat_id=chat_id, text=t["server_busy"].format(active_downloads, MAX_CONCURRENT_SHORT, free_mb, pos), parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if data == "admin_sim_ad" and user_id == ADMIN_ID:
        try:
            r = await asyncio.to_thread(requests.get, f"{WEB_BASE_URL}/monetag-reward", params={"userid": user_id, "secret": API_SECRET}, timeout=8)
            ok = r.status_code == 200
        except Exception as e: logger.error(f"simulate ad: {e}"); ok = False
        await query.answer(t["simulated"] if ok else t["server_unreachable"], show_alert=True)
        return
    if data == "monetag_fallback":
        st = await asyncio.to_thread(adsgram_status, user_id)
        if st.get("status") != "fallback_available": await query.answer(t["monetag_failed_twice"], show_alert=True); return
        bridge_link = f"{BRIDGE_URL}?user={user_id}&start_msg=0&end_msg=0"
        # /bridge initializes the Adsterra session without replacing existing balances.
        await query.message.reply_text(t["monetag_fallback_prompt"] + ADSTERRA_USER_GUIDE, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔓 Open Adsterra Link", url=bridge_link)], [InlineKeyboardButton("✅ Check & Get +1", callback_data="verify_user")]]), parse_mode="Markdown")
        await query.answer(t["adsterra_ready"], show_alert=True)
        return
    if data in ("monetag_check", "adsgram_check"):
        st = await asyncio.to_thread(adsgram_status, user_id)
        if st.get("status") == "pending": await query.answer(t["finish_monetag"], show_alert=True); return
        if st.get("status") == "fallback_available": await query.answer(t["monetag_failed_use_adsterra"], show_alert=True); return
        if st.get("status") != "done": await query.answer(t["ad_link_expired"], show_alert=True); return
        reward = st.get("reward", get_reward_amount())
        try: await query.message.delete()
        except: pass
        if st.get("kind") == "test":
            await query.answer(t["ad_verified_added"].format(reward), show_alert=True)
            await context.bot.send_message(chat_id=chat_id, text=t["test_ad_completed"].format(reward), reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            return
        await query.answer(t["sponsor_viewed"].format(reward), show_alert=True)
        # V97: a music download that hit the ad wall (MUSIC_RETRY was set
        # but never read) now resumes automatically - no 2nd tap needed.
        _mvid97 = MUSIC_RETRY.get(user_id)
        if _mvid97:
            _left97 = await asyncio.to_thread(_music_get_downloads_left, user_id)
            if _left97 > 0:
                MUSIC_RETRY.pop(user_id, None)
                try: await context.bot.send_message(chat_id=chat_id, text="✅ Credit added - downloading your song now...")
                except Exception: pass
                try: await _music_download_song(context.bot, chat_id, user_id, _mvid97, t)
                except Exception as _e97:
                    logger.warning(f"music resume after Monetag ad failed {_mvid97}: {_e97}")
                    try: await context.bot.send_message(chat_id=chat_id, text="❌ Couldn't download the song. Tap Download again.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
                    except Exception: pass
                return
            # Credit not synced yet - leave MUSIC_RETRY in place, fall through.
        paused = paused_batches.pop(user_id, None)
        if paused:
            asyncio.create_task(process_url_batch(context.bot, user_id, paused["chat_id"], paused["target_destination_id"], paused["urls"], paused["dl_type"], start_index=paused["next_index"]))
            return
        msg_start, msg_end = int(st.get("msg_start", 0)), int(st.get("msg_end", 0))
        if msg_start > 0:
            await context.bot.send_message(chat_id=chat_id, text=t["fetching_bundle"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            try: await deliver_bundle(context.bot, user_id, msg_start, msg_end)
            except Exception as e: await context.bot.send_message(chat_id=chat_id, text=f"❌ {e}", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            return
        retry_url = pending_single_links.pop(f"retry_{user_id}", None)
        if retry_url:
            # V11: do NOT auto-download - show format + quality picker so user can choose
            try: _save_pending_file()
            except Exception: pass
            await _resume_pending_link_to_format_menu(context.bot, chat_id, user_id, retry_url, t)
            return
        await context.bot.send_message(chat_id=chat_id, text=t["refilled_send_again"].format(reward), reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if data.startswith("adsgram_complete_") or data in ("adsgram_resume_batch",): await query.answer(t["outdated_button"], show_alert=True); return
    if data == "stop_batch":
        active_batch_sessions[user_id]=False
        await query.answer(t["stopping"], show_alert=True)
        try: await query.edit_message_text(t["stopped"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        except: pass
        return
    if data == "resume_batch":
        paused = paused_batches.pop(user_id, None)
        if not paused: await query.answer(t["batch_expired"], show_alert=True); return
        await query.answer(t["resuming"])
        await query.message.delete()
        asyncio.create_task(process_url_batch(context.bot, user_id, paused["chat_id"], paused["target_destination_id"], paused["urls"], paused["dl_type"], start_index=paused["next_index"]))
        return
    if data.startswith("dest_chat_") or data.startswith("dest_chan_"):
        parts = data.split("_",3); action_type, dl_type, payload_key = parts[1], parts[2], parts[3]
        urls = pending_batch_payloads.pop(payload_key, None)
        if not urls: await query.answer(t["batch_expired"], show_alert=True); return
        if action_type=="chat":
            await query.answer(t["batch_loading"])
            await query.message.delete()
            asyncio.create_task(process_url_batch(context.bot, user_id, chat_id, chat_id, urls, dl_type))
        else:
            user_channels = load_user_channels()
            target = user_channels.get(str(user_id))
            if not target:
                await query.answer(t["batch_no_channel"], show_alert=True)
                linking_states = load_linking_states()
                linking_states[str(user_id)]="waiting_for_channel"
                save_linking_states(linking_states)
                await query.message.edit_text(t["batch_setup_prompt"], parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
                return
            await query.answer(t["batch_loading"])
            await query.message.delete()
            asyncio.create_task(process_url_batch(context.bot, user_id, chat_id, target, urls, dl_type))
        return
    if data == "change_channel":
        linking_states = load_linking_states()
        linking_states[str(user_id)]="waiting_for_channel"
        save_linking_states(linking_states)
        await query.answer(t["batch_mode_activated"])
        await query.message.reply_text(t["batch_change_dest"], parse_mode="Markdown", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        return
    if data == "verify_user":
        try:
            member = await context.bot.get_chat_member(chat_id=PUBLIC_CHANNEL_USERNAME, user_id=user_id)
            if member.status not in ["creator","administrator","member"]: await query.answer(t["join_channel_first_alert"], show_alert=True); return
        except: await query.answer(t["join_channel_first"], show_alert=True); return
        # FIX - claims: send kind so batch claim goes to Batch (+1), single claim goes to Downloads (+1)
        _ad_kind = AD_KIND_BY_USER.get(user_id, "single")
        try:
            claim_response = await asyncio.to_thread(
                requests.post,
                f"{WEB_BASE_URL}/claim-bridge-reward",
                json={"user_id": user_id, "reward": get_reward_amount(), "kind": _ad_kind, "admin_test": user_id == ADMIN_ID},
                headers=API_HEADERS,
                timeout=8,
            )
            if claim_response.status_code not in (200, 409, 410):
                raise RuntimeError(f"claim API HTTP {claim_response.status_code}")
            claim_data = claim_response.json()
        except Exception as e:
            logger.warning("Adsterra reward claim failed for %s: %s", user_id, e)
            await query.answer(t["server_unreachable"], show_alert=True)
            return
        if claim_data.get("status") != "claimed":
            await query.answer(t["finish_timer_first"], show_alert=True)
            return
        msg_start = int(claim_data.get("msg_start", 0) or 0)
        msg_end = int(claim_data.get("msg_end", 0) or 0)
        reward = int(claim_data.get("reward", get_reward_amount()))
        await query.answer(t["verified_added"])
        # FIX - claims: clear kind after successful claim so next single ad does not reuse stale batch kind
        AD_KIND_BY_USER.pop(user_id, None)
        # V97: a music download that hit the ad wall (MUSIC_RETRY was set
        # but never read) now resumes automatically - no 2nd tap needed.
        _mvid97 = MUSIC_RETRY.get(user_id)
        if _mvid97:
            _left97 = await asyncio.to_thread(_music_get_downloads_left, user_id)
            if _left97 > 0:
                MUSIC_RETRY.pop(user_id, None)
                try: await context.bot.send_message(chat_id=chat_id, text="✅ Credit added - downloading your song now...")
                except Exception: pass
                try: await _music_download_song(context.bot, chat_id, user_id, _mvid97, t)
                except Exception as _e97:
                    logger.warning(f"music resume after Adsterra ad failed {_mvid97}: {_e97}")
                    try: await context.bot.send_message(chat_id=chat_id, text="❌ Couldn't download the song. Tap Download again.", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
                    except Exception: pass
                return
            # Credit not synced yet - leave MUSIC_RETRY in place, fall through.
        if user_id in paused_batches:
            keyboard = [[InlineKeyboardButton(f"▶️ Resume Batch +{reward}", callback_data="resume_batch")]]
            await query.message.reply_text(t["resume_prompt"], reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
            return
        # V11: Adsterra refill - if user had a pending link, show format + quality picker (don't ask to resend)
        _retry_v = pending_single_links.get(f"retry_{user_id}")
        if _retry_v:
            pending_single_links.pop(f"retry_{user_id}", None)
            try: _save_pending_file()
            except Exception: pass
            await _resume_pending_link_to_format_menu(context.bot, chat_id, user_id, _retry_v, t)
            return
        if msg_start==0: 
            await query.message.reply_text(t["refilled_download"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            return
        await query.message.reply_text(t["fetching_bundle"], reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
        fwd_ids=[]
        try:
            for tid in range(msg_start, msg_end+1):
                try:
                    fwd = await context.bot.forward_message(chat_id=user_id, from_chat_id=DETECTED_CHANNEL_ID, message_id=tid)
                    fwd_ids.append(fwd.message_id); await asyncio.sleep(0.2)
                except Exception as inner_e: logger.error(f"Forward {tid} fail: {inner_e}")
            await report_vault_delivery(user_id, msg_start, msg_end, fwd_ids)
            if TUTORIAL_MESSAGE_ID not in range(msg_start, msg_end+1):
                try:
                    tut = await context.bot.forward_message(chat_id=user_id, from_chat_id=PRIVATE_CHANNEL_ID, message_id=TUTORIAL_MESSAGE_ID)
                    fwd_ids.append(tut.message_id)
                except Exception as tut_e: logger.error(f"Tutorial forward fail: {tut_e}")
            warn = await context.bot.send_message(chat_id=user_id, text="⏳ Auto-deletes in 9 mins", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))
            fwd_ids.append(warn.message_id)
            asyncio.create_task(schedule_deletion(context.bot, user_id, fwd_ids, 540))
        except Exception as e: await query.message.reply_text(f"❌ {e}", reply_markup=get_main_keyboard(lang, user_id == ADMIN_ID))

ADSTERRA_USER_GUIDE = (
    "\n\n⚠️ **Adsterra not opening or visit not detected?**\n"
    "1. Temporarily disable Private DNS, ad blockers, and ad-filtering apps.\n"
    "2. Turn off VPN or proxy.\n"
    "3. Tap **Open Link** and choose **Open in browser** (not inside Telegram).\n"
    "4. Let the page load and keep it open for at least **20 seconds**.\n"
    "5. Return here and tap **Check & Get +1**.\n\n"
    "Detection depends on Adsterra and your browser/network; these steps do not guarantee a reward."
)

TEST_AD_TEXT = "🧪 AD PLACEMENT TEST\n\n1️⃣ User sends link\n2️⃣ User gets 4 FREE downloads\n3️⃣ LIMIT REACHED screen appears\n4️⃣ Tap Watch Ad\n5️⃣ Tap Check & Get +1\n\n👇 TRY THE AD NOW:"

async def send_adsgram_test(message, user_id):
    extra = [[InlineKeyboardButton("🛠 Admin: simulate ad finished", callback_data="admin_sim_ad")]] if user_id == ADMIN_ID else None
    kb = await asyncio.to_thread(adsgram_keyboard, user_id, "test", 0, 0, extra)
    if not kb: await message.reply_text("⚠️ Ad server not reachable.", reply_markup=get_main_keyboard(get_lang(user_id), user_id == ADMIN_ID)); return
    await message.reply_text(TEST_AD_TEXT, reply_markup=kb)

ADSTERRA_TEST_TEXT = "🧪 AD PLACEMENT TEST (Adsterra)\n\n1️⃣ User sends link\n2️⃣ LIMIT REACHED screen appears\n3️⃣ Stay 20s on ad page\n4️⃣ Tap Check & Get +1\n\n👇 TRY THE AD NOW:" + ADSTERRA_USER_GUIDE

async def send_adsterra_test(message, user_id):
    bridge_link = f"{BRIDGE_URL}?user={user_id}&start_msg=0&end_msg=0"
    keyboard = [[InlineKeyboardButton("🔓 Open Link & Watch Timer ⏰ 20s +1", url=bridge_link)], [InlineKeyboardButton("📢 Join Public Channel 💜", url=PUBLIC_CHANNEL_URL)], [InlineKeyboardButton("💜 Check & Get Files ✅ +1", callback_data="verify_user")]]
    await message.reply_text(ADSTERRA_TEST_TEXT, reply_markup=InlineKeyboardMarkup(keyboard))

async def send_test_ad(message, user_id):
    if get_global_ab_network(user_id) == "monetag": await send_adsgram_test(message, user_id)
    else: await send_adsterra_test(message, user_id)

def build_ad_info_text(user_id):
    mode = load_json_file(CONFIG_FILE).get("ad_mode", "auto")
    monetag = "• Monetag: LIMIT REACHED screen -> Watch Ad Mini App -> Check & Get +1\n"
    adsterra = "• Adsterra: LIMIT REACHED screen -> Open Link 20s -> Check & Get +1\n"
    if mode in ("monetag", "adsgram"): head, body = "Mode: MONETAG only", monetag
    elif mode == "adsterra": head, body = "Mode: ADSTERRA only", adsterra
    else:
        net = "Monetag" if get_global_ab_network(user_id) == "monetag" else "Adsterra"
        head, body = f"Mode: AUTO (you currently get {net})", monetag + adsterra
    return ("📢 AD INFO\n\nBot: @Michaelbbcvaultbot\n" + head + "\n\n📍 Exact ad placement:\n" + body + "\n• Reward: +3 downloads per completed ad\n\n🧪 To test: tap 🧪 Test Ad or send /testad")

async def test_ad_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    await send_test_ad(update.message, update.effective_user.id)

async def tokencheck_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    mine = hashlib.sha256(BOT_TOKEN.encode()).hexdigest()[:8] if BOT_TOKEN else "none"
    try: s = (await asyncio.to_thread(requests.get, f"{WEB_BASE_URL}/monetag-selfcheck", timeout=15)).json()
    except Exception as e: await update.message.reply_text(f"❌ Could not reach server: {type(e).__name__}", reply_markup=get_main_keyboard("en", True)); return
    same = (s.get("fingerprint") == mine)
    lines = ["🔐 TOKEN CHECK", f"Render bot: fingerprint {mine}", f"PythonAnywhere: fingerprint {s.get('fingerprint')}", f"PA token works: {s.get('telegram_ok')}"]
    lines.append("✅ MATCH" if same else "❌ DIFFERENT")
    await update.message.reply_text("\n".join(lines), reply_markup=get_main_keyboard("en", True))

async def ad_info_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    await update.message.reply_text(build_ad_info_text(update.effective_user.id), reply_markup=get_main_keyboard("en", True))


_conflict_warned = {"ts": 0.0}
async def on_telegram_error(update, context):
    # V95: a second Render service polling with the same token makes EVERY
    # button feel slow - half the presses go to the OLD instance running
    # pre-V93 code. Telegram reports this as a 409 Conflict on polling.
    # Catch it and tell the admin exactly what to do (max once per hour).
    err = getattr(context, "error", None)
    if err is not None and ("Conflict" in type(err).__name__ or "Conflict" in str(err) or "terminated by other getUpdates" in str(err)):
        now = time.time()
        if now - _conflict_warned["ts"] > 3600:
            _conflict_warned["ts"] = now
            logger.error(f"TELEGRAM CONFLICT: duplicate instance polling: {err}")
            try:
                await context.bot.send_message(chat_id=ADMIN_ID, text="\u26a0\ufe0f DUPLICATE BOT DETECTED\n\nAnother Render service is polling with the same bot token. That is why buttons feel slow - half your presses go to the OLD instance.\n\nOpen Render \u2192 Services \u2192 suspend/delete the duplicate service (keep only the one running V97-DIAG9+WEB4+X1+M2). Then restart this one.")
            except Exception: pass
            await _diag_report(context.bot, "telegram polling conflict / duplicate instance", chat_id=ADMIN_ID)
        return
    if err is not None: logger.error(f"Update error: {err}")

def run_telegram_bot():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    async def start_bot():
        clean_downloads_startup()
        app = (Application.builder().token(BOT_TOKEN)
               .read_timeout(60).write_timeout(60).media_write_timeout(180)
               .connect_timeout(30).pool_timeout(30).build())
        try:
            from telegram import BotCommand
            await app.bot.set_my_commands([BotCommand("start", "Start bot"), BotCommand("filetolink", "Create a File-to-Link"), BotCommand("language", "Choose language"), BotCommand("stats", "View download balance"), BotCommand("ytdiag", "YouTube diagnostics")])
        except Exception as e: logger.warning(f"Could not set bot menu commands: {e}")
        app.add_handler(CommandHandler("start", start))
        app.add_handler(CommandHandler("filetolink", file_to_link_command))
        app.add_handler(CommandHandler("clearpassword", clearpassword_command))
        app.add_handler(CommandHandler("language", language_command))
        app.add_handler(CommandHandler("stats", stats))
        app.add_handler(CommandHandler("status", status_command))
        app.add_handler(CommandHandler("ytdiag", ytdiag_command))
        app.add_handler(CommandHandler("diag", ytdiag_command))
        app.add_handler(CommandHandler("logs", ytdiag_command))
        app.add_handler(CommandHandler("testad", test_ad_command))
        app.add_handler(CommandHandler("adinfo", ad_info_command))
        app.add_handler(CommandHandler("tokencheck", tokencheck_command))
        app.add_handler(CommandHandler("toggleads", toggle_ads_command))
        app.add_handler(CommandHandler("broadcast", broadcast_command))
        app.add_handler(CommandHandler("ban", ban_command))
        app.add_handler(CommandHandler("unban", unban_command))
        app.add_handler(CommandHandler("backup", backup_command))
        app.add_handler(CommandHandler("restore", restore_command))
        app.add_handler(CommandHandler("setdisk", set_disk_command))
        app.add_handler(CommandHandler("setmtproto", set_mtproto_command))
        app.add_handler(CommandHandler("setbatchchannel", setbatchchannel_command))
        app.add_handler(CommandHandler("admin", admin_command))
        app.add_handler(CommandHandler("reqch", reqch_command))
        app.add_handler(CommandHandler("channels", reqch_command))
        app.add_handler(CommandHandler("limits", limit_command))
        app.add_handler(CommandHandler("setlimit", limit_command))
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_media_link))
        app.add_handler(MessageHandler(filters.Document.ALL, handle_document))
        app.add_handler(MessageHandler(filters.VIDEO | filters.AUDIO | filters.PHOTO | filters.VOICE | filters.ATTACHMENT, handle_user_upload))
        app.add_handler(CallbackQueryHandler(handle_buttons))
        app.add_error_handler(on_telegram_error)
        await app.initialize()
        await app.start()
        asyncio.create_task(disk_cleaner_loop())
        asyncio.create_task(auto_backup_loop(app.bot))
        asyncio.create_task(queue_processor(app.bot))
        asyncio.create_task(state_sync_loop())
        asyncio.create_task(_flush_pending_meta_cards(app.bot))
        await app.updater.start_polling(drop_pending_updates=True, allowed_updates=Update.ALL_TYPES)
        asyncio.create_task(_diag_startup_report(app.bot))
        print(f"Bot started! V97-DIAG9+WEB4+X1+M2 Cloud Sync Vault={VIDEO_VAULT_ID} Backup={PRIVATE_CHANNEL_ID} Free {get_free_disk_mb()}MB")
        await asyncio.Event().wait()
    loop.run_until_complete(start_bot())

try:
    API_ID = int(os.getenv("API_ID", "0") or "0")
except ValueError: API_ID = 0
API_HASH = os.getenv("API_HASH", "").strip()
BOT_API_LIMIT_BYTES = 49 * 1024 * 1024
MTPROTO = {"client": None, "loop": None, "ready": threading.Event(), "no_parse": None}

def mtproto_limit_mb():
    max_mb = get_mtproto_max_mb()
    min_free = get_min_free_disk_mb()
    spare = (shutil.disk_usage(".").free // (1024*1024)) - min_free
    if not MTPROTO["ready"].is_set(): return 49
    return int(max(50, min(max_mb, spare // max(1, active_downloads))))

def probe_video(path):
    import subprocess
    info = {"duration": 0, "width": 0, "height": 0, "thumb": None}
    try:
        text = subprocess.run([ffmpeg_path, "-hide_banner", "-i", path], capture_output=True, text=True, timeout=60).stderr or ""
        m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", text)
        if m: info["duration"] = int(int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)))
        m = re.search(r"Video:.*?,\s*(\d{2,5})x(\d{2,5})[\s,\[]", text)
        if m: info["width"], info["height"] = int(m.group(1)), int(m.group(2))
        thumb = path + ".jpg"
        subprocess.run([ffmpeg_path, "-y", "-ss", "1", "-i", path, "-vframes", "1", "-vf", "scale=320:-2", thumb], capture_output=True, timeout=60)
        if os.path.exists(thumb) and os.path.getsize(thumb) > 0: info["thumb"] = thumb
    except Exception as e: logger.error(f"probe_video: {e}")
    return info

async def mtproto_upload(kind, chat_id, path, caption, **extra):
    if not MTPROTO["ready"].is_set(): raise RuntimeError("MTPROTO_OFF")
    client, loop = MTPROTO["client"], MTPROTO["loop"]
    kwargs = dict(chat_id=chat_id, caption=caption, **extra)
    if MTPROTO["no_parse"] is not None: kwargs["parse_mode"] = MTPROTO["no_parse"]
    async def _send():
        if kind == "audio": return await client.send_audio(audio=path, **kwargs)
        return await client.send_video(video=path, supports_streaming=True, **kwargs)
    fut = asyncio.run_coroutine_threadsafe(_send(), loop)
    try: return await asyncio.wait_for(asyncio.wrap_future(fut), timeout=1800)
    except Exception as e:
        if "PEER_ID_INVALID" in str(e).upper() or "PEER ID INVALID" in str(e).upper(): raise RuntimeError("MTPROTO_PEER")
        raise

async def _tell_uploading(status_msg, path):
    if status_msg is None: return
    try: await status_msg.edit_text(f"📤 Uploading {os.path.getsize(path)/(1024*1024):.0f}MB in fast mode...")
    except Exception: pass

async def send_video_file(bot, chat_id, target_id, path, caption, parse_mode, status_msg=None):
    if os.path.getsize(path) <= BOT_API_LIMIT_BYTES:
        with open(path, 'rb') as f: return await bot.send_video(chat_id=target_id, video=f, caption=caption, parse_mode=parse_mode)
    # BUG 1 FIX: first download after restart fails because MTProto hasn't connected yet.
    # Wait up to 25s for it instead of failing instantly - file is already cached, second try would have worked.
    if not MTPROTO["ready"].is_set():
        try:
            await _tell_uploading(status_msg, path)
        except Exception: pass
        for _ in range(25):
            if MTPROTO["ready"].is_set(): break
            await asyncio.sleep(1)
    await _tell_uploading(status_msg, path)
    info = await asyncio.to_thread(probe_video, path)
    try:
        extra = {k: v for k, v in (("duration", info["duration"]), ("width", info["width"]), ("height", info["height"]), ("thumb", info["thumb"])) if v}
        msg = await mtproto_upload("video", chat_id, path, caption.replace("`", ""), **extra)
    finally:
        if info.get("thumb") and os.path.exists(info["thumb"]): os.remove(info["thumb"])
    media = msg.video or msg.document
    file_id, message_id = media.file_id, msg.id
    if target_id != chat_id:
        copied = await bot.copy_message(chat_id=target_id, from_chat_id=chat_id, message_id=message_id)
        try: await bot.delete_message(chat_id=chat_id, message_id=message_id)
        except Exception: pass
        message_id = copied.message_id
    return types.SimpleNamespace(message_id=message_id, video=types.SimpleNamespace(file_id=file_id))

async def send_audio_file(bot, chat_id, path, caption, parse_mode, status_msg=None, title=None, performer=None):
    # V81: title/performer fix "Unknown artist - <id>.mp3" in player. File on disk is already renamed to real title before this call.
    _extra = {}
    if title: _extra["title"] = title
    if performer: _extra["performer"] = performer
    if os.path.getsize(path) <= BOT_API_LIMIT_BYTES:
        with open(path, 'rb') as f: return await bot.send_audio(chat_id=chat_id, audio=f, caption=caption, parse_mode=parse_mode, **_extra)
    await _tell_uploading(status_msg, path)
    msg = await mtproto_upload("audio", chat_id, path, caption.replace("`", ""), **_extra)
    media = msg.audio or msg.document
    return types.SimpleNamespace(message_id=msg.id, audio=types.SimpleNamespace(file_id=media.file_id))

def run_mtproto_worker():
    if not API_ID or not API_HASH:
        print("MTProto worker skipped: API_ID or API_HASH missing.")
        return
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)  # must exist BEFORE pyrogram is imported (Python 3.14)
    try:
        from pyrogram import Client as PyroClient
    except Exception as e:
        print(f"MTProto worker skipped: pyrogram import failed: {type(e).__name__}: {e}")
        return
    try:
        from pyrogram import enums as pyro_enums
        MTPROTO["no_parse"] = pyro_enums.ParseMode.DISABLED
    except Exception:
        MTPROTO["no_parse"] = None
    import inspect
    try:
        client = PyroClient("mtproto_web_worker", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN, in_memory=True)
        print("Starting MTProto Worker Thread...")
        started = client.start()
        if inspect.isawaitable(started): loop.run_until_complete(started)
        MTPROTO["client"], MTPROTO["loop"] = client, loop
        MTPROTO["ready"].set()
        print("MTProto worker is running.")
        loop.run_forever()
    except Exception as e:
        MTPROTO["ready"].clear()
        logger.error(f"MTProto worker stopped: {e}")

if not getattr(web_app, '_bot_started', False):
    web_app._bot_started = True
    print("Starting bot thread...")
    threading.Thread(target=run_telegram_bot, daemon=True).start()

if not getattr(web_app, '_mtproto_started', False):
    web_app._mtproto_started = True
    if API_ID and API_HASH: threading.Thread(target=run_mtproto_worker, daemon=True).start()
    else: print("MTProto worker not started.")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    web_app.run(host="0.0.0.0", port=port)