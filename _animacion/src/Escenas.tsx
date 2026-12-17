import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing, staticFile, Img} from 'remotion';
import {Lumi, Bit} from './Personajes';
import {Frase, boca, C} from './Video';

type EP = {frase: Frase; frases: Frase[]; desde: number; ultimo: boolean};

// instante (s) en que se dice la primera palabra que empieza por `clave`
export const momento = (f: Frase, clave?: string) => {
  if (!clave) return f.inicio;
  const k = clave.toLowerCase();
  const w = f.palabras.find((p) => p.w.toLowerCase().replace(/[^a-záéíóúñü0-9.º]/g, '').startsWith(k));
  return w ? w.s : f.inicio;
};

const useT = (desde: number) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  return {t: desde + frame / fps, fps, local: frame};
};

const pop = (t: number, en: number, fps: number, damping = 11) =>
  t < en ? 0 : spring({frame: Math.round((t - en) * fps), fps, config: {damping, stiffness: 170}});

const Pos: React.FC<{x: number; y: number; s?: number; r?: number; o?: number; children: React.ReactNode}> = ({x, y, s = 1, r = 0, o = 1, children}) => (
  <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${s}) rotate(${r}deg)`, opacity: o}}>{children}</div>
);

const Entrada: React.FC<{desde: number; children: React.ReactNode}> = ({desde, children}) => {
  const {t, fps} = useT(desde);
  const e = pop(t, desde, fps, 14);
  return <AbsoluteFill style={{opacity: Math.min(1, e * 1.5), transform: `translateY(${(1 - e) * 60}px)`}}>{children}</AbsoluteFill>;
};

const Tarjeta: React.FC<{w: number; children: React.ReactNode; style?: React.CSSProperties}> = ({w, children, style}) => (
  <div style={{width: w, background: C.cream, borderRadius: 40, border: `7px solid ${C.navy}`, boxShadow: `0 16px 0 ${C.navy}, 0 30px 60px rgba(0,0,0,.35)`, padding: '34px 40px', boxSizing: 'border-box', color: C.navy, ...style}}>
    {children}
  </div>
);

const Check: React.FC<{v: number}> = ({v}) => (
  <svg width={70} height={70} viewBox="0 0 70 70">
    <circle cx={35} cy={35} r={31} fill={v > 0 ? C.mint : '#e9e2d2'} stroke={C.navy} strokeWidth={5} />
    <path d="M 20 36 l 10 10 l 20 -22" stroke={C.navy} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" strokeDasharray={60} strokeDashoffset={60 * (1 - Math.min(1, v))} />
  </svg>
);

const Icono: React.FC<{tipo: string}> = ({tipo}) => {
  const s = {stroke: C.navy, strokeWidth: 6, strokeLinejoin: 'round' as const, strokeLinecap: 'round' as const};
  return (
    <svg width={120} height={120} viewBox="0 0 120 120">
      <circle cx={60} cy={60} r={56} fill={tipo === 'chat' ? C.mint : tipo === 'calendario' ? C.sun : C.lila} {...s} />
      {tipo === 'chat' && (
        <>
          <path d="M 30 38 h 60 a 8 8 0 0 1 8 8 v 26 a 8 8 0 0 1 -8 8 h -34 l -14 12 v -12 h -12 a 8 8 0 0 1 -8 -8 v -26 a 8 8 0 0 1 8 -8 z" fill={C.cream} {...s} />
          <circle cx={45} cy={59} r={5} fill={C.navy} /><circle cx={60} cy={59} r={5} fill={C.navy} /><circle cx={75} cy={59} r={5} fill={C.navy} />
        </>
      )}
      {tipo === 'calendario' && (
        <>
          <rect x={28} y={34} width={64} height={56} rx={8} fill={C.cream} {...s} />
          <line x1={28} y1={50} x2={92} y2={50} {...s} />
          <line x1={44} y1={28} x2={44} y2={40} {...s} /><line x1={76} y1={28} x2={76} y2={40} {...s} />
          <rect x={40} y={60} width={12} height={10} fill={C.coral} /><rect x={58} y={60} width={12} height={10} fill={C.navy} /><rect x={40} y={74} width={12} height={10} fill={C.navy} />
        </>
      )}
      {tipo === 'grafico' && (
        <>
          <rect x={30} y={70} width={14} height={20} fill={C.cream} {...s} />
          <rect x={53} y={54} width={14} height={36} fill={C.cream} {...s} />
          <rect x={76} y={36} width={14} height={54} fill={C.mint} {...s} />
        </>
      )}
    </svg>
  );
};

// ---------- ESCENAS ----------

const Caos: React.FC<EP> = ({frase, frases, desde}) => {
  const {t, fps} = useT(desde);
  const v = frase.visual;
  const tIA = momento(frase, v.ayudante_en || 'IA');
  const llega = pop(t, tIA - 0.1, fps, 10);
  const tEmp = momento(frase, 'empleado');
  const items: string[] = v.items;
  const colores = [C.coral, C.sun, C.lila, C.mint, '#7fd0ff'];
  return (
    <AbsoluteFill>
      {items.map((it, i) => {
        const ang = (i / items.length) * Math.PI * 2 + t * 1.3;
        const ent = pop(t, frase.inicio + 0.25 + i * 0.28, fps, 9);
        // antes de la IA giran alrededor de Lumi; después vuelan ordenados hacia Bit
        const ox = 470 + Math.cos(ang) * 250, oy = 880 + Math.sin(ang) * 200;
        const dx = 770, dy = 1260;
        const x = interpolate(llega, [0, 1], [ox, dx]);
        const y = interpolate(llega, [0, 1], [oy, dy]);
        return (
          <Pos key={i} x={x} y={y} s={ent * interpolate(llega, [0, 0.8, 1], [1, 0.6, 0], {extrapolateRight: 'clamp'})} r={interpolate(llega, [0, 1], [Math.sin(t * 4 + i) * 14, -3 + i * 1.5])}>
            <div style={{background: C.cream, border: `6px solid ${C.navy}`, borderRadius: 18, padding: '14px 24px', fontWeight: 700, fontSize: 40, color: C.navy, boxShadow: `0 8px 0 ${C.navy}`, borderLeft: `20px solid ${colores[i % 5]}`, whiteSpace: 'nowrap'}}>
              {it}
            </div>
          </Pos>
        );
      })}
      <Pos x={330 + interpolate(llega, [0, 1], [0, -60])} y={1360} s={1.05}>
        <Lumi t={t} boca={boca(t, frases)} humor={llega > 0.5 ? 'feliz' : 'agobio'} brazoI={llega > 0.5 ? 20 : -150 + Math.sin(t * 9) * 20} brazoD={llega > 0.5 ? -110 : -150 + Math.cos(t * 9) * 20} />
      </Pos>
      <Pos x={770} y={interpolate(llega, [0, 1], [-300, 1330])} s={1}>
        <Bit t={t} etiqueta="IA" brazoI={-120 + Math.sin(t * 7) * 25} />
      </Pos>
      {t > tEmp - 0.1 && (
        <Pos x={770} y={980} s={pop(t, tEmp - 0.1, fps, 8)} r={-6}>
          <div style={{background: C.sun, border: `6px solid ${C.navy}`, borderRadius: 999, padding: '14px 34px', fontWeight: 700, fontSize: 46, color: C.navy, boxShadow: `0 8px 0 ${C.navy}`, whiteSpace: 'nowrap'}}>
            ★ {v.etiqueta}
          </div>
        </Pos>
      )}
    </AbsoluteFill>
  );
};

const Checks: React.FC<EP> = ({frase, frases, desde}) => {
  const {t, fps} = useT(desde);
  const v = frase.visual;
  const tSeg = momento(frase, 'segundos');
  return (
    <Entrada desde={desde}>
      <Pos x={540} y={800}>
        <Tarjeta w={860}>
          <div style={{fontSize: 34, fontWeight: 600, opacity: 0.6}}>{v.sup ?? 'Datos del cliente'}</div>
          <div style={{fontSize: 52, fontWeight: 700, marginBottom: 22}}>{v.titulo}</div>
          {v.items.map(([clave, txt]: [string, string], i: number) => {
            const en = momento(frase, clave);
            const p = pop(t, en - 0.05, fps, 12);
            return (
              <div key={i} style={{display: 'flex', alignItems: 'center', gap: 24, padding: '18px 0', borderTop: '4px dashed #e2d8c4', opacity: 0.35 + 0.65 * Math.min(1, p), transform: `translateX(${(1 - Math.min(1, p)) * 40}px)`}}>
                <Check v={p} />
                <div style={{fontSize: 50, fontWeight: 700}}>{txt}</div>
              </div>
            );
          })}
        </Tarjeta>
      </Pos>
      {frase.palabras.some((w) => /segundos/i.test(w.w)) && t > tSeg - 0.1 && (
        <Pos x={830} y={500} s={pop(t, tSeg - 0.1, fps, 8)} r={8}>
          <div style={{background: C.coral, color: C.cream, border: `6px solid ${C.navy}`, borderRadius: 999, padding: '12px 30px', fontWeight: 700, fontSize: 44, boxShadow: `0 8px 0 ${C.navy}`, whiteSpace: 'nowrap'}}>⏱ en segundos</div>
        </Pos>
      )}
      <Pos x={250} y={1370} s={0.85}>
        <Lumi t={t} boca={boca(t, frases)} brazoD={-60 + Math.sin(t * 5) * 15} />
      </Pos>
      <Pos x={820} y={1380} s={0.8}>
        <Bit t={t} etiqueta="IA" brazoI={-40 + Math.sin(t * 16) * 18} brazoD={-40 + Math.cos(t * 16) * 18} />
      </Pos>
    </Entrada>
  );
};

const Tarjetas: React.FC<EP> = ({frase, frases, desde}) => {
  const {t, fps} = useT(desde);
  const v = frase.visual;
  return (
    <Entrada desde={desde}>
      {v.items.map(([clave, icono, txt]: [string, string, string], i: number) => {
        const p = pop(t, momento(frase, clave) - 0.1, fps, 12);
        return (
          <Pos key={i} x={540 + (1 - Math.min(p, 1)) * 700} y={560 + i * 225} r={(i - 1) * 1.5}>
            <Tarjeta w={840} style={{display: 'flex', alignItems: 'center', gap: 30, padding: '22px 34px'}}>
              <Icono tipo={icono} />
              <div style={{fontSize: 54, fontWeight: 700}}>{txt}</div>
            </Tarjeta>
          </Pos>
        );
      })}
      <Pos x={240} y={1400} s={0.8}>
        <Lumi t={t} boca={boca(t, frases)} brazoD={-100} />
      </Pos>
      <Pos x={840} y={1410} s={0.75}>
        <Bit t={t} etiqueta="IA" brazoI={-130 + Math.sin(t * 6) * 20} />
      </Pos>
    </Entrada>
  );
};

const Dialogo: React.FC<EP> = ({frase, frases, desde}) => {
  const {t, fps} = useT(desde);
  const v = frase.visual;
  const tSello = momento(frase, v.sello_en);
  const tBur = momento(frase, v.burbuja_en);
  const ok = tBur + 1.1;
  return (
    <Entrada desde={desde}>
      {t > tSello - 0.1 && (
        <Pos x={540} y={600} s={interpolate(pop(t, tSello - 0.1, fps, 7), [0, 1], [2.2, 1])} r={-7} o={Math.min(1, pop(t, tSello - 0.1, fps, 7))}>
          <div style={{border: `9px solid ${C.coral}`, color: C.coral, borderRadius: 26, padding: '18px 40px', fontWeight: 700, fontSize: 64, background: 'rgba(11,10,58,.6)', whiteSpace: 'nowrap'}}>{v.sello}</div>
        </Pos>
      )}
      {t > tBur - 0.1 && (
        <Pos x={460} y={900} s={pop(t, tBur - 0.1, fps, 10)}>
          <div style={{position: 'relative', background: C.cream, border: `7px solid ${C.navy}`, borderRadius: 40, padding: '30px 40px', fontSize: 52, fontWeight: 700, color: C.navy, boxShadow: `0 12px 0 ${C.navy}`, width: 700, textAlign: 'center'}}>
            {v.burbuja}
            <div style={{position: 'absolute', left: 80, bottom: -46, width: 0, height: 0, borderLeft: '30px solid transparent', borderRight: '30px solid transparent', borderTop: `46px solid ${C.navy}`}} />
          </div>
        </Pos>
      )}
      {t > ok && (
        <Pos x={810} y={1080} s={pop(t, ok, fps, 8)} r={6}>
          <div style={{background: C.mint, border: `6px solid ${C.navy}`, borderRadius: 999, padding: '12px 34px', fontWeight: 700, fontSize: 48, color: C.navy, boxShadow: `0 8px 0 ${C.navy}`}}>✓ ¡Hecho!</div>
        </Pos>
      )}
      <Pos x={260} y={1380} s={0.9}>
        <Lumi t={t} boca={boca(t, frases)} brazoD={-90 + Math.sin(t * 4) * 20} />
      </Pos>
      <Pos x={820} y={1390} s={0.8}>
        <Bit t={t} etiqueta="IA" brazoI={t > ok ? -150 : 20} brazoD={t > ok ? -150 : 20} />
      </Pos>
    </Entrada>
  );
};

const Cta: React.FC<EP> = ({frase, frases, desde}) => {
  const {t, fps} = useT(desde);
  const v = frase.visual;
  const tCom = momento(frase, v.palabra_en);
  const late = 1 + 0.05 * Math.sin(t * 7);
  const pc = pop(t, tCom - 0.1, fps, 8);
  return (
    <Entrada desde={desde}>
      <Pos x={540} y={600} s={pop(t, frase.inicio + 0.2, fps, 9)} r={-4}>
        <div style={{display: 'flex', alignItems: 'center', gap: 20, background: C.sun, border: `7px solid ${C.navy}`, borderRadius: 30, padding: '20px 40px', fontWeight: 700, fontSize: 58, color: C.navy, boxShadow: `0 10px 0 ${C.navy}`, whiteSpace: 'nowrap'}}>
          🎁 {v.regalo}
        </div>
      </Pos>
      {t > tCom - 0.1 && (
        <Pos x={540} y={880} s={pc * late}>
          <div style={{background: C.mint, border: `8px solid ${C.navy}`, borderRadius: 50, padding: '28px 56px', boxShadow: `0 14px 0 ${C.navy}`, textAlign: 'center', color: C.navy}}>
            <div style={{fontSize: 48, fontWeight: 600}}>{v.etiqueta ?? '💬 Comenta'}</div>
            <div style={{fontSize: 120, fontWeight: 700, letterSpacing: 4, lineHeight: 1}}>{v.palabra}</div>
          </div>
        </Pos>
      )}
      <Pos x={260} y={1380} s={0.9}>
        <Lumi t={t} boca={boca(t, frases)} brazoD={-140 + Math.sin(t * 10) * 25} />
      </Pos>
      <Pos x={820} y={1390} s={0.8}>
        <Bit t={t} etiqueta="IA" brazoI={-140 + Math.sin(t * 10 + 1) * 25} />
      </Pos>
      <Pos x={540} y={1150} s={pop(t, tCom + 0.8, fps, 12)}>
        <Img src={staticFile('logo-worthlens.png')} style={{width: 150, height: 150, borderRadius: '50%'}} />
      </Pos>
    </Entrada>
  );
};


// ---------- v2: GANCHO DE CHOQUE (visible y legible desde el fotograma 0) ----------
const Choque: React.FC<EP> = ({frase, desde}) => {
  const {t, fps} = useT(desde);
  const v = frase.visual;
  const lineas: string[] = v.choque;
  const golpe = interpolate(t, [0, 0.2], [1.12, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.back(2))});
  const temblor = t < 0.35 ? Math.sin(t * 90) * (0.35 - t) * 30 : 0;
  const sub = pop(t, 0.55, fps, 10);
  const emo = pop(t, 0.15, fps, 7);
  return (
    <AbsoluteFill style={{background: v.fondo ?? C.sun, overflow: 'hidden'}}>
      {/* rayos que giran: movimiento desde el primer fotograma */}
      <AbsoluteFill style={{background: `repeating-conic-gradient(from ${t * 25}deg at 50% 46%, rgba(255,255,255,.22) 0deg 9deg, rgba(255,255,255,0) 9deg 22deg)`}} />
      <div style={{position: 'absolute', top: 300, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
        <div style={{background: C.coral, color: C.cream, border: `6px solid ${C.navy}`, borderRadius: 999, padding: '12px 38px', fontWeight: 700, fontSize: 46, letterSpacing: 2, boxShadow: `0 8px 0 ${C.navy}`}}>{v.publico ?? 'AUTÓNOMOS Y PYMES'}</div>
      </div>
      <div style={{position: 'absolute', top: 470, left: 40, right: 40, textAlign: 'center', transform: `scale(${golpe}) translateX(${temblor}px) rotate(-2deg)`}}>
        {lineas.map((l, i) => (
          <div key={i} style={{fontWeight: 700, fontSize: i === lineas.length - 1 ? (l.length > 12 ? 128 : 150) : (l.length > 15 ? 92 : 112), lineHeight: 1.02, color: i === lineas.length - 1 ? C.cream : C.navy,
            WebkitTextStroke: i === lineas.length - 1 ? `10px ${C.navy}` : '0', paintOrder: 'stroke fill', textShadow: i === lineas.length - 1 ? `0 12px 0 ${C.navy}` : 'none', marginBottom: 10}}>{l}</div>
        ))}
      </div>
      <div style={{position: 'absolute', top: 1150, left: 0, right: 0, textAlign: 'center', fontSize: 230, transform: `scale(${0.6 + 0.4 * emo}) rotate(${Math.sin(t * 6) * 8}deg)`}}>{v.emoji}</div>
      <div style={{position: 'absolute', top: 1470, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: Math.min(1, sub), transform: `translateY(${(1 - Math.min(1, sub)) * 40}px)`}}>
        <div style={{background: C.navy, color: C.sun, borderRadius: 30, padding: '18px 44px', fontWeight: 700, fontSize: 64}}>{v.sub}</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- v2: PROMPT QUE SE ESCRIBE SOLO (valor legible: invita a pausar y guardar) ----------
const Prompt: React.FC<EP> = ({frase, frases, desde}) => {
  const {t, fps} = useT(desde);
  const v = frase.visual;
  const txt: string = v.prompt;
  const ini = frase.inicio + 0.15;
  const fin = frase.inicio + Math.max(1.2, frase.dur * 0.7);
  const n = Math.round(interpolate(t, [ini, fin], [0, txt.length], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  const cursor = Math.floor(t * 3) % 2 === 0;
  return (
    <Entrada desde={desde}>
      <Pos x={540} y={560} s={pop(t, desde, fps, 9)} r={-3}>
        <div style={{background: C.sun, border: `7px solid ${C.navy}`, borderRadius: 26, padding: '14px 36px', fontWeight: 700, fontSize: 54, color: C.navy, boxShadow: `0 10px 0 ${C.navy}`, whiteSpace: 'nowrap'}}>📋 COPIA ESTE PROMPT</div>
      </Pos>
      <div style={{position: 'absolute', top: 650, left: 70, right: 70}}>
        <Tarjeta w={940} style={{padding: '34px 40px', minHeight: 520}}>
          <div style={{display: 'flex', gap: 12, marginBottom: 18}}>
            {[C.coral, C.sun, C.mint].map((c, i) => <div key={i} style={{width: 22, height: 22, borderRadius: 11, background: c, border: `3px solid ${C.navy}`}} />)}
            <div style={{marginLeft: 14, fontSize: 30, fontWeight: 600, opacity: 0.55}}>ChatGPT · Claude · Gemini</div>
          </div>
          <div style={{fontSize: 47, fontWeight: 600, lineHeight: 1.28}}>
            {txt.slice(0, n).split(/(\[[^\]]*\]?)/).map((seg, i) => (
              <span key={i} style={seg.startsWith('[') ? {background: C.mint, borderRadius: 10, padding: '0 6px'} : {}}>{seg}</span>
            ))}
            <span style={{opacity: cursor ? 1 : 0, color: C.coral}}>▍</span>
          </div>
        </Tarjeta>
      </div>
      <Pos x={180} y={1500} s={0.6}>
        <Lumi t={t} boca={boca(t, frases)} brazoD={-120 + Math.sin(t * 5) * 15} />
      </Pos>
    </Entrada>
  );
};


// ---------- v3: MÓVIL CON EL RESULTADO YA HECHO (movimiento + dato concreto desde el fotograma 0) ----------
const Movil: React.FC<EP> = ({frase, desde}) => {
  const {t, fps} = useT(desde);
  const v = frase.visual;
  // el móvil ya se ve en el fotograma 0 y sigue subiendo: hay movimiento desde el principio
  const sube = interpolate(t, [0, 0.55], [330, 0], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const giro = interpolate(t, [0, 0.55], [7, -3], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const golpe = interpolate(t, [0, 0.2], [1.1, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.back(2))});
  const lineas: [string, string][] = v.lineas ?? [];
  const sello = pop(t, 0.9, fps, 8);
  return (
    <AbsoluteFill style={{background: v.fondo ?? C.sun, overflow: 'hidden'}}>
      <AbsoluteFill style={{background: `repeating-conic-gradient(from ${t * 25}deg at 50% 60%, rgba(255,255,255,.22) 0deg 9deg, rgba(255,255,255,0) 9deg 22deg)`}} />
      <div style={{position: 'absolute', top: 190, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
        <div style={{background: C.coral, color: C.cream, border: `6px solid ${C.navy}`, borderRadius: 999, padding: '10px 34px', fontWeight: 700, fontSize: 42, letterSpacing: 2, boxShadow: `0 8px 0 ${C.navy}`}}>{v.publico ?? 'AUTÓNOMOS Y PYMES'}</div>
      </div>
      <div style={{position: 'absolute', top: 300, left: 40, right: 40, textAlign: 'center', transform: `scale(${golpe}) rotate(-2deg)`}}>
        <div style={{fontWeight: 700, fontSize: v.titulo?.length > 22 ? 96 : 112, lineHeight: 1.02, color: C.cream, WebkitTextStroke: `10px ${C.navy}`, paintOrder: 'stroke fill', textShadow: `0 12px 0 ${C.navy}`}}>{v.titulo}</div>
      </div>
      {/* móvil */}
      <div style={{position: 'absolute', top: 640, left: 165, width: 750, height: 1180, transform: `translateY(${sube}px) rotate(${giro}deg)`}}>
        <div style={{width: '100%', height: '100%', background: C.navy, borderRadius: 90, padding: 26, boxSizing: 'border-box', boxShadow: '0 40px 80px rgba(0,0,0,.35)'}}>
          <div style={{width: '100%', height: '100%', background: '#efeae2', borderRadius: 66, overflow: 'hidden', position: 'relative'}}>
            <div style={{background: '#128c7e', color: 'white', padding: '34px 36px 24px', fontWeight: 700, fontSize: 40, display: 'flex', alignItems: 'center', gap: 20}}>
              <div style={{width: 64, height: 64, borderRadius: 32, background: C.mint, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 38}}>{v.avatar ?? '🤖'}</div>
              {v.app ?? 'IA'}
            </div>
            <div style={{padding: '30px 30px', display: 'flex', flexDirection: 'column', gap: 22}}>
              {lineas.map(([k, txt], i) => (
                <div key={i} style={{alignSelf: k === 'yo' ? 'flex-end' : 'flex-start', maxWidth: '88%', background: k === 'yo' ? '#d9fdd3' : 'white', borderRadius: 26, padding: '18px 26px', fontSize: 40, fontWeight: 600, lineHeight: 1.22, color: '#111', boxShadow: '0 3px 0 rgba(0,0,0,.12)'}}>
                  {txt.split(/(\*[^*]+\*)/).map((seg, j) => seg.startsWith('*') ? <b key={j} style={{background: C.sun, borderRadius: 8, padding: '0 6px'}}>{seg.slice(1, -1)}</b> : <span key={j}>{seg}</span>)}
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
      {v.sello && (
        <div style={{position: 'absolute', top: 1560, right: 40, transform: `scale(${sello}) rotate(-10deg)`, background: C.coral, color: C.cream, border: `7px solid ${C.navy}`, borderRadius: 30, padding: '16px 30px', fontWeight: 700, fontSize: 58, boxShadow: `0 10px 0 ${C.navy}`}}>{v.sello}</div>
      )}
    </AbsoluteFill>
  );
};

const MAPA: Record<string, React.FC<EP>> = {caos: Caos, checks: Checks, tarjetas: Tarjetas, dialogo: Dialogo, cta: Cta, choque: Choque, prompt: Prompt, movil: Movil};

export const Escena: React.FC<EP> = (p) => {
  const E = MAPA[p.frase.visual?.tipo] ?? Tarjetas;
  return <E {...p} />;
};
