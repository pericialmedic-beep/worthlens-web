import React from 'react';

// Personajes originales de WorthLens.
// Lumi: una lupa (el aro menta del logo) con cara, brazos y piernas. Es la mascota que habla.
// Bit: el «empleado IA», un robot coral con pantalla por cara.

const NAVY = '#0b0a3a';
const MINT = '#5ee0c8';
const CREAM = '#fff8ea';
const CORAL = '#ff7a6b';

type P = {
  t: number; // segundos (para parpadeo y respiración)
  boca?: number; // 0..1
  brazoI?: number; // grados (0 = abajo, -120 = arriba)
  brazoD?: number;
  humor?: 'feliz' | 'agobio' | 'sorpresa';
  andar?: number; // fase de paso
};

const parpadeo = (t: number, semilla = 0) => {
  const c = (t + semilla) % 3.1;
  return c > 2.95 ? 0.12 : 1;
};

const Brazo: React.FC<{x: number; y: number; ang: number; color?: string; flip?: boolean}> = ({x, y, ang, color = NAVY, flip}) => (
  <g transform={`translate(${x} ${y}) rotate(${flip ? -ang : ang})`}>
    <line x1={0} y1={0} x2={0} y2={78} stroke={color} strokeWidth={12} strokeLinecap="round" />
    <circle cx={0} cy={84} r={14} fill={CREAM} stroke={color} strokeWidth={6} />
  </g>
);

export const Lumi: React.FC<P> = ({t, boca = 0, brazoI = 15, brazoD = 15, humor = 'feliz', andar = 0}) => {
  const resp = Math.sin(t * 3.2) * 4;
  const ojo = parpadeo(t);
  const pasoI = Math.sin(andar) * 14;
  const pasoD = -Math.sin(andar) * 14;
  return (
    <svg width={340} height={430} viewBox="-170 -200 340 430" style={{overflow: 'visible'}}>
      {/* sombra */}
      <ellipse cx={0} cy={222} rx={95} ry={14} fill="rgba(0,0,0,.28)" />
      {/* piernas */}
      <g>
        <line x1={-38} y1={110} x2={-38 + pasoI * 0.3} y2={205} stroke={NAVY} strokeWidth={13} strokeLinecap="round" />
        <ellipse cx={-44 + pasoI * 0.3} cy={208} rx={24} ry={12} fill={NAVY} />
        <line x1={38} y1={110} x2={38 + pasoD * 0.3} y2={205} stroke={NAVY} strokeWidth={13} strokeLinecap="round" />
        <ellipse cx={44 + pasoD * 0.3} cy={208} rx={24} ry={12} fill={NAVY} />
      </g>
      <g transform={`translate(0 ${resp})`}>
        {/* mango de la lupa (el «check» del logo) */}
        <g transform="translate(92 92) rotate(-45)">
          <rect x={-14} y={0} width={28} height={70} rx={14} fill={MINT} stroke={NAVY} strokeWidth={6} />
        </g>
        <Brazo x={-128} y={10} ang={brazoI} />
        <Brazo x={128} y={10} ang={brazoD} flip />
        {/* aro y cristal */}
        <circle cx={0} cy={0} r={135} fill={MINT} stroke={NAVY} strokeWidth={7} />
        <circle cx={0} cy={0} r={108} fill={CREAM} stroke={NAVY} strokeWidth={5} />
        <path d="M -70 -55 A 85 85 0 0 1 -20 -92" stroke="#ffffff" strokeWidth={14} strokeLinecap="round" fill="none" opacity={0.9} />
        {/* cara */}
        {humor === 'agobio' ? (
          <>
            <path d="M -58 -22 l 26 14 l -26 14" stroke={NAVY} strokeWidth={9} fill="none" strokeLinecap="round" strokeLinejoin="round" />
            <path d="M 58 -22 l -26 14 l 26 14" stroke={NAVY} strokeWidth={9} fill="none" strokeLinecap="round" strokeLinejoin="round" />
            <path d="M 78 -60 q 8 18 0 26 q -8 -8 0 -26" fill="#7fd0ff" />
          </>
        ) : (
          <>
            <ellipse cx={-40} cy={-12} rx={14} ry={20 * ojo} fill={NAVY} />
            <ellipse cx={40} cy={-12} rx={14} ry={20 * ojo} fill={NAVY} />
            {ojo > 0.5 && <circle cx={-35} cy={-20} r={5} fill="#fff" />}
            {ojo > 0.5 && <circle cx={45} cy={-20} r={5} fill="#fff" />}
          </>
        )}
        <ellipse cx={-70} cy={22} rx={16} ry={10} fill="#ff9aa8" opacity={0.75} />
        <ellipse cx={70} cy={22} rx={16} ry={10} fill="#ff9aa8" opacity={0.75} />
        {/* boca: se abre con la voz */}
        {boca > 0.05 ? (
          <g>
            <ellipse cx={0} cy={36} rx={20 + boca * 6} ry={6 + boca * 18} fill="#3a1030" stroke={NAVY} strokeWidth={4} />
            <ellipse cx={0} cy={44 + boca * 6} rx={10} ry={4 + boca * 4} fill="#ff6f8a" />
          </g>
        ) : humor === 'agobio' ? (
          <path d="M -22 44 q 22 -16 44 0" stroke={NAVY} strokeWidth={7} fill="none" strokeLinecap="round" />
        ) : (
          <path d="M -24 30 q 24 24 48 0" stroke={NAVY} strokeWidth={7} fill="none" strokeLinecap="round" />
        )}
      </g>
    </svg>
  );
};

