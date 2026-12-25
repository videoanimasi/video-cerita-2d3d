#!/usr/bin/env python3
"""story.json -> video 9:16. Default: Edge TTS male Indonesian storyteller."""
import argparse, base64, json, math, pathlib, subprocess, tempfile, wave, sys
import numpy as np
FPS, SR, PAD = 30, 22050, 0.12
HERE = pathlib.Path(__file__).parent
SETS, PROPS, FACES = {"kamar", "teras"}, {"kardus", "papan", "ponsel"}, {"netral", "senang", "sedih", "marah", "kaget", "licik", "datar", "panik"}
SFX, EFEK = {"boing", "dug", "ting", "wus"}, {"zoom", "guncang"}
SUDUT = {"datar", "orbit", "rendah", "atas", "miring", "dekat"}
HANGAT = "bass=g=4:f=180,treble=g=-2"

def check(s):
    assert s["adegan"], "adegan kosong"
    for i, a in enumerate(s["adegan"], 1):
        assert a["set"] in SETS, f"adegan {i}: set harus salah satu {SETS}"
        assert a["narasi"].strip(), f"adegan {i}: narasi kosong"
        assert len(a["kamera"]["dari"]["pos"]) == 3, f"adegan {i}: kamera.dari.pos harus [x,y,z]"
        for k in a.get("karakter", []):
            assert k["nama"] in s["pemain"], f"adegan {i}: pemain '{k['nama']}' belum didefinisikan"
            assert k.get("ekspresi", "netral") in FACES, f"adegan {i}: ekspresi harus {FACES}"
        assert a.get("sfx") in SFX | {None}, f"adegan {i}: sfx harus {SFX}"
        assert a.get("sudut", "datar") in SUDUT, f"adegan {i}: sudut harus {SUDUT}"
        assert set(a.get("efek", [])) <= EFEK, f"adegan {i}: efek harus {EFEK}"
        assert 0 <= a.get("jeda", 0) <= 3, f"adegan {i}: jeda 0-3 detik"
        assert 0.7 <= a.get("nada", 1) <= 1.4, f"adegan {i}: nada 0.7-1.4"
        assert 0.7 <= a.get("kecepatan", 1.0) <= 1.3, f"adegan {i}: kecepatan 0.7-1.3"
        for p in a.get("props", []): assert p["jenis"] in PROPS, f"adegan {i}: props harus {PROPS}"

def sfx(name):
    t=np.arange(int(SR*.45))/SR; noise=np.random.default_rng(0).uniform(-1,1,len(t))
    y={"boing":lambda:np.sin(2*np.pi*(180*t+8*np.sin(2*np.pi*9*t)))*np.exp(-5*t),
       "dug":lambda:np.sin(2*np.pi*70*t)*np.exp(-12*t),
       "ting":lambda:np.sin(2*np.pi*1760*t)*np.exp(-9*t)*.6,
       "wus":lambda:np.convolve(noise,np.ones(12)/12,"same")*np.sin(np.pi*t/.45)**2}[name]()
    return (y*.5).astype(np.float32)

def chunks(text,n=3):
    out=[]; cur=[]
    for w in text.split():
        cur.append(w)
        if len(cur)==n or w[-1] in ".,! ?".replace(" ",""): out.append(cur); cur=[]
    return out+([cur] if cur else [])

def run(cmd): subprocess.run(cmd,check=True)

def decode_audio(path,af="anull"):
    p=subprocess.run(["ffmpeg","-v","error","-i",str(path),"-af",af,"-f","f32le","-ac","1","-ar",str(SR),"-"],check=True,stdout=subprocess.PIPE)
    x=np.frombuffer(p.stdout,dtype="<f4").copy()
    if not len(x): raise RuntimeError(f"Audio kosong: {path}")
    return np.clip(x,-1,1)

# shortcut: nada dipetakan ke Hz dengan asumsi suara dasar ~120 Hz; sesuaikan bila ganti voice
def edge_pitch(nada): return f"{round((nada-1)*120):+d}Hz"

# Intonasi per adegan dari tanda baca akhir narasi: (tambahan rate %, tambahan pitch Hz)
def intonasi(text): return {"!":(6,8),"?":(0,6),".":(0,0)}.get(text.rstrip()[-1:],(0,0))

def edge_tts_audio(text,output,voice,speed,nada=1.0):
    dr,dp=intonasi(text); rate=max(-30,min(40,round((speed-1)*100)+10+dr))
    run([sys.executable,"-m","edge_tts","--voice",voice,f"--rate={rate:+d}%",f"--pitch={int(edge_pitch(nada)[:-2])+dp:+d}Hz","--text",text,"--write-media",str(output)])

