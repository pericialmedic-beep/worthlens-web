import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';

// Despacho nocturno acogedor de WorthLens: ventana con ciudad, lámpara, planta, estantería y luces flotantes.
export const Fondo: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const bokeh = [
    [140, 520, 60, '#ff7a6b'], [930, 430, 80, '#8f7cff'], [820, 980, 50, '#5ee0c8'],
    [200, 1150, 70, '#8f7cff'], [560, 380, 40, '#ffc857'], [980, 1300, 55, '#ff7a6b'],
  ] as const;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{background: 'radial-gradient(120% 80% at 50% 35%, #2a2386 0%, #16135a 45%, #0b0a3a 100%)'}} />
      <svg width={1080} height={1920} style={{position: 'absolute'}}>
        {/* ventana */}
        <g opacity={0.9}>
          <rect x={620} y={520} width={360} height={420} rx={26} fill="#0d0c44" stroke="#2f2a8f" strokeWidth={14} />
          <circle cx={900} cy={600} r={36} fill="#fff1c9" opacity={0.95} />
          <circle cx={915} cy={590} r={30} fill="#0d0c44" />
          {[[640, 820, 50, 120], [700, 780, 60, 160], [770, 840, 45, 100], [825, 760, 70, 180], [905, 810, 60, 130]].map(([x, y, w, h], i) => (
            <rect key={i} x={x} y={y} width={w} height={h} fill="#231f78" />
          ))}
          {Array.from({length: 18}).map((_, i) => (
            <rect key={i} x={652 + (i * 37) % 300} y={800 + ((i * 53) % 110)} width={8} height={10} fill="#ffc857" opacity={(Math.sin(t * 2 + i) + 1) / 2 > 0.3 ? 0.85 : 0.2} />
          ))}
          <line x1={800} y1={520} x2={800} y2={940} stroke="#2f2a8f" strokeWidth={10} />
          <line x1={620} y1={730} x2={980} y2={730} stroke="#2f2a8f" strokeWidth={10} />
        </g>
        {/* estantería */}
        <g>
          <rect x={90} y={600} width={300} height={16} rx={8} fill="#2f2a8f" />
          <rect x={110} y={530} width={36} height={70} rx={6} fill="#ff7a6b" />
          <rect x={152} y={545} width={30} height={55} rx={6} fill="#5ee0c8" />
          <rect x={188} y={520} width={40} height={80} rx={6} fill="#8f7cff" />
          <circle cx={300} cy={575} r={26} fill="#ffc857" />
          <rect x={90} y={760} width={300} height={16} rx={8} fill="#2f2a8f" />
          <rect x={120} y={700} width={110} height={60} rx={10} fill="#fff8ea" opacity={0.9} />
          <path d="M 135 745 l 25 -22 l 20 14 l 30 -28" stroke="#5ee0c8" strokeWidth={6} fill="none" strokeLinecap="round" />
        </g>
        {/* suelo */}
        <rect x={0} y={1560} width={1080} height={360} fill="#100e4a" />
        <rect x={0} y={1556} width={1080} height={10} fill="#2f2a8f" />
        {/* planta */}
        <g transform={`translate(960 1560) rotate(${Math.sin(t * 1.5) * 2})`}>
          <path d="M 0 -60 q -60 -80 -20 -170 q 20 80 20 170" fill="#3ccf9e" />
          <path d="M 0 -60 q 70 -60 50 -150 q -40 60 -50 150" fill="#2fb487" />
          <path d="M -50 -70 h 100 l -15 70 h -70 z" fill="#ff7a6b" />
        </g>
      </svg>
      {bokeh.map(([x, y, r, c], i) => (
        <div key={i} style={{position: 'absolute', left: x - r, top: y + Math.sin(t * 0.8 + i) * 25 - r, width: r * 2, height: r * 2, borderRadius: '50%', background: c, opacity: 0.18, filter: 'blur(18px)'}} />
      ))}
    </AbsoluteFill>
  );
};