export const Bit: React.FC<P & {etiqueta?: string}> = ({t, brazoI = 20, brazoD = 20, etiqueta}) => {
  const flota = Math.sin(t * 2.6 + 1) * 8;
  const ojo = parpadeo(t, 1.3);
  const luz = 0.6 + 0.4 * Math.sin(t * 6);
  return (
    <svg width={300} height={400} viewBox="-150 -190 300 400" style={{overflow: 'visible'}}>
      <ellipse cx={0} cy={200} rx={80} ry={12} fill="rgba(0,0,0,.25)" />
      <g transform={`translate(0 ${flota})`}>
        {/* antena */}
        <line x1={0} y1={-120} x2={0} y2={-160} stroke={NAVY} strokeWidth={8} />
        <circle cx={0} cy={-166} r={14} fill={MINT} opacity={luz} stroke={NAVY} strokeWidth={5} />
        <Brazo x={-112} y={40} ang={brazoI} />
        <Brazo x={112} y={40} ang={brazoD} flip />
        {/* cuerpo */}
        <rect x={-80} y={60} width={160} height={110} rx={40} fill={CORAL} stroke={NAVY} strokeWidth={7} />
        {etiqueta && (
          <g>
            <rect x={-62} y={92} width={124} height={44} rx={12} fill={CREAM} stroke={NAVY} strokeWidth={4} />
            <text x={0} y={124} textAnchor="middle" fontFamily="Fredoka" fontWeight={700} fontSize={30} fill={NAVY}>
              {etiqueta}
            </text>
          </g>
        )}
        {/* cabeza */}
        <rect x={-118} y={-122} width={236} height={190} rx={58} fill={CORAL} stroke={NAVY} strokeWidth={7} />
        <rect x={-90} y={-96} width={180} height={138} rx={40} fill={NAVY} />
        <rect x={-48} y={-52} width={26} height={38 * ojo} rx={13} fill={MINT} />
        <rect x={22} y={-52} width={26} height={38 * ojo} rx={13} fill={MINT} />
        <path d="M -26 10 q 26 18 52 0" stroke={MINT} strokeWidth={8} fill="none" strokeLinecap="round" />
      </g>
    </svg>
  );
};