def sherpa_tts_audio(text,tts_dir,speed):
    import sherpa_onnx
    model=next(tts_dir.glob("*.onnx"),None)
    if model is None: raise FileNotFoundError(f"Tidak ditemukan file .onnx di {tts_dir}")
    tts=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
        vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=str(model),tokens=str(tts_dir/"tokens.txt"),data_dir=str(tts_dir/"espeak-ng-data")),num_threads=2)))
    g=tts.generate(text,speed=speed); x=np.asarray(g.samples,dtype=np.float32)
    if g.sample_rate!=SR and len(x):
        n=round(len(x)*SR/g.sample_rate); x=np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x).astype(np.float32)
    return np.clip(x,-1,1)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("story"); ap.add_argument("out",nargs="?",default="video.mp4")
    ap.add_argument("--three"); ap.add_argument("--tts-engine",choices=["edge","sherpa"],default="edge")
    ap.add_argument("--voice",default="id-ID-ArdiNeural",help="Edge TTS voice; default Indonesian male storyteller")
    ap.add_argument("--tts",help="Folder model Sherpa-ONNX (wajib untuk engine sherpa)")
    ap.add_argument("--audio-dir",help="Audio manual per adegan: scene_001.wav, scene_002.wav, ...")
    ap.add_argument("--musik"); ap.add_argument("--check",action="store_true")
    a=ap.parse_args(); story=json.loads(pathlib.Path(a.story).read_text(encoding="utf-8")); check(story)
    assert chunks("a b c d, e")==[["a","b","c"],["d,"],["e"]]
    assert (edge_pitch(1),edge_pitch(0.85))==("+0Hz","-18Hz")
    if a.check: print("story OK:",len(story["adegan"]),"adegan"); return
    if not a.three: ap.error("--three wajib saat render, contoh: --three node_modules/three")
    if a.tts_engine=="sherpa" and not a.tts: ap.error("--tts wajib bila --tts-engine sherpa")
    if a.tts_engine=="edge" and not a.audio_dir:
        try: import edge_tts  # noqa: F401
        except ImportError: ap.error("Edge TTS belum terpasang. Jalankan: pip install edge-tts")
    from playwright.sync_api import sync_playwright
    tts_dir=pathlib.Path(a.tts) if a.tts else None; audio_dir=pathlib.Path(a.audio_dir) if a.audio_dir else None
    tmp=pathlib.Path(tempfile.mkdtemp(prefix="video_cerita_")); voices=[]
    for idx,sc in enumerate(story["adegan"],1):
        speed=float(sc.get("kecepatan",1.0))
        if audio_dir:
            af=audio_dir/f"scene_{idx:03d}.wav"
            if not af.exists(): raise FileNotFoundError(f"Audio adegan {idx} tidak ditemukan: {af}")
            x=decode_audio(af)
        elif a.tts_engine=="edge":
            mp3=tmp/f"scene_{idx:03d}.mp3"; edge_tts_audio(sc["narasi"],mp3,sc.get("voice",a.voice),speed,float(sc.get("nada",1.0))); x=decode_audio(mp3,HANGAT)
        else:
            x=sherpa_tts_audio(sc["narasi"],tts_dir,speed)
            nada=float(sc.get("nada",1.0))
            if nada!=1.0 and len(x):
                new_len=max(1,round(len(x)/nada)); x=np.interp(np.linspace(0,len(x)-1,new_len),np.arange(len(x)),x).astype(np.float32)
        if not len(x): raise RuntimeError(f"TTS menghasilkan audio kosong pada adegan {idx}")
        n=math.ceil((len(x)/SR+PAD+sc.get("jeda",0))*FPS); voice=np.pad(x,(0,max(0,n*SR//FPS-len(x))))
        mix=voice.copy()
        if sc.get("sfx"):
            fx=sfx(sc["sfx"]); mix[:min(len(fx),len(mix))]+=fx[:len(mix)]
        voices.append((voice,len(x)/SR,n,mix)); print(f"audio adegan {idx}/{len(story['adegan'])} siap",flush=True)
    voice_path=tmp/"voice.wav"
    with wave.open(str(voice_path),"wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        joined=np.concatenate([v[3] for v in voices]); w.writeframes((np.clip(joined,-1,1)*32767).astype(np.int16).tobytes())
    cmd=["ffmpeg","-v","error","-y","-f","image2pipe","-framerate",str(FPS),"-i","-","-i",str(voice_path)]
    if a.musik:
        cmd += ["-stream_loop","-1","-i",a.musik,"-filter_complex","[2:a]volume=0.10[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]","-map","0:v","-map","[a]"]
    else: cmd += ["-af","loudnorm=I=-14:TP=-1.5"]
    cmd += ["-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-c:a","aac","-ar","44100","-shortest",a.out]
    files={"/scene.html":(HERE/"scene.html","text/html"),"/three.module.js":(pathlib.Path(a.three)/"build/three.module.js","text/javascript")}
    def serve(route):
        f=files.get("/"+route.request.url.rsplit("/",1)[-1]); route.fulfill(body=f[0].read_bytes(),content_type=f[1]) if f else route.abort()
    with sync_playwright() as p:
        br=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]); pg=br.new_page(); errors=[]
        pg.on("pageerror",lambda e:errors.append(str(e))); pg.route("http://app/*",serve); pg.goto("http://app/scene.html"); pg.wait_for_function("window.ready",timeout=30000); pg.evaluate("s => init(s)",story)
        ff=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        try:
            for i,(sc,(_,dur,n,_)) in enumerate(zip(story["adegan"],voices)):
                lines=chunks(sc["narasi"]); words=[(li,wi,len(word)+1) for li,line in enumerate(lines) for wi,word in enumerate(line)]
                ends=np.cumsum([v[2] for v in words])/sum(v[2] for v in words)*dur
                for fr in range(n):
                    t=fr/FPS; li,wi,_=words[min(int(np.searchsorted(ends,t)),len(words)-1)]
                    seg=voices[i][0][int(t*SR):int((t+1/FPS)*SR)]; mouth=float(np.sqrt(np.mean(seg**2))*7) if len(seg) else 0.0
                    url=pg.evaluate("f => frame(f)",{"shot":i,"t":t,"p":fr/max(n-1,1),"mouth":mouth,"words":lines[li],"active":wi})
                    ff.stdin.write(base64.b64decode(url.split(",",1)[1]))
                if errors: raise RuntimeError("; ".join(errors))
                print(f"adegan {i+1}/{len(voices)} selesai",flush=True)
            ff.stdin.close()
            if ff.wait()!=0: raise RuntimeError("FFmpeg gagal membuat video")
        finally:
            if ff.poll() is None: ff.kill()
            br.close()
    print("jadi:",a.out)
if __name__=="__main__": main()
