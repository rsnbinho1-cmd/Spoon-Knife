import {Composition} from 'remotion';
import {HelloWorld} from './HelloWorld';

// Root.tsx is Remotion's entry point: every composition the project can
// render must be registered here with an id, a component, its duration,
// and its dimensions/frame rate.
export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="HelloWorld"
      component={HelloWorld}
      durationInFrames={90}
      fps={30}
      width={1280}
      height={720}
      defaultProps={{
        titleText: 'Fork it. Ship it.',
      }}
    />
  );
};
