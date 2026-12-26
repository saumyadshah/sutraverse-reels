#!/usr/bin/env python3
"""Caption lint (formula v5, Saumya 26 Dec 2026). Usage: caption_lint.py <caption.txt>
Fails on production notes (tools, AI, 3D, render, stock, file names), length > 2,200, hashtag count != 5,
missing [keywords] line. Prints OK when clean."""
import re, sys
t = open(sys.argv[1], encoding='utf-8').read(); low = t.lower(); bad = []
BANNED = ['blender', 'poly haven', 'polyhaven', 'canva', 'hyperframes', 'ffmpeg', 'gemini', 'midjourney', 'chatgpt', 'claude',
          'render', 'cgi', '3d', 'animation', 'animated', 'motion graphic', 'ai-generated', 'ai generated', 'ai image', 'generated',
          'stock', 'footage', 'template', 'pixabay', 'pexels', 'design reference', 'image & design', 'voiceover', 'voice-over',
          'tts', 'b-roll', 'storyboard', 'keyframe', 'mockup', 'design & score']
for w in BANNED:
    if re.search(r'(?<![a-z0-9])' + re.escape(w) + r'(?![a-z0-9])', low): bad.append(f'production word: "{w}"')
for m in re.findall(r'\b[\w-]+\.(?:jpe?g|png|mp4|wav|webp|svg|html)\b', low): bad.append(f'file name: {m}')
for m in re.findall(r'\b(?:ci|cc|xp|ov|ew)\d{3}\b', low): bad.append(f'asset label: {m}')
if len(t) > 2200: bad.append(f'length {len(t)} > 2200')
tags = re.findall(r'(?<!\S)#\w+', t)
if len(tags) != 5: bad.append(f'{len(tags)} hashtags (need exactly 5)')
if tags and tags[-1].lower() != '#otlo': bad.append('last hashtag must be #Otlo')
if not re.search(r'^\[[^\]]{20,}\]\s*$', t, re.M): bad.append('missing [keywords] line')
print('OK' if not bad else 'FAIL\n- ' + '\n- '.join(bad)); sys.exit(1 if bad else 0)
