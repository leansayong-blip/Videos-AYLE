import React from "react";
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from "remotion";

type Tok = {text: string; startMs: number; endMs: number; hl: boolean};
type Hook = {text: string; start: number; end: number};
type Data = {tokens: Tok[]; hooks: Hook[]; cover: string; coverEnd: number};

const FONT = "'Inter Display', Inter, sans-serif";
const YELLOW = "#FFE45E";
const strokeStyle = (w: number): React.CSSProperties => ({
  WebkitTextStroke: `${w}px #000`,
  paintOrder: "stroke fill",
  textShadow: "0 6px 18px rgba(0,0,0,.6)",
});

// groupe les mots en phrases (coupure quand il y a un blanc entre deux mots)
const phrases = (tokens: Tok[]) => {
  const out: Tok[][] = [];
  let cur: Tok[] = [];
  tokens.forEach((t, i) => {
    if (cur.length && t.startMs - tokens[i - 1].endMs > 50) { out.push(cur); cur = []; }
    cur.push(t);
  });
  if (cur.length) out.push(cur);
  return out;
};

const Word: React.FC<{t: Tok; t0: number; active: boolean}> = ({t, t0, active}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const enter = (t.startMs / 1000) * fps;
  const p = spring({frame: frame - enter, fps, config: {damping: 12, mass: 0.6}});
  const scale = interpolate(p, [0, 1], [0.6, 1]) * (active ? 1.08 : 1);
  return (
    <span style={{
      display: "inline-block", transform: `scale(${scale})`, opacity: interpolate(p, [0, 1], [0, 1]),
      color: t.hl ? YELLOW : "#fff", margin: "0 0.14em",
    }}>{t.text}</span>
  );
};

const Phrase: React.FC<{ws: Tok[]; next?: number}> = ({ws, next}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = ws[0].startMs / 1000, b = ws[ws.length - 1].endMs / 1000;
  const end = Math.min(b + 0.35, next ? next - 0.05 : b + 0.35);
  const f0 = a * fps, f1 = end * fps;
  if (frame < f0 - 2 || frame > f1) return null;
  const op = interpolate(frame, [f0 - 2, f0 + 2, f1 - 6, f1], [0, 1, 1, 0], {extrapolateLeft: "clamp", extrapolateRight: "clamp"});
  const t = (frame / fps) * 1000;
  return (
    <AbsoluteFill style={{justifyContent: "flex-end", alignItems: "center", paddingBottom: 1920 - 1360 - 120, opacity: op}}>
      <div style={{fontFamily: FONT, fontWeight: 700, fontSize: 66, lineHeight: 1.12, textAlign: "center", width: 900, ...strokeStyle(7)}}>
        {ws.map((w, i) => <Word key={i} t={w} t0={a} active={t >= w.startMs && t < w.endMs} />)}
      </div>
    </AbsoluteFill>
  );
};

const Cover: React.FC<{text: string; end: number}> = ({text, end}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (frame > end * fps) return null;
  const lines = text.split("\n");
  const op = interpolate(frame, [(end - 0.4) * fps, end * fps], [1, 0], {extrapolateLeft: "clamp"});
  return (
    <AbsoluteFill style={{justifyContent: "center", alignItems: "center", opacity: op}}>
      <div style={{fontFamily: FONT, fontWeight: 800, fontSize: 100, lineHeight: 1.05, textAlign: "center", width: 960, ...strokeStyle(9)}}>
        {lines.map((l, i) => {
          const p = spring({frame: frame - i * 5, fps, config: {damping: 14, mass: 0.7}});
          const hi = i === lines.length - 1;
          return <div key={i} style={{transform: `translateY(${interpolate(p, [0, 1], [40, 0])}px)`, opacity: p, color: hi ? YELLOW : "#fff"}}>{l}</div>;
        })}
      </div>
    </AbsoluteFill>
  );
};

// carte « dossier » : texte tapé lettre par lettre, filet qui se trace, sortie en fondu
const Stamp: React.FC<{h: Hook}> = ({h}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const f0 = h.start * fps, f1 = h.end * fps;
  if (frame < f0 || frame > f1) return null;
  const n = Math.floor(interpolate(frame, [f0, f0 + 14], [0, h.text.length], {extrapolateRight: "clamp"}));
  const line = interpolate(frame, [f0 + 4, f0 + 22], [0, 100], {extrapolateRight: "clamp"});
  const op = interpolate(frame, [f1 - 8, f1], [1, 0], {extrapolateLeft: "clamp"});
  return (
    <AbsoluteFill style={{justifyContent: "flex-end", alignItems: "center", paddingBottom: 1920 - 1690 - 50, opacity: op}}>
      <div style={{fontFamily: FONT, fontWeight: 800, fontSize: 56, letterSpacing: "0.12em", color: "#fff", ...strokeStyle(6)}}>
        {h.text.slice(0, n)}<span style={{opacity: frame % 12 < 6 ? 1 : 0}}>▌</span>
      </div>
      <div style={{width: `${line * 8}px`, maxWidth: 800, height: 6, background: YELLOW, marginTop: 10, boxShadow: "0 4px 12px rgba(0,0,0,.6)"}} />
    </AbsoluteFill>
  );
};

export const Overlay: React.FC<{data: Data}> = ({data}) => {
  const ps = phrases(data.tokens);
  return (
    <AbsoluteFill>
      <Cover text={data.cover} end={data.coverEnd} />
      {data.hooks.slice(1).map((h, i) => <Stamp key={i} h={h} />)}
      {ps.map((ws, i) => <Phrase key={i} ws={ws} next={ps[i + 1]?.[0].startMs / 1000} />)}
    </AbsoluteFill>
  );
};
