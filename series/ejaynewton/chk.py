import sherpa_onnx,soundfile as sf,subprocess
d='/home/claude/asr/sherpa-onnx-whisper-base/'
for l in ['fr','es','pt','zh','ja']:
    subprocess.run(f'ffmpeg -v error -y -i dub_{l}.wav -ac 1 -ar 16000 c.wav',shell=True);a,sr=sf.read('c.wav')
    rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'base-encoder.int8.onnx',decoder=d+'base-decoder.int8.onnx',tokens=d+'base-tokens.txt',language=l,task='transcribe')
    print('==',l)
    for s,e in [(0,16.3),(16.3,32.7),(32.7,50.8),(50.8,67.8),(67.8,79.5)]:
        st=rec.create_stream();st.accept_waveform(sr,a[int(s*sr):int(e*sr)]);rec.decode_stream(st);print(s,st.result.text)
