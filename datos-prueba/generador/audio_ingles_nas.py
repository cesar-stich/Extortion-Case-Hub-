"""NAS-compatible audio (12 Dec 2026): every voice note and memo is regenerated in ENGLISH and saved as AAC .m4a.

Why: on the hackathon NAS (hackathon-07) the speech-to-text model lists Chinese, English, German and Japanese only,
so Spanish audio may not be transcribed. Proper names stay as they are (Los Malditos del Puente, los de la Curva,
el Tio, Los Tiburones del Cono, Mercado, Puente, Hospital, Fabrica, Panamericana, Comas) so the planted matches
still work. Screenshots, chats and the minutes stay in Spanish (they are read by OCR, not by speech-to-text).
WhatsApp voice notes keep their PTT-*.m4a name (same date, same content, other format), the identical group audio
stays identical in A and C, and E's voice note stays inaudible.

Usage:  python3 audio_ingles_nas.py      (then: rebuild_zips.py ..)
"""
import os, subprocess, sys, tempfile, urllib.request, csv
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import build as B
import voicenote as V

OUT = os.path.abspath(os.path.join(HERE, "..", "dataset"))
MAN = os.path.abspath(os.path.join(HERE, "..", "manifiesto.csv"))
HF = "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US"
EN_VOICES = {"ald": ("joe", "medium"), "claude": ("ryan", "high")}

for key, (name, q) in EN_VOICES.items():
    os.makedirs(os.path.join(HERE, "voices"), exist_ok=True)
    base = os.path.join(HERE, "voices", f"en_US-{name}-{q}.onnx")
    for ext in ("", ".json"):
        if not os.path.exists(base + ext):
            urllib.request.urlretrieve(f"{HF}/{name}/{q}/en_US-{name}-{q}.onnx{ext}", base + ext)
    V.VOICES[key] = base

