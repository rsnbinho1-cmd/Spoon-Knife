import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';

type HelloWorldProps = {
  titleText: string;
};

// A Remotion component is a pure function of the current frame: given the
// same `frame`, it must always render the same output. There is no
// useState/useEffect-driven interactivity here — animation comes from
// deriving values from useCurrentFrame().
export const HelloWorld: React.FC<HelloWorldProps> = ({titleText}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  // Physics-based entrance: scales the title up with a spring instead of a
  // linear tween, so it settles with a little overshoot.
  const scale = spring({
    frame,
    fps,
    config: {damping: 200},
  });

  // Fade the title out over the last 20 frames. `interpolate` is clamped so
  // values never go outside [0, 1] before/after the given input range.
  const opacity = interpolate(frame, [0, 15, 70, 90], [0, 1, 1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: '#0b0b0f',
        alignItems: 'center',
        justifyContent: 'center',
      }}
    >
      <div
        style={{
          transform: `scale(${scale})`,
          opacity,
          fontFamily: 'Helvetica, Arial, sans-serif',
          fontSize: 80,
          fontWeight: 700,
          color: '#ffffff',
        }}
      >
        {titleText}
      </div>
    </AbsoluteFill>
  );
};
