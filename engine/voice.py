import sherpa_onnx as s, numpy as np, os, glob
M=os.environ.get('TTS_MODELS') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','models')  # folder with the three unpacked model archives
_e=_t=_w=None
def en():
    global _e
    if _e: return _e
    k=M+'/kokoro-multi-lang-v1_0/'
    c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=s.OfflineTtsKokoroModelConfig(model=k+'model.onnx',voices=k+'voices.bin',tokens=k+'tokens.txt',data_dir=k+'espeak-ng-data',lexicon=k+'lexicon-us-en.txt'),num_threads=2))
    _e=s.OfflineTts(c); return _e
def tr():
    global _t
    if _t: return _t
    k=glob.glob(M+'/sherpa-onnx-super*')[0]+'/'
    c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(k+'duration_predictor.int8.onnx',k+'text_encoder.int8.onnx',k+'vector_estimator.int8.onnx',k+'vocoder.int8.onnx',k+'tts.json',k+'unicode_indexer.bin',k+'voice.bin'),num_threads=2))
    _t=s.OfflineTts(c); return _t
def say(text,lang):
    if lang=='en': a=en().generate(text,sid=16,speed=float(os.environ.get('EN_SPEED','1.12')))
    else:
        g=s.GenerationConfig(); g.sid=0; g.speed=1.15; g.num_steps=14; g.extra={'lang':'tr'}
        a=tr().generate(text,g)
    x=np.array(a.samples,dtype=np.float32); sr=a.sample_rate
    # trim silence, resample 48k
    i=np.where(np.abs(x)>0.01)[0]; x=x[max(0,i[0]-800):i[-1]+2400]
    n=int(len(x)*48000/sr); return np.interp(np.arange(n)*sr/48000,np.arange(len(x)),x)
def hear(x,lang):
    global _w
    k=M+'/sherpa-onnx-whisper-small/'
    r=s.OfflineRecognizer.from_whisper(encoder=k+'small-encoder.int8.onnx',decoder=k+'small-decoder.int8.onnx',tokens=k+'small-tokens.txt',language=lang,num_threads=2) if not _w or _w[0]!=lang else _w[1]
    _w=(lang,r); st=r.create_stream(); st.set_option('max_tokens_per_second','14'); y=np.interp(np.arange(len(x)//3)*3,np.arange(len(x)),x).astype(np.float32)
    st.accept_waveform(16000,y); r.decode_stream(st); return st.result.text