P2 = {"p": 0.2}
EN = {  # original rel path -> (who, lines, keywords that the local English check must hear)
    f"{B.A}/PTT-20261109-WA0004.opus": ("FLACO", [
        "Hey, listen to me carefully, buddy, because I am not going to repeat it.",
        ("This is el Flaco, from Los Malditos del Puente. Los Malditos.", {"ls": 1.25, "p": 0.5}),
        "We know you drive the T, three, Z, eight, four, seven, on line forty-seven, and that you leave at five in the morning.",
        "From today you are on our list. Five hundred soles to sign up, and then twenty soles a day per bus.",
        "Every Monday you deposit one hundred and forty, no excuses. I will send you the account here.",
        "And do not try to be smart, pal, because we will kill you. No cops, no police station, we find out about everything.",
        ("Your call.", P2)], ["maldito", "kill you"]),
    f"{B.A}/PTT-20261113-WA0009.opus": ("FLACO", [
        "Hey, Julio. Monday came and went, and I see nothing.",
        "We followed you from the Mercado to the Puente, with your fare collector and everything.",
        ("Listen carefully: pay me the daily fee, or we kill you.", {"ls": 1.12, "pitch": 1.0, "tempo": 1.0}),
        ("Do not make me come looking for you.", P2)], ["mercado", "kill you"]),
    f"{B.A}/Voz 002.m4a": ("JULIO", [
        "Okay, I am recording this so there is a record.",
        "Today is November nineteenth. Besides Los Malditos, at the curve we have to pay five soles per pass to los de la Curva, el Tio's people.",
        "A kid stands there all day with a notebook, writing down the plates.",
        "Today I paid three passes in cash, fifteen soles.",
        ("Here in Comas, nobody is safe anymore.", P2)], ["curva", "comas"]),
    "GROUP_AUDIO": (None, None, ["next one"]),
    f"{B.B}/PTT-20261111-WA0007.opus": ("FLACO", [
        "Okay, Carlos, pay attention.",
        "I sent you the account in writing, the Caja Sur one, the one ending in zero one.",
        ("One hundred and forty every Monday, and you send me the screenshot.", P2)], ["forty|140", "monday"]),
    f"{B.B}/Voz 003.m4a": ("CARLOS", [
        "It is two thirty in the morning, Monday, November twenty-third.",
        "I got to the Terminal depot, and someone had left a note on the door.",
        "It says last warning: that we get in line with Los Malditos del Puente, or the next dead man is one of us.",
        ("I already took a photo. Tomorrow I will tell the owner. I am scared for my daughter.", P2)], ["terminal", "maldito"]),
    f"{B.C}/PTT-20261122-WA0005.opus": ("X332", [
        "Hey, minibus driver. Did you see the video?",
        "That is how bus twelve ended up, for not listening.",
        ("If you do not deposit on Friday, we kill you. You are next.", P2)], ["video", "kill you"]),
    f"{B.C}/Voz 006.m4a": ("PEDRO", [
        "Thursday, November twenty-sixth, a quarter past seven in the morning.",
        "At six forty, between the Mercado stop and the Puente, two guys on a motorcycle shot at my bus.",
        "They shattered my windshield. Thank God they did not hit me.",
        "Yesterday's audio, the one about our coworker Carlos, was sent to the drivers' group. We all got it.",
        ("I do not know what to do anymore.", P2)], ["mercado", "motorcycle"]),
    f"{B.D}/PTT-20261114-WA0003.opus": ("TIO", [
        "This is el Tio, pal. Los de la Curva are not playing around.",
        "Five thousand soles one time only, and five soles per pass at the curve.",
        ("I already sent you the account. You have until Monday, or we kill you.", P2)], ["curva", "kill you"]),
    f"{B.D}/Voz 001.m4a": ("LUIS", [
        "Thursday, November nineteenth. I am not going out to work anymore.",
        "They sent me a photo of my house. I am scared for my kids.",
        ("I am going to leave the van with the owner. May God protect us.", P2)], ["work", "house"]),
    f"{B.E}/PTT-20261120-WA0002.opus": ("FLACO", [
        ("Hey, fare collector, tell your driver to catch up on his payments.", {"far": True, "g": 1.0}),
        ("Tomorrow at six, same place.", {"far": True, "g": 1.0, "p": 0.2})], None),   # stays inaudible on purpose
    f"{B.E}/Voz 007.m4a": ("MARCO", [
        "Saturday, November twenty-first. They called me again, from a private number.",
        "They told me: if you do not pay, you know.",
        "I do not have money. I am a fare collector, I make forty soles a day.",
        ("Here in Comas, we are all in the same situation.", P2)], ["private number", "comas"]),
    f"{B.E}/Voz 008.m4a": ("MARCO", [
        ("Sunday, November twenty-second. Today they killed my son Kevin.", {"p": 0.8}),
        ("At eight at night, leaving the institute. He was nineteen years old.", {"p": 0.8}),
        ("They had written to me that they knew where he studied. I did not pay.", {"p": 0.9}),
        ("Let this be on record.", P2)], ["killed my son", "kevin"]),
    f"{B.G}/PTT-20261115-WA0006.opus": ("TIBURON", [
        "Mister Victor, good evening.",
        ("This is Los Tee-boo-roh-nes del Koh-no.", {"ls": 1.1}),  # spelled for the English voice: heard as Los Tiburones del Cono
        "You have eighteen buses, and your office is next to the depot. We know everything.",
        "We do not ask twice. Thirty thousand to sign up.",
        ("I already sent you the code to pay. If not, we kill your drivers.", P2)], ["tiburones", "kill your drivers"]),
    f"{B.G}/Voz 004.m4a": ("VICTOR", [
        "Saturday the twenty-first. Yesterday, Friday, at five fifty in the afternoon, they burned bus twelve, between the Mercado and the Puente.",
        "The driver survived because he ran off the bus with the passengers.",
        "On Tuesday the seventeenth we paid five thousand soles to Los Tiburones, and they still burned our bus.",
        ("I do not know who to pay anymore. There are several groups.", P2)], ["mercado", "five thousand|5,000|5000"]),
    f"{B.G}/Voz 005.m4a": ("VICTOR", [
        "Wednesday the twenty-fifth. Today at one in the afternoon they killed Carlos, our driver.",
        "It was right on the Panamericana, between the Hospital and the Fabrica. Two guys on a motorcycle.",
        "He had paid on Monday. His family is devastated.",
        ("We are going to stop the service.", P2)], ["hospital", "carlos"]),
    f"{B.NA}/PTT-20261127-WA0003.opus": ("FLACO", [
        "Hey, Julio, listen.",
        "Starting in December it is twenty-five soles a day per bus. Every Monday, as always.",
        ("Whoever does not pay, dies. That is how this works.", P2)], ["twenty-five|twenty five|25", "dies"]),
}
GROUP = (B.segs("FORZADO", [("Coworkers of line forty-seven, they are telling me to tell you this.", {"p": 0.5}),
                            ("The driver of the C, two, M, five, one, nine is lying on the road, for not getting in line.", {"p": 0.6, "ls": 1.08})])
         + B.segs("FLACO", [("Tell them the next one is someone else.", {"far": True, "p": 0.5})])
         + B.segs("FORZADO", [("They say the next one is someone else. Get in line, coworkers, please, do it.", P2)]))

