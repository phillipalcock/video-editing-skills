# The five-minute test project

Verify a fresh setup end to end before trusting it with real footage.

1. **Doctor**: `python tools/doctor.py`. Note the transcription route it prints for your machine.
2. **Make the test clip**: `python tools/make_test_clip.py test-clip.mp4`. Thirty seconds, vertical, with a beep at 2s, 12s, and 22s.
3. **Contact sheet**: `python tools/contact_sheet.py test-clip.mp4 sheet.jpg`. Expect 30 labelled tiles.
4. **Loudness**: `python tools/loudness.py test-clip.mp4`. Expect a measurement, whatever the numbers: the point is the tool runs.
5. **Caption QA**: extract audio (`ffmpeg -i test-clip.mp4 -vn -ar 16000 -ac 1 test.wav`), write captions at the three beeps, and run `python tools/caption_qa.py test.wav captions.json --exemplar`. Expect 3 of 3 to pass. Then move one caption a second late and watch it fail: that failure is the tool working.
6. **Sounds**: `python tools/synth_sfx.py sfx`. Expect eleven WAV files.
7. **Caption sprite**: `python tools/caption_render.py "MAKE PANCAKES?" PANCAKES caption.png`. Open it: white type, black pill, teal highlight.

If all seven run, the machine and the toolkit are ready. Then do a real job: Way 1 or a Top 10 effect from the README, on a clip you do not mind re-doing.
