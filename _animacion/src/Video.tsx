import React from 'react';
import {AbsoluteFill, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {Lumi, Bit} from './Personajes';
import {Fondo} from './Fondo';
import {Escena} from './Escenas';

export type Palabra = {w: string; s: number};
export type Frase = {escena: string; texto: string; inicio: number; dur: number; palabras: Palabra[]; visual: any};
export type Tiempos = {total: number; frases: Frase[]};
export type VideoProps = {id: string; tiempos?: Tiempos};

export const C = {
  navy: '#0b0a3a',
  navy2: '#16135a',
  mint: '#5ee0c8',
  cream: '#fff8ea',
  coral: '#ff7a6b',
  sun: '#ffc857',
  lila: '#8f7cff',
};

const fontCss = `
@font-face{font-family:'Fredoka';src:url('${staticFile('fredoka-600.woff2')}') format('woff2');font-weight:600}
@font-face{font-family:'Fredoka';src:url('${staticFile('fredoka-700.woff2')}') format('woff2');font-weight:700}
`;

// ¿Está hablando en el instante t? Devuelve apertura de boca 0..1
export const boca = (t: number, frases: Frase[]) => {
  for (const f of frases) {
    if (t < f.inicio || t > f.inicio + f.dur) continue;
    const ws = f.palabras;
    for (let i = 0; i < ws.length; i++) {
      const fin = i + 1 < ws.length ? ws[i + 1].s : f.inicio + f.dur;
      if (t >= ws[i].s && t < Math.min(fin, ws[i].s + 0.45)) {
        const p = (t - ws[i].s) * 9;
        return 0.35 + 0.65 * Math.abs(Math.sin(p));
      }
    }
  }
  return 0;
};

const Subtitulos: React.FC<{frases: Frase[]}> = ({frases}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const f = frases.find((x) => t >= x.inicio - 0.05 && t <= x.inicio + x.dur + 0.25);
  if (!f) return null;
  const ws = f.palabras;
  let idx = ws.findIndex((w, i) => t >= w.s && (i + 1 >= ws.length || t < ws[i + 1].s));
  if (idx < 0) idx = t < ws[0].s ? 0 : ws.length - 1;
  const g = Math.floor(idx / 3) * 3; // bloques de 3 palabras
  const grupo = ws.slice(g, g + 3);
  const desde = grupo[0].s;
  const pop = spring({frame: Math.round((t - desde) * fps), fps, config: {damping: 12, stiffness: 180}});
  return (
    <div style={{position: 'absolute', top: 250, left: 60, right: 60, textAlign: 'center', transform: `scale(${0.85 + 0.15 * pop})`}}>
      {grupo.map((w, i) => {
        const activa = g + i === idx;
        const clave = /PROMPTS|IA|empleado|segundos|técnico|pyme|autónomo/i.test(w.w);
        return (
          <span
            key={i}
            style={{
              fontFamily: 'Fredoka',
              fontWeight: 700,
              fontSize: 96,
              lineHeight: 1.15,
              margin: '0 14px',
              display: 'inline-block',
              color: activa ? (clave ? C.sun : C.mint) : C.cream,
              WebkitTextStroke: '3px #07062a',
              textShadow: '0 8px 0 #07062a, 0 0 30px rgba(0,0,0,.35)',
              transform: activa ? 'translateY(-6px) scale(1.06)' : 'none',
            }}
          >
            {w.w}
          </span>
        );
      })}
    </div>
  );
};

// RESULTADO en texto enorme desde el fotograma 1 (visual.resultado de la primera frase)
const Resultado: React.FC<{texto: string; hasta: number}> = ({texto, hasta}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  if (t > hasta) return null;
  const sale = interpolate(t, [hasta - 0.25, hasta], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const late = 1 + 0.025 * Math.sin(t * 8);
  return (
    <div style={{position: 'absolute', top: 200, left: 50, right: 50, display: 'flex', justifyContent: 'center', opacity: sale}}>
      <div style={{background: C.sun, border: '8px solid #07062a', borderRadius: 44, padding: '30px 40px', boxShadow: '0 16px 0 #07062a', textAlign: 'center', transform: `rotate(-2deg) scale(${late})`,
        fontFamily: 'Fredoka', fontWeight: 700, fontSize: 104, lineHeight: 1.05, color: C.navy}}>
        {texto}
      </div>
    </div>
  );
};

export const Video: React.FC<VideoProps> = ({tiempos}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (!tiempos) return null;
  const fr = tiempos.frases;
  return (
    <AbsoluteFill style={{background: C.navy, fontFamily: 'Fredoka'}}>
      <style>{fontCss}</style>
      <Fondo />
      {fr.map((f, i) => {
        const from = Math.max(0, Math.round((i === 0 ? 0 : f.inicio - 0.15) * fps));
        const next = i + 1 < fr.length ? fr[i + 1].inicio - 0.15 : tiempos.total;
        return (
          <Sequence key={i} from={from} durationInFrames={Math.round(next * fps) - from} layout="none">
            <Escena frase={f} frases={fr} desde={from / fps} ultimo={i === fr.length - 1} />
          </Sequence>
        );
      })}
      {['choque', 'movil'].includes(fr[0].visual?.tipo) ? (
        <Subtitulos frases={fr.slice(1)} />
      ) : fr[0].visual?.resultado ? (
        <>
          <Resultado texto={fr[0].visual.resultado} hasta={fr[0].inicio + fr[0].dur + 0.1} />
          <Subtitulos frases={fr.slice(1)} />
        </>
      ) : (
        <Subtitulos frases={fr} />
      )}
      {/* barra de progreso: el vídeo se ve corto y da ganas de acabarlo */}
      <div style={{position: 'absolute', top: 0, left: 0, height: 14, width: `${Math.min(100, (frame / fps / tiempos.total) * 100)}%`, background: C.coral}} />
      {/* marca */}
      <div style={{position: 'absolute', top: 120, left: 0, right: 0, textAlign: 'center', fontWeight: 600, fontSize: 34, letterSpacing: 4, color: 'rgba(255,248,234,.55)'}}>
        @worthlens.media
      </div>
    </AbsoluteFill>
  );
};