_ASR = None


def heard(path):
    global _ASR
    import numpy as np
    from faster_whisper import WhisperModel
    if _ASR is None:
        _ASR = WhisperModel("small", device="cpu", compute_type="int8", download_root=os.path.join(HERE, "whisper-models"))
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs, info = _ASR.transcribe(a, beam_size=5)          # no language given: auto-detect, like the NAS "other" option
    return info.language, " ".join(s.text for s in segs).strip()


def to_m4a(src_opus, dst):   # same conversion as the old plan B
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src_opus, "-map_metadata", "-1", "-fflags", "+bitexact",
                    "-flags:a", "+bitexact", "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-ar", "48000", dst], check=True)


def make(rel, sg, fmt, amb, snr, seed, when, keys, tmp):
    dst_rel = rel[:-5] + ".m4a" if rel.endswith(".opus") else rel
    dst = os.path.join(OUT, dst_rel)
    for attempt in range(6):
        if fmt == "opus":
            o = os.path.join(tmp, "x.opus")
            V.build(o, sg, ambience_kind=amb, snr_db=snr, seed=seed + 100 * attempt, fmt="opus")
            to_m4a(o, dst)
        else:
            V.build(dst, sg, ambience_kind=amb, snr_db=snr, seed=seed + 100 * attempt, fmt="m4a", creation_time=B.utc_iso(when))
        if keys is None:
            return dst_rel, "inaudible a proposito", ""
        lang, txt = heard(dst)
        low = txt.lower()
        miss = [k for k in keys if not any(x in low for x in k.split("|"))]
        if not miss:
            return dst_rel, f"ok ({lang})", txt
        print("  reintento", dst_rel, lang, "faltan", miss, flush=True)
    return dst_rel, f"SIN CONFIRMAR ({lang}) faltan {miss}", txt


def main():
    tmp = tempfile.mkdtemp(prefix="en_")
    results, renames = [], {}
    for rel, when, fmt, amb, snr, seed, _old in B.AUDIO:
        who, lines, keys = EN[rel]
        sg = GROUP if rel == "GROUP_AUDIO" else B.segs(who, lines)
        target_rel = "_group.opus" if rel == "GROUP_AUDIO" else rel
        dst_rel, status, txt = make(target_rel, sg, fmt, amb, snr, seed, when, keys, tmp)
        if rel == "GROUP_AUDIO":
            src = os.path.join(OUT, dst_rel)
            for crel, _ in B.GROUP_AUDIO_COPIES:
                new = crel[:-5] + ".m4a"
                open(os.path.join(OUT, new), "wb").write(open(src, "rb").read())
                renames[crel] = new
                results.append((new, status, txt))
            os.remove(src)
        else:
            if rel != dst_rel:
                renames[rel] = dst_rel
            results.append((dst_rel, status, txt))
        print("audio", dst_rel, status, flush=True)
    for old in renames:                                   # drop the old .opus files
        p = os.path.join(OUT, old)
        if os.path.exists(p):
            os.remove(p)
    rows = list(csv.DictReader(open(MAN, encoding="utf-8")))
    for r in rows:
        r["ruta"] = renames.get(r["ruta"], r["ruta"])
    with open(MAN, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader(); w.writerows(rows)
    with open(os.path.join(HERE, "..", "QA-AUDIO-INGLES.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# Control local del audio en inglés (12 dic 2026)\n\n"
                "Transcripción local con faster-whisper `small` **sin indicar idioma** (detección automática, como la opción "
                "`other` del NAS). Este modelo no es el del NAS: solo muestra que el audio se entiende.\n\n"
                "| Archivo | Resultado | Transcripción local |\n|---|---|---|\n")
        for p, s, t in sorted(results):
            f.write(f"| `{p}` | {s} | {t.replace('|', '/')} |\n")
    print("listo")


if __name__ == "__main__":
    main()
