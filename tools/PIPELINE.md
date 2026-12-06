# Huellitas Curiosas: daily pipeline

- 2 Shorts per day: 12:00 pm and 6:00 pm PT. Spanish, 1080x1920, ~45-55 s.
- Voice: Poly (Muse agent) records with a Latin female voice and uploads `huellitas-epNN-<slug>.mp3` to the `main` branch.
- Video: copy `tools/ep3.py` to `epNN.py`, change `segs` (from ffmpeg silencedetect n=-35dB d=0.3), `TXT` (the script split by pauses), `BEATS` and the scenes, then:
  `python3 epNN.py t1 t2 ...` makes a contact sheet to check frames; `python3 epNN.py` renders video.mp4.
- Mix: `ffmpeg -i video.mp4 -i narr.mp3 -i tools/music.wav -filter_complex "[1:a]loudnorm=I=-15:TP=-1.5:LRA=11,apad=whole_dur=DUR[n];[2:a]atrim=0:DUR,volume=0.55,afade=t=out:st=DUR-1.8:d=1.8[m];[n][m]amix=inputs=2:duration=longest:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t DUR out.mp4`
- Check that the narration is not cut off at the end (volumedetect on the last seconds).
- Upload: push to `videos/` on branch `videos`; YouTube via Windsor `upload_video` on account 160027 with the raw.githubusercontent URL, private + publish_at; TikTok via Poly.
- Rules: each episode has a fact from a reliable source; no medical advice; no dramatic animal rescues.
