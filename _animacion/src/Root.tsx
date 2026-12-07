import React from 'react';
import {Composition, staticFile} from 'remotion';
import {Video, VideoProps} from './Video';

const FPS = 30;
export const Root: React.FC = () => (
  <Composition
    id="WorthLens"
    component={Video}
    fps={FPS}
    width={1080}
    height={1920}
    durationInFrames={30 * FPS}
    defaultProps={{id: 'pymes-01'} as VideoProps}
    calculateMetadata={async ({props}) => {
      const t = await fetch(staticFile(`${props.id}/tiempos.json`)).then((r) => r.json());
      return {durationInFrames: Math.ceil(t.total * FPS), props: {...props, tiempos: t}};
    }}
  />
);
