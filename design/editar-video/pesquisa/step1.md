### Items List
1. color_correction_workflow: order of operations in professional grading (normalize/balance -> shot match -> look), node/layer order, why primaries before secondaries. Sources: The Colorist Guide to DaVinci Resolve (Blackmagic), Alexis Van Hurkman Color Correction Handbook, Cullen Kelly, Mixing Light.
2. video_scopes_reading: waveform (luma/RGB parade), vectorscope, histogram — what each measures, graticule targets, how to judge black/white points and color casts on scopes. Sources: Adobe Premiere Pro Lumetri Scopes docs, Resolve manual, Van Hurkman.
3. bt709_legal_levels: ITU-R BT.709 / BT.1886 code values (8-bit 16-235 luma, 16-240 chroma; 10-bit 64-940), EBU R103 tolerances (-1%..103%), full vs limited range, color tags. Sources: ITU-R BT.709-6, BT.1886, EBU R103, ffmpeg docs.
4. hlg_bt2100_to_sdr: iPhone HLG 10-bit capture, BT.2100/BT.2390/BT.2408 HLG reference levels (75% HLG = reference white), HDR->SDR conversion methods and ffmpeg zscale/tonemap/libplacebo options. Sources: ITU-R BT.2100, BT.2408, BT.2390, Apple docs, ffmpeg docs.
5. contrast_and_curves: lift/gamma/gain, offset, contrast + pivot, custom curves, S-curve, protecting highlights/shadows. Sources: Resolve Colorist Guide, Adobe Lumetri docs, Van Hurkman.
6. saturation_vibrance_gamut: saturation vs vibrance, saturation vs luminance, chroma limits/gamut legality, oversaturation risks. Sources: Adobe Lumetri docs, Resolve, EBU R103, Van Hurkman.
7. skin_tone: vectorscope skin tone indicator line (~123 deg / I-line), skin tone hue/saturation ranges, keeping skin natural when grading. Sources: Van Hurkman, Adobe Lumetri vectorscope docs, Resolve, Mixing Light, Cullen Kelly.
8. shot_matching: matching exposure/contrast/balance across shots, using scopes, reference stills, split screen. Sources: Resolve Colorist Guide, Mixing Light, Lowepost, Frame.io Insider.
9. creative_look_and_luts: building a look after correction, LUT types (technical vs creative), .cube format spec (Adobe Cube LUT Specification 1.0), LUT placement in pipeline, intensity/mix, ffmpeg lut3d. Sources: Adobe Cube LUT spec, Cullen Kelly, Resolve, ffmpeg docs.
10. cutting_principles_murch: Walter Murch Rule of Six (emotion 51%, story, rhythm, eye-trace, 2D plane, 3D space), blink as cut point, cutting on action. Sources: In the Blink of an Eye confirmed via open sources (interviews, articles, Frame.io Insider), Adobe Premiere docs.
11. split_edits_jl_cuts: J-cut, L-cut, audio leading picture, room tone, crossfades for audio. Sources: Adobe Premiere Pro docs, Frame.io Insider, Lowepost.
12. short_form_pacing_meta: Meta official creative guidance for Reels and video ads (hook in first seconds, sound-off design, captions, 9:16, safe zones, length). Sources: Meta for Business / Meta Creative Hub / Meta Blueprint, Facebook Ads Guide.
13. short_form_pacing_tiktok: TikTok official creative best practices (TikTok Creative Center, TikTok for Business: hook in 3s, pacing, text, safe zone, length, native feel). Sources: TikTok Creative Center, TikTok Ads Manager help.
14. layers_compositing: blend modes math, alpha/premultiplied, masks/mattes, track mattes, overlay of graphics, ffmpeg overlay/blend/alphamerge/maskedmerge. Sources: Adobe After Effects docs (blending modes, track mattes, alpha), ffmpeg docs.
15. text_over_video: legibility of text on moving image (contrast, box/shadow, size, safe areas, reading time), caption style guidance. Sources: Netflix Timed Text Style Guide, BBC Subtitle Guidelines, Meta/TikTok safe zones, WCAG contrast.
16. motion_keyframes_easing: keyframe interpolation (linear, bezier, easy ease, temporal vs spatial), speed graph, motion blur, zoom/pan (Ken Burns) on footage, ffmpeg zoompan/crop with expressions, avoiding jitter. Sources: Adobe After Effects keyframe interpolation docs, ffmpeg docs.
17. ffmpeg_color_filters: exact behavior and parameters of eq, colorlevels, colorbalance, colortemperature, curves, lut3d, vibrance, huesaturation, colorchannelmixer, limiter, zscale, tonemap, signalstats, waveform, vectorscope, histogram, scdet, xfade. Sources: ffmpeg-filters documentation (ffmpeg.org).
18. delivery_encoding_qc: H.264 settings for social (yuv420p, BT.709 tags, range tv, +faststart, bitrate/CRF), Meta/TikTok upload specs, QC checklist (levels, gamut, flashes, loudness EBU R128 / ITU-R BS.1770, -14 LUFS claims). Sources: ffmpeg docs, Meta ads specs, TikTok specs, EBU R128, ITU-R BS.1770.

### Field Framework
- core: item_name, summary, primary_sources (url list with title and source type: official_doc/standard/professional/platform)
- rules: rules list — each rule as {rule, numeric_values, source_title, source_url, source_type, quote_or_paraphrase}
- measurement: how to measure it objectively (scope, numeric target, tolerance)
- ffmpeg_implementation: ffmpeg filters and parameter values that implement it, with doc URL
- common_errors: mistakes and how they show on scopes/frames
- common_practice_unsourced: widespread practices found WITHOUT a citable source (kept separate)
- conflicts: places where sources disagree
